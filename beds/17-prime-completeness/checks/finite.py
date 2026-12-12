"""Small synthetic changing-support records. Full spectral absolute value on even arrays."""

from itertools import combinations
from math import gcd, isqrt, log, sqrt

import numpy as np
from scipy.linalg import eigh


CHI = (0, 1, 1j, -1j, -1)
RES = 12


class Level:
    """One coordinate for each signed pair, in the orthonormal even basis."""

    def __init__(self, base, prime):
        self.b, self.p = base, prime
        assert (prime-1) % (base*base) == 0
        assert all(prime % j for j in range(2, isqrt(prime)+1))
        assert (2*13*base)**2 < RES**2*prime
        self.div = [a for a in range(1, base+1) if base % a == 0]
        self.mu = sum(gcd(j, base) == 1 for j in range(base))/base
        self.mass = prime**(-.25)/sqrt(len(self.div)*self.mu)
        self.rows = [(a, m) for a in self.div for m in range(1, isqrt(prime*169)//RES+1)
                     if prime <= (RES*m)**2 < 169*prime and gcd(m, base) == 1]
        self.index = {r: j for j, r in enumerate(self.rows)}
        self.labels = [abs((m*pow(a, -1, prime)+prime//2) % prime-prime//2)
                       for a, m in self.rows]
        assert len(set(self.labels)) == len(self.rows) and min(self.labels) > 0

    def encode(self, n=1):
        # Ordinary unit reciprocal cells j=1,...,12 on [1,13)/12.
        out = np.zeros((len(self.rows), 12), dtype=complex)
        for k, (_, m) in enumerate(self.rows):
            j = isqrt((RES*m)**2//(n*n*self.p))
            if 1 <= j <= 12 and n*(j+1) <= 13:
                out[k, j-1] = self.mass*CHI[m % 5]*sqrt(n*j*(j+1)*self.p/RES)/m
        return out

    def action(self, n):
        out = np.zeros((len(self.rows),)*2)
        for src, (a, m) in enumerate(self.rows):
            l = (m+self.b-1)//self.b
            for q in range(n):
                child = (n*a, m+self.b*((n-1)*l-q))
                if child in self.index:
                    out[self.index[child], src] = 1/sqrt(n)
        assert np.all(np.count_nonzero(out, axis=1) <= 1)
        return out

    def transport(self, target):
        # Send each source line to its children by exact block membership.
        out = np.zeros((len(target.rows), len(self.rows)))
        scale = (self.p/target.p)**.25*sqrt(len(self.div)*self.mu/(len(target.div)*target.mu))
        assert abs(scale*self.mass-target.mass) < 1e-14
        assert target.b % self.b == 0 and all(self.b % (p*p) for p in range(2, self.b+1))
        for col, (a, m) in enumerate(self.rows):
            step = a*self.b
            lo = m//step*step
            for row, (ap, mp) in enumerate(target.rows):
                if gcd(ap, self.b) != a or (m-mp) % step:
                    continue
                if lo**2*target.p < mp**2*self.p <= (lo+step)**2*target.p:
                    out[row, col] = scale
        assert np.all(np.count_nonzero(out, axis=1) <= 1)
        return out

    def spectrum(self):
        p = self.p
        j = np.arange(p)*self.b % p
        j = np.minimum(j, p-j)
        divisor = np.gcd(j, self.b**2)
        height = np.zeros(p)
        height[1:] = np.log(j[1:]/(sqrt(p)*divisor[1:]))
        # F* A F is circulant. Fold the full matrix by t <-> -t.
        # The zero mode has different normalization and is retained.
        circ = np.fft.ifft(height)
        assert np.max(abs(circ.imag)) < 1e-12
        circ = circ.real
        s = np.arange(p//2+1)
        matrix = circ[np.abs(s[:, None]-s)] + circ[s[:, None]+s]
        matrix[0, :] /= sqrt(2)
        matrix[:, 0] /= sqrt(2)
        matrix[s, s] += height[s]
        # Check the folding against the entirely unfolded complex D.
        test = np.random.default_rng(17).normal(size=len(s))
        full = np.r_[test[0], test[1:]/sqrt(2), test[:0:-1]/sqrt(2)]
        dfull = height*full+np.fft.fft(height*np.fft.ifft(full))
        folded = matrix @ test
        assert np.max(abs(dfull-np.r_[folded[0], folded[1:]/sqrt(2),
                                      folded[:0:-1]/sqrt(2)])) < 1e-11
        eig, vec = eigh(matrix, driver="evd", overwrite_a=True)
        assert min(eig) < 0 < max(eig) and max(abs(eig)) <= log(p)
        print(f"  full even dimension {len(eig)}, negative modes {sum(eig<0)}")
        print(f"  spectral range [{min(eig):.8f}, {max(eig):.8f}]")
        restrict = vec[self.labels, :].T
        return np.sqrt(1+abs(eig))[:, None]*restrict, eig, restrict


def check():
    print("Synthetic angular model, 5 -> 10 or 15 -> 30, no admissible lifts")
    r, a, c, h = [Level(*args) for args in ((5, 601), (10, 1601), (15, 2251), (30, 6301))]
    print("  signed rows", [2*len(s.rows) for s in (r, a, c, h)])
    ra, rc, ah, ch, rh = r.transport(a), r.transport(c), a.transport(h), c.transport(h), r.transport(h)
    assert np.linalg.matrix_rank(r.encode()) == 12
    assert not r.action(2).any() and not r.action(3).any()
    assert np.allclose(h.action(2) @ h.action(3), h.action(6))
    assert np.allclose(h.action(3) @ h.action(2), h.action(6))
    plus, eig, spectral = h.spectrum()

    def score(name, diff):
        # Compare with both sign tests and second-moment enclosures.
        y = spectral @ diff
        s = np.linalg.norm(diff, 2)
        t = np.linalg.norm(plus @ diff, 2)
        m = np.linalg.norm(eig[:, None]*y, 2)
        assert s <= t+1e-12 and t*t <= s*(s+m)+1e-12
        for weight in (eig, -eig, eig**2/log(h.p)):
            gram = y.conj().T @ ((1+weight)[:, None]*y)
            assert max(np.linalg.eigvalsh(gram)) <= t*t+1e-12
        print(f"  {name:23s} {s:.9f}  {t:.9f}  {sqrt(s*(s+m)):.9f}")
        return t

    print("  comparison               ordinary     full positive  upper")
    routes = dict(direct=rh, via2=ah @ ra, via3=ch @ rc)
    for left, right in combinations(routes, 2):
        inc = routes[left]-routes[right]
        assert score(left+" - "+right, inc @ r.encode()) > 1e-6
    for name, route in routes.items():
        score(name+" - target", route @ r.encode()-h.encode())
    for path, mid, step, n in (("2", a, ah, 2), ("3", c, ch, 3)):
        fit = 13//n-1
        score("commutator "+path, (step @ mid.action(n)-h.action(n) @ step) @ mid.encode()[:, :fit])
    paths = {
        "2 then 3": h.action(3) @ ah @ a.action(2) @ ra,
        "3 then 2": h.action(2) @ ch @ c.action(3) @ rc,
        "direct 6": h.action(6) @ rh,
    }
    for name, mat in paths.items():
        score(name+" - U6", mat @ r.encode()[:, :1]-h.encode(6)[:, :1])
    for name, mat in routes.items():
        active = mat[mat > 0]
        assert np.allclose(active, h.mass/r.mass)
    print("PASS  full FFT, spectral enclosures, products and telescoping masses")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
