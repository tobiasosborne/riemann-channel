"""Match the cubic sign sums to the companion step built from the monic coefficients."""

from sympy import Matrix

p = 17


def chi(t):
    return 0 if t % p == 0 else (1 if pow(t % p, 8, p) == 1 else -1)


def f(g, r):
    return sum(c * pow(r, i, p) for i, c in enumerate(g)) % p


c1 = sum(chi(f((a, 1), 0) * f((a, 1), 1) * f((a, 1), 3)) for a in range(p))
c2 = sum(
    chi(f((a, b, 1), 0) * f((a, b, 1), 1) * f((a, b, 1), 3))
    for a in range(p)
    for b in range(p)
)
c3 = sum(
    chi(f((a, b, d, 1), 0) * f((a, b, d, 1), 1) * f((a, b, d, 1), 3))
    for a in range(p)
    for b in range(p)
    for d in range(p)
)
print(
    "\np=17, the all-squares sector: size-p sum =",
    c1,
    "(three-fold sum from before: 6), size-p^2 sum =",
    c2,
    ", size-p^3 sum =",
    c3,
)


assert (c1, c2, c3) == (6, 17, 0)
M = Matrix([[0, -1], [c2, -c1]])
H = Matrix([[c2, -c1 // 2], [-c1 // 2, 1]])
assert H.det() == 8 and M.T * H * M == p * H
totals = [-(M**m).trace() for m in (1, 2, 3)]
assert totals == [6, -2, -90]  # independent direct point counts in transfer.py
print("Negative traces of powers 1, 2, 3:", totals)
print("M^T H M = 17 H with H =", H.tolist(), "and det H =", H.det())
