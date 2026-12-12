"""Compare coefficient extraction modulo 17 with direct sign sums in three finite fields."""

# Operator "multiply by the collapsing power, then keep every p-th coefficient"
import itertools
import random

import numpy as np

p = 17
n = (p - 1) // 2


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return r


def ppow(a, e):
    r = [1]
    for _ in range(e):
        r = pmul(r, a)
    return r


def poly_from_roots(rs):
    f = [1]
    for r in rs:
        f = pmul(f, [(-r) % p, 1])
    return f


# --- field with p^m elements: polynomials in t modulo an irreducible of degree m
def make_field(m):
    if m == 1:
        return [(a,) for a in range(p)], (lambda a, b: ((a[0] * b[0]) % p,)), (1,)

    def red_mul(a, b, mod):
        r = [0] * (2 * m - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        for k in range(2 * m - 2, m - 1, -1):
            c = r[k]
            if c:
                for i in range(m):
                    r[k - m + i] = (r[k - m + i] - c * mod[i]) % p
        return tuple(r[:m])

    for low in itertools.product(range(p), repeat=m):
        mod = list(low)  # t^m + low
        # irreducible iff no root (m=2,3)
        if all(
            (pow(x, m, p) + sum(c * pow(x, i, p) for i, c in enumerate(mod))) % p
            for x in range(p)
        ):
            break
    els = [tuple(e) for e in itertools.product(range(p), repeat=m)]
    one = tuple([1] + [0] * (m - 1))
    return els, (lambda a, b: red_mul(a, b, mod)), one


def charsum(f, m):
    """sum over x in the field with p^m elements of (+1 if f(x) is a nonzero square, -1 if nonsquare, 0 if zero)"""
    els, mul, one = make_field(m)
    zero = tuple([0] * m)

    def fpow(a, e):
        r = one
        while e:
            if e & 1:
                r = mul(r, a)
            a = mul(a, a)
            e >>= 1
        return r

    E = (p**m - 1) // 2
    tot = 0
    for x in els:
        v = zero
        for c in reversed(f):  # Horner
            v = mul(v, x)
            v = tuple((v[i] + (c if i == 0 else 0)) % p for i in range(m))
        if v == zero:
            continue
        tot += 1 if fpow(v, E) == one else -1
    return tot


def core_matrix(f, g):
    H = ppow(f, n)
    H = H + [0] * (p * g + 1)
    return [[H[p * i - j] for j in range(1, g + 1)] for i in range(1, g + 1)], H


def matmul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(A))) % p for j in range(len(A))]
        for i in range(len(A))
    ]


def trace_pow(A, m):
    M = A
    for _ in range(m - 1):
        M = matmul(M, A)
    return sum(M[i][i] for i in range(len(A))) % p


def centred(a):
    a %= p
    return a if a <= p // 2 else a - p


print(
    "== check of the trace rule on a random polynomial H:  trace(keep-every-p-th after multiply-by-H) = -(sum of H over nonzero x) mod p"
)

random.seed(1)
H = [random.randrange(p) for _ in range(60)]
N = 10  # act on polynomials of degree <= N ; image has degree <= (59+N)/p < N
tr = sum(H[(p - 1) * j] for j in range(N + 1) if (p - 1) * j < len(H)) % p
s = sum(sum(c * pow(x, k, p) for k, c in enumerate(H)) for x in range(1, p)) % p
assert tr == (-s) % p
print("  trace =", tr, "   -(sum) =", (-s) % p)

print("\n== three roots (one 1x1 matrix).  f = x(x-v)(x-w), p=17")
bad = 0
for v in range(1, p):
    for w in range(v + 1, p):
        f = poly_from_roots([0, v, w])
        A, _ = core_matrix(f, 1)
        T = charsum(f, 1)
        if centred(-A[0][0]) != T:
            bad += 1
assert bad == 0
print(
    "  pairs (v,w) where the three-fold sum differs from the centred value of -(coefficient of x^16 in f^8):",
    bad,
    "of",
    (p - 1) * (p - 2) // 2,
)
f = poly_from_roots([0, 1, 3])
A, _ = core_matrix(f, 1)
c = A[0][0]
for m in (1, 2, 3):
    total = charsum(f, m)
    assert total == (6, -2, -90)[m - 1] and total % p == (-pow(c, m, p)) % p
    print(
        f"  f=x(x-1)(x-3): field with 17^{m} elements: sum = {total:6d}   -(c^{m}) mod 17 = {(-pow(c, m, p)) % p:2d}   sum mod 17 = {total % p:2d}"
    )

print("\n== five roots (a 2x2 matrix).  p=17")
for roots in ([0, 1, 2, 3, 4], [0, 1, 3, 7, 12], [0, 2, 5, 6, 11]):
    f = poly_from_roots(roots)
    A, H = core_matrix(f, 2)
    T = [charsum(f, m) for m in (1, 2, 3)]
    print("  roots", roots, "  matrix", A)
    for m in (1, 2, 3):
        assert T[m - 1] % p == (-trace_pow(A, m)) % p
        print(
            f"     field with 17^{m} elements: sum = {T[m - 1]:6d}   sum mod 17 = {T[m - 1] % p:2d}   -trace(matrix^{m}) mod 17 = {(-trace_pow(A, m)) % p:2d}"
        )
    s1 = -T[0]
    p2 = -T[1]
    s2 = (s1 * s1 - p2) // 2
    print(
        f"     inferred using the genus-two functional equation: sum of the four zeros' reciprocals = {s1}, second symmetric function = {s2};  mod 17: {s1 % p}, {s2 % p};  matrix trace, determinant: {(A[0][0] + A[1][1]) % p}, {(A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p}"
    )
    # sizes of the true roots of u^4 - s1 u^3 + s2 u^2 - p s1 u + p^2

    r = np.roots([1, -s1, s2, -p * s1, p * p])
    print(
        "     moduli of the four inferred reciprocal roots:",
        np.round(np.abs(r), 4),
        "  sqrt(17) = 4.1231",
    )
