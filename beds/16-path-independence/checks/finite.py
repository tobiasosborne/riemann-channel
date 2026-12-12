"""Independent finite diamonds. Only the arithmetic reference and scorer are imported."""

from itertools import combinations
from math import gcd, isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import fft, ifft
from scipy.linalg import eigh, eigvalsh
from scipy.sparse import csr_matrix

BED10 = Path(__file__).resolve().parents[2] / "10-lift-tests/checks"
SCORE = run_path(str(BED10 / "transport.py"))
CELLS = run_path(str(BED10 / "targets.py"))
CHI = np.array([0, 1, 1j, -1j, -1])


def valuation(n, p):
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def peak(a):
    return float(abs(a).max(initial=0))


def top(a, g):
    return sqrt(max(0., eigvalsh((a+a.conj().T)/2, g)[-1]))


class Level:
    """A synthetic orbit with B supported on 2 and 5, using [1,12)/scale."""

    def __init__(self, b, p, scale):
        assert all(p % i for i in range(2, isqrt(p)+1)) and (p-1) % (b*b) == 0
        assert (24*b)**2 < p*scale**2 and b % 10 == 0
        self.b, self.p, self.scale = b, p, scale
        self.div = [i for i in range(1, b+1) if b % i == 0]
        self.mass = p**(-.25)/sqrt(2*len(self.div)*.4)
        self.index = {}
        labels = []
        for m in range(1, isqrt(144*p)//scale+1):
            if gcd(m, b) > 1 or not p <= (scale*m)**2 < 144*p:
                continue
            for a in self.div:
                for r in (-m, m):
                    self.index[a, r] = len(labels)
                    labels.append((a, r, r*pow(a, -1, p) % p))
        self.a, self.r, self.t = np.array(labels).T
        assert len(set(self.t)) == len(self.t)
        centered = (self.t*b+p//2) % p-p//2
        assert np.all(centered == b//self.a*self.r)
        self.n = len(labels)

    def packet(self):
        y = self.scale*abs(self.r)/sqrt(self.p)
        factor = self.mass*CHI[self.r % 5]*np.sign(self.r)*sqrt(self.scale)
        return factor[:, None]*np.column_stack(
            [sqrt(j)/y*((j <= y) & (y < 2*j)) for j in (1, 2, 3)])

    def cell_samples(self, n):
        # Coordinates at the rescaled window. Direct evaluation on each label.
        y = self.scale*abs(self.r)/sqrt(self.p)
        k = (n*y).astype(int)
        data = (self.mass*CHI[self.r % 5]*np.sign(self.r)
                * np.sqrt(self.scale*k*(k+1)/n)/y)
        return csr_matrix((data, (np.arange(self.n), k-n)), shape=(self.n, 11*n))

    def height(self):
        # Reconstruct the multiplier from the nearest root and its order.
        angle = np.arange(self.p)*pow(self.b, -1, self.p) % self.p
        near = (self.b**2*angle+self.p//2)//self.p
        distance = abs(self.b**2*angle-near*self.p)/(self.b**2*self.p)
        order = self.b**2//np.gcd(near, self.b**2)
        a = np.zeros(self.p)
        a[1:] = np.log(sqrt(self.p)*order[1:]*distance[1:])
        assert peak(a[self.t]-np.log(abs(self.r)/sqrt(self.p))) < 1e-12
        return a

    def dense_positive(self):
        ids = np.arange(self.p)
        f = np.exp(2j*np.pi*((np.outer(ids, ids) % self.p)/self.p))/sqrt(self.p)
        h = self.height()
        d = np.diag(h)+f.conj().T @ (h[:, None]*f)
        assert peak(d.imag) < 1e-12
        eig, vec = eigh(d.real)
        assert eig[0] < 0 < eig[-1]
        # Restrict only after forming the absolute value on every translate.
        v = vec[self.t]
        return (v*(1+abs(eig))) @ v.T


def children(x, y):
    """Enumerate all target points in a source block, going FORWARDS."""
    common = gcd(x.b, y.b)
    rows, cols = [], []
    copies = [a for a in y.div if all(valuation(a, p) % (1+valuation(x.b, p)) == 0
                                      for p in (2, 5))]
    for (a, r), col in x.index.items():
        size = a*common
        base = (abs(r)//size)*size
        lo, hi = (isqrt(s*s*y.p//x.p) for s in (base, base+size))
        # A source offset may occur zero, one or several times in this interval.
        start = lo+1+(abs(r)-lo-1) % size
        for mult in copies:
            if y.b % (a*mult):
                continue
            for z in range(start, hi+1, size):
                row = y.index.get((a*mult, z if r > 0 else -z))
                if row is not None:
                    rows.append(row)
                    cols.append(col)
    assert len(set(rows)) == len(rows)
    return csr_matrix((np.ones(len(rows), dtype=int), (rows, cols)), shape=(y.n, x.n))


def backwards(path, matrix):
    """Test the multiplied matrices by a separate end-to-start integer recursion."""
    first, last = path[0], path[-1]
    result = np.full(last.n, -1)
    for (a, r), row in last.index.items():
        m = abs(r)
        for x, y in reversed(list(zip(path, path[1:]))):
            a = 2**(valuation(a, 2) % (1+valuation(x.b, 2))) * (
                5**(valuation(a, 5) % (1+valuation(x.b, 5))))
            d = a*min(x.b, y.b)
            j = isqrt((m*m*x.p-1)//(d*d*y.p))+1
            prev = j*d-(-m % d)
            assert gcd(prev, x.b) == 1 and (m-prev) % 5 == 0
            assert (j-1)**2*d*d*y.p < m*m*x.p <= j*j*d*d*y.p
            m = prev
            if not x.p <= (x.scale*m)**2 < 144*x.p:
                break
        else:
            result[row] = first.index[a, m if r > 0 else -m]
    assert np.all(matrix.data == 1)
    assert np.array_equal(np.diff(matrix.indptr), result >= 0)
    assert np.array_equal(result[result >= 0], matrix.indices)
    return result


def route(path):
    arrows = children(*path[:2])
    mass = 1.
    for j, (x, y) in enumerate(zip(path, path[1:])):
        if j:
            arrows = children(x, y) @ arrows
        mass *= (x.p/y.p)**.25*sqrt(len(x.div)/len(y.div))
    assert abs(mass-path[-1].mass/path[0].mass) < 2e-15
    parents = backwards(path, arrows)
    return arrows*mass, parents


def score(y, residual, ref):
    # Every component of D is kept for the scorer.
    x = np.zeros((y.p, 3), complex)
    x[y.t] = residual
    h = y.height()
    dx = np.empty_like(x)
    for j, v in enumerate(x.T):
        dx[:, j] = h*v+fft(h*ifft(v, norm="ortho"), norm="ortho")
    assert peak(dx-SCORE["apply_d"](x, y.b)) < 1e-10
    lo, hi = SCORE["norm_bounds"](x, dx, ref)
    off = np.linalg.norm(dx)**2-np.linalg.norm(dx[y.t])**2
    assert off > 1e-9
    return lo, hi, sqrt(off)


def diamond(levels, dense=False):
    x, a, b, y = levels
    print("B,P =", [(z.b, z.p) for z in levels], "window [1,12)/", x.scale)
    print("marked counts", [z.n for z in levels])
    paths = {"23": (x, a, y), "32": (x, b, y), "6": (x, y)}
    maps = {key: route(path) for key, path in paths.items()}
    for key, (action, live) in maps.items():
        print(f"  {key:2}  live rows={action.nnz:6}  live parents={len(set(live)-{-1}):6}")
    # Introduce the packets and independent reference only AFTER all maps.
    u = x.packet()
    assert np.linalg.matrix_rank(u) == 3
    basis = CELLS["packet_columns"](1, 6, [1, 2, 3])
    ref = basis.T @ CELLS["reference"](1, 6, 5) @ basis
    assert eigvalsh(ref, basis.T @ basis)[0] > .16 and ref[0, 1].imag < 0
    r6 = CELLS["refine"](1, 12, 6)
    for factor, z in ((1, x), (2, a), (3, b), (6, y)):
        refine = CELLS["refine"](1, 12, factor)
        more = CELLS["refine"](factor, 12*factor, 6//factor)
        assert peak(more @ refine-r6) < 1e-14
        assert peak(z.cell_samples(factor) @ refine-z.cell_samples(1).toarray()) < 1e-13
        assert peak(z.cell_samples(factor) @ CELLS["packet_columns"](
            factor, 12*factor, [1, 2, 3])-z.packet()) < 1e-13
    if dense:
        gx, gy = x.dense_positive(), y.dense_positive()
    for left, right in combinations(maps, 2):
        t1, p1 = maps[left]
        t2, p2 = maps[right]
        diff = t1-t2
        w = diff @ u
        lo, hi, off = score(y, w, ref)
        print(f"  {left}-{right:2}  different rows={sum(p1 != p2):6}  "
              f"packet norm+ in [{lo:.7f},{hi:.7f}]   D off window={off:.7f}")
        if dense:
            exact = top(w.conj().T @ gy @ w, ref)
            full = top(diff.T @ (gy @ diff.toarray()), gx)
            assert lo-1e-10 <= exact <= hi+1e-10
            print(f"         dense spectral packet norm={exact:.8f}   all inputs={full:.8f}")
    # Nonmonotone orientation and repeated legs also have to match the row oracle.
    for path in ((y, b, x), (x, y, a, b), (a, b, x, y, a, b)):
        route(path)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    # Use Bed 10's four small primes for a direct cross-check of all three scores.
    diamond([Level(b, p, 14) for b, p in ((10, 701), (20, 1201), (10, 1301), (20, 1601))],
            dense=True)
    diamond([Level(b, p, 1) for b, p in (
        (10, 57601), (20, 232801), (10, 460301), (40, 921601))])
    print("PASS  forward blocks, backward integer parents, dead rows, mass and subdivision")
    print("PASS  all three full derivative comparisons and small dense spectral oracles")
