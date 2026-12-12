"""Exercise the pullbacks as partial injections on original level labels."""

from collections import Counter
from math import gcd, isqrt, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.sparse import csr_matrix, diags, eye

from rotation import CELLS, CHI, Level, background, divisors, integral, maximum, phi, scaled


def norm(x):
    return np.linalg.norm(x, 2)


def map_labels(v, n):
    """Implement (11) by a Z-label lookup, one source per allowed target."""
    b, p = v.b, v.p
    c = -abs(v.u) % b
    numer = n*abs(v.u)+(n-1)*c
    allowed = (b % (n*v.a) == 0) & (numer*numer < 49*p)
    inverse = {n*int(a): pow(n*int(a), -1, p) for a in np.unique(v.a[allowed])}
    out = np.flatnonzero(allowed)
    diff = np.sign(v.u[out])*(n-1)*c[out]
    source_label = (v.t[out] + diff*np.array([inverse[n*a] for a in v.a[out]], dtype=int)) % p
    where = dict(zip(v.t, range(len(v.t))))
    inputs = np.array([where[y] for y in source_label], dtype=int)
    assert np.array_equal(v.a[inputs], n*v.a[out])
    assert np.array_equal(v.u[inputs], np.sign(v.u[out])*numer[out])
    assert len(np.unique(inputs)) == len(inputs)
    # Last index is the absorbing marker for a missing image.
    mapping = np.full(len(v.t)+1, len(v.t))
    mapping[out] = inputs
    return mapping


def flag(v, maps, w):
    """Filter the arrows, no dependence on chi or on the cell coordinates."""
    result = {}
    for n, raw in maps.items():
        ids = raw.copy()
        for prime in range(2, n+1):
            if n % prime or any(prime % d == 0 for d in range(2, prime)):
                continue
            modulus = prime
            while v.b % (modulus*prime) == 0:
                modulus *= prime
            drop = np.flatnonzero((v.a*n*w) % (modulus*prime) == 0)
            ids[drop] = len(v.t)
        result[n] = ids
    return result


def matrix(mapping):
    size = len(mapping)-1
    rows = np.flatnonzero(mapping != size)
    return csr_matrix((np.ones(len(rows)), (rows, mapping[rows])), shape=(size, size))


def response(v, maps):
    """Take a log derivative on the full label space by a nilpotent inverse."""
    for a in range(1, 8):
        for b in range(1, 8):
            assert np.array_equal(maps[b][maps[a]], maps[min(7, a*b)])
    ops = {n: matrix(m) for n, m in maps.items()}
    identity = eye(len(v.t), format="csr")
    assert (ops[1]-identity).nnz == 0 and ops[7].nnz == 0
    off = sum(CHI[n % 5]*ops[n] for n in range(2, 7))
    derivative = sum(log(n)*CHI[n % 5]*ops[n] for n in range(2, 7))
    inv = identity-off+off@off
    assert ((identity+off) @ inv - identity).nnz == 0
    action = derivative @ inv
    # Only now test the answer on every label, including both paths at 6.
    expected = 1j*log(2)*ops[2] - 1j*log(3)*ops[3] - log(2)*ops[4]
    assert np.max(abs((action-expected).data), initial=0) < 1e-14
    jstar = v.J.getH()
    dind = (jstar @ action @ v.J).toarray()
    height = diags(v.angular(v.t))
    comm = (off @ height - height @ off) @ inv
    err = norm((jstar @ (comm-action) @ v.J).toarray())
    assert err <= 40*v.b/sqrt(v.p)*norm(v.H)
    return dind, ops, err


def pullback_sample(v, n):
    """Compute (14) independently, visiting only positive numerators once."""
    b, p = v.b, v.p
    u = v.u[(v.a == 1) & (v.u > 0)]
    x, y = u/sqrt(p), (n*u + (n-1)*(-u % b))/sqrt(p)

    def samples(t):
        j = CELLS[:, None]
        return (np.floor(6*t) == j)*np.sqrt(j*(j+1)/6)/t

    return (samples(x) @ samples(y).T) * b/(phi(b)*sqrt(p))


def count_layers(b, steps):
    """Solve (17) on the denominator indices using just gcd for the cut.

    All paths a -> a*n in (10) have the same block pullback l -> n*l.
    Compute their coefficient first, then apply (14) for that pullback.
    """
    ds = divisors(b)
    weights = np.zeros(7, complex)
    for w in range(b):
        m = np.eye(len(ds), dtype=complex)
        dm = np.zeros_like(m)
        edges = []
        for i, a in enumerate(ds):
            for j, d in enumerate(ds):
                n, remainder = divmod(d, a)
                if remainder or not 1 < n < 7 or gcd(n, d*w//gcd(b, d*w)) != 1:
                    continue
                edges.append((i, j, n))
                m[i, j] = CHI[n % 5]
                dm[i, j] = m[i, j]*log(n)
        response = np.linalg.solve(m.T, dm.T).T
        for i, j, n in edges:
            weights[n] += response[i, j]
    return sum(weights[n]*steps[n] for n in range(2, 7))/(b*len(ds))


def check(b, p):
    v = Level(b, p)
    maps = {n: map_labels(v, n) for n in range(1, 8)}
    raw, ops, comm_error = response(v, maps)
    # A cut depends only on gcd(w,B). Test all distinct cuts and their weights.
    cut = np.zeros_like(raw)
    counts = Counter(gcd(w, b) for w in range(b))
    for w, count in counts.items():
        got, _, _ = response(v, flag(v, maps, w))
        cut += (count/b)*got
    samples = {n: pullback_sample(v, n) for n in range(1, 8)}
    assert maximum(count_layers(b, samples)-cut) < 1e-12
    cells = {}
    h = b/sqrt(p)
    delta = 1526*h/(1-14*h)
    assert norm(v.H-np.eye(36)) <= 14*h
    for n in range(1, 8):
        q = (v.J.getH() @ ops[n] @ v.J).toarray()
        alpha = np.mean(b % (n*np.unique(v.a)) == 0)
        assert maximum(q - alpha*samples[n]) < 1e-12
        cells[n] = np.linalg.solve(v.H, q)
    assert norm(cells[5]) > 0
    e22 = cells[2] @ cells[2] - cells[4]
    e23 = cells[2] @ cells[3] - cells[6]
    e32 = cells[3] @ cells[2] - cells[6]
    # A separate dense right solve with compression before the logarithm.
    m = sum(CHI[n % 5]*cells[n] for n in range(1, 7))
    dm = sum(log(n)*CHI[n % 5]*cells[n] for n in range(1, 7))
    d1 = np.linalg.solve(m.T, dm.T).T
    d0 = np.linalg.solve(v.H, raw)
    assert maximum(d1-d0 - log(2)*e22 + log(2)*e23 + log(3)*e32) < 1e-12
    # Discarded squared terminal length for the 13th cell label.
    discard = ops[2] @ v.J[:, 7] - v.J @ cells[2][:, 7, None]
    leakage = np.linalg.norm(discard)**2
    real = background()
    comparison = np.triu(real-integral(b, real), 1)
    assert maximum(cut-comparison) <= 42*h*log(12)
    print(f"{b:3} {p:9} {norm(cells[5]):10.6f} {norm(e22):10.6f} {norm(e23):10.6f}"
          f" {norm(e32):10.6f} {leakage:10.6f} {comm_error:10.6f}"
          f" {maximum(scaled(cut-comparison)):10.6f}")
    # Reference matrices are only read for scoring after all operations.
    scorer = run_path(str(Path(__file__).resolve().parents[2]/"10-lift-tests/checks/targets.py"))
    for n in range(1, 8):
        target = scorer["transfer"](n, 6, 42)
        alpha = np.mean(b % (n*np.unique(v.a)) == 0)
        assert maximum(samples[n]-target) <= 42*h
        assert norm(cells[n]-alpha*target) <= alpha*delta + 1e-12
        for m in range(1, 8):
            error = cells[n] @ cells[m]-cells[min(7, n*m)]
            a_m = np.mean(b % (m*np.unique(v.a)) == 0)
            a_nm = np.mean(b % (n*m*np.unique(v.a)) == 0)
            main = (alpha*a_m-a_nm)*scorer["transfer"](n*m, 6, 42)
            assert norm(error-main) <= 3*delta+delta*delta
    return len(counts)


def fine(p):
    """Direct sum (14) with exact endpoint decisions and one residue at a time."""
    b = 60
    assert (p-1) % (b*b) == 0 and all(p % q for q in range(2, isqrt(p)+1))
    steps = np.zeros((7, 36, 36))
    cuts = [isqrt(j*j*p)//6 for j in range(6, 43)]
    for c in range(1, b):
        if gcd(c, b) != 1:
            continue
        l = np.arange((cuts[0]+c)//b+1, (cuts[-1]+c)//b+1)
        u = b*l-c
        j = np.searchsorted(cuts, u)+5
        for n in range(1, 7):
            length = np.searchsorted(l, (cuts[-1]+c)//(n*b), side="right")
            y = n*b*l[:length]-c
            r = np.searchsorted(cuts, y)+5
            x, i = u[:length], j[:length]
            weight = np.sqrt(i*(i+1)*r*(r+1))/(x*y)
            steps[n] += np.bincount(36*(i-6)+(r-6), weight, minlength=1296).reshape(36, 36)
    steps *= b*sqrt(p)/(6*phi(b))
    ds = np.array(divisors(b))
    t = {n: np.linalg.solve(steps[1], steps[n])*np.mean(b % (n*ds) == 0) for n in range(1, 7)}
    vals = [norm(t[2]@t[2]-t[4]), norm(t[2]@t[3]-t[6]), norm(t[3]@t[2]-t[6]), norm(t[5])]
    real = background()
    vals.append(maximum(scaled(count_layers(b, steps)-np.triu(real-integral(b, real), 1))))
    print(f"{p:16} {sqrt(p)/b:10.1f}", *(f"{v:12.9f}" for v in vals))
    return vals


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    print("  B         P    norm T5        2,2        2,3        3,2    leakage   comm err  cut vs S2")
    number = sum(check(b, p) for b, p in [(30, 921601), (60, 3686401), (120, 14760001)])
    print(f"PASS  all 49 uncompressed products, raw and across {number} residue classes by gcd")
    print("PASS  log inverse and square, conductor and composite on every label within 1e-14")
    print("PASS  independent pullback sums and repeated-compression identity within 1e-12")
    print("PASS  bounds on the commutator, transfer, composition and cut vs integral")
    print("B=60 fixed, finer meshes by direct summation")
    print("               P        1/h          2,2          2,3          3,2      norm T5    cut vs S2")
    for prime in [3686401, 58986001, 943718401, 15099519601, 241591939201,
                  3865470609601, 61847529105601]:
        final = fine(prime)
    assert maximum(np.array(final)-[1/18, 0, 0, 1/(2*sqrt(5)), 0]) < 0.0001
    print("PASS  finest mesh vs the fixed-B limits within 0.0001")
