"""Evaluation of the masked finite integrals in theorem (7). No label action here."""

from functools import lru_cache
from math import log, prod

import numpy as np
from scipy.linalg import cholesky, eigvalsh, norm, solve_triangular

CHI = (0, 1, 1j, -1j, -1)
PRIMES = (2, 3, 5, 7, 11, 9239)


def record(k):
    return {p: (4*k if p == 2 else k) + 1 for p in PRIMES}


def valuation(n, p):
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s


def background(start, stop):
    """Odd real place plus conductor, by interval polarization."""
    def L(t):
        return t*np.log(t) if t else 0

    @lru_cache(None)
    def interval(j, k):
        a = np.longdouble(1)/min(j, k)
        d = np.longdouble(1)/max(j, k)
        c = log(5/(2*np.pi)) - np.euler_gamma
        return (a-d)*c + L(a) - L(d) - L(a-d) + (L(2*a) + L(2*d))/2 - L(a+d)

    def entry(j, k):
        scale = np.sqrt(np.longdouble(j*(j+1)*k*(k+1)))/2
        return scale*(interval(j, k+1) + interval(j+1, k)
                      - interval(j, k) - interval(j+1, k+1))

    return np.array([[entry(j, k) for k in range(start, stop)]
                     for j in range(start, stop)], dtype=float)


def transfer(n, start, stop):
    out = np.zeros((stop-start, stop-start))
    for k in range(n*start, stop):
        j = k//n
        out[j-start, k-start] = np.sqrt(j*(j+1)/(k*(k+1)))
    return out


class Window:
    """Cells [start/N,stop/N). Common dilation removes N from the forms."""

    def __init__(self, start, stop):
        assert stop <= 13*start
        self.start, self.stop = start, stop
        self.R = background(start, stop)
        self.eye = np.eye(stop-start)
        self.edges = {}
        for p in PRIMES:
            d = 1
            while p**d*start < stop and p != 5:
                self.edges[p, d] = log(p)*CHI[p**d % 5]*transfer(p**d, start, stop)
                d += 1
        self.G = self.R.astype(complex)
        for t in self.edges.values():
            self.G -= t + t.conj().T

    def scaled(self, n):
        """Columns for U_n of all cells that fit. Only used for comparison."""
        count = self.stop//n - self.start
        assert count > 0
        return np.sqrt(n)*transfer(n, self.start, self.stop).T[:, :count]

    def packet(self, r):
        j = np.arange(self.start, self.stop)
        a = self.start*r
        assert a == int(a) and self.start <= a and 2*a <= self.stop
        return np.sqrt(a/(j*(j+1)))*((a <= j) & (j < 2*a))

    def integral(self, ell, left=1, right=1):
        """Mask n selects n|a. A dict instead selects fixed valuations."""
        def interval(mask, p):
            if isinstance(mask, dict):
                return (mask[p], mask[p]+1) if p in mask else (0, ell[p])
            assert prod(q**valuation(mask, q) for q in ell) == mask
            return valuation(mask, p), ell[p]

        def count(p, d=0, first=left, second=right):
            a, b = interval(first, p)
            c, e = interval(second, p)
            lo, hi = max(a, c-d), min(b, e-d)
            if hi <= lo:
                return 0., 0.
            total = (hi-lo)/ell[p]
            weighted = (p**(hi+d-ell[p]) - p**(lo+d-ell[p]))/((p-1)*ell[p])
            return total, weighted

        same = {p: count(p)[0] for p in ell}
        mass = prod(same.values())
        result = mass*self.R.astype(complex)
        for p in ell:
            if p == 5:
                continue
            other = prod(same[q] for q in ell if q != p)
            result += other*log(p)*count(p)[1]*self.eye
            for (q, d), t in self.edges.items():
                if p != q:
                    continue
                total, weighted = count(p, d)
                result -= other*(total-weighted)*t
                total, weighted = count(p, d, right, left)
                result -= other*(total-weighted)*t.conj().T
        return result


def star(a):
    return a.conj().T


def herm(a):
    assert np.max(abs(a-star(a))) < 1e-10
    return (a+star(a))/2


def relative(a, g):
    assert eigvalsh(herm(g))[0] > 0
    return max(abs(eigvalsh(herm(a), g)))


def mixed(a, g, h):
    """Two-sided norm on the indicated positive input spaces."""
    l = cholesky(herm(g), lower=True)
    r = cholesky(herm(h), lower=True)
    b = solve_triangular(l, a, lower=True)
    return norm(solve_triangular(r, star(b), lower=True), 2)
