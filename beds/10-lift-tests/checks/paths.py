"""Small-level control for 5b. Subdivide the cells and vary the records separately."""

from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigvalsh

from targets import packet_columns, reference, refine
from transport import apply_d, norm_bounds


def check():
    finite = run_path(str(Path(__file__).resolve().parents[2] /
                          "15-record-transport/checks/finite.py"))
    level, bridge = finite["Level"], finite["correspondence"]
    # Synthetic congruent levels. The subscripts below refer only to resolution.
    scale = 14
    records = {1: level(10, 701, scale), 2: level(20, 1201, scale),
               3: level(10, 1301, scale), 6: level(20, 1601, scale)}
    edges = {(i, j): bridge(records[i], records[j])
             for i, j in ((1, 6), (1, 2), (2, 6), (1, 3), (3, 6))}

    # The direct route and both products act on every original translate.
    routes = {6: edges[1, 6], 2: edges[2, 6] @ edges[1, 2], 3: edges[3, 6] @ edges[1, 3]}
    basis = packet_columns(1, 6, [1, 2, 3])
    g = basis.T @ reference(1, 6, 5) @ basis
    assert eigvalsh(g)[0] > 0
    direct = refine(1, 6, 6)
    for n in (2, 3):
        split = refine(n, 6*n, 6//n) @ refine(1, 6, n)
        assert np.max(abs(split-direct)) < 1e-14

    for n, r in records.items():
        # Reconstruct each level's packet for the subdivision control only.
        # Nothing here is inserted into the middle of a transport route.
        j = np.array([isqrt((n*scale*int(m))**2//r.p) for m in r.m])
        coefficients = refine(1, 6, n) @ basis
        cells = np.zeros_like(r.packet())
        use = (j >= n) & (j < 6*n)
        k = j[use]
        weight = (r.mass * finite["CHI"][r.m[use] % 5] / r.m[use]
                  * np.sqrt(k*(k+1)*r.p/(n*scale)))
        cells[use] = weight[:, None]*coefficients[k-n]
        assert np.max(abs(cells-r.packet())) < 1e-13
    print("PASS  both cell subdivisions and all four independent packet encodings")

    source, target = records[1], records[6]
    assert np.linalg.matrix_rank(source.packet()) == 3
    vals, vecs = target.dense()
    paths = {i: t @ source.packet() for i, t in routes.items()}
    for a, b in ((2, 6), (3, 6), (2, 3)):
        residual = target.full(paths[a]-paths[b])
        derivative = apply_d(residual, target.b)
        lo, hi = norm_bounds(residual, derivative, g)
        freq = vecs.T @ residual
        gram = freq.conj().T @ ((1+abs(vals[:, None]))*freq)
        score = sqrt(eigvalsh(gram, g)[-1])
        assert lo-1e-11 <= score <= hi+1e-11 and score > 1e-6
        print(f"route {a} vs {b}  norm+ {score:.8f}  bounds [{lo:.8f}, {hi:.8f}]")
    print("PASS  nonzero finite path discrepancies, checked against the full spectral norm")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check()
