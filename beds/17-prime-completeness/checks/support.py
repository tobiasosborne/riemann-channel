"""A 13,17 synthetic diamond. Full target height and derivative moments by circulants."""

from itertools import combinations
from math import gcd, isqrt, log, sqrt

import numpy as np
from scipy.fft import fft, ifft
from scipy.linalg import eigvalsh


CHI = (0, 1, 1j, -1j, -1)


class Marked:
    def __init__(self, base, prime):
        self.b, self.p = base, prime
        assert (prime-1) % (base*base) == 0 and (12*base)**2 < 49*prime
        assert all(prime % j for j in range(2, isqrt(prime)+1))
        divisors = [d for d in range(1, base+1) if base % d == 0]
        mu = sum(gcd(j, base) == 1 for j in range(base))/base
        self.mass = prime**(-.25)/sqrt(len(divisors)*mu)  # orthonormal even coordinates
        self.rows = [(a, m) for a in divisors for m in range(1, isqrt(36*prime)//7+1)
                     if prime < 49*m*m < 36*prime and gcd(m, base) == 1]
        self.index = {r: j for j, r in enumerate(self.rows)}

    def independent(self):
        # Three ordinary unit packets at scales 1/7, 2/7 and 3/7.
        return np.array([[self.mass*CHI[m % 5]*sqrt(2*r*self.p/7)/m
                          if r*r*self.p < 49*m*m < 4*r*r*self.p else 0j for r in (1, 2, 3)]
                         for a, m in self.rows])

    def send(self, array, target):
        assert len(array) == len(self.rows) and target.b % self.b == 0
        y = np.zeros((len(target.rows), array.shape[1]), complex)
        live = 0
        for row, (ap, mp) in enumerate(target.rows):
            # All four moduli here are squarefree.
            a = gcd(ap, self.b)
            d = a*self.b
            offset = mp % d
            assert offset and gcd(offset, self.b) == 1
            q = isqrt(mp*mp*self.p//target.p)//d
            assert (q*d)**2*target.p < mp*mp*self.p < ((q+1)*d)**2*target.p
            parent = self.index.get((a, q*d+offset))
            if parent is not None:
                live += 1
                y[row] = array[parent]*(target.mass/self.mass)
        print(f"  {self.b:4d} -> {target.b:4d}   {live:5d} live of {len(y):5d} signed pairs")
        return y


def moments(level, array):
    """H, Q and M before any projection of D. Preserve the off-window part via F* A^2 F."""
    p, b = level.p, level.b
    s = np.array([abs((m*pow(a, -1, p)+p//2) % p-p//2) for a, m in level.rows])
    assert len(set(s)) == len(s) and min(s) > 0
    j = np.arange(p)*b % p
    j = np.minimum(j, p-j)
    height = np.zeros(p)
    height[1:] = np.log(j[1:]/(np.gcd(j[1:], b*b)*sqrt(p)))
    assert np.max(abs(height[s]-np.log([m/sqrt(p) for _, m in level.rows]))) < 1e-12
    del j
    # A and A^2 are even, so their two real convolution kernels fit one transform.
    kernel = ifft(height+1j*height**2)
    ka = np.empty_like(array)
    k2a = np.empty_like(array)
    for start in range(0, len(s), 128):
        r = slice(start, start+128)
        k = kernel[s[r, None]-s]+kernel[s[r, None]+s]
        ka[r] = k.real @ array
        k2a[r] = k.imag @ array
    ax = height[s, None]*array
    h = array.conj().T @ array
    q = array.conj().T @ (ax+ka)
    mixed = ax.conj().T @ ka
    m = ax.conj().T @ ax+mixed+mixed.conj().T+array.conj().T @ k2a
    # Cross-check a complex superposition by explicitly forming D on all p entries.
    coeff = np.arange(1, array.shape[1]+1)*1j**np.arange(array.shape[1])
    coeff /= np.linalg.norm(coeff)
    x = np.zeros(p, complex)
    x[s] = x[-s] = array @ coeff/sqrt(2)
    dx = height*x+fft(height*ifft(x))
    for matrix, val in ((h, np.vdot(x, x)), (q, np.vdot(x, dx)), (m, np.vdot(dx, dx))):
        assert np.max(abs(matrix-matrix.conj().T)) < 1e-10
        assert abs(coeff.conj() @ matrix @ coeff-val) < 1e-10
    omitted = np.vdot(dx, dx).real-2*np.vdot(dx[s], dx[s]).real
    assert omitted > 1e-4
    print(f"  full derivative check, squared length outside marked rows {omitted:.8f}")
    return h, q, m


def reference():
    """Bed 12 (7)-(8) and directed overlaps, only for scoring assembled arrays."""
    def entropy(t):
        return t*log(t) if t else 0

    def interval(a, b):
        x, y = sorted([1/a, 1/b], reverse=True)
        return ((x-y)*(log(5/(2*np.pi))-np.euler_gamma)+entropy(x)-entropy(y)
                - entropy(x-y)+(entropy(2*x)+entropy(2*y))/2-entropy(x+y))

    g = np.zeros((3, 3), complex)
    for r in range(1, 4):
        for s in range(r, 4):
            z = sqrt(r*s)/2*(interval(r, 2*s)+interval(2*r, s)
                             - interval(r, s)-interval(2*r, 2*s))
            for n, p in ((2, 2), (3, 3), (4, 2)):
                hits = max(0, 1/max(r, s/n)-1/min(2*r, 2*s/n))
                z -= log(p)*CHI[n]*sqrt(r*s)*hits/n
            g[r-1, s-1] = z
            g[s-1, r-1] = z.conjugate()
    assert eigvalsh(g)[0] > .04
    loop = g[0, 1]*g[1, 2]*g[2, 0]/np.prod(g.diagonal())
    assert abs(loop-(.170541868297355+.028281106038910j)) < 1e-13
    return 2*g  # The three packet amplitudes have been multiplied by sqrt(2).


def check():
    print("Synthetic 13,17 diamond, W = [1/7,6/7), three ordinary unit scale packets")
    r, a, c, end = [Marked(*args) for args in ((5, 1601), (65, 16901), (85, 28901), (1105, 4884101))]
    x = r.independent()
    assert np.linalg.matrix_rank(x) == 3
    target = end.independent()
    names = ("direct", "via13", "via17", "target")
    outputs = [r.send(x, end), a.send(r.send(x, a), end), c.send(r.send(x, c), end)]
    joined = np.hstack([z-target for z in outputs])
    moments_all = moments(end, joined)
    gram = reference()

    def norm2(mat):
        return eigvalsh(mat, gram)[-1]

    print("  reference input Gram, terminal error and positive error bounds")
    slices = list(np.split(np.eye(9), 3, axis=1))+[np.zeros((9, 3))]
    for i, j in combinations(range(4), 2):
        t = slices[i]-slices[j]
        h, q, m = (t.T @ v @ t for v in moments_all)
        lower = max(norm2(h+q), norm2(h-q), norm2(h+m/log(end.p)))
        upper = norm2(h)+sqrt(norm2(h)*norm2(m))
        assert 0 < norm2(h) < lower <= upper < (1+log(end.p))*norm2(h)
        print(f"  {names[i]:6s} vs {names[j]:6s}  terminal {sqrt(norm2(h)):.8f}"
              f"    [{sqrt(lower):.8f}, {sqrt(upper):.8f}]")
    print("PASS  every final row, full first and second derivative moments, all six comparisons")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
