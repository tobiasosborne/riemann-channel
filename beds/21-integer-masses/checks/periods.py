"""Test the last Fourier obstruction and theta reflection in the tied tower case."""

from itertools import combinations
from math import prod, sqrt

import numpy as np


CHI = np.array([0, 1, 1j, -1j, -1])


def prime_divisors(n):
    for p in range(2, n+1):
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p


def check():
    count, best = 0, (2., 0, 0)
    for q in range(5, 2001, 5):
        ps = [p for p in prime_divisors(q) if p != 5]
        for k in range(len(ps)+1):
            for subset in combinations(ps, k):
                d = prod(subset)
                j = np.arange(q)
                tab = CHI[j % 5]*(np.gcd(j, d) == 1)
                # Fourier on the residue ring with negative exponent.
                dual = np.fft.fft(tab, norm="ortho")
                expected = 1/sqrt(d) if q == 5*d else 0
                assert abs(abs(dual[1])-expected) < 1e-12
                if q == 5:
                    phase = dual[1]
                    assert max(abs(dual-phase*tab.conj())) < 1e-12
                else:
                    best = min(best, (1-abs(dual[1]), q, d))
                    assert 1-abs(dual[1]) >= 1-1/sqrt(2)-1e-12
                count += 1
    print(f"Q through 2000, {count} conductor and deleted-prime pairs")
    print(f"  smallest false first-mode deficit {best[0]:.10f} at Q={best[1]}, D={best[2]}")
    # Rebuild the theta root number independently of the DFT test.
    eps = -1j*np.dot(CHI, np.exp(2j*np.pi*np.arange(5)/5))/sqrt(5)
    assert abs(-1j*eps-phase) < 1e-12
    j = np.arange(1, 400)
    def theta(t):
        return np.dot(j*CHI[j % 5], np.exp(-np.pi*j*j*t/5))

    for t in (1/8, .25, .6, 1, 1.8, 5, 9.1):
        assert abs(theta(t)-eps*t**(-1.5)*theta(1/t).conjugate()) < 2e-13
    print(f"  root number {eps.real:+.9f}{eps.imag:+.9f}i")
    print("PASS  first Fourier coefficient, conjugate reflection, odd theta powers")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    check()
