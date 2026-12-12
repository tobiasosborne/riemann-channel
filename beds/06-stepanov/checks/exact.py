"""Residue triples of monic polynomials. Run with p = 5 or 7. Fourier checks use complex floats."""

# Exact toy: "numbers" = polynomials g(T) with coefficients mod p, leading coefficient 1.  size(g) = p^degree.
# Vertex set: triples (g(0), g(1), g(3)) of nonzero residues.  "Powering by g" = multiply the triple by (g(0),g(1),g(3)).
import itertools
import math
import sys

import numpy as np

p = int(sys.argv[1]) if len(sys.argv) > 1 else 7
if p not in (5, 7):
    raise SystemExit("use p = 5 or 7 (enumerates p^6 polynomials)")
roots = [0, 1, 3]
NMAX = 6
gen = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p - 1)}) == p - 1)
dlog = {pow(gen, k, p): k for k in range(p - 1)}


def ev(c, r):
    v = 0
    for a in reversed(c):
        v = (v * r + a) % p
    return v


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return tuple(r)


monics = {
    n: [tuple(c) + (1,) for c in itertools.product(range(p), repeat=n)]
    for n in range(NMAX + 1)
}
# irreducibles by sieve
irr = {}
for n in range(1, NMAX + 1):
    red = set()
    for i in range(1, n // 2 + 1):
        for a in irr[i]:
            for b in monics[n - i]:
                red.add(mul(a, b))
    irr[n] = [g for g in monics[n] if g not in red]
print(
    f"p={p}; number of 'primes' (irreducible polynomials) of degree 1..{NMAX}:",
    [len(irr[n]) for n in range(1, NMAX + 1)],
)


def logs(g):
    v = [ev(g, r) for r in roots]
    return None if 0 in v else tuple(dlog[x] for x in v)


m = p - 1
# counts of triples by degree -> sector sums by Fourier transform
c = {}
for n in range(5):
    cnt = np.zeros((m, m, m))
    for g in monics[n]:
        k = logs(g)
        if k:
            cnt[k] += 1
    if n >= 3:
        assert np.all(cnt == p ** (n - 3))  # every nonzero triple occurs equally often
    c[n] = np.fft.fftn(
        cnt
    )  # c[n][e] = sum over g of conj-character(e)(g); all sectors covered
sectors = [e for e in itertools.product(range(m), repeat=3)]
nontriv = [e for e in sectors if e != (0, 0, 0)]
print(
    "\n(1) collapse: uniform counts and vanishing character sums checked at n=3,4:",
    all(abs(c[n][e]) < 1e-8 for n in (3, 4) for e in nontriv),
    f"  ({len(nontriv)} sectors; trivial sector gives {c[3][0, 0, 0].real:.0f}, {c[4][0, 0, 0].real:.0f})",
)
prim = [e for e in sectors if all(e)]
odd = [e for e in prim if sum(e) % m]
even = [e for e in prim if sum(e) % m == 0]


def reciprocal_roots(e):
    c1, c2 = c[1][e], c[2][e]
    return np.roots([1, c1, c2])  # alpha with alpha^2 + c1 alpha + c2 = 0


mo = np.array([sorted(abs(reciprocal_roots(e))) for e in odd])
print(
    f"(2) sectors new at this level (all three components nontrivial): {len(prim)}; of these {len(odd)} 'odd', {len(even)} 'even'"
)
assert np.allclose(mo, math.sqrt(p), rtol=0, atol=1e-8)
print(
    f"    odd sectors: two reciprocal roots each; |root| ranges over [{mo.min():.6f}, {mo.max():.6f}];  sqrt(p) = {math.sqrt(p):.6f}"
)
if even:
    me = np.array([sorted(abs(reciprocal_roots(e))) for e in even])
    assert np.allclose(me, [1, math.sqrt(p)], rtol=0, atol=1e-8)
    print(
        f"    even sectors: smaller root in [{me[:, 0].min():.6f}, {me[:, 0].max():.6f}], larger root in [{me[:, 1].min():.6f}, {me[:, 1].max():.6f}]"
    )
print(
    f"    size-p^2 sum on odd sectors has absolute value in [{min(abs(c[2][e]) for e in odd):.6f}, {max(abs(c[2][e]) for e in odd):.6f}]  (p = {p})"
)
print(
    f"    size-p sum on odd sectors: largest absolute value {max(abs(c[1][e]) for e in odd):.4f}; 2 sqrt(p) = {2 * math.sqrt(p):.4f}"
)
old = [e for e in nontriv if not all(e)]
print(
    f"(3) sectors that come from a smaller level (some component trivial): {len(old)}; their size-p^2 sums are not of absolute value p: range [{min(abs(c[2][e]) for e in old):.3f}, {max(abs(c[2][e]) for e in old):.3f}]"
)
# prime-power sums vs powers of the 2x2 step matrix
pl = {d: [logs(P) for P in irr[d]] for d in irr}
# Independently accumulate powers of irreducibles, weighted by the degree
# of the underlying irreducible. One transform tests every character.
psi = {}
for n in range(1, NMAX + 1):
    weights = np.zeros((m, m, m), dtype=int)
    for d in range(1, n + 1):
        if n % d:
            continue
        for k in pl[d]:
            if k is not None:
                weights[tuple((n // d) * j % m for j in k)] += d
    psi[n] = np.fft.fftn(weights)
worst = 0
for e in nontriv:
    step = np.array([[-c[1][e], -c[2][e]], [1, 0]])
    power = np.eye(2, dtype=complex)
    for n in range(1, NMAX + 1):
        power = power @ step
        worst = max(worst, abs(psi[n][e] + np.trace(power)))
assert worst < 1e-8
print(
    f"(4) weighted prime-power sum = -trace(step^n) for n=1..{NMAX}, all {len(nontriv)} nontrivial sectors, max discrepancy {worst:.2e}"
)
