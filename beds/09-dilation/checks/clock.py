"""Finite dilation matrices assembled from local terms. No zeros or L-values as input."""

import cmath
from dataclasses import dataclass
from functools import lru_cache
from math import ceil, cosh, exp, expm1, log, log1p, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, polar, schur, toeplitz
from scipy.special import digamma

L = log(2)
omega = 2 * pi / L

# q -> chi(0),...,chi(q-1). The character at 5 has chi(2)=i.
CHARACTERS = {1: [1], 5: [0, 1, 1j, -1j, -1], 7: [0, 1, 1, -1, 1, -1, -1]}


def A(t):
    """Ordinary log-coordinate correlation of the reciprocal dyadic packet."""
    x = abs(t)
    return exp(-x / 2) * (-expm1(x - L)) if x < L else 0.0


def profile(fn, t, xp):
    """Ordinary correlations of v with itself or g. t is a log-ratio."""
    if fn == "packet":
        return (
            A(t)
            if xp is cmath
            else xp.maximum(0.0, xp.exp(-xp.abs(t) / 2) - 0.5 * xp.exp(xp.abs(t) / 2))
        )
    if xp is cmath:
        if abs(t) >= L:
            return 0.0
        lo, width = max(t, 0), L - abs(t)
    else:
        lo, width = xp.maximum(t, 0), xp.maximum(L - xp.abs(t), 0)

    def integral(freq):
        p = -1 + 1j * freq
        return xp.exp(p * lo) * (xp.exp(p * width) - 1) / p

    phase = xp.exp(1j * omega * t)
    j0 = integral(0).real
    j2 = phase.conjugate() * integral(2 * omega)
    if fn == "gram":
        return xp.exp(t / 2).real * (phase.real * j0 - j2.real) / 2
    assert fn == "mixed"
    return (
        xp.exp(t / 2).real
        * (integral(omega).imag - (j2.imag + phase.imag * j0) / 2)
        / omega
    )


@lru_cache(None)
def prime_terms(bound, q):
    """The complex coefficient includes the minus sign from the conductor operator."""
    chi = CHARACTERS[q]
    sieve = np.ones(bound, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(sqrt(bound)) + 1):
        if sieve[p]:
            sieve[p * p :: p] = False
    terms = []
    for prime in np.flatnonzero(sieve):
        n = int(prime)
        k = 1
        while n < bound:
            terms.append((log(n), -log(prime) * chi[n % q] / sqrt(n), k))
            n *= int(prime)
            k += 1
    x, c, k = zip(*sorted(terms))
    return np.array(x), np.array(c, dtype=complex), np.array(k)


def real_place(fn, t, odd):
    """Bed 07, Eq. (10). Split at every kink in the correlation."""

    def corr(t):
        return profile(fn, t, cmath)

    center = corr(t)

    def integrand(v):
        w = exp(-(odd + 0.5) * v) / (-expm1(-2 * v))
        return w * (2 * center - corr(t + v) - corr(t - v))

    # For larger v both shifted correlations vanish. Integrate the remaining
    # tail after substituting y=exp(-v/2) to remove the infinite endpoint.
    end = abs(t) + L
    breaks = sorted(
        {abs(t - j * L) for j in range(-1, 2) if 1e-13 < abs(t - j * L) < end - 1e-13}
    )
    finite = quad(integrand, 0, end, points=breaks, epsabs=2e-12, epsrel=2e-12)[0]
    tail = quad(
        lambda y: 4 * center * y ** (2 * odd) / (1 - y**4),
        0,
        exp(-end / 2),
        epsabs=1e-13,
    )[0]
    return (digamma((1 + 2 * odd) / 4) - log(pi)) * center + finite + tail


def entry(fn, t, q, bound):
    """Compute one local pairing by cancelling the boundary of two finite boxes."""
    if log(bound) < abs(t) + L:
        raise ValueError("prime cutoff must cover the pair of windows")
    odd = int(CHARACTERS[q][-1] == -1)
    pole = 0.0
    if q == 1:
        if fn == "packet":
            pole = L * cosh(t / 2)
        elif fn == "mixed":
            pole = L / (2 * (1 + omega**2)) * exp(t / 2)
    base = real_place(fn, t, odd) + log(q) * profile(fn, t, cmath) + pole
    x, coeff, k = prime_terms(bound, q)
    m = ceil(log(bound) / L)
    assert k.max() <= m
    # E = 2 E_{2m} - E_m. Accumulate this combination locally for accuracy.
    total = complex(base)
    for sign, c in ((1, coeff), (-1, coeff.conj())):
        lo, hi = np.searchsorted(x, [sign * t - L, sign * t + L])
        if lo == hi:
            continue
        i = slice(lo, hi)
        box = 2 * (1 - k[i] / (2 * m)) - (1 - k[i] / m)
        total += np.dot(c[i] * box, profile(fn, t - sign * x[i], np))
    return total


@dataclass
class Spectrum:
    size: int
    prime_bound: int
    condition: float
    distortion: float
    energies: np.ndarray
    weights: np.ndarray
    residuals: np.ndarray


def clock(q, density, half_width):
    """Use scales (1+1/density)^j with -radius <= j <= radius."""
    step = log1p(1 / density)
    radius = ceil(half_width / step)
    size = 2 * radius + 1
    bound = ceil(2 * exp(2 * radius * step)) + 1
    lag = np.arange(size) * step
    G = np.array([entry("gram", t, q, bound) for t in lag])
    E = np.array([entry("mixed", t, q, bound) for t in lag])
    reverse = np.array([entry("mixed", -t, q, bound) for t in lag])
    G = toeplitz(G.conj(), G)
    M = toeplitz(reverse, E)
    assert np.max(abs(G - G.conj().T)) < 1e-11
    d, basis = eigh(G)
    assert d[0] > 0, d[0]
    X = (basis / np.sqrt(d)) @ basis.conj().T
    # For the Cayley transform C, E(v_i, C v_j) = G_ij - M_ij.
    matrix = np.eye(size) - X @ M @ X
    unitary, modulus = polar(matrix)
    assert np.linalg.norm(unitary.conj().T @ unitary - np.eye(size)) < 1e-10
    singular_values = np.linalg.eigvalsh(modulus)
    assert 0 < singular_values[0] and singular_values[-1] <= 1 + 1e-8
    distortion = np.max(abs(singular_values - 1))
    triangular, vectors = schur(unitary, output="complex")
    phases = np.diag(triangular)
    assert np.linalg.norm(np.triu(triangular, 1)) < 1e-10
    # In the orthonormal coordinates G^(1/2) e_radius represents the untranslated seed.
    seed = (basis * np.sqrt(d)) @ basis[radius, :].conj()
    weights = abs(seed.conj() @ vectors) ** 2
    assert abs(sum(weights) - G[radius, radius]) < 1e-10
    overlap = np.sum(vectors.conj() * (matrix @ vectors), axis=0)
    defect = 2 - 2 * np.real(phases.conj() * overlap)
    assert np.min(defect) > -2e-8
    phase = np.angle(phases)
    # Phase zero is the point at infinity. Do not assign it a finite energy.
    finite = np.flatnonzero(abs(phase) > 1e-10)
    energies = -0.5 / np.tan(phase[finite] / 2)
    order = np.argsort(energies)
    keep = finite[order]
    return Spectrum(
        size,
        bound,
        d[-1] / d[0],
        distortion,
        energies[order],
        weights[keep],
        np.sqrt(np.maximum(0, defect[keep])),
    )


def mass_per_zero(y):
    mu = 0.5 - 1j * y
    return abs(omega * (1 - np.exp(-L * mu)) / (mu**2 + omega**2)) ** 2


def run():
    # Compute all spectra before any comparison with analytic L-functions.
    results = {}
    for q in CHARACTERS:
        print(
            f"q={q}   size  prime bound   cond(G)    polar change   nearest -     nearest +"
        )
        for density, half_width in [(6, 2), (12, 3), (24, 4), (32, 4.7)]:
            model = clock(q, density, half_width)
            y = model.energies
            print(
                f"{model.size:10}  {model.prime_bound:9}   {model.condition:9.2e}    {model.distortion:9.2e}   {max(y[y < 0]):11.6f}  {min(y[y > 0]):11.6f}",
                flush=True,
            )
            results[q] = model
    return results


if __name__ == "__main__":
    run()
