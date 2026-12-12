"""Relate directed walks, the symplectic step and the old and new sectors of double covers."""

import collections
import itertools

import numpy as np
from sympy import Matrix, eye

np.set_printoptions(linewidth=200, suppress=True)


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


def mats(A, q):
    n = len(A)
    I = np.eye(n, dtype=object)
    Z = np.zeros((n, n), dtype=object)
    step = np.block([[Z, -I], [q * I, A]]).astype(object)
    Om = np.block([[Z, I], [-I, Z]]).astype(object)
    return n, I, Z, step, Om


def nbt_tables(A, E, M):
    # direct count of never-turn-back walks of length m between vertices, via directed edges
    n = len(A)
    D = [(a, b) for a, b in E] + [(b, a) for a, b in E]
    idx = {d: i for i, d in enumerate(D)}
    B = np.zeros((len(D), len(D)), dtype=object)
    for a, b in D:
        for c, d in D:
            if c == b and d != a:
                B[idx[(a, b)], idx[(c, d)]] = 1
    S = np.zeros((n, len(D)), dtype=object)
    T = np.zeros((len(D), n), dtype=object)
    for (a, b), i in idx.items():
        S[a, i] = 1
        T[i, b] = 1
    out = [np.eye(n, dtype=object)]
    Bp = np.eye(len(D), dtype=object)
    for m in range(1, M + 1):
        out.append(S.dot(Bp).dot(T))
        Bp = Bp.dot(B)
    return out, B


def run(name, A, E, q, M=10):
    print("=====", name)
    n, I, Z, step, Om = mats(A, q)
    Am, B = nbt_tables(A, E, M + 1)
    # ball tables P_m: P_0=I, P_1=A, P_{m+1}=A P_m - q P_{m-1}
    P = [I, A.copy()]
    for m in range(1, 2 * M + 3):
        P.append(A.dot(P[m]) - q * P[m - 1])

    def Pm(m):
        return P[m] if m >= 0 else Z

    ok1 = ok2 = ok3 = ok4 = ok5 = ok6 = True
    sp2 = np.eye(2 * n, dtype=object)
    for m in range(1, M + 1):
        sp2 = sp2.dot(step)
        blk = np.block([[-q * Pm(m - 2), -Pm(m - 1)], [q * Pm(m - 1), Pm(m)]])
        ok1 &= (sp2 == blk).all()
        # sphere = ball_m - ball_{m-2}, compared with direct walk count
        ok2 &= (Am[m] == Pm(m) - Pm(m - 2)).all()
        # ball = sum of spheres m, m-2, ...
        ok3 &= (Pm(m) == sum(Am[j] for j in range(m, -1, -2))).all()
        # overlap identity
        ok4 &= (Pm(m).dot(Pm(m)) - Pm(m + 1).dot(Pm(m - 1)) == q**m * I).all()
        # mod q: never-turn-back ball == ordinary power
        Apow = np.linalg.matrix_power(A, m)
        ok5 &= (((Pm(m) - Apow) % q) == 0).all()
        # product rule
        for k in range(1, m + 1):
            ok6 &= (
                Pm(m).dot(Pm(k)) == sum(q**j * Pm(m + k - 2 * j) for j in range(k + 1))
            ).all()
    assert all([ok1, ok2, ok3, ok4, ok5, ok6])
    print("step^m blocks = (-q ball_{m-2}, -ball_{m-1}; q ball_{m-1}, ball_m):", ok1)
    print(
        "sphere_m (direct walk count) = ball_m - ball_{m-2}:",
        ok2,
        "; ball = sum of spheres:",
        ok3,
    )
    print("overlap identity ball_m^2 - ball_{m+1} ball_{m-1} = q^m I:", ok4)
    print("product rule ball_m ball_k = sum q^j ball_{m+k-2j}:", ok6)
    print("ball_m == A^m mod q:", ok5)
    # mod q: image of step is Omega-null mod q
    assert np.array_equal(step.T @ Om @ step, q * Om)
    print(
        "Omega on image of step, all divisible by q:",
        ((step.T.dot(Om).dot(step)) % q == 0).all(),
    )
    # trace table
    Af = A.astype(float)
    lam, V = np.linalg.eigh(Af)
    triv = np.isclose(np.abs(lam), q + 1)
    r1 = len(E) - n
    print(
        " m | tr step^m | closed never-turn-back walks tr B^m | difference | (edges-vertices)(1+(-1)^m) | min entry of T_m | max|T_m|/(2 q^(m/2)) nontrivial | max|sphere_m|/(2 sqrt(deg-1)) nontrivial"
    )
    Bp = np.eye(len(B), dtype=object)
    sp2 = np.eye(2 * n, dtype=object)
    for m in range(1, M + 1):
        Bp = Bp.dot(B)
        sp2 = sp2.dot(step)
        T = Pm(m) - q * Pm(m - 2)
        # The symplectic adjoint equals q^m times the inverse, over the integers.
        adjoint = -Om @ sp2.T @ Om
        assert np.array_equal(sp2 + adjoint, np.kron(np.eye(2, dtype=object), T))
        assert np.trace(Bp) - np.trace(sp2) == r1 * (1 + (-1) ** m)
        ev = (V.T @ np.array(T, dtype=float) @ V).diagonal()[~triv]
        sv = (V.T @ np.array(Am[m], dtype=float) @ V).diagonal()[~triv]
        deg = (q + 1) * q ** (m - 1)
        print(
            f"{m:2d} | {np.trace(sp2)} | {np.trace(Bp)} | {np.trace(Bp) - np.trace(sp2)} | {r1 * (1 + (-1) ** m)} | {T.min()} | {np.abs(ev).max() / (2 * q ** (m / 2)):.4f} | {np.abs(sv).max() / (2 * np.sqrt(deg - 1)):.4f}"
        )
    return n, step, Om


A, E = petersen()
run("Petersen", A, E, 2)
A2, E2 = prism()
run("prism 40", A2, E2, 2)

# ---- reduction: signings of Petersen (2-sheeted covers)
print("===== signings of Petersen")
q = 2
n = 10
Af = A.astype(float)
# spanning tree to fix switching: BFS

adj = collections.defaultdict(list)
for a, b in E:
    adj[a].append(b)
    adj[b].append(a)
seen = {0}
tree = set()
dq = [0]
while dq:
    u = dq.pop(0)
    for v in adj[u]:
        if v not in seen:
            seen.add(v)
            tree.add((min(u, v), max(u, v)))
            dq.append(v)
free = [e for e in E if (min(e), max(e)) not in tree]
print(
    "free edges (classes of signings up to relabelling the two sheets):", 2 ** len(free)
)
good = 0
res = []
for bits in itertools.product([1, -1], repeat=len(free)):
    S = np.zeros((n, n))
    for a, b in E:
        S[a, b] = S[b, a] = 1
    for (a, b), s in zip(free, bits):
        S[a, b] = S[b, a] = s
    ev = np.linalg.eigvalsh(S)
    mx = np.abs(ev).max()
    # Exact check: strict positivity of 4q I - S^2 is equivalent to all
    # signed eigenvalues lying strictly inside the band. The two exceptions
    # have a trivial eigenvalue +3 or -3, detected by the determinant.
    signed = Matrix(S.astype(int).tolist())
    inside = (4 * q * eye(n) - signed**2).is_positive_definite
    assert inside is not None and inside == bool(mx < 2 * np.sqrt(q))
    if not inside:
        assert (signed - 3 * eye(n)).det() == 0 or (signed + 3 * eye(n)).det() == 0
    res.append((mx, bits, S))
    good += int(inside)
assert (good, len(res)) == (62, 64)
print("classes strictly inside the band (|eig|<2sqrt2):", good, "of", len(res))
res.sort(key=lambda t: t[0])
for label, (mx, bits, S) in (
    ("best", res[0]),
    ("worst non-trivial", [r for r in res if r[0] < 3 - 1e-9][-1]),
):
    # build the cover on 20 vertices and check the splitting
    L = np.zeros((2 * n, 2 * n))
    for a, b in E:
        s = S[a, b]
        if s > 0:
            pairs = [(a, b), (a + n, b + n)]
        else:
            pairs = [(a, b + n), (a + n, b)]
        for x, y in pairs:
            L[x, y] = L[y, x] = 1
    Z = np.zeros((2 * n, 2 * n))
    I = np.eye(2 * n)
    stepL = np.block([[Z, -I], [q * I, L]])
    OmL = np.block([[Z, I], [-I, Z]])
    # change of basis: sum and difference over the two sheets
    U = np.block([[np.eye(n), np.eye(n)], [np.eye(n), -np.eye(n)]]) / np.sqrt(2)
    W = np.kron(np.eye(2), U)
    st = W.T @ stepL @ W
    om = W.T @ OmL @ W
    Zn = np.zeros((n, n))
    In = np.eye(n)
    old = np.block([[Zn, -In], [q * In, Af]])
    new = np.block([[Zn, -In], [q * In, S]])
    # reorder coordinates: (x_old,x_new,p_old,p_new) -> (x_old,p_old,x_new,p_new)
    perm = (
        list(range(n))
        + list(range(2 * n, 3 * n))
        + list(range(n, 2 * n))
        + list(range(3 * n, 4 * n))
    )
    st2 = st[np.ix_(perm, perm)]
    om2 = om[np.ix_(perm, perm)]
    blockdiag = np.block(
        [[old, np.zeros((2 * n, 2 * n))], [np.zeros((2 * n, 2 * n)), new]]
    )
    Om1 = np.block([[Zn, In], [-In, Zn]])
    assert np.allclose(st2, blockdiag) and np.allclose(om2, np.kron(np.eye(2), Om1))
    print(label, ": signed eigenvalues", np.round(np.linalg.eigvalsh(S), 3))
    print(
        "   cover step = old step (+) signed step:",
        np.allclose(st2, blockdiag),
        "; symplectic form splits the same way:",
        np.allclose(
            om2,
            np.block(
                [[Om1, np.zeros((2 * n, 2 * n))], [np.zeros((2 * n, 2 * n)), Om1]]
            ),
        ),
    )
    print("   signed step scales form by q:", np.allclose(new.T @ Om1 @ new, q * Om1))
    mu = np.abs(np.linalg.eigvals(new)) / np.sqrt(q)
    print(
        f"   stretch per step in new sector: max {mu.max():.4f}",
        "; modes stretched:",
        int((mu > 1 + 1e-9).sum()),
    )
    for m in (1, 2, 3, 4, 5, 6):
        t_cover = np.trace(np.linalg.matrix_power(stepL, m))
        t_old = np.trace(np.linalg.matrix_power(old, m))
        t_new = np.trace(np.linalg.matrix_power(new, m))
        assert t_cover == t_old + t_new
        print(
            f"   m={m}: trace on cover {t_cover:.0f} = old {t_old:.0f} + new {t_new:.0f}"
        )
