"""Certify the sign split on the doubled triple and check the general limit."""

from fractions import Fraction as Q
from itertools import product
from math import prod, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigvalsh, norm

from certificate import ZERO, log_int, matrices, min_bounds, positive
from comparison import Window, record, star, valuation


def triple_certificate():
    # In the rational basis at N=1 the three packets are sums of consecutive
    # interval indicators divided by y, up to three harmless scalar factors.
    groups = [(0,), (1, 2), (2, 3, 4)]
    w, r, edges = matrices(1, 6)

    def restrict(matrix, intervals):
        indices = intervals + [tuple(i+5 for i in g) for g in intervals]
        return np.array([[sum((matrix[i, j] for i in a for j in b), ZERO)
                          for b in indices] for a in indices], dtype=object)

    mass = restrict(w, groups)
    full = restrict(r-edges[2]-edges[3]-edges[4], groups)
    missing = restrict(r-edges[3], groups)
    positive(full - mass*Q(".16"))
    positive(restrict(r-edges[3], groups[1:]) - restrict(w, groups[1:])*Q(".46"))
    print("PASS  full triple above 0.16 and last two packets without 2 above 0.46")
    print("Missing 2-layer relative to the ordinary packet norm")
    min_bounds(missing, mass, "-.1366953963", "-.1366953962")
    # log(2)*(1/sqrt(2)+1/2)/sqrt(113), using 1/sqrt(2)<.71 and sqrt(113)>10.6.
    assert log_int(2).inside("0", ".694")
    assert Q(".694")*Q("1.21")/Q("10.6") < Q(".0795")
    assert Q(".058")*Q(".45") > Q(".08")**2
    print("PASS  cross term below 0.0795 before mesh losses and positive 5-column bound")


def independent_triple():
    bed10 = run_path(str(Path(__file__).resolve().parents[2]/"10-lift-tests/checks/targets.py"))
    packets = bed10["packet_columns"](1, 6, [1, 2, 3])
    g = bed10["reference"](1, 6, 5)
    missing = g.copy()
    for n, z in ((2, 1j), (4, -1)):
        edge = np.log(2)*z*bed10["transfer"](n, 1, 6)
        missing += edge + star(edge)
    mass = packets.T @ packets
    eig = eigvalsh(packets.T @ missing @ packets, mass)
    assert -.1366953963 < eig[0] < -.1366953962 and eig[1] > 1
    witness = packets @ np.array([1, (1+.5j)/sqrt(2), 1j/sqrt(3)])
    rayleigh = (star(witness) @ missing @ witness / norm(witness)**2).real
    assert -.099488 < rayleigh < -.099487
    print("Bed 10 quadrature, three eigenvalues", *(f"{v:.10f}" for v in eig))
    print(f"Bed 10 quadrature, original witness quotient {rayleigh:.10f}")


def block_limit():
    # Include powers 2,4,8 and 3,9, mixed indices 6,10, and the conductor 5.
    w = Window(1, 12)
    masks = {n: {p: valuation(n, p)-1 for p in record(28) if n % p == 0}
             for n in range(1, 12)}
    # Offsets n-1 through the end are exactly the cells on [n,12).
    def assemble(entry):
        return np.block([[entry(n, m)[n-1:, m-1:] for m in masks] for n in masks])

    def limit(n, m):
        a, b = masks[n], masks[m]
        if a.keys() != b.keys():
            return np.zeros_like(w.G)
        out = w.R.astype(complex) if n == m else np.zeros_like(w.G)
        for (p, d), edge in w.edges.items():
            if p not in a:
                if n == m:
                    out -= edge+star(edge)
                continue
            end = a.copy()
            end[p] += d
            if end == b:
                out -= edge
            start = b.copy()
            start[p] += d
            if start == a:
                out -= star(edge)
        return out

    exact = assemble(limit)
    print("Window [1,12), 66 columns, all fitting indices")
    print("  k      max entry error    sqrt(k) * operator error")
    for k in (28, 94, 358, 1414):
        ell = record(k)
        scales = {n: sqrt(prod(ell[p] for p in mask)) for n, mask in masks.items()}
        def finite(n, m):
            return scales[n]*scales[m]*w.integral(ell, masks[n], masks[m])
        block = assemble(finite)
        if k == 28:
            # Rebuild from untransformed image pairings by inclusion-exclusion.
            def expansion(n):
                base = n//prod(masks[n])
                return [(base*prod(d), (-1)**sum(x > 1 for x in d))
                        for d in product(*[(1, p) for p in masks[n]])]
            def changed(n, m):
                return scales[n]*scales[m]*sum(
                    a*b*w.integral(ell, i, j)
                    for i, a in expansion(n) for j, b in expansion(m))
            assert np.max(abs(assemble(changed)-block)) < 1e-10
        diff = block-exact
        size = sqrt(k)*norm(diff, 2)
        assert np.max(abs(diff-star(diff))) < 1e-12
        assert size < 20
        print(f"{k:4}       {np.max(abs(diff)):.8f}               {size:.8f}")
    print("PASS  inclusion-exclusion agrees with direct fixed valuations at k=28")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    triple_certificate()
    independent_triple()
    block_limit()
