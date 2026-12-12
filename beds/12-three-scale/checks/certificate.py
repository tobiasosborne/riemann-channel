"""Rational enclosures for Bed 12. Run with Python 3 and assertions enabled."""

from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from pathlib import Path
from runpy import run_path

# Only elementary Taylor bounds. No reference matrices or packet scorers.
elementary = run_path(str(Path(__file__).resolve().parents[2] / "10-lift-tests/checks/grid_bound.py"))
logs, atan = elementary["logs"], elementary["atan"]
SCALE = 10**22


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        y = interval(other)
        return Interval(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        y = interval(other)
        products = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = interval(other)
        assert y.lo > 0
        return self * Interval(1/y.hi, 1/y.lo)

    def inside(self, lo, hi):
        assert Q(lo) < self.lo <= self.hi < Q(hi)


def interval(x, y=None):
    if isinstance(x, Interval):
        return x
    return Interval(Q(x), Q(x if y is None else y))


def root(n):
    k = isqrt(n * SCALE**2)
    return interval(Q(k, SCALE), Q(k+1, SCALE))


@lru_cache(None)
def log_bounds(x):
    x = interval(x)
    assert x.lo > 0
    if x.hi < 1:
        return -log_bounds(interval(1)/x)
    assert x.lo >= 1
    # Round outwards to keep subsequent rational products small.
    a, b = logs(x.lo)[0], logs(x.hi)[1]
    return interval(Q(a*SCALE // 1, SCALE), -Q(-b*SCALE // 1, SCALE))


def constants():
    pi = 16*interval(*atan(Q(1, 5))) - 4*interval(*atan(Q(1, 239)))
    n = 1024
    # Beds/11-doubling/REPORT.md, section 6.
    harmonic = sum(Q(1, j) for j in range(1, n+1))
    gamma = (harmonic - log_bounds(n) - Q(1, 2*n) + Q(1, 12*n**2)
             - Q(1, 120*n**4) + interval(0, Q(1, 252*n**6)))
    return log_bounds(5) - log_bounds(2) - log_bounds(pi) - gamma


def real_entries():
    """Polarize interval norms directly, without the simplified log formulas."""
    c = constants()

    def L(t):
        return t * log_bounds(t) if t else interval(0)

    def norm(a, b):
        x, y = Q(1, min(a, b)), Q(1, max(a, b))
        return ((x-y)*c + L(x) - L(y) - L(x-y)
                + (L(2*x) + L(2*y) - 2*L(x+y))/2)

    def R(r, s):
        return (root(r*s)/2
                * (norm(r, 2*s) + norm(2*r, s) - norm(r, s) - norm(2*r, 2*s)))

    d = R(1, 1)
    for r in (1, 2, 3):
        R(r, r).inside("0.375269289519255", "0.375269289519256")
    return d, R(1, 2), R(2, 3), R(1, 3)


D, R12, R23, R13 = real_entries()
L2, L3 = log_bounds(2), log_bounds(3)
U = root(6)/12


def entries(t, v, w, correction, noise=0):
    """Return diagonal and real coordinates for -a-ib, -c-id, e-if."""
    return (
        D + correction + noise,
        -R12 + noise,
        root(2)*(t*L2/4 - v*L3/12) + noise,
        -R23 - 2*U*correction + noise,
        U*t*L2 + noise,
        R13 + root(3)*w*L2/12 + noise,
        root(3)*(2*v*L3 - t*L2)/12 + noise,
    )


def numerator(a, b, c, d, e, f):
    return ((a*c-b*d)*e + (a*d+b*c)*f, (b*d-a*c)*f + (a*d+b*c)*e)


def check_limit():
    x, *edges = entries(1, 1, 1, 0)
    re, im = numerator(*edges)
    cube = x*x*x
    (re/cube).inside("0.170541868297355", "0.170541868297356")
    (im/cube).inside("0.028281106038910", "0.028281106038911")
    ratio = im/re
    ratio.inside(0, 1)
    angle = interval(atan(ratio.lo)[0], atan(ratio.hi)[1])
    angle.inside("0.164335357783411", "0.164335357783412")
    print("PASS  0.170541868297355 < Re W < 0.170541868297356")
    print("PASS  0.028281106038910 < Im W < 0.028281106038911")
    print("PASS  0.164335357783411 < arg W < 0.164335357783412")


def check_records():
    assert sum(log_bounds(p).hi/(p-1) for p in (2, 3, 7, 11, 9239)) < 2
    t, v, w = interval(1-Q(2, 113), 1), interval(1-Q(3, 58), 1), interval(1-Q(3, 113), 1)
    values = entries(t, v, w, interval(0, Q(1, 29)), interval("-0.000001", "0.000001"))
    bounds = [(375, 411), (257, 258), (111, 123), (32, 47), (138, 142), (10, 13), (200, 220)]
    box = []
    for value, (lo, hi) in zip(values, bounds):
        value.inside(Q(lo, 1000), Q(hi, 1000))
        box.append(interval(Q(lo, 1000), Q(hi, 1000)))

    x, *edges = box
    re, im = numerator(*edges)
    assert re.lo > Q("0.0075") and im.lo > Q("0.001")
    assert im.lo/x.hi**3 > Q("0.014")
    assert sum(a.hi**2 for a in edges) < Q("0.153")
    lengths = [Q("0.29"), Q("0.15"), Q("0.23")]
    for j, b in enumerate(lengths):
        assert edges[2*j].hi**2 + edges[2*j+1].hi**2 < b*b
    y = x.lo - Q("0.04")
    assert y > max(lengths) and y**3 - y*Q("0.153") + Q("0.015") > 0
    print("PASS  record box, minimum eigenvalue > 0.04 and Im W > 0.014")

    # Entry loss in units of 1/(k+1), using ell_2 >= 3(k+1).
    assert root(2).hi*(Q(2, 3)*L2.hi/4 + Q(3, 2)*L3.hi/12) < 1
    assert U.hi*(2 + Q(2, 3)*L2.hi) < 1
    assert root(3).hi*(Q(5, 3)*L2.hi + 3*L3.hi)/12 < 1
    a, b, c = lengths
    assert (a*b+a*c+b*c)/x.lo**3 + 3*a*b*c/x.lo**4 < 5
    print("PASS  entry and loop error constants")

    # Section 3.1. Use the same entry box and the unvaried metric error.
    h23 = U + interval("-0.000001", "0.000001")
    h23.inside(0, "0.205")
    h_min = Q(1, 2) - Q("0.000001")
    assert h_min > Q("0.499")
    a, b, _, _, e, f = edges
    slope = 2*h23*(a*f-b*e)
    assert slope.lo > 0 and Q("0.042")*slope.hi < Q("0.001") < im.lo
    assert 2*Q("0.042")*h_min > x.hi/10
    print("PASS  a nonpositive loop orientation forces c2(a) > (10/9) c2(0)")


def check_scalar():
    # Sensitivity only. No such rescaling is applied to the measured columns.
    x, *edges = entries(1, 1, 1, Q(-7, 100))
    re, im = numerator(*edges)
    assert x.lo > 0 and x.lo**2 - sum(a.hi**2 for a in edges[:2]) > Q("0.013")
    det = x*x*x - x*sum(a*a for a in edges) + 2*re
    assert det.lo > Q("0.0015")
    (im/(x*x*x)).inside("-0.002074", "-0.002073")
    print("PASS  alternative scalar a = -0.07 gives a positive limit with Im W < -0.002073")

    # The zero of the loop numerator is inside the positive interval just checked.
    d, *edges = entries(1, 1, 1, 0)
    a, b, _, _, e, f = edges
    _, im = numerator(*edges)
    crossing = -im / (2*U*(a*f-b*e))
    crossing.inside("-0.067342277", "-0.067342276")
    diagonal = d + crossing
    assert diagonal.lo > 0
    squared = (a*a+b*b) / (diagonal*diagonal)
    squared.inside(Q("0.916039901")**2, Q("0.916039903")**2)
    print("PASS  -0.067342277 < a* < -0.067342276 and 0.916039901 < c* < 0.916039903")


def check_small_moduli():
    # B = 2^(ell-1) * 3 * 5, so ell_3 = 2. Bound the comparison integral only.
    for ell, lo, hi in [(2, "0.002103", "0.002104"), (3, "0.000347", "0.000348"),
                        (4, "-0.000336", "-0.000335")]:
        def shift(j):
            return 1 - Q(j, ell) - (1-Q(1, 2**(ell-j)))/ell if j < ell else 0

        correction = L2*(1-Q(1, 2**ell))/(2*ell) + L3*(1-Q(1, 9))/8
        x, *edges = entries(shift(1), Q(1, 3), shift(2), correction)
        _, im = numerator(*edges)
        (im/(x*x*x)).inside(lo, hi)
    print("PASS  comparison integral Im W is positive at B = 30, 60 and negative at B = 120")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the certificate")
    check_limit()
    check_records()
    check_scalar()
    check_small_moduli()
