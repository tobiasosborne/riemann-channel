"""Finite diagnostics for the quadrature and prime correction in Bed 20."""

from math import isqrt, pi
import numpy as np
from scipy.optimize import brentq
from scipy.special import digamma, loggamma, roots_legendre


def gauss(lo, hi, count):
    nodes, weights = roots_legendre(count)
    return (hi + lo + (hi - lo) * nodes) / 2, weights * ((hi - lo) / 2)


def bump(t):
    t = np.asarray(t, dtype=float)
    y = np.zeros_like(t)
    inside = np.abs(t) < 1
    y[inside] = np.exp(1 - 1 / (1 - t[inside] ** 2))
    return y


def exponential_sum(x, frequencies, coefficients):
    """Bound the working memory for smooth Fourier integrals."""
    result = np.empty(x.size, dtype=complex)
    for start in range(0, x.size, 512):
        sl = slice(start, start + 512)
        result[sl] = np.exp(1j * np.outer(x[sl], frequencies)) @ coefficients
    return result


def test_wave(x, center, width, angle, count):
    # g(u) = exp(i angle) bump((u-center)/width) on u>0, reflected on u<0.
    t, weights = gauss(-1, 1, count)
    envelope = width * exponential_sum(x, width * t, weights * bump(t)).real
    return 2 * np.cos(center * x + angle) * envelope


def arch(z):
    return (np.log(5 / pi) + 1
            + (digamma(.75 + .5j * z) + digamma(.75 - .5j * z)) / 2) / (2 * pi)


def phase(z, scale):
    return scale * ((1 + np.log(5 / pi)) * z
                    + (loggamma(.75 + .5j * z) - loggamma(.75 - .5j * z)) / 1j
                    ) / (2 * pi)


def quadrature(limit, step, count):
    scale, shift = 8, .5
    x = np.arange(-limit, limit, step)
    jmax = int(phase(limit, scale).real)
    grid = np.array([brentq(lambda v: phase(v, scale).real - j, 0, limit)
                     for j in range(1, jmax + 1)])
    grid = np.r_[-grid[::-1], 0., grid]
    center, width, angle = 7.25, 1.2, .47
    h = test_wave(x, center, width, angle, count)
    h_grid = test_wave(grid, center, width, angle, count)
    lhs = (step * np.dot(arch(x), h)).real - h_grid.sum() / scale
    u, weights = gauss(center - width, center + width, count)
    # The positive and negative k sums in (11) are geometric after shifting.
    # Sample Q at positive u, independently of the unshifted quadrature.
    spectrum = np.zeros_like(u, dtype=complex)
    for sign in (-1, 1):
        z = x + sign * 1j * shift
        ratio = np.exp(sign * 2j * pi * phase(z, scale))
        assert np.max(np.abs(ratio)) < 1
        amplitudes = arch(z) * ratio / (1 - ratio)
        spectrum -= step * exponential_sum(u, z, amplitudes)
    rhs = 2 * np.real(np.dot(weights * np.exp(1j * angle)
                             * bump((u - center) / width), spectrum))
    print(f"quadrature  X={limit}  K={scale}  nodes={grid.size}")
    print(f"integral minus sum  {lhs:+.11f}   shifted integral  {rhs:+.11f}")
    print(f"absolute discrepancy  {abs(lhs-rhs):.3e}")
    assert abs(lhs) > .01 and abs(lhs - rhs) < 1e-7


def correction(limit, step, count):
    # Compact Q permits a separate direct geometric evaluation of (15).
    primes = np.array([p for p in range(2, 101) if p != 5
                       and all(p % k for k in range(2, isqrt(p) + 1))])
    chi = np.array([0, 1, 1j, -1j, -1])[primes % 5]
    logs = np.log(primes)
    qcenter = 3.1
    qamplitude = .8 - 1.1j
    gcenter, gwidth, angle = 5., 3., .72
    # The support of Q and k_u forces log p <= 4.1 + exp(-4.1/4).
    assert qcenter - 1 > 2 and 4.1 + np.exp(-4.1 / 4) < np.log(100)
    t, wt = gauss(0, 1, 96)
    wt *= bump(2 * t - 1)  # Normalization cancels in k/Z.

    def q(u):
        return qamplitude * bump(u - qcenter)

    def g(u):
        return np.exp(1j * angle) * bump((u - gcenter) / gwidth)

    def densities(u):
        delta = np.exp(-u / 4)
        kernel = bump(2 * (logs[None, :] - u[:, None]) / delta[:, None] - 1)
        norm = .25 * np.exp(u / 4) * (np.exp(.5 * np.outer(delta, t)) @ wt)
        parts = np.maximum(0., np.real(np.outer(q(u), chi.conj())))
        return parts * kernel / norm[:, None]

    u, weights = gauss(qcenter - 1, qcenter + 1, 2 * count)
    coefficients = weights @ densities(u)
    lhs = 2 * np.real(weights @ (q(u) * g(u)))
    assert np.min(coefficients) >= 0
    towers = np.zeros_like(logs)
    reversed_towers = np.zeros_like(logs)
    for r in range(1, 13):
        z = chi**r * np.exp(-.5 * r * logs)
        towers += 2 * logs * (z * g(r * logs)).real
        reversed_towers += 2 * logs * (z.conj() * g(r * logs)).real
        if r == 1:
            first = towers.copy()
    assert 13 * np.log(2) > gcenter + gwidth

    x = np.arange(-limit, limit, step)
    h = test_wave(x, gcenter, gwidth, angle, count)
    # Integrate Q and the prime kernels on a second grid for the residual.
    u2 = np.linspace(qcenter - 1, qcenter + 1, 4 * count, endpoint=False)
    du = 2. / u2.size
    raw = exponential_sum(x, -u2, du * q(u2))
    loc = chi * np.exp(-np.outer(.5 + 1j * x, logs))
    raw -= (loc / (1 - loc)) @ (logs * du * densities(u2).sum(axis=0))
    residual = step / pi * np.dot(raw.real, h)
    prime_part = coefficients @ towers
    error = lhs - (prime_part + residual)
    dropped = lhs - (coefficients @ first + residual)
    reversed_error = lhs - (coefficients @ reversed_towers + residual)
    print(f"prime correction  X={limit}  contributing primes="
          f"{primes[coefficients>1e-12].tolist()}")
    print(f"2 Re integral  {lhs:+.11f}   prime part  {prime_part:+.11f}"
          f"   residual  {residual:+.11f}")
    print(f"absolute discrepancy  {abs(error):.3e}   first powers only  "
          f"{abs(dropped):.7f}   reversed character  {abs(reversed_error):.7f}")
    assert abs(error) < 1e-7 and min(abs(dropped), abs(reversed_error)) > 1e-3


if __name__ == "__main__":
    print(f"minimum of A+1  {2*pi*arch(0).real:.10f}")
    print(f"unit coefficient, imaginary 13 entry  {np.log(13)/np.sqrt(13):.10f}")
    for parameters in [(160, 1/32, 384), (224, 1/64, 512)]:
        quadrature(*parameters)
        correction(*parameters)
