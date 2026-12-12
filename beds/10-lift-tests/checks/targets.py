"""Finite reference matrices for testing a future lift. No automorphic lift is simulated."""

import sys
from functools import lru_cache
from math import exp, expm1, log, log1p, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, eigvalsh, norm, solve_triangular
from scipy.special import digamma

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "09-dilation" / "checks"))
from clock import CHARACTERS, entry


def transfer(n, start, stop):
    """Compress f(x) -> f(n*x) onto reciprocal cells j = start,...,stop-1."""
    k = np.arange(start, stop)
    j = k // n
    keep = j >= start
    j, k = j[keep], k[keep]
    out = np.zeros((stop - start, stop - start))
    out[j - start, k - start] = np.sqrt(j * (j + 1) / (k * (k + 1)))
    return out


def incidence(start, stop, chi):
    """All integer dilations. Neither a prime list nor a von Mangoldt function is used."""
    identity = np.eye(stop - start, dtype=complex)
    m, dm = identity.copy(), 0 * identity
    for n in range(2, (stop - 1) // start + 1):
        block = chi[n % len(chi)] * transfer(n, start, stop)
        m += block
        dm += log(n) * block
    return solve_triangular(m.T, dm.T, lower=True, unit_diagonal=True).T


@lru_cache(None)
def real_entry(j, k, parity):
    """Log-scale translation integral only. The log conductor and pole are separate."""
    assert 0 < j <= k
    if j == k:
        width = log1p(1 / j)

        def near(t):
            weight = exp(-(parity + 0.5) * t) / (-expm1(-2 * t))
            difference = j * expm1(t / 2) - (j + 1) * expm1(-t / 2)
            return 2 * weight * difference

        def tail(z):
            return 4 * z ** (2 * parity) / (1 - z**4)

        return quad(near, 0, width)[0] + quad(tail, 0, exp(-width / 2))[0]

    # Integrate one position variable analytically. Adjacent cells have an
    # integrable log singularity at the common endpoint. Set distance = u^2.
    def integrand(u):
        if u == 0:
            return 0.0
        gap = (k - j - 1) + u * u
        other = k + u * u if parity else j + 1 - u * u
        # The nonsingular denominator is y+j (odd) or k+1+x (even).
        far = other + (j if parity else k + 1)
        return u * log1p(2 * other / (gap * far)) / other**2

    value = quad(integrand, 0, 1, epsabs=1e-16, epsrel=1e-12)[0]
    return -sqrt(j * (j + 1) * k * (k + 1)) * value


def reference(start, stop, q):
    chi = CHARACTERS[q]
    parity = int(chi[-1] == -1)
    j = np.arange(start, stop)
    background = np.array(
        [[real_entry(int(min(r, s)), int(max(r, s)), parity) for s in j] for r in j]
    )
    background += (log(q / pi) + digamma((1 + 2 * parity) / 4)) * np.eye(len(j))
    if q == 1:
        scale = np.sqrt(j * (j + 1))
        pole = np.outer(1 / scale, scale * np.log1p(1 / j))
        background += pole + pole.T
    d = incidence(start, stop, chi)
    return background - d - d.conj().T


def refine(start, stop, factor):
    old = np.arange(start, stop)
    new = np.arange(factor * start, factor * stop)
    parent = new // factor
    matrix = np.zeros((len(new), len(old)))
    matrix[new - factor * start, parent - start] = np.sqrt(
        factor * parent * (parent + 1) / (new * (new + 1))
    )
    return matrix


def packet_columns(start, stop, scales):
    j = np.arange(start, stop)
    columns = []
    for r in scales:
        assert start * r == int(start * r) and 1 <= r and 2 * start * r <= stop
        columns.append(
            np.sqrt(start * r / (j * (j + 1)))
            * ((j >= start * r) & (j < 2 * start * r))
        )
    return np.column_stack(columns)


def loop(g):
    return g[0, 1] * g[1, 2] * g[2, 0] / np.prod(np.diag(g))


def relative_error(candidate, target):
    """Worst relative error over all linear combinations, using a Hermitian candidate."""
    if not np.allclose(candidate, candidate.conj().T, atol=1e-12, rtol=0):
        raise ValueError("non-Hermitian candidate")
    return max(abs(eigvalsh(candidate - target, target)))


def score(candidate, q=5):
    """Score an independently generated 3-packet Gram or a full 5N-cell Gram on [1,6)."""
    if candidate.ndim != 2 or candidate.shape[0] != candidate.shape[1]:
        raise ValueError("expected a square Gram matrix")
    if not np.all(np.isfinite(candidate)) or not np.allclose(
        candidate, candidate.conj().T, atol=1e-12, rtol=0
    ):
        raise ValueError("expected finite Hermitian entries")
    if len(candidate) == 3:
        p = packet_columns(1, 6, [1, 2, 3])
        target = p.T @ reference(1, 6, q) @ p
        p = np.eye(3)
    elif len(candidate) > 0 and len(candidate) % 5 == 0:
        n = len(candidate) // 5
        target = reference(n, 6 * n, q)
        p = packet_columns(n, 6 * n, [1, 2, 3])
    else:
        raise ValueError("use a 3-packet Gram or a 5N-cell Gram")
    g, g0 = p.T @ candidate @ p, p.T @ target @ p
    if min(np.diag(g).real) <= 0:
        raise ValueError("each of the three packets must have a positive squared norm")
    print("minimum eigenvalue", eigvalsh(candidate)[0])
    print("doubling magnitude", abs(g[0, 1]) / sqrt((g[0, 0] * g[1, 1]).real))
    print("loop", loop(g), "absolute loop error", abs(loop(g) - loop(g0)))
    values, vectors = eigh(candidate - target, target)
    index = np.argmax(abs(values))
    print("worst relative error in the prescribed basis", abs(values[index]))
    print("witness coefficients in input order", vectors[:, index])


def check_local():
    print("ORDER CELLS  character modulo 5 with chi(2)=i")
    start, stop = 6, 42
    d = incidence(start, stop, CHARACTERS[5])
    # Predictions used here only for validation.
    expected = [1j * log(2), -1j * log(3), -log(2), 0, 0]
    for n, value in enumerate(expected, 2):
        k = np.arange(start * n, (start + 1) * n)
        block = d[0, k - start] * np.sqrt(k * (k + 1) / (start * (start + 1)))
        assert np.max(abs(block - value)) < 1e-13
        print(
            f"n={n}  cells {k[0]}..{k[-1]}  scaled coefficient {value.real:+.9f}{value.imag:+.9f}i"
        )
    for a in range(1, 8):
        for b in range(1, 8):
            assert (
                norm(
                    transfer(a, start, stop) @ transfer(b, start, stop)
                    - transfer(a * b, start, stop)
                )
                < 1e-13
            )
    print("PASS  All 49 multiplication laws and all 20 cell probes")
    assert norm(refine(1, 6, 6) - refine(2, 12, 3) @ refine(1, 6, 2)) < 1e-13
    assert norm(refine(1, 6, 6) - refine(3, 18, 2) @ refine(1, 6, 3)) < 1e-13
    print("PASS  Refinement to six subdivisions agrees in both orders")


def check_grams():
    scales = [1, 2, 3]
    for q in (5, 1, 7):
        print(f"\nGRAM  q={q}  scales 1,2,3")
        direct = np.array(
            [[entry("packet", log(s / r), q, 20) for s in scales] for r in scales]
        )
        old = None
        for n in (1, 2, 4, 8):
            a = reference(n, 6 * n, q)
            p = packet_columns(n, 6 * n, scales)
            g = p.T @ a @ p
            assert np.max(abs(g - direct)) < 5e-11
            assert eigvalsh(a)[0] > 0
            if old is not None:
                r = refine(n // 2, 3 * n, 2)
                assert norm(r.T @ r - np.eye(len(old))) < 1e-13
                assert norm(r @ packet_columns(n // 2, 3 * n, scales) - p) < 1e-13
                assert relative_error(r.T @ a @ r, old) < 1e-9
            old = a
        print(
            "PASS  5,10,20,40 cells vs independent Bed 09 entries and all doubling maps"
        )
        print(f"diagonal {g[0, 0].real:.10f}")
        for i, j in [(0, 1), (1, 2), (0, 2)]:
            print(f"G{scales[i]}{scales[j]}  {g[i, j].real:+.10f}{g[i, j].imag:+.10f}i")
        print("eigenvalues", " ".join(f"{e:.10f}" for e in eigvalsh(g)))
        z = loop(g)
        print(f"loop {z.real:+.10f}{z.imag:+.10f}i   angle {np.angle(z):+.10f} rad")
        gauge = np.diag([2 + 3j, -1j, -3])
        assert abs(loop(gauge.conj().T @ g @ gauge) - z) < 1e-12
        if q == 5:
            assert (
                abs(
                    g[0, 1]
                    + log(5**5 / 3**6) / (4 * sqrt(2))
                    + 1j * log(8 / 3) / (6 * sqrt(2))
                )
                < 1e-12
            )
            print(f"doubling magnitude {abs(g[0, 1]) / g[0, 0].real:.10f}")
            assert abs(g[0, 2].imag - sqrt(3) * log(4.5) / 12) < 1e-12
            assert z.imag > 0
            # q=5 and its conjugate have the same eigenvalues but opposite loop phase.
            assert np.max(abs(eigvalsh(g) - eigvalsh(g.conj()))) < 1e-12
            print(f"loop distance to conjugate {abs(z - z.conjugate()):.10f}")
            print(f"relative error of conjugate {relative_error(g.conj(), g):.8f}")
            print(
                f"relative error of matched diagonal only {relative_error(np.diag(g.diagonal()), g):.8f}"
            )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        score(
            np.load(sys.argv[1], allow_pickle=False),
            int(sys.argv[2]) if len(sys.argv) > 2 else 5,
        )
    else:
        check_local()
        check_grams()
