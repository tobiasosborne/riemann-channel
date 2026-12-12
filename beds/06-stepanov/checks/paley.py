"""Compare spectral and polynomial bounds. Count signed closed walks independently on directed edges."""

import itertools
import math

import numpy as np
from sympy import Matrix


def chi(t, p):
    t %= p
    if t == 0:
        return 0
    return 1 if pow(t, (p - 1) // 2, p) == 1 else -1


def clique_number(p):
    sq = [t for t in range(1, p) if chi(t, p) == 1]
    best = [[0]]

    def ext(cl, cands):
        if len(cl) > len(best[0]):
            best[0] = cl[:]
        for i, v in enumerate(cands):
            if len(cl) + len(cands) - i <= len(best[0]):
                return
            ext(cl + [v], [w for w in cands[i + 1 :] if chi(w - v, p) == 1])

    ext([0], sq)
    return best[0]


def rank_mod(M, p):
    M = [r[:] for r in M]
    rk = 0
    rows = len(M)
    cols = len(M[0])
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if M[r][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], -1, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for r in range(rows):
            if r != rk and M[r][c] % p:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


# polynomials mod p: list of coefficients, index = power
def padd(a, b, p):
    L = max(len(a), len(b))
    a = a + [0] * (L - len(a))
    b = b + [0] * (L - len(b))
    return [(x + y) % p for x, y in zip(a, b)]


def pmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return r


def ppow(a, e, p):
    r = [1]
    for _ in range(e):
        r = pmul(r, a, p)
    return r


def deg(a):
    d = len(a) - 1
    while d >= 0 and a[d] == 0:
        d -= 1
    return d


def mult_root(a, r, p):
    a = a[: deg(a) + 1]
    k = 0
    while True:
        # synthetic division by (x-r)
        q = [0] * (len(a) - 1)
        carry = 0
        for i in range(len(a) - 1, -1, -1):
            carry = (a[i] + carry * r) % p
            if i > 0:
                q[i - 1] = carry
        if carry != 0:
            return k
        k += 1
        a = q
        if len(a) == 1:
            return k


print("== table: clique number of the Paley graph, two upper bounds ==")
print(
    " p   n=(p-1)/2  true  eigenvalue bound floor(sqrt p)  Stepanov bound max m with m(m-1)<=n"
)
for p in [13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]:
    n = (p - 1) // 2
    w = len(clique_number(p))
    m = 1
    while (m + 1) * m <= n:
        m += 1
    assert w <= m and w <= math.isqrt(p)
    print(f"{p:4d} {n:6d} {w:8d} {math.isqrt(p):12d} {m:26d}")

p = 17
n = 8
S = [[chi(x - y, p) for y in range(p)] for x in range(p)]
Sn = np.array(S)
print(
    "\n== p=17: the sign matrix S[x][y] = +1 if x-y is a nonzero square, -1 if not, 0 on the diagonal =="
)
print(
    "S@S == p*I - J :",
    np.array_equal(Sn @ Sn, p * np.eye(p, dtype=int) - np.ones((p, p), dtype=int)),
)
ev = np.round(np.linalg.eigvalsh(Sn.astype(float)), 6)
vals, counts = np.unique(ev, return_counts=True)
print(
    "eigenvalues of S over the reals:",
    dict(zip(vals.tolist(), counts.tolist())),
    f" sqrt(17)={math.sqrt(17):.6f}",
)
print(
    "rank of S over the rationals:",
    Matrix(S).rank(),
    "  rank of S mod 17:",
    rank_mod(S, p),
)
P = [[pow((x - y) % p, n, p) for y in range(p)] for x in range(p)]
print(
    "S mod p equals the table of (x-y)^n mod p:",
    all((S[x][y] - P[x][y]) % p == 0 for x in range(p) for y in range(p)),
)

K = clique_number(p)
m = len(K)
print("\na largest clique K =", K)
# unknowns c_b: G(x)=sum c_b (x-b)^(m-1) == 1
V = [
    [pow(b, t, p) for b in K] for t in range(m)
]  # equations sum c_b b^t = 0 (t<m-1), = (-1)^(m-1) (t=m-1)
rhs = [0] * (m - 1) + [pow(-1, m - 1, p) % p]
# solve by brute force (m=3)
sol = None
for c in itertools.product(range(p), repeat=m):
    if all(sum(ci * V[t][i] for i, ci in enumerate(c)) % p == rhs[t] for t in range(m)):
        sol = c
        break
print("coefficients c_b =", sol)
D = n + m - 1
F = [(-1) % p]
G = [0]
for b, c in zip(K, sol):
    F = padd(F, [c * x % p for x in ppow([(-b) % p, 1], D, p)], p)
    G = padd(G, [c * x % p for x in ppow([(-b) % p, 1], m - 1, p)], p)
assert Matrix(S).rank() == 16 and rank_mod(S, p) == 9
assert sol == (9, 16, 9) and G[: deg(G) + 1] == [1] and deg(F) == 8
assert all(mult_root(F, b, p) >= m - 1 for b in K)
print("small polynomial G =", G[: deg(G) + 1], "(should be the constant 1)")
print(
    f"big polynomial F = sum c_b (x-b)^{D} - 1; written out it has degree",
    deg(F),
    "; coefficients",
    F[: deg(F) + 1],
)
tot = 0
for a in range(p):
    k = (
        mult_root(F, a, p)
        if sum(c * pow(a, i, p) for i, c in enumerate(F)) % p == 0
        else 0
    )
    if k:
        print(f"  F vanishes at x={a} to order {k}" + ("   (in K)" if a in K else ""))
        tot += k
assert tot == deg(F)
print("total zeros with multiplicity:", tot, " <= degree", deg(F))

print("\n== three-fold sums  T(u,v,w) = sum_x chi((x-u)(x-v)(x-w)), u,v,w distinct ==")
for p in [13, 17, 29, 37, 41]:
    mx = max(
        abs(sum(chi((x) * (x - v) * (x - w), p) for x in range(p)))
        for v in range(1, p)
        for w in range(v + 1, p)
    )
    print(f" p={p}: max |T| = {mx},  2*sqrt(p) = {2 * math.sqrt(p):.3f}")

print(
    "\n== signed closed walks that never turn straight back, complete graph on p=13 points =="
)
p = 13
q = p - 2
edges = [(x, y) for x in range(p) for y in range(p) if x != y]
idx = {e: i for i, e in enumerate(edges)}
B = np.zeros((len(edges), len(edges)))
Bs = np.zeros_like(B)
for x, y in edges:
    for z in range(p):
        if z != y and z != x:
            B[idx[(x, y)], idx[(y, z)]] = 1
            Bs[idx[(x, y)], idx[(y, z)]] = chi(z - y, p)
Sn = np.array([[chi(x - y, p) for y in range(p)] for x in range(p)], dtype=float)
lam = np.linalg.eigvalsh(Sn)
Bm = np.eye(len(edges))
Bsm = np.eye(len(edges))
for mm in range(1, 11):
    Bm = Bm @ B
    Bsm = Bsm @ Bs
    tot = round(np.trace(Bm))
    sgn = round(np.trace(Bsm))
    pred = sum(
        ((l + np.sqrt(complex(l * l - 4 * q))) / 2) ** mm
        + ((l - np.sqrt(complex(l * l - 4 * q))) / 2) ** mm
        for l in lam
    ).real + (len(edges) // 2 - p) * (1 + (-1) ** mm)
    assert abs(pred - sgn) < 1e-4
    print(
        f" length {mm:2d}: all walks {tot:14d}   (plus)-(minus) {sgn:10d}   formula from eigenvalues of S {pred:12.1f}   p*q^(m/2) = {p * q ** (mm / 2):10.1f}"
    )
