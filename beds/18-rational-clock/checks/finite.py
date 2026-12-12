"""Integer incidences, uncompressed Cayley motion and full derivative scores.

Synthetic levels only. Work in the orthonormal even pairs at chi(2)=i,
unfolding both signs before applying D on the full P labels.
"""

from itertools import product
from math import gcd, isqrt, log, pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import polar
from scipy.sparse import csr_matrix, eye

BEDS = Path(__file__).resolve().parents[2]
SCORE = run_path(str(BEDS/"10-lift-tests/checks/transport.py"))
SPECTRUM = run_path(str(BEDS/"17-prime-completeness/checks/finite.py"))["Level"].spectrum
CHI = np.array([0, 1, 1j, -1j, -1])


def valuation(d, p):
    i = 0
    while d % p == 0:
        i += 1
        d //= p
    return i


def check_masks():
    # Simulate arrows on individual divisor layers. Count paths which
    # survive reversal, including excursions with zero net displacement.
    ratios = [(3, 2), (2, 3), (2, 1), (1, 2), (9, 8), (1, 5)]
    n = 0
    for b in (30, 180, 360, 5400):
        divs = [d for d in range(1, b+1) if b % d == 0]
        for word in product(ratios, repeat=4):
            keep = set(divs)
            for u, v in word:
                keep = {d//v*u for d in keep if d % v == 0 and b % (u*d//v) == 0}
            count = 1
            for p in (2, 3, 5):
                s = [0]
                for u, v in word:
                    s.append(s[-1]+valuation(u, p)-valuation(v, p))
                count *= max(0, 1+valuation(b, p)-max(s)+min(s))
            assert count == len(keep)
            n += 1
    print(f"PASS  {n} words with partial divisor masks")


class Window:
    def __init__(self, base, prime, res):
        self.b, self.p, self.res = base, prime, res
        assert (prime-1) % base**2 == 0 and all(prime % i for i in range(2, isqrt(prime)+1))
        ds = [d for d in range(1, base+1) if base % d == 0]
        ms = [m for m in range(1, isqrt(169*prime)//res+1)
              if prime <= (res*m)**2 < 169*prime and gcd(m, base) == 1]
        self.rows = list(product(ds, ms))
        self.index = {r: j for j, r in enumerate(self.rows)}
        self.labels = [abs((m*pow(d, -1, prime)+prime//2) % prime-prime//2)
                       for d, m in self.rows]
        assert len(set(self.labels)) == len(self.rows) and min(self.labels) > 0
        mu = sum(gcd(j, base) == 1 for j in range(base))/base
        self.mass = prime**(-.25)/sqrt(len(ds)*mu)
        self.n = len(self.rows)

    def launch(self, ratio=1):
        m = np.array([m for d, m in self.rows])
        x = m/sqrt(self.p)
        y = np.log(x*self.res/(3*ratio))
        w = 2*pi/log(2)
        amp = self.mass*CHI[m % 5]*np.exp(-y/2)/np.sqrt(x)*((y >= 0) & (y < log(2)))
        return amp*(1-np.cos(w*y))/w, amp*np.sin(w*y)

    def ratio(self, a, b):
        """Intersect the actual children, then independently build (2)."""
        assert gcd(a, b) == 1
        assert (4*max(a, b)*13*self.b)**2 < self.res**2*self.p
        positions = {}

        def arrows(n):
            links = []
            for col, (d, m) in enumerate(self.rows):
                if self.b % (d*n):
                    continue
                l = (m+self.b-1)//self.b
                for q in range(n):
                    y = m+self.b*((n-1)*l-q)
                    assert self.p <= (2*y*self.res)**2
                    assert (y*self.res)**2 < (2*max(a, b)*13)**2*self.p
                    child = (n*d, y)
                    links.append((positions.setdefault(child, len(positions)), col))
            assert len({i for i, j in links}) == len(links)
            return links

        left, right = arrows(b), arrows(a)

        def incidence(links):
            return csr_matrix(([1]*len(links), tuple(zip(*links))), shape=(len(positions), self.n))

        counts = incidence(left).T @ incidence(right)
        rows, cols = [], []
        for i, (d, m) in enumerate(self.rows):
            if d % a or self.b % (b*d):
                continue
            c = (-m) % self.b
            l = (m+c)//self.b
            for q in range(b):
                parent = (b*d//a, self.b*((b*l-q+a-1)//a)-c)
                if parent in self.index:
                    rows.append(i)
                    cols.append(self.index[parent])
        formula = csr_matrix(([1]*len(rows), (rows, cols)), shape=counts.shape)
        assert (formula != counts).nnz == 0
        return counts.tocsr()/sqrt(a*b)

    def full(self, w):
        out = np.zeros((self.p, 1), complex)
        out[self.labels, 0] = w/sqrt(2)
        out[-np.array(self.labels), 0] = w/sqrt(2)
        return out

    def entries(self, cols):
        # Only the signed entries use this shortcut. Compressing first
        # would give a wrong positive error norm.
        p = self.p
        j = self.b*np.arange(p) % p
        j = np.minimum(j, p-j)
        height = np.zeros(p)
        height[1:] = np.log(j[1:]/(sqrt(p)*np.gcd(j[1:], self.b**2)))
        circ = np.fft.ifft(height).real
        labels = np.asarray(self.labels)
        dy = height[labels, None]*cols
        for start in range(0, self.n, 128):
            here = labels[start:start+128, None]
            mat = circ[abs(here-labels)]+circ[here+labels]
            dy[start:start+len(here)] += mat @ cols
        return cols.conj().T @ dy

    def bounds(self, w):
        x = self.full(w)
        return SCORE["norm_bounds"](x, SCORE["apply_d"](x, self.b), np.eye(1))


def test(level, a, b, dense=False):
    vmap = level.ratio(a, b)
    assert (vmap != level.ratio(b, a).T).nnz == 0
    s, t = level.ratio(a, 1), level.ratio(b, 1)
    g, v = level.launch()
    assert np.linalg.norm(g) > 0 and np.linalg.norm(v) > 0
    target = level.launch(a/b)[1]
    direct = vmap @ v
    print(f"B={level.b}, P={level.p}, W=[1,13)/{level.res}, even labels {level.n}, ratio {a}/{b}")
    print("  ordinary action errors (common, up first, down first)",
          " ".join(f"{np.linalg.norm(z-target):.8f}" for z in (direct, t.T @ (s @ v), s @ (t.T @ v))))
    if level.b == 180:
        assert np.linalg.norm(direct-t.T @ (s @ v)) > .01
        assert np.linalg.norm(direct-s @ (t.T @ v)) > .01
    alpha = sqrt(b/a)
    ident = eye(level.n, format="csr")
    depth = 1+min(valuation(level.b, p)//valuation(a, p) for p in (2, 3) if a % p == 0)
    power = ident
    cayley = alpha*ident
    for j in range(1, depth+1):
        power = power @ vmap
        cayley -= (1-alpha**2)*alpha**(j-1)*power
    assert power.nnz == 0
    x, y = ident-alpha*vmap, alpha*ident-vmap
    assert np.linalg.norm((cayley @ x-y).data) < 1e-12
    assert np.linalg.norm((x.T @ x-y.T @ y-(1-alpha**2)*(ident-vmap.T @ vmap)).data) < 1e-12
    assert max(abs(cayley.diagonal()-alpha)) < 1e-15
    for z in [g, vmap @ g, vmap.T @ g]:
        assert np.linalg.norm(cayley @ (x @ z)-y @ z) < 1e-13
    # Three measured columns, including a return with V V*.
    z = np.column_stack((vmap.T @ g, g, vmap @ g))/log(a/b)
    cols = np.column_stack((x @ z, y @ z))
    measured = level.entries(cols)
    assert np.linalg.norm(measured-measured.conj().T) < 1e-12
    if dense:
        full = np.column_stack([level.full(c) for c in cols.T])
        assert np.linalg.norm(full.conj().T @ SCORE["apply_d"](full, level.b)-measured) < 1e-12
    gram, cross = measured[:3, :3], measured[:3, 3:]
    lam, basis = np.linalg.eigh(gram)
    print(f"  measured three-time Gram minimum {lam[0]:.8f}")
    if lam[0] > 1e-10:
        inv = (basis/np.sqrt(lam)) @ basis.conj().T
        unitary, modulus = polar(inv @ cross @ inv)
        assert np.linalg.norm(unitary.conj().T @ unitary-np.eye(3)) < 1e-11
        print(f"  measured compression polar correction {np.linalg.norm(modulus-np.eye(3), 2):.8f}")
    # Direct residual (12), different from the exact identity (13).
    residual = cayley @ v-(v-g)
    low, high = level.bounds(residual)
    bottom, top = level.bounds(v)
    print(f"  V^{depth}=0, relative Cayley error in full positive norm within "
          f"[{low/top:.8f}, {high/bottom:.8f}]")
    assert low > 0 and bottom > 0
    if dense:
        plus, eig, spectral = SPECTRUM(level)
        for z in (v, residual):
            exact = np.linalg.norm(plus @ z)
            lo, hi = level.bounds(z)
            assert lo-1e-12 <= exact <= hi+1e-12
            arr = level.full(z)
            derivative = SCORE["apply_d"](arr, level.b)
            assert abs(np.vdot(arr, derivative)-np.dot(eig, abs(spectral @ z)**2)) < 1e-11
        actual = np.linalg.norm(plus @ residual)/np.linalg.norm(plus @ v)
        print(f"  relative Cayley error by full even diagonalization {actual:.8f}")
        assert low/top-1e-12 <= actual <= high/bottom+1e-12
        assert np.linalg.norm(cayley.toarray(), 2) <= 1+1e-12


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    print("Synthetic marked arrays only, the levels are below admissible size")
    check_masks()
    test(Window(30, 6301, 60), 3, 2, dense=True)
    test(Window(30, 153001, 12), 3, 2)
    test(Window(180, 1425601, 24), 3, 2)
    test(Window(360, 5184001, 78), 9, 8)
    print("PASS  integer arrows, adjoints, nilpotence, full D and Cayley pairs")
