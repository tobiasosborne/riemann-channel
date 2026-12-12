"""Rational bounds for the overlap limit and the sign margins in Bed 11."""

from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

# Reuse only elementary interval arithmetic. The scoring code in Bed 10 is not run.
base = run_path(str(Path(__file__).resolve().parents[2] / "10-lift-tests/checks/grid_bound.py"))
logs, atan = base["logs"], base["atan"]


def certify():
    n = 1024
    harmonic = sum(Q(1, j) for j in range(1, n + 1))
    correction = -Q(1, 2*n) + Q(1, 12*n**2) - Q(1, 120*n**4)
    gamma_lo = harmonic - logs(n)[1] + correction
    gamma_hi = harmonic - logs(n)[0] + correction + Q(1, 252*n**6)
    a, b = atan(Q(1, 5))
    c, d = atan(Q(1, 239))
    pi_lo, pi_hi = 16*a - 4*d, 16*b - 4*c
    d_lo = (logs(320/(27*pi_hi))[0] - gamma_hi) / 2
    d_hi = (logs(320/(27*pi_lo))[1] - gamma_lo) / 2
    real = logs(Q(5**5, 3**6))
    imag = logs(Q(8, 3))
    sq_lo = real[0]**2 / 32 + imag[0]**2 / 72
    sq_hi = real[1]**2 / 32 + imag[1]**2 / 72
    assert Q(375, 1000) < d_lo < d_hi
    assert 0 < sq_lo < sq_hi < Q(283, 1000)**2
    lo, hi = Q(751656047478980, 10**15), Q(751656047478981, 10**15)
    assert lo**2 < sq_lo/d_hi**2 < sq_hi/d_lo**2 < hi**2
    print("PASS  0.751656047478980 < c < 0.751656047478981")
    assert Q(5641468618, 10**10)**2 < 4*sq_lo < 4*sq_hi < Q(5641468619, 10**10)**2
    print("PASS  0.5641468618 < normalized mixed response magnitude < 0.5641468619")

    # Upper and lower bounds on alpha, beta. For k>=28 the ratio (k+1)/(4k+1)
    # is at most 29/113. All inequalities are rational.
    assert 1414**2 < 2 * 1000**2 < 1415**2
    alpha_hi = logs(2)[1] / (2 * Q(1414, 1000))
    beta_lo = logs(3)[0] / (6 * Q(1415, 1000))
    beta_hi = logs(3)[1] / (6 * Q(1414, 1000))
    assert 0 < Q(29, 113)*alpha_hi < beta_lo < beta_hi < 29 * Q(5, 1000)
    assert Q(3, 2) * beta_hi + 2 * Q(29, 113) * alpha_hi < Q(4, 10)
    assert sum(logs(p)[1] / (p - 1) for p in (2, 3, 7, 11, 9239)) < 2
    assert Q(375-283-5-2, 1000) > Q(8, 100)
    print("PASS  d > 0.375, |z| < 0.283 and the correction and positivity bounds")


if __name__ == "__main__":
    certify()
