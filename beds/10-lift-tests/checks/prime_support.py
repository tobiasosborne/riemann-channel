"""5c arithmetic control. No lift data, prime-power weights or zeros in assembly."""

from fractions import Fraction
from math import gcd, isqrt, log, sqrt

import numpy as np

from grid_bound import logs
from targets import CHARACTERS, incidence


SCALES = (1, 13, 17, 169, 221, 289)
WIDTH = 300


def compressed(excluded):
    """Prime part of the limiting form via the all-integer incidence matrix.

    To remove a prime, use its principal character on the integer shifts.
    No real-place or conductor term changes in this comparison.
    """
    chi = CHARACTERS[5]
    weights = [chi[n % 5] if gcd(n, excluded) == 1 else 0
               for n in range(5*excluded)]
    d = incidence(1, max(SCALES)+1, weights)
    # In row 1, column n, all shifts k with n/2 < k <= n have the
    # same reciprocal-cell factor. Difference adjacent sums and put
    # back the term k=n/2 when it has just dropped out of the range.
    n = np.arange(1, len(d)+1)
    coefficients = np.diff(d[0]*np.sqrt(n*(n+1)/2), prepend=0)
    for k in range(2, len(d)+1, 2):
        coefficients[k-1] += coefficients[k//2-1]
    # Check the recovered coefficients against every row of the solve.
    replay = np.zeros_like(d)
    for k, weight in enumerate(coefficients, 1):
        j = n[k-1:]
        i = j//k
        replay[i-1, j-1] += weight*np.sqrt(i*(i+1)/(j*(j+1)))
    assert np.max(abs(replay-d)) < 1e-12
    out = np.zeros((len(SCALES), len(SCALES)), dtype=complex)
    for i, r in enumerate(SCALES):
        for j, s in enumerate(SCALES):
            if s <= r:
                continue
            # Supports [r,r*(1+1/WIDTH)) and [s/n,s*(1+1/WIDTH)/n).
            hits = [k for k in range(1, max(SCALES)+1)
                    if max(k*r, s)*WIDTH < min(k*r, s)*(WIDTH+1)]
            assert hits == ([s//r] if s % r == 0 else [])
            for k in hits:
                out[i, j] -= coefficients[k-1]/sqrt(k)
    return out+out.conj().T


def certificate(p, exponent):
    """Enclose log(p)/sqrt(p**exponent) using rational endpoints."""
    scale = 10**18
    floor = isqrt(p**exponent*scale**2)
    a, b = logs(p)
    lo, hi = a*scale/(floor+1), b*scale/floor
    k = int(lo*10**12)
    assert Fraction(k, 10**12) < lo < hi < Fraction(k+1, 10**12)
    print(f"PASS  {k} < 10^12 log({p}) / sqrt({p**exponent}) < {k+1}")


def check():
    # The probes see only products of 13 and 17. All other local factors
    # may remain enabled at every stage without changing these entries.
    old, via13, via17, full = [compressed(n) for n in (221, 17, 13, 1)]
    assert np.max(abs(old)) < 1e-12
    for p, first, last, phase in ((13, via13-old, full-via17, 1j),
                                  (17, via17-old, full-via13, -1j)):
        expected = np.zeros_like(full)
        for i, r in enumerate(SCALES):
            for j, s in enumerate(SCALES):
                if s == p*r:
                    expected[i, j] = phase*log(p)/sqrt(p)
                elif s == p*p*r:
                    expected[i, j] = log(p)/p
        expected += expected.conj().T
        for actual in (first, last):
            assert np.max(abs(actual-expected)) < 1e-12
        for exponent in (1, 2):
            certificate(p, exponent)
    for s, value in zip(SCALES[1:], full[0, 1:]):
        if s == 221:
            assert abs(value) < 1e-12
        print(f"  1 to {s:3d}  {value.real:+.12f}{value.imag:+.12f}i")
    # On the four scales 1,13,17,221 the two responses act on separate
    # factors of a square. Check their superpositions as well as each edge.
    square = [SCALES.index(s) for s in (1, 13, 17, 221)]
    a, b = log(13)/sqrt(13), log(17)/sqrt(17)
    eig = np.linalg.eigvalsh((full-old)[np.ix_(square, square)])
    assert np.max(abs(eig-[-a-b, -a+b, a-b, a+b])) < 1e-12
    print(f"PASS  independent increments in both orders, square norm {eig[-1]:.12f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check()
