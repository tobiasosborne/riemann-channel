"""Actual incidence, angular first variation and D^2 on small congruent levels."""

from math import gcd, isqrt, sqrt

import numpy as np
from scipy.fft import fft, ifft
from scipy.linalg import eigvalsh, norm
from scipy.sparse import csr_matrix, hstack

from comparison import CHI, PRIMES, Window, herm, mixed, relative, star, valuation


def maximum(a):
    return np.max(abs(a))


def scores(h, q, ref, j, x, y):
    """Bed 10 (4b) in the reference Gram, for actual columns and intended dilates."""
    r = x-y
    return (sqrt(relative(star(r) @ h @ r, ref)),
            relative(star(x) @ q @ x-star(j) @ q @ j, ref),
            relative(star(r) @ q @ r, ref),
            mixed(star(r) @ q @ y, ref, ref))


class Level:
    def __init__(self, b, p, resolution, end):
        assert (p-1) % (b*b) == 0 and b % 30 == 0 and 2*end*b < sqrt(p)
        assert all(p % q for q in range(2, isqrt(p)+1))
        self.b, self.p = b, p
        self.window = Window(resolution, resolution*end)
        self.ell = {q: valuation(b, q)+1 for q in PRIMES if b % q == 0}
        self.divisors = [d for d in range(1, b+1) if b % d == 0]
        self.phi = sum(gcd(i, b) == 1 for i in range(b))
        pos = np.arange(isqrt(p)+1, isqrt(p*end**2)+1)
        pos = pos[np.gcd(pos, b) == 1]
        r = np.r_[pos, -pos]
        self.t = np.concatenate([r*pow(d, -1, p) % p for d in self.divisors])
        self.r = np.tile(r, len(self.divisors))
        self.a = np.repeat(self.divisors, len(r))
        self.row = np.full(p, -1, dtype=int)
        self.row[self.t] = np.arange(len(self.t))
        assert np.array_equal(self.row[self.t], np.arange(len(self.t)))
        # Determine membership by exact integer comparisons.
        j = np.array([isqrt((resolution*int(u))**2//p) for u in self.r])
        s = np.sqrt(j*(j+1)/resolution)
        samples = s*sqrt(p)/abs(self.r)
        z = np.array(CHI)[self.r % 5] * np.sign(self.r)
        values = z*samples*p**(-.25)/sqrt(2*len(self.divisors)*self.phi/b)
        self.J = csr_matrix((values, (np.arange(len(values)), j-resolution)),
                            shape=(len(values), (end-1)*resolution))
        # Read angular distance and order directly on Z(1/B).
        angle = np.arange(p)*pow(b, -1, p) % p
        nearest = (b*b*angle + p//2)//p
        gap = abs(b*b*angle-nearest*p)
        assert np.all(2*gap < p) and np.all(gap[1:] > 0)
        order = b*b//np.gcd(nearest, b*b)
        self.height = np.zeros(p)
        self.height[1:] = np.log(order[1:]*gap[1:]/(b*b*sqrt(p)))
        assert maximum(self.height[self.t] - np.log(abs(self.r)/sqrt(p))) < 1e-13

    def intended(self, n, dim):
        """Independently sample the reciprocal functions on the n-scaled intervals."""
        y = abs(self.r)
        p, resolution = self.p, self.window.start
        x2 = (resolution*y)**2
        phase = np.array(CHI)[self.r % 5]*np.sign(self.r)
        norm_factor = p**(-.25)/sqrt(2*len(self.divisors)*self.phi/self.b)
        columns = []
        for j in range(resolution, resolution+dim):
            keep = ((n*j)**2*p <= x2) & (x2 < (n*(j+1))**2*p)
            samples = np.zeros(len(y), complex)
            samples[keep] = (norm_factor*phase[keep]*sqrt(n*j*(j+1)*p/resolution)
                             / y[keep])
            columns.append(csr_matrix(samples[:, None]))
        return hstack(columns, format="csc")

    def incidence(self, n):
        """Generate the translations X(t'-t) on every coarse label. Return n C_n."""
        b, p = self.b, self.p
        c = -abs(self.r) % b
        inv = np.zeros(b+1, dtype=int)
        for a in self.divisors:
            inv[a] = pow(a, -1, p)
        coarse = np.flatnonzero(b % (n*self.a) == 0)
        rows, cols = [], []
        for q in range(n):
            shift = np.sign(self.r[coarse])*((n-1)*c[coarse]-b*q)
            fine_t = (self.t[coarse] + shift*inv[n*self.a[coarse]]) % p
            fine = self.row[fine_t]
            # Do not use reduced labels to wrap a path through the upper boundary.
            mag = n*abs(self.r[coarse]) + np.sign(self.r[coarse])*shift
            end = self.window.stop//self.window.start
            ok = mag**2 < p*end**2
            i, j = coarse[ok], fine[ok]
            assert min(j, default=0) >= 0
            assert np.array_equal(self.a[j], n*self.a[i])
            assert np.array_equal(self.r[j], np.sign(self.r[i])*mag[ok])
            assert np.array_equal((abs(self.r[j])+b-1)//b, n*((abs(self.r[i])+b-1)//b)-q)
            rows.extend(i)
            cols.extend(j)
        return csr_matrix((np.ones(len(rows), dtype=int), (rows, cols)),
                          shape=(len(self.t), len(self.t)))

    def columns(self):
        raw = {n: self.incidence(n) for n in (2, 3, 4, 5, 6)}
        for n in raw:
            assert raw[n].sum(axis=0).max() <= 1 and raw[n].sum(axis=1).max() <= n
            assert bool(raw[n].nnz) == (self.b % n == 0)
        for a, b in ((2, 2), (2, 3), (3, 2)):
            assert (raw[a].T @ raw[b].T - raw[a*b].T).nnz == 0
        # The columns measured here are unprojected. Determine fitting inputs by endpoints.
        w = self.window
        self.groups = {1: slice(0, self.J.shape[1])}
        data = [self.J]
        start = self.J.shape[1]
        for n in (2, 3, 6):
            dim = w.stop//n - w.start
            v = (raw[n].T @ self.J[:, :dim])/sqrt(n)
            self.groups[n] = slice(start, start+dim)
            data.append(v)
            start += dim
        return hstack(data, format="csc")

    def measure(self, x):
        """Apply the full P-point transform. Retain all frequencies, including off-window."""
        t, p, a = self.t, self.p, self.height
        ax = x.multiply(a[t, None]).tocsc()
        h = (x.getH() @ x).toarray()
        q = (x.getH() @ ax).toarray()
        q2 = (ax.getH() @ ax).toarray()
        cross = np.zeros_like(q)
        for j in range(x.shape[1]):
            u = np.zeros(p, complex)
            u[t] = x[:, j].toarray().ravel()
            spectrum = ifft(u, norm="ortho")
            back = fft(a*spectrum, norm="ortho")[t]
            back2 = fft(a*a*spectrum, norm="ortho")[t]
            q[:, j] += x.getH() @ back
            q2[:, j] += x.getH() @ back2
            cross[:, j] = ax.getH() @ back
            if j == 0:
                for s in (1, p//11, p//2):
                    exact = np.exp(2j*np.pi*((s*t) % p)/p) @ u[t]/sqrt(p)
                    assert abs(exact - spectrum[s]) < 1e-12
        q2 += cross + star(cross)
        # A complex combination, differencing the original exponential family.
        rng = np.random.default_rng(1405)
        z = rng.normal(size=(2, x.shape[1]))
        z = z[0] + 1j*z[1]
        z /= norm(z)
        u = np.zeros(p, complex)
        u[t] = x @ z

        def length(s):
            freq = ifft(np.exp(s*a/2)*u, norm="ortho")
            return np.exp(s*a) @ abs(freq)**2

        derivative = (length(1e-5)-length(-1e-5))/(2e-5)
        du = a*u + fft(a*ifft(u, norm="ortho"), norm="ortho")
        assert abs(derivative - z.conj() @ q @ z) < 1e-7
        assert abs(norm(du)**2 - z.conj() @ q2 @ z) < 1e-10
        return herm(h), herm(q), herm(q2)

    def verify(self):
        x = self.columns()
        h, q, q2 = self.measure(x)
        w, g = self.window, self.groups
        print(f"B={self.b} P={self.p} h={self.b/sqrt(self.p):.6f}  "
              f"N={w.start} [1,{w.stop//w.start}) labels={len(self.r)}")
        p = q[g[1], g[1]]
        mineig = eigvalsh(p)[0]
        eta = relative(p-w.G, w.G)
        comp = w.integral(self.ell)
        print(f" packet min={mineig:.8f} eta={eta:.6f} "
              f"max entry vs integral={maximum(p-comp):.6f} joint min={eigvalsh(q)[0]:.7f}")
        assert mineig > 0
        print(" n dim   actionG      isoG      resG      mixG    action0    mesh0"
              "    ||Dr||0     isoQ    mixAllG   Q pair gap")
        identity = np.eye(len(q))
        for n, index in list(g.items())[1:]:
            v = identity[:, index]
            j = identity[:, g[1]]
            desired = j @ w.scaled(n)
            dim = v.shape[1]
            residual = v-desired
            retained = (self.a % n == 0).astype(float)
            independently_sampled = self.intended(n, dim)
            delta = independently_sampled - self.J @ csr_matrix(w.scaled(n))
            assert np.max(abs(delta)) < 1e-13
            left = x[:, index] - independently_sampled.multiply(retained[:, None])
            mesh_sq = (left.getH() @ left).toarray()
            miss = sum(a % n != 0 for a in self.divisors)/len(self.divisors)
            ordinary = star(residual) @ h @ residual
            assert maximum(ordinary - mesh_sq - miss*(star(desired) @ h @ desired)) < 1e-11
            base = p[:dim, :dim]
            ref = w.G[:dim, :dim]
            cross = star(residual) @ q @ j
            pair = w.scaled(n).T @ self.window.integral(self.ell, n, n) @ w.scaled(n)
            actual = star(v) @ q @ v
            values = (*scores(h, q, ref, j[:, :dim], v, desired),
                      sqrt(norm(ordinary, 2)), sqrt(norm(mesh_sq, 2)),
                      sqrt(norm(star(residual) @ q2 @ residual, 2)),
                      relative(actual-base, base), mixed(cross, ref, w.G), maximum(actual-pair))
            print(f"{n:2} {dim:3}", *(f"{value:9.6f}" for value in values))
        if w.stop == 12*w.start:
            # Distinct unprojected paths to a common profile.
            def image(n, r):
                dim = g[n].stop-g[n].start
                return identity[:, g[n]] @ w.packet(r)[:dim]

            paths = [image(1, 6), image(2, 3), image(3, 2), image(6, 1)]
            y = np.column_stack(paths)
            print(" f6 intended, S2 Jf3, S3 Jf2, S6 Jf1  measured joint eigenvalues",
                  np.round(eigvalsh(herm(star(y) @ q @ y)), 7))
        print(flush=True)

    def common(self):
        assert self.window.start == 12 and self.window.stop == 84
        start = self.J[:, :2]
        raw = {n: self.incidence(n).T for n in (2, 3, 6)}
        actual = {n: raw[n] @ start/sqrt(n) for n in raw}
        target = {n: self.intended(n, 2) for n in raw}
        for n in raw:
            assert np.max(abs(target[n]-self.J @ csr_matrix(self.window.scaled(n)[:, :2]))) < 1e-13
        # Preserve both paths as separate measured columns, even though the maps agree.
        for a, b in ((2, 3), (3, 2)):
            actual[10*a+b] = raw[a] @ actual[b]/sqrt(a)
            assert np.max(abs(actual[10*a+b]-actual[6])) < 1e-13
        x = hstack([start, *target.values(), *actual.values()], format="csc")
        h, q, _ = self.measure(x)
        ref = self.window.G[:2, :2]
        print(f"B={self.b} P={self.p}  N=12 j=12,13  joint min (distinct paths once)"
              f"={eigvalsh(q[:14, :14])[0]:.7f}")
        print(" path      actionG        isoG        resG        mixG")
        eye = np.eye(len(q))
        for i, n in enumerate(actual):
            ix = min(i, 2)
            val = scores(h, q, ref, eye[:, :2], eye[:, 8+2*i:10+2*i], eye[:, 2+2*ix:4+2*ix])
            print(f"{n:5}", *(f"{v:11.7f}" for v in val))
        print(flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    for b, p in ((30, 236701), (30, 921601), (60, 3686401)):
        Level(b, p, 12, 7).common()
    for args in [(30, 236701, 6, 7), (30, 921601, 6, 7),
                 (60, 921601, 8, 7), (30, 921601, 2, 12)]:
        Level(*args).verify()
    print("PASS  cleared S2 S2, S2 S3, S3 S2 on all labels and exact missing-layer split")
    print("PASS  direct Fourier probes, finite differences of the family, full ||D w||^2")
