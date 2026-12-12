"""Small congruent levels. Enumerate arrows both ways and keep the full derivative."""

from math import gcd, isqrt, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import fft, ifft
from scipy.linalg import eigh, eigvalsh, norm
from scipy.sparse import csr_matrix

BED10 = Path(__file__).resolve().parents[2] / "10-lift-tests/checks"
SCORER = run_path(str(BED10 / "transport.py"))
CHI = np.array([0, 1, 1j, -1j, -1])


def valuation(m, p):
    s = 0
    while m % p == 0:
        s += 1
        m //= p
    return s


def peak(matrix):
    return float(np.max(np.abs(matrix)))


def gram(x, y):
    return x.conj().T @ y


def top(x, g):
    return eigvalsh((x + x.conj().T)/2, g)[-1]


def power_remainder(a, mod):
    return np.prod([q ** (valuation(a, q) % (1+valuation(mod, q))) for q in (2, 5)])


class Level:
    def __init__(self, b, p, scale):
        # Window [1/scale, 12/scale). Keep each translate only once.
        assert (p-1) % (b*b) == 0 and b % 10 == 0 and 24*b < scale*sqrt(p)
        assert all(p % q for q in range(2, isqrt(p)+1))
        self.b, self.p, self.scale = b, p, scale
        self.d = 1+valuation(b, 2)
        self.div = [a for a in range(1, b+1) if b % a == 0]
        self.phi = sum(gcd(c, b) == 1 for c in range(b))
        self.mass = p**(-.25)/sqrt(2*len(self.div)*self.phi/b)
        self.position = {}
        # First recognize labels from their centered level spectral data.
        items = []
        for t in range(1, p):
            centered = (t*b+p//2) % p-p//2
            g = gcd(b, centered)
            m = centered//g
            if gcd(m, b) == 1 and p <= (scale*m)**2 < 144*p:
                a = b//g
                self.position[(a, m)] = len(items)
                items.append((a, m, t))
        self.a, self.m, self.t = np.array(items).T
        assert len(self.a) == len(self.position)
        assert np.all((self.t*self.a-self.m) % p == 0)
        self.s = self.cosets()
        # Read the height via angle, nearest root, order, distance in cycles.
        angle = np.arange(p)*pow(b, -1, p) % p
        near = (b*b*angle + p//2)//p
        gap = abs(b*b*angle-near*p)
        assert 2*max(gap) < p and min(gap[1:]) > 0
        order = b*b//np.gcd(near, b*b)
        self.height = np.zeros(p)
        self.height[1:] = np.log(order[1:]*gap[1:]/(b*b*sqrt(p)))
        assert peak(self.height[self.t]-np.log(abs(self.m)/sqrt(p))) < 1e-12

    def cosets(self):
        # Parent to fine via the two actual root shifts, original adjoint.
        rows, cols = [], []
        for (a, m), parent in self.position.items():
            if self.b % (2*a):
                continue
            c = -abs(m) % self.b
            sign = 1 if m > 0 else -1
            for q in (0, 1):
                child = self.position.get((2*a, 2*m+sign*(c-q*self.b)))
                if child is None:
                    continue
                shift = sign*(c-q*self.b)*pow(2*a, -1, self.p)
                assert (self.t[parent]+shift) % self.p == self.t[child]
                rows.append(child)
                cols.append(parent)
        assert len(rows) == len(set(rows))
        return csr_matrix((np.full(len(rows), 1/sqrt(2)), (rows, cols)),
                          shape=(len(self.m),)*2)

    def packet(self, factor=1):
        m, p, z = self.m, self.p, self.scale
        x2 = (z*m)**2
        cols = []
        for j in (1, 2, 3):
            r = j*factor
            fit = (r*r*p <= x2) & (x2 < 4*r*r*p)
            cols.append(self.mass*CHI[m % 5]*sqrt(r*p/z)*fit/m)
        return np.column_stack(cols)

    def full(self, x):
        out = np.zeros((self.p, x.shape[1]), complex)
        out[self.t] = x
        return out

    def derivative(self, x):
        out = self.full(x)
        for j, y in enumerate(out.T):
            w = ifft(y, norm="ortho")
            y[:] = self.height*y+fft(self.height*w, norm="ortho")
        return out

    def dense(self):
        freq = np.arange(self.p)
        f = np.exp(2j*np.pi*((np.outer(freq, freq) % self.p)/self.p))/sqrt(self.p)
        d = np.diag(self.height)+gram(f, self.height[:, None]*f)
        assert peak(d.imag) < 1e-12
        val, vec = eigh(d.real)
        assert val[0] < 0 < val[-1]
        return val, vec


def correspondence(x, y):
    """Parent formula with integer endpoint tests, checked by enumerating children."""
    p, t, common = x.p, y.p, gcd(x.b, y.b)
    up = np.full(len(y.m), -1)
    for (a, m), row in y.position.items():
        source = power_remainder(a, x.b)
        b = source*common
        j = isqrt((m*m*p-1)//(t*b*b))+1
        parent = (b*j-(-abs(m) % b))*(1 if m > 0 else -1)
        up[row] = x.position.get((source, parent), -1)
    down = np.full_like(up, -1)
    # Copy the translated rational lattices. Search every child in each block.
    copies = [r for r in y.div if all(valuation(r, q) % (valuation(x.b, q)+1) == 0
                                     for q in (2, 5))]
    for (a, m), col in x.position.items():
        b = a*common
        j = (abs(m)-1)//b+1
        lo, hi = [isqrt((k*b)**2*t//p) for k in (j-1, j)]
        first = lo+1+(abs(m)-lo-1) % b
        for r in copies:
            if y.b % (r*a):
                continue
            for child in range(first, hi+1, b):
                row = y.position.get((r*a, child if m > 0 else -child))
                if row is not None:
                    assert down[row] == -1
                    down[row] = col
    assert np.array_equal(up, down)
    rows = np.flatnonzero(up != -1)
    cols = up[rows]
    sigma = (p/t)**.25*sqrt(len(x.div)/len(y.div))
    assert abs(sigma-y.mass/x.mass) < 1e-14
    assert np.all((y.m[rows]-x.m[cols]) % (x.a[cols]*common) == 0)
    assert np.all(y.m[rows]*x.m[cols] > 0)
    count = np.bincount(cols, minlength=len(x.m))
    n = csr_matrix((np.ones(len(rows), int), (rows, cols)), shape=(len(up), len(count)))
    assert ((n.T @ n).diagonal() == count).all() and (n.T @ n).nnz == np.count_nonzero(count)
    # Doubling incidences and their difference have the claimed signed rows.
    paths = sqrt(2)*(n @ x.s-y.s @ n)
    assert peak(paths.data-np.rint(paths.data)) < 1e-15
    assert max(np.diff(paths.indptr)) <= 2 and peak(paths.sum(axis=1)) <= 1+1e-14
    print(f"B,P {x.b},{p} -> {y.b},{t}   window [1,12)/{x.scale}   "
          f"labels {len(count)} -> {len(up)}   arrows {len(rows)}   rank {np.count_nonzero(count)}")
    print(f"  sigma={sigma:.8f}   ||T||0={sigma*sqrt(max(count)):.8f}   "
          f"empty rows={len(up)-len(rows)}   q={(y.d-1)//x.d/y.d:.6f}")
    return sigma*n


def compare(x, y, dense=False):
    transport = correspondence(x, y)
    # Only now build packets and their arithmetic scoring Gram.
    j, intended = x.packet(), y.packet()
    tx = transport @ (x.s @ j)
    tj = transport @ j
    sx = y.s @ tj
    inputs = run_path(str(BED10 / "targets.py"))
    basis = inputs["packet_columns"](1, 6, [1, 2, 3])
    ref = basis.T @ inputs["reference"](1, 6, 5) @ basis
    assert eigvalsh(ref, basis.T @ basis)[0] > .16
    # Compare actual child vectors with independent profile evaluations.
    m = y.m
    b = min(x.b, y.b)*np.array([power_remainder(int(a), x.b) for a in y.a])
    parent = (b*np.ceil(abs(m)*sqrt(x.p/y.p)/b).astype(int)-(-abs(m) % b))
    l = (parent+x.b-1)//x.b
    coarse = parent-x.b*(l//2)
    for samples, source, denom, factor in (
        (tj, parent, np.ones_like(m), 1), (tx, coarse,
           np.array([valuation(int(a), 2) % x.d != 0 for a in y.a]), 2)):
        formula = []
        for r in (1, 2, 3):
            ok = ((x.scale*parent)**2 >= x.p) & ((x.scale*parent)**2 < 144*x.p)
            ok &= (r*r*x.p <= (x.scale*source)**2) & ((x.scale*source)**2 < 4*r*r*x.p)
            formula.append(y.mass*CHI[abs(m) % 5]*sqrt(r*x.p/(x.scale*factor))*denom*ok/source)
        assert peak(samples-np.column_stack(formula)) < 1e-13
    # The commutator's principal mask is measured independently of either path.
    mask = np.array([a % 2 == 0 and valuation(int(a), 2) % x.d == 0 for a in y.a])
    assert abs(mask.mean()-(y.d-1)//x.d/y.d) < 1e-14
    correction = mask[:, None]*y.packet(2)
    if dense:
        vals, vecs = y.dense()
        # Every marked input, before restriction to packets. Compress only
        # after taking the absolute value of each FULL spectral operator.
        src_val, src_vec = x.dense()
        def positive(values, vectors, positions):
            v = vectors[positions]
            return (v*(1+abs(values))) @ v.T
        gx = positive(src_val, src_vec, x.t)
        gy = positive(vals, vecs, y.t)
        def size(matrix):
            a = matrix.toarray()
            return sqrt(top(a.T @ gy @ a, gx))
        size_t = size(transport)
        size_comm = size(transport @ x.s-y.s @ transport)
        assert size_t <= sqrt(1+log(y.p))*norm(transport.toarray(), 2)
        assert size_comm <= 2*sqrt(1+log(y.p))*norm(transport.toarray(), 2)
        print(f"  all marked inputs, positive operator norms   T={size_t:.9f}   square={size_comm:.9f}")
    for name, small in (("state", tj-intended), ("square", tx-sx)):
        columns = y.full(small)
        derivative = y.derivative(small)
        independent = SCORER["apply_d"](columns, y.b)
        assert peak(derivative-independent) < 1e-11
        del independent
        lo, hi = SCORER["norm_bounds"](columns, derivative, ref)
        h = gram(small, small)
        q = gram(small, derivative[y.t])
        mm = gram(derivative, derivative)
        lower = max(top(h+q, ref), top(h-q, ref), top(h+mm/log(y.p), ref))
        upper = top(h, ref)+sqrt(top(h, ref)*top(mm, ref))
        assert abs(lo*lo-lower)+abs(hi*hi-upper) < 1e-10
        off = norm(derivative)**2-norm(derivative[y.t])**2
        assert off > 1e-7
        print(f"  {name:7}  norm0={sqrt(top(h, ref)):.7f}   "
              f"norm+ in [{lo:.7f},{hi:.7f}]   full D off-window Frobenius={sqrt(off):.7f}")
        if dense:
            z = vecs.T @ columns
            exact = sqrt(top(gram(z, (1+abs(vals[:, None]))*z), ref))
            assert peak(vecs @ (vals[:, None]*z)-derivative) < 1e-10
            assert lo-1e-11 <= exact <= hi+1e-11
            print(f"           exact spectral calculation {exact:.9f}")
        del derivative, columns
    extra = tx-sx+correction
    print(f"  square after removing predicted omitted layers   norm0="
          f"{sqrt(top(gram(extra, extra), ref)):.7f}")
    for name, before, after in (("state", j, tj), ("genuine image", x.s @ j, tx)):
        diff = gram(after, y.derivative(after)[y.t])-gram(before, x.derivative(before)[x.t])
        print(f"  {name:13} signed Gram gap per G {peak(eigvalsh(diff, ref)):.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    compare(Level(10, 1201, 16), Level(20, 1601, 16), True)
    source, target = Level(10, 133201, 1), Level(20, 462401, 1)
    compare(source, target)
    compare(target, source)
    compare(source, Level(10, 460301, 1))
    print("PASS  two incidence constructions, unweighted cosets, independent packet profiles")
    print("PASS  full angular derivative, positive norm enclosures and dense spectral oracle")
