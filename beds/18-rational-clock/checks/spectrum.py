"""Log step experiment in the complete comparison integral.

Keep the rational time step and trial differences, omit finite-record mesh
and divisor losses. No analytic zeros or intended Cayley images in assembly.
"""

from functools import lru_cache
from math import ceil, exp, expm1, log, pi
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, polar, schur, toeplitz
from scipy.special import digamma

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "09-dilation" / "checks"))
from clock import L, omega, prime_terms


def autocorrelation(t):
    """Ordinary correlation of the single smooth launch g, even in log lag."""
    x = np.minimum(abs(t), L)
    w = omega
    phase = np.exp(-1j*w*x)

    def integral(n):
        p = -1+1j*w*n
        return np.exp(p*x)*np.expm1(p*(L-x))/p

    return np.exp(x/2)/w**2*((1+phase.real/2)*integral(0).real
                              - ((1+phase)*integral(1)).real
                              + (phase*integral(2)).real/2)


def real_place(x):
    center = autocorrelation(x)

    def integrand(s):
        return (exp(-1.5*s)/(-expm1(-2*s))
                * (2*center-autocorrelation(x+s)-autocorrelation(x-s)))

    end = x+L
    points = sorted({abs(x+j*L) for j in (-1, 0, 1) if 0 < abs(x+j*L) < end})
    near = quad(integrand, 0, end, points=points, epsabs=2e-15, epsrel=5e-13)[0]
    tail = quad(lambda y: 4*y*y/(1-y**4), 0, exp(-end/2), epsabs=1e-14)[0]
    return (digamma(.75)+log(5/pi)+tail)*center+near


def step(n):
    # Compare the fractions with integer cross-products.
    a, b = 3, 1
    for i in range(1, n+1):
        for j in range(1, n+1):
            u, v = sorted((2**i, 3**j), reverse=True)
            if u*b < v*a:
                a, b = u, v
    return np.log1p((a-b)/b)


def assemble(n, stride, radius):
    t = step(n)
    alpha = exp(-t/2)
    bound = ceil(2*exp((2*radius*stride+1)*t))+1
    x, coeff, _ = prime_terms(bound, 5)

    @lru_cache(None)
    def value(j):
        if j < 0:
            return value(-j).conjugate()
        lag = t*j
        i, k = np.searchsorted(x, [lag-L, lag+L])
        z = real_place(lag)+np.dot(coeff[i:k], autocorrelation(lag-x[i:k]))
        # The smallest contributing prime is 2. At nonnegative lag the
        # reverse overlap vanishes, including contact at the endpoint.
        return z

    size = 2*radius+1
    lags = stride*np.arange(size)
    center = toeplitz([value(-j) for j in lags], [value(j) for j in lags])
    ahead = toeplitz([value(1-j) for j in lags], [value(1+j) for j in lags])
    back = ahead.conj().T
    # X=(I-alpha V)Z/t, Y=(alpha I-V)Z/t. Both slots come from g only.
    gram = ((1+alpha**2)*center-alpha*(ahead+back))/t**2
    cross = (2*alpha*center-ahead-alpha**2*back)/t**2
    assert np.max(abs(gram-gram.conj().T)) < 1e-11
    d, u = eigh(gram)
    assert d[0] > 0
    inv = (u/np.sqrt(d)) @ u.conj().T
    r = inv @ cross @ inv
    unitary, modulus = polar(r)
    vals = np.linalg.eigvalsh(modulus)
    assert vals[0] > 0 and vals[-1] < 1.0001
    tri, vec = schur(unitary, output="complex")
    assert np.linalg.norm(np.triu(tri, 1)) < 1e-10
    seed = (u*np.sqrt(d)) @ u[radius].conj()
    weights = abs(seed.conj() @ vec)**2
    assert abs(weights.sum()-gram[radius, radius].real) < 1e-8
    phase = np.angle(np.diagonal(tri))
    use = abs(phase) > 1e-10
    energies = -.5/np.tan(.5*phase[use])
    order = np.argsort(energies)
    energies, weights = energies[order], weights[use][order]
    print(f"{n:4}  {t:.8f}  {size:4}  {bound:6}  {d[-1]/d[0]:9.2e}  "
          f"{max(abs(vals-1)):.2e}  {max(energies[energies<0]):11.6f}  "
          f"{min(energies[energies>0]):11.6f}", flush=True)
    return energies, weights, t


def check():
    from math import cos
    for x in (0, .002, .1, .34, .6, L):
        def g(y):
            return exp(-y/2)*(1-cos(omega*y))/omega
        assert abs(quad(lambda y: g(y)*g(y-x), x, L)[0]-autocorrelation(x)) < 1e-14
    print("Complete arithmetic integral, discrete Cayley pairs, no lift sampling")
    print("   N   time step   dim   bound   cond(X*DX)  polar      nearest -    nearest +")
    for args in ((8, 2, 20), (19, 5, 45), (84, 20, 96), (485, 22, 225)):
        energies, weights, t = assemble(*args)

    # Only now compare with sign changes of the phase-corrected L-function.
    import mpmath as mp
    from verify import critical_line_scan
    from clock import mass_per_zero
    mp.mp.dps = 28
    refs = critical_line_scan(5)
    ns = np.r_[np.flatnonzero(energies < 0)[-3:], np.flatnonzero(energies > 0)[:3]]
    # Invert the step's scalar dispersion on the central branch before
    # scoring. This is diagnostic only. The proof uses the raw energies.
    adjusted = 2*np.arctan(2*energies*np.tanh(t/4))/t
    print("      energy      reference   abs error  adjusted error   weight / unit")
    for i, z in zip(ns, refs, strict=True):
        e = energies[i]
        # The mass of a simple zero for X_t, relative to the limiting v.
        unit = mass_per_zero(z)*abs(1-np.exp(t*(-.5+1j*z)))**2/(t*t*(.25+z*z))
        print(f"{e:13.6f}  {z:13.6f}   {abs(e-z):.2e}     "
              f"{abs(adjusted[i]-z):.2e}      {weights[i]/unit:11.6f}")
        assert abs(weights[i]/unit-1) < 1e-4
    assert max(abs(energies[ns]-refs)) < 2e-4
    assert max(abs(adjusted[ns]-refs)) < 2e-5
    print("PASS  six sampled sign changes and seed weights, no zero data in assembly")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    check()
