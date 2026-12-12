"""Squeeze and then transfer, or transfer first, on small synthetic arrays."""

from math import gcd, isqrt, log, sqrt

import numpy as np
from scipy.sparse import csr_matrix

from finite import Window


def transfer(src, dst):
    """Squarefree source. Test exact block inequalities with integers."""
    assert dst.b % src.b**2 == 0 and src.res == dst.res
    assert all(src.b % (j*j) for j in range(2, src.b+1))
    row, col = [], []
    for i, (e, n) in enumerate(dst.rows):
        d = gcd(e, src.b)
        step = d*src.b
        block = isqrt(n*n*src.p//(dst.p*step**2))
        m = block*step+n % step
        assert (block*step)**2*dst.p < n*n*src.p < ((block+1)*step)**2*dst.p
        if (d, m) in src.index:
            row.append(i)
            col.append(src.index[d, m])
    a = csr_matrix((np.ones(len(row)), (row, col)), shape=(dst.n, src.n))
    assert np.all(a.sum(axis=1) <= 1)
    return (dst.mass/src.mass)*a


def cayley(matrix, a, b, x):
    # Explicit power sum compared with the defining linear system.
    alpha = sqrt(b/a)
    out = alpha*x
    v = matrix @ x
    for j in range(1, 4):
        out -= (1-alpha**2)*alpha**(j-1)*v
        v = matrix @ v
    assert not v.any()
    assert np.linalg.norm(out-alpha*(matrix @ out)-alpha*x+matrix @ x) < 1e-12
    return out


def check():
    print("Synthetic changes, B^2 divides B', no admissible lifts or asymptotic size claims")
    src = Window(30, 153001, 24)
    dst = Window(900, 61560001, 24)
    tr = transfer(src, dst)
    print(f"Even pairs {src.n} -> {dst.n}, {tr.nnz} nonzero transfer rows")
    v = src.launch()[1]
    g1, v1 = dst.launch()
    a0, a1 = src.ratio(3, 2), dst.ratio(3, 2)
    slow = dst.ratio(4, 3)
    print("Ordinary errors                 early       late      difference   positive upper")

    def compare(name, early, late, intended):
        # The last column bounds the full positive discrepancy by the
        # whole-space height inequality, with no truncation of |D|.
        e, l = [np.linalg.norm(z-intended) for z in (early, late)]
        d = np.linalg.norm(early-late)
        assert 1e-6 < d <= e+l+1e-12 and max(e, l) < 2
        print(f"{name:28} {e:.8f}  {l:.8f}  {d:.8f}    {sqrt(1+log(dst.p))*d:.8f}")

    compare("3/2", tr @ (a0 @ v), a1 @ (tr @ v), dst.launch(3/2)[1])
    compare("3/2 then 2/3", tr @ (a0.T @ (a0 @ v)), a1.T @ (a1 @ (tr @ v)), v1)
    early = tr @ cayley(a0, 3, 2, v)
    compare("Cayley, same step", early, cayley(a1, 3, 2, tr @ v), v1-g1)
    compare("Cayley, 3/2 vs 4/3", early, cayley(slow, 4, 3, tr @ v), v1-g1)
    print("PASS  exact block membership, full intermediate arrays, Cayley equation")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    check()
