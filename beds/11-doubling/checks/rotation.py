"""Finite group and Fourier checks for Bed 11. No automorphic forms are evaluated."""

from itertools import product
from math import gcd, isqrt, log, pi, sqrt

import numpy as np
from scipy.fft import fft, ifft
from scipy.integrate import quad


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def group_test():
    """Multiply 4 by 4 matrices, then use an actual left regular action.

    Coordinates of each element are H((x,z),c) W^l. The W-coset of the
    rotated seed is disjoint from the initial coset, testing multiplicity.
    """
    p = 13
    j = np.array([[0, -1], [1, 0]])
    eye = np.eye(4, dtype=int)
    w = eye.copy()
    w[1:3, 1:3] = j
    powers = [np.linalg.matrix_power(w, q) for q in range(4)]

    def mat(x=0, z=0, c=0, q=0):
        m = eye.copy()
        m[0, 3] = c
        m[1:3, 3] = (x, z)
        m[0, 1:3] = (np.array([x, z]) @ j) * pow(2, -1, p)
        return (m @ powers[q]) % p

    for a, t in product(range(1, p), range(p)):
        dilation = np.diag([1, a, pow(a, -1, p), 1])
        assert not np.any((dilation @ mat(t) - mat(a * t) @ dilation) % p)
    for s, t in product(range(p), repeat=2):
        x, z = mat(t), mat(z=s)
        assert not np.any((z @ x - mat(c=s * t) @ x @ z) % p)
        assert not np.any((w @ x - mat(z=t) @ w) % p)
        assert not np.any((w @ z - mat(-s) @ w) % p)

    group = np.array([mat(*a) for a in product(range(p), range(p), range(p), range(4))])
    index = {g.tobytes(): i for i, g in enumerate(group)}
    assert len(index) == 4 * p**3

    def perm(g):
        # Return the indices for pulling values back along left translation.
        return np.argsort([index[u.tobytes()] for u in g @ group % p])

    xp, zp, wp = perm(mat(1)), perm(mat(z=1)), perm(w)
    seed = np.zeros(len(group), dtype=complex)
    roots = np.exp(2j * pi * np.arange(p) / p)
    for c, s in product(range(p), repeat=2):
        seed[index[mat(z=s, c=c).tobytes()]] = roots[-c]
    assert np.allclose(seed[perm(mat(c=1))], roots[1] * seed)
    assert np.allclose(seed[zp], seed)
    assert not np.any(seed * seed[wp])
    cols = [seed]
    for _ in range(1, p):
        cols.append(cols[-1][xp])
    basis = np.array(cols).T
    assert np.allclose(basis[zp], basis * roots)
    assert np.allclose(basis.conj().T @ basis, p**2 * np.eye(p))

    # Use B=2 for this group check of (G4)-(G5), without packet data.
    size = weights(p, 2)
    a = np.exp(1j * np.arange(2 * p).reshape(p, 2) ** 2 / p)
    mixed = basis @ a
    rotated = mixed[wp]
    transforms = ifft(a, axis=0, norm="ortho")
    direct = mixed.conj().T @ (basis @ (size[:, None] * a))
    for k in range(p):
        # Apply the character sum for E_k to the seed and both columns.
        triple = np.column_stack((seed[wp], rotated))
        projection = np.zeros_like(triple)
        for t in range(p):
            projection += roots[(-k * t) % p] * triple / p
            triple = triple[zp]
        assert np.allclose(projection[:, 1:], sqrt(p) * projection[:, :1] * transforms[k])
        assert abs(np.linalg.norm(projection[:, 0]) ** 2 - p) < 1e-10
        direct += size[k] * projection[:, 1:].conj().T @ projection[:, 1:]
    expected = a.conj().T @ (size[:, None] * a)
    expected += transforms.conj().T @ (size[:, None] * transforms)
    assert np.max(abs(direct / p**2 - expected)) < 1e-10
    print("PASS  (G2)-(G5) in matrices and regular action of order", len(group))


def weights(p, b):
    """Implement (3) by exact nearest-root arithmetic, independently checking (3a)."""
    t = np.arange(p, dtype=np.int64)
    phase_num = t * pow(b, -1, p) % p  # eigenvalue of Z(1/B), in cycles times P
    nearest = (b**2 * phase_num + p // 2) // p
    residual = abs(b**2 * phase_num - p * nearest)
    order = b**2 // np.gcd(nearest, b**2)
    assert np.max(residual) * 2 < p
    assert np.max(order * residual) * 2 < p * b**2
    j = (t * b + p // 2) % p - p // 2
    assert np.all(residual == abs(j))
    assert np.all(order * residual == b**2 * (abs(j) // np.gcd(j, b**2)))
    weight = np.zeros(p)
    weight[1:] = np.log(order[1:] * residual[1:] / (b**2 * sqrt(p)))
    return weight


def check_variation(cols, size, gram):
    """Differentiate the actual finite metric numerically, before and after rescaling."""
    original = cols.conj().T @ cols
    predicted = gram[0, 1] / sqrt(original[0, 0].real * original[1, 1].real)

    def metric(t, offset):
        scale = np.exp(t * size / 2)[:, None]
        fields = scale * ifft(scale * cols, axis=0, norm="ortho")
        return np.exp(2 * offset * t) * (fields.conj().T @ fields)

    def normalized(matrix):
        return matrix[0, 1] / sqrt(matrix[0, 0].real * matrix[1, 1].real)

    step = 1e-5
    for offset in (0, 0.5):
        plus, minus = metric(step, offset), metric(-step, offset)
        derivative = (plus - minus) / (2 * step)
        assert np.max(abs(derivative - (gram + 2 * offset * original))) < 1e-7
        response = (normalized(plus) - normalized(minus)) / (2 * step)
        assert abs(response - predicted) < 1e-7


def measure(p, b, *, rounded=False):
    """Only finite characters, the two packet envelopes, the rotation and (3)."""
    assert prime(p) and (p - 1) % b**2 == 0 and b % 30 == 0 and b / sqrt(p) <= 1 / 16
    divisors = [d for d in range(1, b + 1) if b % d == 0]
    unit_count = sum(gcd(n, b) == 1 for n in range(b))
    chi = {pow(2, j, 5): 1j**j for j in range(4)}
    # Test the unit character sum on one complete block.
    orbit = {a: chi[a % 5] for a in range(b) if gcd(a, b) == 1}
    for a, ca in orbit.items():
        for u, cu in orbit.items():
            assert orbit[u * a % b] == cu * ca

    cols = np.zeros((p, 2), dtype=complex)
    pref = p**0.25 / sqrt(2 * len(divisors) * unit_count / b)
    for r in (1, 2):
        positive = np.arange(isqrt(r * r * p) + 1, isqrt(4 * r * r * p) + 1)
        n = np.concatenate((positive, -positive))
        # Recover n mod B using the rounded eigenvalues in §1.
        phase_num = n * ((1 - p) // b) % p
        residue = -((b * phase_num + p // 2) // p) % b
        assert np.all(residue == n % b)
        keep = np.gcd(residue, b) == 1
        values = np.array([orbit[u] for u in residue[keep]])
        n = n[keep]
        if rounded:
            factors = np.sign(n) * (p // abs(n))
            assert np.max(abs(factors) * sqrt(r)) <= sqrt(p)
            reciprocal = factors / p
        else:
            reciprocal = 1 / n
        for a in divisors:
            labels = n * pow(a, -1, p) % p
            assert np.all((b * labels + p // 2) % p - p // 2 == n * (b // a))
            assert not np.any(cols[labels])
            cols[labels, r - 1] = pref * sqrt(r) * values * reciprocal
    assert np.vdot(cols[:, 0], cols[:, 1]) == 0
    size = weights(p, b)
    gram = cols.conj().T @ (size[:, None] * cols)
    assert gram[0, 1] == 0
    rotated = ifft(cols, axis=0, norm="ortho")
    assert np.max(abs(rotated.conj().T @ rotated - cols.conj().T @ cols)) < 1e-10
    gram += rotated.conj().T @ (size[:, None] * rotated)
    if not rounded and b == 30 and p == 236701:
        check_variation(cols, size, gram)
    return gram


def integrated(b):
    """Integrate (S2) via all B^2 residues, without using the local response formulas."""
    divisors = [d for d in range(1, b + 1) if b % d == 0]
    unit_count = sum(gcd(n, b) == 1 for n in range(b))
    shells = np.zeros((b**2, len(divisors)), dtype=complex)
    for j, a in enumerate(divisors):
        # lambda=a^(-1) B n. Strip off the normalized real dilation sqrt(a).
        for n in range(a * b):
            if gcd(n, b) == 1:
                phase = [0, 1, 1j, -1j, -1][n % 5]
                shells[(b // a) * n, j] = phase / sqrt(unit_count * a)
    assert np.allclose(shells.conj().T @ shells, np.eye(len(divisors)))
    size = np.log(b / np.gcd(np.arange(b**2), b**2))
    fourier = fft(shells, axis=0, norm="ortho")
    kernel = shells.conj().T @ (size[:, None] * shells)
    kernel += fourier.conj().T @ (size[:, None] * fourier)
    answer = np.zeros((2, 2), dtype=complex)
    for r, s in product((1, 2), repeat=2):
        for i, a in enumerate(divisors):
            for j, c in enumerate(divisors):
                lo, hi = max(r / a, s / c), min(2 * r / a, 2 * s / c)
                integral = sqrt(r * s / (a * c)) * max(0, 1 / lo - 1 / hi)
                answer[r-1, s-1] += kernel[i, j] * integral / len(divisors)
    # Integrate the real kernels in (8)-(9) independently of the closed forms.
    def diag(x):
        return (log(2 / (2 - x)) + log(2 * (x + 1) / (x + 2)) / 2) / x**2

    def mixed(u):
        return -log((1 + 2*u) * (1 - u) / ((1 - 2*u) * (1 + u))) / sqrt(2)

    d = quad(diag, 1, 2, epsabs=1e-12, epsrel=1e-12)[0] - (np.euler_gamma + log(2*pi)) / 2
    z = quad(mixed, 0.25, 0.5, epsabs=1e-12, epsrel=1e-12)[0]
    return answer + np.array([[d, z], [z, d]])


def reference(exponents):
    """Only for scoring after measurement. Use general m_p for the small examples."""
    diagonal = (log(320 / (27 * pi)) - np.euler_gamma) / 2
    edge = -log(5**5 / 3**6) / (4 * sqrt(2)) - 1j * log(8 / 3) / (6 * sqrt(2))
    for p, m in exponents.items():
        if p == 5:
            continue
        diagonal += log(p) * (1 - p ** (-m - 1)) / (2 * (p - 1) * (m + 1))
        if p in (2, 3):
            missing = (1 + (1 - p**-m) / (p - 1)) / (m + 1)
            factor = 1j / 2 if p == 2 else -1j / 6
            edge += factor * missing * log(p) / sqrt(2)
    return np.array([[diagonal, edge], [edge.conjugate(), diagonal]])


def overlap(gram):
    return abs(gram[0, 1]) / sqrt(gram[0, 0].real * gram[1, 1].real)


def main():
    group_test()
    assert prime(9239) and 2 * (9239 + 1) == 18480
    for b, exponents in [(30, {2: 1, 3: 1, 5: 1}), (60, {2: 2, 3: 1, 5: 1}),
                         (90, {2: 1, 3: 2, 5: 1}), (150, {2: 1, 3: 1, 5: 2})]:
        assert np.max(abs(integrated(b) - reference(exponents))) < 1e-11
    print("PASS  (S2) with finite orders vs (10) to 1e-11 for B = 30, 60, 90, 150")
    print("Small congruent primes used as tests of the finite formulas only")
    print(" B       P      G11        G22      Re G12     Im G12       c       max error vs (10)")
    for b, p in [(30, 236701), (30, 921601), (60, 921601)]:
        gram = measure(p, b)
        rounded = measure(p, b, rounded=True)
        assert np.max(abs(rounded - gram)) <= 80 * log(p) / sqrt(p)
        comparison = reference({2: 1 if b == 30 else 2, 3: 1, 5: 1})
        error = np.max(abs(gram - comparison))
        assert np.min(np.linalg.eigvalsh(gram)) > 0
        print(f"{b:2} {p:7} {gram[0,0].real:10.6f} {gram[1,1].real:10.6f} "
              f"{gram[0,1].real:10.6f} {gram[0,1].imag:10.6f} {overlap(gram):10.6f} {error:11.6f}")
    print("PASS  coefficient sizes and added error in the rounded version")
    print("PASS  metric derivatives and normalized mixed response at two scalar offsets")
    print("Formal exponent pattern of the records, analytic values before error (6)")
    print("   k      c from (10)   absolute error from limit")
    limit = overlap(reference({}))
    for k in (28, 50, 94, 182, 358, 710, 1414):
        gram = reference({2: 4 * k, 3: k, 5: k, 7: k, 11: k, 9239: k})
        c = overlap(gram)
        assert abs(c - limit) < 4 / (k + 1)
        print(f"{k:4}   {c:.12f}   {abs(c - limit):.12f}")
    print(f"limit  {limit:.14f}")


if __name__ == "__main__":
    main()
