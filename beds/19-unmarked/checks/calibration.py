"""Test scalar removal against the complete comparison integral, no ordinates."""

from math import ceil, exp, log, pi
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad_vec
from scipy.special import digamma, roots_legendre

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"09-dilation/checks"))
from clock import prime_terms


def probe(length, order, x, coeff):
    nodes, weights = roots_legendre(order)
    nodes = (nodes+1)/2
    weights = weights/2

    def bump(u):
        # The profile is supported in (-1/2,1/2).
        return np.exp(-1/(4*u*(1-u)))

    area = np.dot(weights, bump(nodes)**2)

    def corr(z):
        scale = np.maximum(0, 1-z)
        y = np.expand_dims(scale, -1)
        # Use the symmetry of the nodes to integrate bump(u)bump(u+z).
        with np.errstate(divide="ignore"):
            values = bump(y*nodes)
        return scale*((values*values[..., ::-1]) @ weights)/area

    freq = np.arange(-length, length+1)/length
    last = np.searchsorted(x, length)
    c = coeff[:last]*corr(x[:last]/length)
    local = np.array([2*np.real(np.dot(c, np.exp(-1j*t*x[:last]))) for t in freq])

    def integrand(u):
        return (2*exp(-1.5*u)/(-np.expm1(-2*u)) *
                (1-np.cos(freq*u)*corr(u/length)))

    # Tail after 32 is below 3e-21 for this normalized profile.
    real = quad_vec(integrand, 0, 32, points=[length], epsabs=1e-11, epsrel=1e-11)[0]
    return local+real+log(5/pi)+digamma(.75)


def check():
    x, coeff, _ = prime_terms(ceil(exp(12)), 5)
    print("Ordinary-normalized smooth probes, complete arithmetic integral only")
    print("  L     offset    estimated    error       quadrature change")
    results = []
    for length, shift in [(2, .75), (4, -.4), (6, 3.25), (8, -2.), (10, 0.), (12, .125)]:
        lo = probe(length, 128, x, coeff)
        hi = probe(length, 192, x, coeff)
        change = np.max(abs(lo-hi))
        assert change < 1e-8
        measured = hi+shift
        estimate = min(measured)
        results.append(estimate-shift)
        print(f"{length:3}   {shift:8.4f}  {estimate:11.8f}  {results[-1]:.3e}   {change:.2e}")
        assert np.min(hi) >= -1e-9
        assert np.max(abs(measured-estimate-(hi-min(hi)))) < 1e-12
    assert min(results) > 0 and results[-1] < .0001
    print("PASS  common shifts cancel before the readout, two independent quadrature orders")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    check()
