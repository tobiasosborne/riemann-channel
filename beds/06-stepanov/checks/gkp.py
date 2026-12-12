"""Integer displacement labels. These tests do not determine stabiliser phases."""

from collections import Counter

import numpy as np
from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form


def petersen():
    n = 10
    A = np.zeros((n, n), dtype=object)
    E = (
        [(i, (i + 1) % 5) for i in range(5)]
        + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
        + [(i, i + 5) for i in range(5)]
    )
    for a, b in E:
        A[a, b] = A[b, a] = 1
    return A, E


def prism(k=20):
    n = 2 * k
    A = np.zeros((n, n), dtype=object)
    E = []
    for i in range(k):
        E += [(i, (i + 1) % k), (k + i, k + (i + 1) % k), (i, k + i)]
    for a, b in E:
        A[a, b] = A[b, a] = 1
    return A, E


def build(A, q):
    n = len(A)
    I = np.eye(n, dtype=object)
    Z = np.zeros((n, n), dtype=object)
    return (
        n,
        np.block([[Z, -I], [q * I, A]]).astype(object),
        np.block([[Z, I], [-I, Z]]).astype(object),
    )


def snf(M):
    S = smith_normal_form(Matrix(M.tolist()), domain=ZZ)
    return Counter(abs(int(S[i, i])) for i in range(S.shape[0]))


rng = np.random.default_rng(0)
for name, (A, E), q in (("Petersen", petersen(), 2), ("prism40", prism(), 2)):
    n, step, Om = build(A, q)
    print("=====", name)
    # 1. one step: image lattice = {(a,b): b = -A a mod q}
    ok = True
    for _ in range(200):
        z = rng.integers(-5, 6, size=2 * n).astype(object)
        w = step.dot(z)
        a, b = w[:n], w[n:]
        ok &= (((b + A.dot(a)) % q) == 0).all()
    # converse: any (a,b) with b=-Aa mod q is in the image: solve
    for _ in range(200):
        a = rng.integers(-5, 6, size=n).astype(object)
        t = rng.integers(-5, 6, size=n).astype(object)
        b = -A.dot(a) + q * t
        p = -a
        x = (b - A.dot(p)) // q
        ok &= (step.dot(np.concatenate([x, p])) == np.concatenate([a, b])).all()
    assert ok
    print(
        "image of one step = {(a,b): b = -A a mod q} (graph-state stabilisers, dimension q):",
        ok,
    )
    # 2. action mod q on those stabilisers: label b -> A b
    ok = True
    for _ in range(100):
        b = rng.integers(0, q, size=n).astype(object)
        K = np.concatenate([-b, A.dot(b)])
        Ab = A.dot(b)
        ok &= (((step.dot(K) - np.concatenate([-Ab, A.dot(Ab)])) % q) == 0).all()
    assert ok
    print("mod q the step sends stabiliser with label b to the one with label A b:", ok)
    # For q=2 the odd elementary divisors count the rank over the residue field.
    rank = sum(count for d, count in snf(A).items() if d % q)
    assert rank == (6 if n == 10 else 40)
    print("rank of A mod q:", rank)
    # 3. m steps: q^m Z^2n inside image; elementary divisors of step^m
    sp = np.eye(2 * n, dtype=object)
    for m in range(1, 5):
        sp = sp.dot(step)
        adj = (-Om).dot(sp.T).dot(Om)  # q^m step^-m
        inside = (sp.dot(adj) == q**m * np.eye(2 * n, dtype=object)).all()
        comm = (sp.T.dot(Om).dot(sp) == q**m * Om).all()
        assert inside and comm
        if m == 2 and n == 10:
            assert snf(sp) == {1: 6, 2: 8, 4: 6}
        print(
            f" m={m}: q^m*grid inside image: {inside}; evolved stabilisers commute (form = q^m * integer): {comm}; elementary divisors of step^m: {dict(sorted(snf(sp).items()))}"
            if n <= 10
            else f" m={m}: q^m*grid inside image: {inside}; commute: {comm}"
        )
# 4. cover: grid lattice of the cover in sum/difference modes = Bell pairs
print("===== two-sheeted cover, one vertex, one quadrature")
pts = set()
for x1 in range(-4, 5):
    for x2 in range(-4, 5):
        pts.add((x1 + x2, x1 - x2))  # (sum,diff) in units of 1/sqrt2
print(
    "points (s,d)/sqrt2 with s,d integers: all have s = d mod 2:",
    all((s - d) % 2 == 0 for s, d in pts),
    "; every such pair occurs:",
    all(
        ((s, d) in pts) for s in range(-3, 4) for d in range(-3, 4) if (s - d) % 2 == 0
    ),
)
print(
    "so lattice = (sqrt2 Z)^2 + multiples of (1,1)/sqrt2: code lattice of two dimension-2 GKP modes plus the joint shift X(x)X; same for momentum gives Z(x)Z"
)
