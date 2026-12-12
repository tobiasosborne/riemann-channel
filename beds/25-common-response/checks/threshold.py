"""Measure the scalar obstruction directly from the real, prime and pole terms.

The cosine window is continuous, compact and piecewise smooth. Its quadratic
form is the limit on smooth mollifications. No zeta ordinates enter the test.
"""

from math import cos, exp, fsum, log, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import digamma


def correlation(t, length):
    u = abs(t) / length
    if u >= 1:
        return 0.
    return (1-u)*cos(pi*u) + sin(pi*u)/pi


def integrate(function, length):
    # Split the interval to keep the near-endpoint cancellation local.
    return fsum(quad(function, j, j+1, epsabs=1e-12, epsrel=2e-12)[0]
                for j in range(length))


def reference(length, energy):
    def r(x):
        return cos(energy*x) * correlation(x, length)
    real = digamma(.25) - log(pi)
    real += integrate(lambda x: 2 * exp(-x/2) * (1-r(x)) / -np.expm1(-2*x),
                      length)
    real += fsum(2*exp(-length*(.5+2*j))/(.5+2*j) for j in range(20))
    pole = integrate(lambda x: 2 * (exp(x/2)+exp(-x/2)) * r(x), length)
    # Independent pole evaluation by the Mellin integrals of the wave.
    z = .5 - 1j * energy
    freq = pi/length
    left = sqrt(2/length) * 2 * freq * np.cosh(z*length/2) / (z*z + freq*freq)
    assert abs(pole - 2*(left*left).real) < 1e-9
    n = int(exp(length))
    sieve = np.ones(n+1, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(sqrt(n))+1):
        if sieve[p]:
            sieve[p*p::p] = False
    def terms():
        for p in np.flatnonzero(sieve):
            power = p = int(p)
            while power <= n:
                yield 2*log(p)*r(log(power))/sqrt(power)
                power *= p
    return real + pole - fsum(terms())


def run():
    # Keep every shift except the first one at 2. At this modulation its
    # phase is -1. The sharp offset is the negative minimum on one circle.
    exact = 2 * log(2)/sqrt(2)
    print(f"One missing coefficient at 2, sharp scalar threshold {exact:.10f}")
    print("length      zeta energy      minimum scalar from this wave")
    last = -1.
    for length in (4, 8, 12, 14):
        base = reference(length, pi/log(2))
        bound = exact * correlation(log(2), length) - base
        print(f"{length:6d}   {base:15.10f}   {bound:18.10f}")
        assert base > 0 and last < bound < exact
        last = bound
    assert last > .98 * exact
    print(f"Fraction detected {last / exact:.6f}")
    # A finite tower at 2 with first and second harmonics. The minimizer
    # solves a quadratic in cos(theta), so adding the individual costs
    # at this one prime would overestimate the sharp bound.
    a1, a2 = log(2)/sqrt(2), log(2)/2
    argmin = -a1/(4*a2)
    budget = 2*a2 + a1*a1/(4*a2)
    x = np.cos(np.arange(2**16)*(2*pi/2**16))
    samples = 2*a1*x + 2*a2*(2*x*x-1)
    assert abs(np.min(samples) + budget) < 1e-8
    assert abs(x[np.argmin(samples)] - argmin) < .0001
    assert budget < 2*(a1 + a2)
    print(f"Two missing powers, same prime  {budget:.9f}  separate maxima {2*(a1+a2):.9f}")
    print("PASS  direct compact waves, independent pole integral and local harmonic budget")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
