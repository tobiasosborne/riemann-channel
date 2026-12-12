"""Compare Petersen powers to the tree benchmark. A value over the line is expected for ordinary walks."""

import itertools
import math

import numpy as np

V = list(itertools.combinations(range(5), 2))
A = np.zeros((10, 10))
for i, a in enumerate(V):
    for j, b in enumerate(V):
        if not set(a) & set(b):
            A[i, j] = 1
q = 2
L = [np.eye(10), A, A @ A - 3 * np.eye(10)]
for m in range(3, 13):
    L.append(A @ L[-1] - q * L[-2])


def second(X):
    w = np.sort(np.abs(np.linalg.eigvalsh(X)))[::-1]
    return w[0], w[1]


print(
    " m | ordinary power: degree, 2nd eigenvalue, benchmark 2*sqrt(deg-1) | never-turn-back power: degree, 2nd eigenvalue, benchmark"
)
for m in (1, 2, 4, 6, 8, 10, 12):
    d1, s1 = second(np.linalg.matrix_power(A, m))
    d2, s2 = second(L[m])
    assert (s1 > 2 * math.sqrt(d1 - 1) + 1e-9) == (m >= 6)
    assert s2 <= 2 * math.sqrt(d2 - 1) + 1e-9
    print(
        f"{m:2d} | {d1:9.0f} {s1:8.1f} {2 * math.sqrt(d1 - 1):8.1f} {'ok' if s1 <= 2 * math.sqrt(d1 - 1) + 1e-9 else 'over':5s} | {d2:6.0f} {s2:7.1f} {2 * math.sqrt(d2 - 1):7.1f} {'ok' if s2 <= 2 * math.sqrt(d2 - 1) + 1e-9 else 'over'}"
    )
