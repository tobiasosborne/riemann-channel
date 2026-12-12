"""Count pairwise neighbourhood intersections and test the second moment over all third points."""

import math

import numpy as np

for p in (17, 29, 37):
    n = (p - 1) // 2

    def chi(t, p=p, n=n):
        return 0 if t % p == 0 else (1 if pow(t % p, n, p) == 1 else -1)

    S = np.array(
        [[chi(x - u) for u in range(p)] for x in range(p)]
    )  # column u = sign pattern of vertex u
    A = (S == 1).astype(int)  # column u = indicator of the neighbourhood of u
    G = A.T @ A  # G[u,v] = size of (neighbourhood of u) intersect (neighbourhood of v)
    adj = sorted(
        {G[u, v] for u in range(p) for v in range(p) if u != v and chi(u - v) == 1}
    )
    non = sorted(
        {G[u, v] for u in range(p) for v in range(p) if u != v and chi(u - v) == -1}
    )
    print(
        f"p={p}: |N_u|={G[0, 0]}, overlap of two neighbourhoods: joined pair {adj}, unjoined pair {non};  min eigenvalue of overlap table {np.linalg.eigvalsh(G.astype(float)).min():.4f}"
    )
    # S/sqrt(p) is a rotation on vectors with zero sum
    P = np.eye(p) - np.ones((p, p)) / p
    R = S / math.sqrt(p)
    print(
        "   (S/sqrt p) preserves lengths on zero-sum vectors:",
        np.allclose(P @ R.T @ R @ P, P),
    )
    # three-fold sums as overlaps of a product pattern with a third pattern
    v = 1
    T = np.array([sum(S[x, 0] * S[x, v] * S[x, w] for x in range(p)) for w in range(p)])
    print(
        f"   three-fold sums T(0,{v},w): sum of squares over w = {int((T**2).sum())},  p(p-2)-1 = {p * (p - 2) - 1};  root-mean-square = {math.sqrt((T**2).mean()):.3f}, sqrt(p) = {math.sqrt(p):.3f}, max = {abs(T).max()}, 2 sqrt(p) = {2 * math.sqrt(p):.3f}"
    )
    assert np.array_equal(
        S.T @ S, p * np.eye(p, dtype=int) - np.ones((p, p), dtype=int)
    )
    assert int(T @ T) == p * (p - 2) - 1 and int(T[2:] @ T[2:]) == p * (p - 2) - 3
    D = np.diag(S[:, v])
    M = S.T @ D @ S / p
    print(
        f"   matrix S D S / p: largest entry {abs(M).max():.4f}  (2/sqrt p = {2 / math.sqrt(p):.4f}); eigenvalues rounded:",
        dict(zip(*np.unique(np.round(np.linalg.eigvalsh(M), 3), return_counts=True))),
    )
