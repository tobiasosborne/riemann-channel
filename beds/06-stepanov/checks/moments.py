"""Even moments over distinct third points. Only the second moment is asserted algebraically."""

import math

import numpy as np

for p in (101, 1009, 10007):
    n = (p - 1) // 2
    leg = np.zeros(p, dtype=np.int64)
    leg[1:] = -1
    leg[(np.arange(1, p, dtype=np.int64) ** 2) % p] = 1
    x = np.arange(p, dtype=np.int64)
    base = leg[x] * leg[(x - 1) % p]
    T = np.array(
        [int((base * leg[(x - w) % p]).sum()) for w in range(2, p)], dtype=object
    )  # family over the new point w
    assert sum(t * t for t in T) == p * (p - 2) - 3
    out = []
    for k in (1, 2, 3, 4, 6, 10):
        mom = sum(int(t) ** (2 * k) for t in T)
        out.append((k, mom / p ** (k + 1), (mom ** (1 / (2 * k))) / math.sqrt(p)))
    print(
        f"p={p}: largest |T| / sqrt(p) = {max(abs(int(t)) for t in T) / math.sqrt(p):.4f}"
    )
    print("    k : (sum over w of T^(2k)) / p^(k+1) ; (that sum)^(1/2k) / sqrt(p)")
    for k, a, b in out:
        print(f"   {k:2d} : {a:10.4f}   {b:8.4f}")
print("Catalan numbers 1,2,5,14,132,16796 for k=1,2,3,4,6,10")
