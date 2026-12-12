"""Check both origins and the coset mean directly on the lifted labels."""

from collections import Counter
from math import gcd, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.sparse import csr_matrix, diags, eye

from rotation import CHI, Level, background, integral, maximum, scaled


def blocks(v, n, order):
    """Integer incidence n*C_n, with q=0 returned separately."""
    a, b, p = v.a, v.b, v.p
    c = -abs(v.u) % b
    allowed = np.flatnonzero(b % (n*a) == 0)
    inv = np.zeros(b+1, dtype=int)
    for d in np.unique(n*a[allowed]):
        inv[d] = pow(int(d), -1, p)
    offsets = []
    for q in range(n):
        mag = n*abs(v.u[allowed]) + (n-1)*c[allowed] - b*q
        keep = mag*mag < 49*p
        rows = allowed[keep]
        shift = np.sign(v.u[rows]) * ((n-1)*c[rows] - b*q)
        labels = (v.t[rows] + shift*inv[n*a[rows]]) % p
        columns = order[np.searchsorted(v.t[order], labels)]
        assert np.array_equal(n*a[rows], a[columns])
        assert np.array_equal(v.u[columns], np.sign(v.u[rows])*mag[keep])
        offsets.append((rows, columns))

    def incidence(pairs):
        rows, columns = (np.concatenate(seq) for seq in zip(*pairs))
        return csr_matrix((np.ones(len(rows), dtype=int), (rows, columns)),
                          shape=(len(a), len(a)))

    result = incidence(offsets)
    assert np.max(result.sum(axis=0)) <= 1
    assert np.max(result.sum(axis=1)) <= n
    if 2 <= n <= 6:
        mass = abs(v.J[:, 0].toarray().ravel())**2
        frac = np.mean(b % (n*np.unique(a)) == 0)
        total = v.H[0, 0].real
        for q, (rows, columns) in enumerate(offsets):
            block_no = (abs(v.u[columns])+b-1)//b
            assert np.all(block_no % n == -q % n)
            loss = frac*total - mass[rows].sum()
            assert -1e-12 <= loss <= 14*b/sqrt(p) + 1e-12
    return result, incidence(offsets[:1])


def squared(x):
    return (x.getH() @ x).toarray()


def norm(x):
    return np.linalg.norm(x, 2)


def check(b, p):
    v = Level(b, p)
    h = b/sqrt(p)
    assert h < 1/32
    order = np.argsort(v.t)
    raw, right = {}, {}
    for n in range(1, 9):
        raw[n], right[n] = blocks(v, n, order)
    assert raw[8].nnz == 0
    assert (raw[7].nnz > 0) == (b % 7 == 0)
    assert (raw[1] - eye(len(v.t))).nnz == 0
    for a in raw:
        for d in raw:
            assert (raw[a] @ raw[d] - raw[min(a*d, 8)]).nnz == 0
    mean = {n: raw[n]/n for n in raw}
    first = v.J[:, 0]/sqrt(v.H[0, 0].real)
    plus = right[2].T @ first
    minus = (raw[2]-right[2]).T @ first
    alpha = np.mean(b % (2*np.unique(v.a)) == 0)
    for col in (plus, minus):
        assert abs(squared(col)[0, 0]-alpha) < 1e-12
    assert (plus.getH() @ minus).nnz == 0

    def leakage(col):
        expected = np.linalg.solve(v.H, (v.J.getH() @ col).toarray())
        return squared(col - v.J @ csr_matrix(expected))[0, 0].real

    single, both = leakage(plus), leakage((plus+minus)/2)
    assert both < single
    # Compute each cut before the log derivative. Nilpotence follows from 2^3 = 8.
    cut = np.zeros_like(v.H)
    counts = Counter(gcd(w, b) for w in range(b))
    height = diags(v.angular(v.t))
    for w, count in counts.items():
        off, deriv = 0, 0
        for n in range(2, 8):
            numer = n*v.a*w
            keep = np.gcd(n, numer//np.gcd(b, numer)) == 1
            term = CHI[n % 5] * (diags(keep.astype(float)) @ mean[n])
            off += term
            deriv += log(n)*term
        second = off @ off
        assert (second @ off).nnz == 0
        inverse = eye(len(v.t), format="csr") - off + second
        err = (off @ height - height @ off - deriv) @ inverse
        # Bound the spectral norm by the geometric mean of the 1 and infinity norms.
        upper = sqrt(np.max(abs(err).sum(axis=0))*np.max(abs(err).sum(axis=1)))
        assert upper <= 26*h
        cut += (count/b)*(v.J.getH() @ deriv @ inverse @ v.J).toarray()
    real = background()
    error = cut - np.triu(real-integral(b, real), 1)
    assert maximum(error) <= 42*h*log(84)
    # Only use the cell matrices to score the full vectors after assembly.
    transfer = run_path(str(Path(__file__).resolve().parents[2] /
                            "10-lift-tests/checks/targets.py"))["transfer"]
    worst = 0
    for n, op in mean.items():
        frac = np.mean(b % (n*np.unique(v.a)) == 0)
        t = transfer(n, 6, 42)
        q = (v.J.getH() @ op @ v.J).toarray()
        assert maximum(q-frac*t) <= 42*frac*h + 1e-12
        diff = op.T @ v.J - v.J @ csr_matrix(t.T)
        err = norm(squared(diff)-(1-frac)*(t @ t.T))
        assert err <= 3073*h
        worst = max(worst, err)
        assert max(squared((op-right[n]) @ v.J).diagonal().real) <= 14*h
    print(f"{b:3} {p:10} {raw[7].nnz:7} {alpha:10.6f} {single:10.6f} {both:10.6f}"
          f" {worst:11.7f} {maximum(scaled(error)):11.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    print("  B          P  # at 7    alpha_2   one leak  mean leak  adjoint err  cut vs S2")
    for args in [(30, 921601), (60, 3686401), (210, 45378901)]:
        check(*args)
    print("PASS  all 64 integer products, including both orders and the boundary at 7")
    print("PASS  exact disjoint supports and squared lengths at both origins within 1e-12")
    print("PASS  all offsets at indices 2 through 6 have separate support and bounded mass loss")
    print("PASS  cut response, frozen commutator, full adjoint error and forward comparison bounds")
