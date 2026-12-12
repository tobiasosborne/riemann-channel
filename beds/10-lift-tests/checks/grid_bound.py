"""Rational bounds on the q=5 doubling test and the primitive grid obstruction."""

from fractions import Fraction as Q


def atan(x):
    # Alternating series at x in (0,1).
    lower = sum((-1) ** i * x ** (2 * i + 1) / (2 * i + 1) for i in range(12))
    return lower, lower + x**25 / 25


def logs(x):
    # 2 atanh((x-1)/(x+1)), with a geometric tail after 20 terms.
    x = Q(x)
    assert x >= 1
    if x > 2:
        a, b = logs(2)
        c, d = logs(x / 2)
        return a + c, b + d
    u = (x - 1) / (x + 1)
    lower = 2 * sum(u ** (2 * i + 1) / (2 * i + 1) for i in range(20))
    return lower, lower + 2 * u**41 / (41 * (1 - u * u))


def certify():
    a, b = atan(Q(1, 5))
    c, d = atan(Q(1, 239))
    pi_lo, pi_hi = 16 * a - 4 * d, 16 * b - 4 * c
    n = 1024
    harmonic = sum(Q(1, j) for j in range(1, n + 1))
    # Bound log(1+1/j)-1/(j+1) by integrating 1/x-1/(j+1).
    gamma_lo = harmonic - logs(n)[1] - Q(1, 2 * n)
    gamma_hi = harmonic - logs(n)[0] - Q(1, 2 * (n + 1))
    d_lo = (logs(320 / (27 * pi_hi))[0] - gamma_hi) / 2
    d_hi = (logs(320 / (27 * pi_lo))[1] - gamma_lo) / 2
    assert 0 < d_lo < d_hi
    aa = logs(Q(5**5, 3**6))
    bb = logs(Q(8, 3))
    # G12 = -log(5^5/3^6)/(4 sqrt(2)) - i log(8/3)/(6 sqrt(2)).
    low = (aa[0] ** 2 / 32 + bb[0] ** 2 / 72) / d_hi**2
    high = (aa[1] ** 2 / 32 + bb[1] ** 2 / 72) / d_lo**2
    threshold = Q(75165, 100000)
    assert Q(1, 2) < threshold**2 < low < high < Q(75166, 100000) ** 2 < 1
    delta = Q(524, 10000)
    assert 2 * threshold > delta and (2 * threshold - delta) ** 2 > 2 + 2 * delta
    print(
        "PASS  0.75165 < |G12| / G11 < 0.75166 and the two-state Gram is positive definite"
    )
    print("PASS  max displacement residual must exceed 0.0524 for exact target overlap")


if __name__ == "__main__":
    certify()
