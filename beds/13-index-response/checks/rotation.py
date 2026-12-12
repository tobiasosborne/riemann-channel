"""Evaluate (2) and the all-residue integral independently of index maps."""

from functools import lru_cache
from math import gcd, isqrt, log, pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import fft, ifft
from scipy.sparse import csr_matrix

CELLS = np.arange(6, 42)
CHI = np.zeros(5, complex)
for power in range(4):
    CHI[pow(2, power, 5)] = 1j**power


def divisors(b):
    return [a for a in range(1, b + 1) if b % a == 0]


def phi(b):
    return sum(gcd(n, b) == 1 for n in range(b))


class Level:
    """Keep the original Z labels. A row is one translate, separate from cells."""

    def __init__(self, b, p):
        assert b % 30 == 0 and (p - 1) % (b*b) == 0 and 14*b < sqrt(p)
        assert all(p % q for q in range(2, isqrt(p) + 1))
        self.b, self.p = b, p
        u = np.arange(isqrt(p) + 1, isqrt(49*p) + 1)
        u = u[np.gcd(u, b) == 1]
        numerators = np.concatenate((u, -u))
        divs = divisors(b)
        self.a = np.repeat(divs, len(numerators))
        self.u = np.tile(numerators, len(divs))
        self.t = np.concatenate([numerators * pow(a, -1, p) % p for a in divs])
        assert len(np.unique(self.t)) == len(self.t)
        assert np.array_equal((self.t*b+p//2) % p-p//2, (b//self.a)*self.u)
        # Exact left endpoints by integer comparison, with no floating binning.
        cuts = [isqrt(j*j*p)//6 for j in range(6, 43)]
        j = np.searchsorted(cuts, abs(self.u), side="left") + 5
        assert set(j) == set(CELLS)
        values = CHI[self.u % 5] * np.sqrt(j*(j+1)) / self.u
        values *= p**0.25 / sqrt(12*len(divs)*phi(b)/b)
        rows = np.arange(len(values))
        self.J = csr_matrix((values, (rows, j - 6)), shape=(len(rows), len(CELLS)))
        self.H = (self.J.getH() @ self.J).toarray()
        assert np.count_nonzero(self.H) == len(CELLS) and min(self.H.diagonal().real) > 0

    def angular(self, t):
        """Round the Z(1/B) eigenangles to B^2-th roots, in integer units."""
        b, p = self.b, self.p
        phase = t * pow(b, -1, p) % p
        nearest = (b*b*phase + p//2)//p
        gap = abs(b*b*phase - nearest*p)
        order = b*b // np.gcd(nearest, b*b)
        assert np.all((0 < 2*gap) & (2*gap < p))
        return np.log(order*gap/(b*b*sqrt(p)))

    def variation(self):
        """Full matrix via the terminal identity F* A F. One column at a time."""
        p = self.p
        weight = np.zeros(p)
        for i in range(1, p, 100000):
            stop = min(i+100000, p)
            weight[i:stop] = self.angular(np.arange(i, stop))
        assert np.array_equal(weight[1:], weight[:0:-1])
        Jstar = self.J.getH().tocsr()
        result = np.zeros((36, 36), complex)
        for j in range(36):
            pos = np.zeros(p, complex)
            pos[self.t] = self.J[:, j].toarray().ravel()
            local = weight[self.t] * pos[self.t]
            tests = [1, p//11, p//3]
            keep = np.flatnonzero(pos)
            check = [np.exp(2j*pi*(k*keep % p)/p) @ pos[keep] / sqrt(p) for k in tests]
            freq = ifft(pos, norm="ortho", overwrite_x=True)
            assert np.max(abs(freq[tests]-check)) < 1e-12
            freq *= weight
            back = fft(freq, norm="ortho", overwrite_x=True)
            result[:, j] = Jstar @ (local + back[self.t])
            del pos, freq, back
        assert maximum(result - result.conj().T) < 1e-11
        return result


def background():
    """Compute (4) by polarization, with extra precision for short intervals."""
    def L(t):
        return t*np.log(t) if t else 0

    @lru_cache(None)
    def Q(j, r):
        a = np.longdouble(1)/min(j, r)
        d = np.longdouble(1)/max(j, r)
        c = log(5/(2*pi)) - np.euler_gamma
        return (a-d)*c + L(a)-L(d)-L(a-d) + (L(2*a)+L(2*d))/2-L(a+d)

    def entry(j, r):
        scale = sqrt(j*(j+1)*r*(r+1))/2
        return scale * (Q(j, r+1)+Q(j+1, r)-Q(j, r)-Q(j+1, r+1))

    return np.array([[entry(j, r) for r in CELLS] for j in CELLS], dtype=float)


def integral(b, real):
    """All B^2 residues of (S2), no local factors, retaining all divisor pairs."""
    ds = divisors(b)
    shells = np.zeros((len(ds), b*b), complex)
    for row, a in zip(shells, ds):
        u = np.arange(a*b)
        u = u[np.gcd(u, b) == 1]
        row[(b//a)*u] = CHI[u % 5] / sqrt(a*phi(b))
    assert maximum(shells.conj() @ shells.T - np.eye(len(ds))) < 1e-12
    weight = np.log(b/np.gcd(np.arange(b*b), b*b))
    kernel = (shells.conj()*weight) @ shells.T
    fourier = fft(shells, axis=1, norm="ortho")
    kernel += (fourier.conj()*weight) @ fourier.T
    # The real-place logs are invariant under simultaneous normalized dilation.
    result = real.astype(complex) - log(5)*np.eye(len(CELLS))
    j, r = CELLS[:, None], CELLS[None, :]
    factors = np.sqrt(j*(j+1)*r*(r+1))
    for i, a in enumerate(ds):
        for l, d in enumerate(ds):
            low = np.maximum(j/a, r/d)
            high = np.minimum((j+1)/a, (r+1)/d)
            overlap = factors*np.maximum(1/low-1/high, 0)/sqrt(a*d)
            result += kernel[i, l] * overlap / len(ds)
    return result


def maximum(x):
    return np.max(abs(x))


def scaled(d):
    return np.array([d[0, r-6]*sqrt(r*(r+1)/42)
                     for n in range(2, 7) for r in range(6*n, 7*n)])


def scores(b=None):
    """For comparison only, (5)-(7), or the limiting answer for b=None."""
    out = np.zeros((36, 36), complex)
    diag = 0.0
    if b:
        remainder = b
        for p in range(2, b+1):
            if remainder % p:
                continue
            ell = 1
            while remainder % p == 0:
                ell += 1
                remainder //= p
            if p != 5:
                diag += log(p)*(1-p**(-ell))/((p-1)*ell)
    for p, d in [(2, 1), (3, 1), (2, 2)]:
        tau = 1.0
        if b:
            ell = 1
            while b % p**ell == 0:
                ell += 1
            if ell <= d:
                continue
            tau -= (d + (1 - p**(d-ell))/(p-1))/ell
        n = p**d
        for r in CELLS:
            j = r//n
            if j >= 6:
                out[j-6, r-6] += tau*log(p)*CHI[n % 5]*sqrt(j*(j+1)/(r*(r+1)))
    return out, diag


def check():
    real = background()
    print("Finite angular variation vs all-residue comparison, max absolute errors")
    print(" B       P      labels    630 upper   20 scaled   20 vs limit")
    for b, p in [(30, 921601), (60, 3686401)]:
        level = Level(b, p)
        measured = level.variation()
        dout = np.triu(real - measured, 1)
        comparison = integral(b, real)
        inferred = np.triu(real-comparison, 1)
        target = scaled(scores()[0])
        assert len(target) == 20
        errors = maximum(dout-inferred), maximum(scaled(dout-inferred)), maximum(scaled(dout)-target)
        print(f"{b:2} {p:7} {len(level.t):10}", *(f"{v:12.8f}" for v in errors))
        for n in range(2, 7):
            print(f"  n={n}", *(f"{dout[0,r-6]*sqrt(r*(r+1)/42):+.6f}"
                               for r in range(6*n, 7*n)))

    moduli = [30, 60, 90, 120, 150, 210]
    errors = []
    for b in moduli:
        measured = integral(b, real)
        d, correction = scores(b)
        errors.append(maximum(measured - (real + correction*np.eye(36) - d - d.conj().T)))
    assert max(errors) < 1e-11
    print("PASS  all-residue integrals vs (7) within 1e-11 for B =", *moduli)

    # Independent quadrature, transfer and triangular solve from Bed 10.
    scorer = run_path(str(Path(__file__).resolve().parents[2]/"10-lift-tests/checks/targets.py"))
    d10 = scorer["incidence"](6, 42, CHI)
    r10 = scorer["reference"](6, 42, 5) + d10 + d10.conj().T
    assert maximum(real-r10) < 1e-11
    assert maximum(scores()[0]-d10) < 1e-12
    assert maximum(scaled(d10)-np.repeat([1j*log(2), -1j*log(3), -log(2), 0, 0],
                                          np.arange(2, 7))) < 1e-12
    print("PASS  background vs independent quadrature within 1e-11")
    print("PASS  all limiting directed entries vs independent incidence within 1e-12")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check()
