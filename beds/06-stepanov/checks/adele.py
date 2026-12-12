"""Quadratic field and lattice checks. The final zero scan is numerical and truncated."""

import math

import mpmath as mp
from sympy import ZZ, Matrix, primerange, simplify
from sympy import sqrt as ssqrt
from sympy.matrices.normalforms import smith_normal_form

mp.mp.dps = 25
P = 17
squares = {(x * x) % P for x in range(1, P)}


def chi(n):
    return 0 if n % P == 0 else (1 if n % P in squares else -1)


print("== 1. one mode of a graph = multiplication in a quadratic field")
for lam, q, name in (
    (1, 2, "Petersen lam=1"),
    (-2, 2, "Petersen lam=-2"),
    (3, 2, "Petersen trivial"),
):
    disc = lam * lam - 4 * q
    if disc < 0:
        th = math.atan2(math.sqrt(-disc), lam)
        print(
            f"  {name}: x^2-({lam})x+{q}, discriminant {disc}: rotation, angle {th:.4f}"
        )
    else:
        a = (lam + math.sqrt(disc)) / 2
        print(
            f"  {name}: discriminant {disc}: real roots {a:.3f}, {q / a:.3f}: squeeze"
        )

print("== 2. lattice of integers of Q(sqrt17), basis 1, w=(1+sqrt17)/2")
s = ssqrt(P)
w, wc = (1 + s) / 2, (1 - s) / 2
emb = [(1, 1), (w, wc)]
tr = [[simplify(a[0] * b[0] + a[1] * b[1]) for b in emb] for a in emb]
print(
    "  trace form on the basis:",
    tr,
    "det",
    Matrix(tr).det(),
    "Smith",
    [smith_normal_form(Matrix(tr), domain=ZZ)[i, i] for i in range(2)],
)
alt = [[simplify((a[0] * b[1] - a[1] * b[0]) / s) for b in emb] for a in emb]
print(
    "  alternating form (x y' - x' y)/sqrt17 on the basis:",
    alt,
    "-> determinant",
    Matrix(alt).det(),
)


def mulmat(a, b):  # multiplication by a+b*w on basis (1,w); w^2 = w+4
    return Matrix([[a, 4 * b], [b, a + b]])


J = Matrix(alt)
assert Matrix(tr).det() == 17 and J.det() == 1
for (a, b), label in (
    ((3, 2), "unit 4+sqrt17 = 3+2w"),
    ((2, 1), "(5+sqrt17)/2 = 2+w"),
    ((1, 1), "(3+sqrt17)/2 = 1+w"),
):
    M = mulmat(a, b)
    mult = M.T * J * M
    ev = [complex(e) for e in M.eigenvals()]
    big = max(abs(e) for e in ev)
    n = M.det()
    assert mult == n * J
    print(
        f"  {label}: matrix {M.tolist()}, det(norm) {n}, M^T J M = {mult.tolist()} ; eigenvalues {sorted(round(e.real, 4) for e in ev)} ; eigenvalue stretch {20 * math.log10(big / math.sqrt(abs(n))):.2f} dB"
    )
M7 = Matrix([[0, -2], [1, 1]])  # multiplication by (1+sqrt-7)/2 on basis (1,a): a^2=a-2
print(
    "  compare Q(sqrt-7): (1+sqrt-7)/2, matrix",
    M7.tolist(),
    "det",
    M7.det(),
    "eigenvalue sizes",
    [round(abs(complex(e)), 4) for e in M7.eigenvals()],
    "(= sqrt2: rotation)",
)

print("== 3. sign of the prime l in the cover Q(sqrt17) = Paley sign of l mod 17")
ok = True
ex = []
for l in primerange(2, 400):
    if l == P:
        continue
    roots = sum(1 for x in range(l) if (x * x - x - 4) % l == 0)
    ok &= roots == 1 + chi(l)
    if l < 24:
        ex.append((l, roots, chi(l)))
assert ok
print(
    "  roots of x^2-x-4 mod l equal 1 + Paley sign, primes below 400 except ramified 17:",
    ok,
)
print("  (l, sheets-of-size-l above l, sign):", ex)

print(
    "== 4. sublattices of the plane lattice of index l^m (one-mode grid states reachable in m steps)"
)


def sublattices(N):  # Hermite normal forms [[a,b],[0,d]], ad=N, 0<=b<d
    out = []
    for a in range(1, N + 1):
        if N % a:
            continue
        d = N // a
        for b in range(d):
            out.append((a, b, d))
    return out


for l in (2, 3, 5):
    row = []
    for m in range(1, 5):
        subs = sublattices(l**m)
        prim = [t for t in subs if math.gcd(math.gcd(t[0], t[1]), t[2]) == 1]
        ball = sum((l + 1) * l ** (j - 1) if j > 0 else 1 for j in range(m, -1, -2))
        row.append((len(subs), ball, len(prim), (l + 1) * l ** (m - 1)))
    assert all(a == b and c == d for a, b, c, d in row)
    print(
        f"  l={l}: (all sublattices, ball of the tree, primitive ones, sphere of the tree) for m=1..4:",
        row,
    )

print(
    "== 5. zeros of the new sector L(s, sign mod 17) and the trace formula with Paley signs"
)
chilist = [chi(n) for n in range(P)]


def Z(t):
    sv = mp.mpf(1) / 2 + 1j * t
    g = mp.gamma(sv / 2)
    ph = (mp.mpf(P) / mp.pi) ** (1j * t / 2) * g / abs(g)
    return mp.re(ph * mp.dirichlet(sv, chilist))


zeros = []
T = 18.0
step = 0.05
t = 0.01
prev = Z(t)
while t < T:
    t2 = min(T, t + step)
    cur = Z(t2)
    if prev * cur < 0:
        zeros.append(mp.findroot(Z, (t, t2), solver="anderson"))
    t, prev = t2, cur
print(
    "  sign changes detected below 18 (no completeness claim):",
    [float(mp.nstr(z, 8)) for z in zeros],
)
sig = mp.mpf(2)


def h(r):
    return mp.e ** (-r * r / (2 * sig * sig))


def g(x):
    return sig / mp.sqrt(2 * mp.pi) * mp.e ** (-sig * sig * x * x / 2)


lhs = 2 * sum(h(z) for z in zeros)
arch = mp.quad(
    lambda r: (
        h(r)
        * (mp.log(mp.mpf(P) / mp.pi) + mp.re(mp.digamma(mp.mpf(1) / 4 + 1j * r / 2)))
    ),
    [-40, 0, 40],
) / (2 * mp.pi)


def primesum(signed):
    tot = mp.mpf(0)
    for l in primerange(2, 400):
        m = 1
        while l**m < 400:
            c = (chi(l) ** m) if signed else 1
            tot += mp.log(l) * c / mp.sqrt(l**m) * g(m * mp.log(l))
            m += 1
    return tot


assert len(zeros) == 8 and abs(lhs - (arch - 2 * primesum(True))) < mp.mpf("1e-12")
print("  sum over zeros of h:", mp.nstr(lhs, 12))
print(
    "  smooth term - 2*signed prime-power sum:",
    mp.nstr(arch - 2 * primesum(True), 12),
    "  (smooth term",
    mp.nstr(arch, 8),
    ", signed sum",
    mp.nstr(primesum(True), 8),
    ")",
)
print("  same with the signs dropped:", mp.nstr(arch - 2 * primesum(False), 12))
