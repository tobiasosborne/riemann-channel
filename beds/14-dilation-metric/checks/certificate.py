"""Exact interval certificates. Floating point only proposes test columns."""

from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigh, solve_triangular

base = run_path(str(Path(__file__).resolve().parents[2] / "10-lift-tests/checks/grid_bound.py"))
logs, atan = base["logs"], base["atan"]
SCALE = 10**23


class Box:
    """Closed rational intervals in units of 1/SCALE. All endpoints are Python ints."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi
        assert type(self.lo) is type(self.hi) is int and self.lo <= self.hi

    def __add__(self, other):
        return Box(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return Box(self.lo - other.hi, self.hi - other.lo)

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __mul__(self, f):
        f = Q(f)
        a, b = f.numerator, f.denominator
        if a < 0:
            return -self * (-f)
        return Box(self.lo*a//b, -((-self.hi*a)//b))

    def inside(self, low, high):
        return Q(low)*SCALE < self.lo <= self.hi < Q(high)*SCALE


def box(lo, hi):
    return Box(lo*SCALE//1, -((-hi*SCALE)//1))


ZERO = Box(0)
ONE = Box(SCALE)


@lru_cache(None)
def log_int(n):
    return box(*logs(n))


def constant():
    # Bed 11 §6 for Euler's constant, Bed 10 for pi.
    n = 1024
    h = sum(Q(1, j) for j in range(1, n+1))
    g = h - Q(1, 2*n) + Q(1, 12*n**2) - Q(1, 120*n**4)
    gamma = box(g, g + Q(1, 252*n**6)) - log_int(n)
    a, b = atan(Q(1, 5))
    c, d = atan(Q(1, 239))
    log_pi = box(logs(16*a-4*d)[0], logs(16*b-4*c)[1])
    return log_int(5) - log_int(2) - log_pi - gamma


C0 = constant()


def xlog(y):
    if not y:
        return ZERO
    return (log_int(y.numerator) - log_int(y.denominator))*y


@lru_cache(None)
def interval(j, k):
    """Bed 12 (7), with the conductor included."""
    a, b = Q(1, min(j, k)), Q(1, max(j, k))
    return (C0*(a-b) + xlog(a) - xlog(b) - xlog(a-b)
            + (xlog(2*a) + xlog(2*b))*Q(1, 2) - xlog(a+b))


def zeros(n):
    return np.full((n, n), ZERO, dtype=object)


def realify(a, b):
    return np.block([[a, -b], [b, a]])


def matrices(start, end):
    """Use b_j/sqrt(j(j+1)) so every algebraic multiplier is rational."""
    cells = range(start, end)
    n = len(cells)
    w, r, zero = zeros(n), zeros(n), zeros(n)
    for i, j in enumerate(cells):
        w[i, i] = ONE*Q(1, j*(j+1))
        for l, k in enumerate(cells):
            r[i, l] = (interval(j, k+1) + interval(j+1, k)
                       - interval(j, k) - interval(j+1, k+1))*Q(1, 2)
    assert end <= 7*start
    # E_m includes log p, the character and the reverse edge.
    edges = {}
    for m in (2, 3, 4):
        t = zeros(n)
        for l, k in enumerate(cells):
            if k//m >= start:
                t[k//m-start, l] = log_int(3 if m == 3 else 2)*Q(1, k*(k+1))
        if m == 4:
            edges[m] = realify(-t-t.T, zero)
        elif m == 2:
            edges[m] = realify(zero, t-t.T)
        else:
            edges[m] = realify(zero, t.T-t)
    return realify(w, zero), realify(r, zero), edges


def mid_rad(a):
    assert all(x.lo == y.lo and x.hi == y.hi for x, y in zip(a.flat, a.T.flat))
    low = np.array([x.lo for x in a.flat], dtype=object).reshape(a.shape)
    high = np.array([x.hi for x in a.flat], dtype=object).reshape(a.shape)
    return low+high, high-low  # units 1/(2*SCALE)


def approximate(a):
    return mid_rad(a)[0].astype(float)/float(2*SCALE)


def integer_columns(v):
    return np.array([round(float(x)*10**14) for x in v.flat], dtype=object).reshape(v.shape)


def positive(a):
    """Strict diagonal dominance after exact integer congruence proves definiteness."""
    mid, rad = mid_rad(a)
    lower = np.linalg.cholesky(approximate(a))
    v = integer_columns(solve_triangular(lower.T, np.eye(len(a))))
    m = v.T @ mid @ v
    err = abs(v).T @ rad @ abs(v)
    assert all(2*m[i, i] > sum(abs(m[i])) + sum(err[i]) for i in range(len(a)))


def negative(a, v=None):
    """Exhibit a strictly negative Rayleigh quotient, reusing a vector if requested."""
    if v is None:
        v = integer_columns(eigh(approximate(a), subset_by_index=[0, 0])[1][:, 0])
    mid, rad = mid_rad(a)
    assert v @ mid @ v + abs(v) @ rad @ abs(v) < 0
    return v


def min_bounds(g, w, low, high, pad=Q(0)):
    positive(g - w*(Q(low)+pad))
    negative(g - w*(Q(high)-pad))
    print("  minimum eigenvalue in", low, high)


def benchmark(n, limits, at28, eta, at_inf, threshold, upper):
    w, r, edges = matrices(n, 7*n)
    g = r - edges[2] - edges[3] - edges[4]
    print(f"N={n}, {6*n} cells on [1,7)")
    min_bounds(g, w, *limits)
    positive(w*6 - r)
    positive(w*6 + r)
    # (k+1)(K-G), ignoring exponentially small powers.
    def diag(p):
        out = zeros(len(g))
        np.fill_diagonal(out, [log_int(p)*Q(1, (p-1)*j*(j+1)) for j in range(n, 7*n)]*2)
        return out

    a = diag(2) + edges[2]*2 + edges[4]*3
    b = diag(3) + diag(7) + diag(11) + diag(9239) + edges[3]*Q(3, 2)
    # Operator norm cost in normalized coordinates, using ||T_j|| <= 1.
    tail = ZERO
    for p in (2, 3, 7, 11, 9239):
        ell = 113 if p == 2 else 29
        tail = tail + log_int(p)*Q(1, (p-1)*p**ell)
        for d in (1, 2):
            if p**d < 7:
                tail = tail + log_int(p)*Q(2, (p-1)*p**(ell-d))
    pad = Q(1, 10**12)
    assert tail.hi < SCALE*pad/2  # other half covers (k+1)*sampling
    d0, d1 = b + a*Q(1, 4), b + a*Q(29, 113)
    witness = None
    for d in (d0, d1):
        positive(d - w*(Q(".08")+pad))
        positive(w*(Q("2.70")-pad) - d)
        positive(g*Q(eta[1]) - d - w*pad)
        witness = negative(g*Q(eta[0]) - d + w*pad, witness)
    print("  0.08 I < (k+1)(measured - reference) < 2.70 I")
    print("  (k+1) eta in", *eta)
    positive(g*Q(at_inf[1]) - d0)
    negative(g*Q(at_inf[0]) - d0)
    print("  limit of (k+1) eta in", *at_inf)
    for d in (d0, b + a*Q(threshold+1, 4*threshold+1)):
        positive(g*Q(upper) - d - w*pad)
    assert Q(upper) < threshold+1 and Q(eta[0]) > threshold
    print("  eta < 1 iff k >=", threshold)
    print("  if k=28, measured")
    min_bounds(g + d1*Q(1, 29), w, *at28, pad=pad/29)


def obstruction():
    dropped = interval(1, 6) + interval(3, 6) - log_int(3)*Q(1, 3)
    # For f = X_[1,6) + i X_[3,6), add back the shifts at 2 and 4.
    # B_2 has imaginary part (2/3 - 1/3)/2. Re B_4 = (1-2/3)/4.
    full = dropped + log_int(2)*Q(1, 2)
    assert dropped.inside("-.131730", "-.131729")
    assert full.inside(".214844", ".214845")
    print("PASS  on [1,12), doubling witness has reference in (.214844,.214845)")
    print("      limiting scaled residual in (-.131730,-.131729)")
    # X_[1,2) + (1+i/2) X_[2,4) + i X_[3,6), in the rescaled cells.
    w, r, edges = matrices(1, 6)
    z = np.array([2, 2, 2, 0, 0, 0, 1, 3, 2, 2], dtype=object)

    def value(matrix):
        x = ZERO
        for i, j in np.ndindex(matrix.shape):
            x = x + matrix[i, j]*Q(z[i]*z[j], 4)
        return x

    assert value(w).inside("1.062499", "1.062501")
    assert value(r-edges[3]).inside("-.105706", "-.105705")
    assert value(r-edges[2]-edges[3]-edges[4]).inside(".298630", ".298631")
    assert sum(log_int(p).hi*Q(1, p-1) for p in (3, 7, 11, 9239)) < SCALE*Q("1.12")
    print("PASS  three-scale doubling witness has reference in (.298630,.298631)")
    print("      limiting scaled residual in (-.105706,-.105705)")


def fitting():
    for start, end in ((6, 21), (2, 12)):
        w, r, edges = matrices(start, end)
        positive(r - edges[2] - edges[3] - edges[4] - w*Q(".06"))
    print("PASS  G > 0.06 I on the two largest fitting input spans")
    w, r, _ = matrices(12, 14)
    print("N=12, common inputs j=12,13")
    min_bounds(r, w, "2.1035109996", "2.1035109997")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the certificates")
    benchmark(6, (".0093574243", ".0093574244"), (".0487823880", ".0487823882"),
              ("128.86", "129.46"), ("128.8680", "128.8681"), 128, "128.998")
    benchmark(8, (".0057720513", ".0057720514"), (".0450776738", ".0450776740"),
              ("207.46", "208.49"), ("207.4691", "207.4692"), 207, "207.7")
    fitting()
    obstruction()
