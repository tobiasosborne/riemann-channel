"""Finite tests of the denominator-block operation and the first-step identity."""

from itertools import product
from math import gcd, isqrt, log, sqrt, prod

import numpy as np


def vacuum():
    # A fitting synthetic level. Build the actual labels and read their
    # denominators back without retaining the order used to build the packet.
    B, P = 35, 20837251
    assert (P - 1) % (B * B) == 0 and all(P % j for j in range(2, isqrt(P) + 1))
    divs = np.array([d for d in range(1, B + 1) if B % d == 0])
    M = len(divs)
    mu = sum(gcd(j, B) == 1 for j in range(B)) / B
    lam = sqrt(P) / (2 * M * mu)
    # Restrict to the packet supports since we only evaluate input pairings.
    m = np.arange(isqrt(P) + 1, isqrt(36 * P) + 1)
    m = m[np.gcd(m, B) == 1]
    m = np.r_[m, -m]
    x = abs(m) / sqrt(P)
    r = np.array([1., 2., 3.])
    f = sqrt(P) * np.sqrt(r) / abs(m[:, None])
    f *= (r <= x[:, None]) & (x[:, None] < 2 * r)
    t = np.concatenate([(m * pow(int(d), -1, P)) % P for d in divs])
    assert len(np.unique(t)) == len(t)
    j = (B * t + P // 2) % P - P // 2
    orders = B // np.gcd(j, B)
    assert np.array_equal(orders, np.repeat(divs, len(m)))
    inv = sqrt(P) * np.gcd(j, B * B) / abs(j)
    assert np.max(abs(inv - np.tile(1 / x, M))) < 1e-14
    vectors = [np.ones(M) / 2, np.array([1, 1j, -1, -1j]) / 2,
               np.array([1, 0, 0, 0]), np.array([2, -1j, 1+1j, 3]) / 4]
    print(f"Synthetic level B={B} P={P} denominator blocks={M}")
    for q, chi in [(1, [1]), (5, [0, 1, 1j, -1j, -1]),
                   (7, [0, 1, 1, -1, 1, -1, -1])]:
        v = f * np.array(chi)[abs(m) % q, None]
        l1 = v.sum(axis=0) / (2 * mu * sqrt(P))
        l0 = (v / x[:, None]).sum(axis=0) / (2 * mu * sqrt(P))
        exact = np.outer(l1.conj(), l0) + np.outer(l0.conj(), l1)
        vals = []
        for a in vectors:
            assert abs(np.linalg.norm(a) - 1) < 1e-14
            u = np.kron(a[:, None], v) * P**(-.25) / sqrt(2 * mu)
            # N_X has every matrix element 1/P.
            def cross(mask):
                first = u[mask].sum(axis=0)
                second = inv[mask] @ u[mask]
                h = np.outer(first.conj(), second)
                return (h + h.conj().T) * (lam / P)
            coherent = cross(slice(None))
            separate = M * sum(cross(orders == d) for d in divs)
            assert np.max(abs(coherent - abs(a.sum())**2 / M * exact)) < 1e-10
            assert np.max(abs(separate - exact)) < 1e-10
            vals.append((coherent[0, 0].real, separate[0, 0].real))
        print(f"q={q}  coherent and separate for flat, cancelling, one layer, mixed")
        print("  " + "   ".join(f"({abs(c):.9f}, {abs(s):.9f})" for c, s in vals))
        if q == 1:
            assert max(abs(vals[1][0]), abs(vals[1][1] - log(2))) < .002
            assert abs(vals[1][0]) < 1e-13


def lattice():
    rng = np.random.default_rng(1285)
    primes = (2, 3, 5, 13)
    sizes = (8, 7, 5, 4)
    indices = list(product(*(range(k) for k in sizes)))
    labels = [prod(p**i for p, i in zip(primes, idx)) for idx in indices]
    positions = {d: j for j, d in enumerate(labels)}
    tested = 0
    worst = float('inf')
    for _ in range(64):
        v = rng.standard_normal(len(indices)) + 1j * rng.standard_normal(len(indices))
        v /= np.linalg.norm(v)
        for axis, (p, ell) in enumerate(zip(primes, sizes)):
            k = np.array([idx[axis] for idx in indices])
            alpha = np.sum(abs(v)**2 * np.power(float(p), k - ell))
            shifted = np.zeros_like(v)
            c = 0j
            for i, d in enumerate(labels):
                if p * d in positions:
                    j = positions[p * d]
                    shifted[j] = v[i]
                    c += v[i].conjugate() * v[j] * (1 - float(p)**(k[j] - ell))
            eta2 = np.linalg.norm(shifted - v)**2
            # Recompute the right side from reshaped slices, without the label map.
            top = np.moveaxis(v.reshape(sizes), axis, 0)[::-1]
            diffs = np.diff(top, axis=0, append=np.zeros_like(top[:1]))
            w = 1 - np.power(float(p), -np.arange(1, ell + 1))
            rhs = (p+1)*alpha + w @ np.sum(abs(diffs.reshape(ell, -1))**2, axis=1)
            assert abs(rhs - 2*(1 - c.real)) < 2e-13
            assert eta2 <= 2*(1 - c.real)/(1 - 1/p) + 1e-13
            assert (1 - c.real)/(sqrt(p)*alpha) >= (p+1)/(2*sqrt(p)) - 1e-13
            worst = min(worst, (1 - c.real)/(sqrt(p)*alpha))
            tested += 1
    print(f"Correlated divisor states on {len(labels)} layers, {tested} prime steps")
    print(f"Smallest sampled first harmonic / scalar ratio {worst:.6f}")
    print(f"Uniform lower bound {3/(2*sqrt(2)):.8f}, escape fraction {1-2*sqrt(2)/3:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    vacuum()
    lattice()
    print("PASS  vacuum invariance on packets, boundary defects and ordinary motion")
