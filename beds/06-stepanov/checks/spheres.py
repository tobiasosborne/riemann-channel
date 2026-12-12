"""Test exact sphere products and compare nontrivial modes of Petersen and a prism."""

import itertools
import math

import numpy as np


def nb(A, q, M):
    n = len(A)
    L = [np.eye(n, dtype=int), A.copy(), A @ A - (q + 1) * np.eye(n, dtype=int)]
    for m in range(3, M + 1):
        L.append(A @ L[-1] - q * L[-2])
    return L


def nontrivial_norm(X, A, q):
    w, V = np.linalg.eigh(A)
    keep = np.abs(np.abs(w) - (q + 1)) > 1e-8
    return np.abs(np.diag(V.T @ X @ V))[keep].max()


def petersen():
    V = list(itertools.combinations(range(5), 2))
    A = np.zeros((10, 10), dtype=int)
    for i, a in enumerate(V):
        for j, b in enumerate(V):
            if not set(a) & set(b):
                A[i, j] = 1
    return A


def prism(n):
    A = np.zeros((2 * n, 2 * n), dtype=int)
    for i in range(n):
        for s in (0, n):
            A[s + i, s + (i + 1) % n] = A[s + (i + 1) % n, s + i] = 1
        A[i, n + i] = A[n + i, i] = 1
    return A


q = 2
M = 12
P = petersen()
R = prism(20)
LP = nb(P, q, 2 * M)
LR = nb(R, q, 2 * M)
print(
    "== overlap rule: (m-step table)^2 = (q+1)q^(m-1) I + sum_j (q-1)q^(m-j-1) (2j-step table) + (2m-step table)"
)
for name, L in (("Petersen", LP), ("prism on 40 points", LR)):
    ok = all(
        np.array_equal(
            L[m] @ L[m],
            (q + 1) * q ** (m - 1) * np.eye(len(L[0]), dtype=int)
            + sum((q - 1) * q ** (m - j - 1) * L[2 * j] for j in range(1, m))
            + L[2 * m],
        )
        for m in range(1, M + 1)
    )
    assert ok
    print("  ", name, ":", ok)
print(
    f"\nlargest nontrivial eigenvalue: Petersen {max(abs(x) for x in np.linalg.eigvalsh(P) if abs(abs(x) - 3) > 1e-8):.4f}, prism(20) {max(abs(x) for x in np.linalg.eigvalsh(R) if abs(abs(x) - 3) > 1e-8):.4f}, band edge 2*sqrt(q) = {2 * math.sqrt(q):.4f}"
)
print(
    "\n m   sphere size   sqrt(size)   Petersen: norm/q^(m/2)   prism(20): norm/q^(m/2)    m+1"
)
for m in range(1, M + 1):
    print(
        f"{m:2d} {(q + 1) * q ** (m - 1):10d} {math.sqrt((q + 1) * q ** (m - 1)):11.2f} {nontrivial_norm(LP[m], P, q) / q ** (m / 2):18.3f} {nontrivial_norm(LR[m], R, q) / q ** (m / 2):22.3f} {m + 1:10d}"
    )

print(
    "\n== one eigenvector at a time: the wave  x_m = (eigenvalue of m-step table)/q^(m/2)"
)
for lam, name in (
    (1.0, "Petersen, eigenvalue 1"),
    (-2.0, "Petersen, eigenvalue -2"),
    (2 * math.cos(math.pi / 10) + 1, "prism(20), eigenvalue 2.902"),
):
    x = [1, lam, lam * lam - (q + 1)]
    for m in range(3, 11):
        x.append(lam * x[-1] - q * x[-2])
    print("  ", name, ":", [round(x[m] / q ** (m / 2), 2) for m in range(11)])
    Hm = np.array([[q, lam / 2], [lam / 2, 1]])
    Bm = np.array([[0, -1], [q, lam]])
    assert np.allclose(Bm.T @ Hm @ Bm, q * Hm)
    print(
        "      2x2 step matrix: (step)^T H (step) = q H:",
        np.allclose(Bm.T @ Hm @ Bm, q * Hm),
        "; eigenvalues of H:",
        np.round(np.linalg.eigvalsh(Hm), 3),
        "; |eigenvalues of step| =",
        np.round(np.abs(np.linalg.eigvals(Bm)), 3),
        f"sqrt(q)={math.sqrt(q):.3f}",
    )

print(
    "\n== signed version: complete graph on 13 points with the square/non-square signs"
)
p = 13
qq = p - 2


def chi(t):
    return 0 if t % p == 0 else (1 if pow(t % p, (p - 1) // 2, p) == 1 else -1)


S = np.array([[chi(x - y) for y in range(p)] for x in range(p)], dtype=float)
LS = [np.eye(p), S, S @ S - (qq + 1) * np.eye(p)]
for m in range(3, 9):
    LS.append(S @ LS[-1] - qq * LS[-2])
print(
    " m   number of walks from a point   largest |eigenvalue| of signed m-step table   that / q^(m/2)"
)
for m in range(1, 9):
    print(
        f"{m:2d} {(qq + 1) * qq ** (m - 1):22d} {np.abs(np.linalg.eigvalsh(LS[m])).max():30.1f} {np.abs(np.linalg.eigvalsh(LS[m])).max() / qq ** (m / 2):22.3f}"
    )
