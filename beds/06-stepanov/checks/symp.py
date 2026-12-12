"""Test the phase-space step, invariant metric and fixed points on the torus."""

import itertools
import math

import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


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
for name, A in (("Petersen", petersen()), ("prism on 40 points", prism(20))):
    n = len(A)
    I = np.eye(n, dtype=int)
    Z = np.zeros((n, n), dtype=int)
    step = np.block(
        [[Z, -I], [q * I, A]]
    )  # acts on pairs (x,p): one position and one momentum per vertex
    Om = np.block([[Z, I], [-I, Z]])
    print(f"== {name}: {n} vertices, phase space of dimension {2 * n}")
    assert np.array_equal(step.T @ Om @ step, q * Om)
    print(
        "  step^T Om step == q Om (integer matrix, scales the symplectic form by q):",
        np.array_equal(step.T @ Om @ step, q * Om),
    )
    shear = np.block([[I, Z], [-A, I]])
    four = np.block([[Z, -I], [I, Z]])
    scale = np.block([[q * I, Z], [Z, I]])
    assert np.array_equal(shear @ four @ scale, step)
    print(
        "  step == (edge shear p -> p - A x) . (Fourier (x,p)->(-p,x)) . (scale x by q):",
        np.array_equal(shear @ four @ scale, step),
    )
    print(
        "  shear and Fourier preserve Om exactly:",
        np.array_equal(shear.T @ Om @ shear, Om),
        np.array_equal(four.T @ Om @ four, Om),
    )
    sig = np.block(
        [[q * I, A / 2], [A / 2, I]]
    )  # invariant quadratic form after normalising the step
    assert np.allclose(step.T @ sig @ step, q * sig)
    print("  step^T sigma step == q sigma:", np.allclose(step.T @ sig @ step, q * sig))
    w, V = np.linalg.eigh(A.astype(float))
    keep = np.abs(np.abs(w) - (q + 1)) > 1e-8
    P = V[:, keep] @ V[:, keep].T
    PP = np.block([[P, 0 * P], [0 * P, P]])
    # Restrict first. A zero at the band edge must not be discarded.
    Vk = V[:, keep]
    basis = np.kron(np.eye(2), Vk)
    ev = np.linalg.eigvalsh(basis.T @ sig @ basis)
    print(
        f"  sigma on nontrivial modes: smallest eigenvalue {ev.min():.4f}  -> {'positive definite' if ev.min() > 0 else 'indefinite'}"
    )
    # symp2.py correction: the bipartite prism also has the trivial eigenvalue -3.
    radii = np.array(
        [max(abs(np.roots([1, -lam, q]))) / math.sqrt(q) for lam in w[keep]]
    )
    large = int(np.count_nonzero(radii > 1 + 1e-9))
    assert large == (0 if name == "Petersen" else 4)
    print(
        f"  nontrivial modes above the band in absolute value: {large}, largest normalised radius {radii.max():.6f} ({20 * math.log10(radii.max()):.2f} dB)"
    )
    if ev.min() > 0:
        # complex structure commuting with the step on the non-uniform modes
        lam = w[keep]
        Dm = Vk @ np.diag(1 / np.sqrt(q - lam**2 / 4)) @ Vk.T
        Jc = (
            np.linalg.inv(Om.astype(float))
            @ sig
            @ np.block([[Dm, 0 * Dm], [0 * Dm, Dm]])
        )
        assert np.allclose(Jc @ Jc, -PP) and np.allclose(Jc @ step @ PP, step @ Jc @ PP)
        print(
            "  complex structure J = Om^-1 sigma / sqrt(q - A^2/4):  J^2 = -1 on non-uniform modes:",
            np.allclose(Jc @ Jc, -PP),
            "; J commutes with step:",
            np.allclose(Jc @ step @ PP, step @ Jc @ PP),
        )
        th = np.arccos(lam / (2 * math.sqrt(q)))
        print(
            "  rotation angles theta (step = sqrt(q) x rotation by theta):",
            dict(zip(*np.unique(np.round(th, 4), return_counts=True))),
        )

print("\n== syndromes fixed by the step, Petersen")
A = petersen()
n = 10
L = (q + 1) * np.eye(n, dtype=int) - A
kappa = sp.Matrix(L[1:, 1:]).det()
print(
    "  number of spanning trees (determinant of Laplacian with one vertex removed):",
    kappa,
)

snf = smith_normal_form(sp.Matrix(L[1:, 1:]), domain=sp.ZZ)
assert kappa == 2000 and [abs(snf[i, i]) for i in range(9)] == [1] * 5 + [2, 10, 10, 10]
print(
    "  group structure (Smith normal form diagonal):",
    [abs(snf[i, i]) for i in range(9)],
)
# explicit fixed syndromes: solve L x = e_j - e_0
Lr = sp.Matrix(L[1:, 1:])
ok = True
orders = set()
step = np.block(
    [
        [np.zeros((n, n), dtype=int), -np.eye(n, dtype=int)],
        [q * np.eye(n, dtype=int), A],
    ]
)
for j in range(1, n):
    e = sp.zeros(9, 1)
    e[j - 1] = 1
    xr = Lr.solve(e)
    x = [sp.Integer(0)] + list(xr)
    v = sp.Matrix(x + [-t for t in x])
    d = sp.Matrix(step) * v - v
    ok &= all(sp.Rational(t).q == 1 for t in d)
    orders.add(sp.ilcm(*[sp.Rational(t).q for t in x]))
assert ok
print(
    "  for x solving (Laplacian) x = e_j - e_0, the point (x,-x) of the torus is fixed by the step:",
    ok,
    "; orders of these points:",
    sorted(orders),
)
print(
    "  fixed by the m-th power on the zero-sum subtorus  = prod over eigenvalues of (1 + q^m - R_m):"
)
for m in range(1, 7):
    tot = 1
    for lam, mult in ((1, 5), (-2, 4)):
        R = [2, lam]
        for _ in range(m):
            R.append(lam * R[-1] - q * R[-2])
        tot *= (1 + q**m - R[m]) ** mult
    assert m != 1 or tot == 10 * kappa
    lo = (q ** (m / 2) - 1) ** 18
    hi = (q ** (m / 2) + 1) ** 18
    print(
        f"    m={m}: {tot}   (Ramanujan window: {lo:.3e} .. {hi:.3e})"
        + ("   = 10 x spanning trees" if m == 1 else "")
    )
