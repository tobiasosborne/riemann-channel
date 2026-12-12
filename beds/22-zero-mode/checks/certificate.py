"""Rational interval certificates for the zeta and quadratic mod-7 cell tests."""

from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from runpy import run_path

import numpy as np

BEDS = Path(__file__).resolve().parents[2]
cert = run_path(str(BEDS/"14-dilation-metric/checks/certificate.py"))
reference = run_path(str(BEDS/"10-lift-tests/checks/targets.py"))["reference"]
zeros, one, logs, xlog = (cert[k] for k in ("zeros", "ONE", "log_int", "xlog"))
positive, negative, min_bounds = (cert[k] for k in ("positive", "negative", "min_bounds"))
pad = Q(1, 10**12)


@lru_cache(None)
def interval(j, k, q):
    a, b = Q(1, min(j, k)), Q(1, max(j, k))
    c = cert["C0"]-logs(5)+logs(q)
    mirror = (xlog(2*a)+xlog(2*b))*Q(1, 2)-xlog(a+b)
    return c*(a-b)+xlog(a)-xlog(b)-xlog(a-b)+mirror*(-1 if q == 1 else 1)


def matrices(n, q):
    cells = range(n, 7*n)
    dim = 6*n
    g, w, pole = [zeros(dim) for _ in range(3)]
    def length(j):
        return Q(1, j*(j+1))
    for i, j in enumerate(cells):
        w[i, i] = one*length(j)
        for t, k in enumerate(cells):
            g[i, t] = (interval(j, k+1, q)+interval(j+1, k, q)
                       -interval(j, k, q)-interval(j+1, k+1, q))*Q(1, 2)
            if q == 1:
                pole[i, t] = ((logs(k+1)-logs(k))*length(j)
                              +(logs(j+1)-logs(j))*length(k))

    edges = {}
    for step in (2, 3, 4, 5):
        chi = 1 if q == 1 or step in (2, 4) else -1
        e = zeros(dim)
        for t, k in enumerate(cells):
            if k//step >= n:
                e[k//step-n, t] = logs(2 if step == 4 else step)*(chi*length(k))
        edges[step] = e+e.T
        g -= edges[step]
    if q == 1:
        negative(g)
    g += pole
    # The independent quadrature and incidence calculation is a diagnostic only.
    scale = np.sqrt(np.array([j*(j+1) for j in cells]))
    mat = cert["approximate"](g)*np.outer(scale, scale)
    assert np.max(abs(mat-reference(n, 7*n, q))) < 1e-10

    def diag(p):
        out = zeros(dim)
        if p != q:
            np.fill_diagonal(out, [logs(p)*(length(j)/(p-1)) for j in cells])
        return out

    a = diag(2)+edges[2]*2+edges[4]*3
    b = (diag(3)+diag(5)+diag(7)+diag(11)+diag(9239)
         +edges[3]*Q(3, 2)+edges[5]*Q(5, 4))
    return g, w, a, b


def check_tail():
    error = cert["ZERO"]
    for p in (2, 3, 5, 7, 11, 9239):
        ell = 113 if p == 2 else 29
        error += logs(p)*Q(1, (p-1)*p**ell)
        for r in (1, 2):
            if p**r < 7:
                error += logs(p)*Q(2, (p-1)*p**(ell-r))
    assert error.hi < cert["SCALE"]*pad/2


def check(n, q, ref, at28, threshold, upper):
    print(f"q={q}, N={n}, {6*n} cells, fixed base 18480*9239")
    g, w, a, b = matrices(n, q)
    min_bounds(g, w, *ref)
    high = b+a*Q(29, 113)
    low = b+a*Q(1, 4)
    witness = None
    for d in (low, high):
        positive(d+g*Q(1, 10)-w*pad)
        positive(g*Q(upper)-d-w*pad)
        witness = negative(g*threshold-d+w*pad, witness)
    print(f"  {threshold} < (k+1) eta < {upper} and (k+1) error > -G/10")
    for d in (low, b+a*Q(threshold+1, 4*threshold+1)):
        positive(g*(threshold+1)-d-w*pad)
    print(f"  eta < 1 iff k >= {threshold}, positive for all k >= 28")
    print("  if k=28, measured")
    min_bounds(g+high*Q(1, 29), w, *at28, pad=pad/29)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    check_tail()
    check(6, 1, (".0032866411", ".0032866412"), (".0224409540", ".0224409541"), 752, "756.51")
    check(8, 1, (".0021298352", ".0021298353"), (".0186641309", ".0186641310"), 1123, "1129.38")
    check(6, 7, (".0120940943", ".0120940944"), (".0515917116", ".0515917117"), 94, "95.36")
    check(8, 7, (".0086880787", ".0086880788"), (".0482812061", ".0482812062"), 131, "133.02")
    print("PASS  rational cell certificates, negative bare zeta directions and quadrature comparison")
