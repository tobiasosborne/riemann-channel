"""5c finite control with changing unit densities and two orders of adding primes."""

from itertools import combinations
from math import gcd, isqrt, log, sqrt

import numpy as np
from scipy.linalg import eigvalsh

from targets import packet_columns, reference


class Level:
    """Squarefree synthetic modulus, fixed real window [1,6)."""

    def __init__(self, b, p):
        assert (p-1) % (b*b) == 0 and 12*b < isqrt(p)
        assert all(p % i for i in range(2, isqrt(p)+1))
        assert all(b % (i*i) for i in range(2, isqrt(b)+1))
        self.b, self.p = b, p
        self.div = [a for a in range(1, b+1) if b % a == 0]
        self.density = sum(gcd(i, b) == 1 for i in range(b))/b
        self.mass = p**(-.25)/sqrt(2*len(self.div)*self.density)


def parents(source, target, a, m):
    """Pull a batch of positive target labels back, recording killed rows by 0."""
    assert target.b % source.b == 0
    # For nested squarefree moduli the common divisor retains the old exponents.
    parent = gcd(a, source.b)
    step = parent*source.b
    # Distinct primes keep nonzero samples off every real block boundary.
    block = np.fromiter((isqrt(int(z)**2*source.p//target.p)//step for z in m),
                        dtype=np.int64, count=len(m))
    r = block*step + m % step
    assert np.all((r-m) % 5 == 0)
    assert np.all((m == 0) | (np.gcd(r, source.b) == 1))
    r[(r*r < source.p) | (r*r >= 36*source.p)] = 0
    return parent, r


def samples(record, m):
    # Signs contribute identically because chi is odd. The surviving phase
    # chi(m) is common to all routes at a given row and cancels in the Gram.
    r = np.arange(1, 4)
    x2 = m[:, None]**2
    fit = (r*r*record.p <= x2) & (x2 < 4*r*r*record.p)
    return record.mass*np.sqrt(r*record.p)*fit/np.maximum(m[:, None], 1)


def factor(source, target):
    return ((source.p/target.p)**.25
            * sqrt(len(source.div)*source.density/(len(target.div)*target.density)))


def diamond(primes, gram):
    source, a, b, end = [Level(mod, p) for mod, p in zip((5, 65, 85, 1105), primes)]
    direct = factor(source, end)
    assert abs(source.mass*direct/end.mass-1) < 1e-14
    pairs = list(combinations(("direct", "via13", "via17", "target"), 2))
    scores = {pair: np.zeros((3, 3)) for pair in pairs}
    rows = 0
    for lo in range(isqrt(end.p)+1, isqrt(36*end.p)+1, 32768):
        m = np.arange(lo, min(lo+32768, isqrt(36*end.p)+1))
        m = m[np.gcd(m, end.b) == 1]
        rows += 2*len(end.div)*len(m)
        encoded = samples(end, m)
        # All eight final divisor layers, both signs. No projection at a vertex.
        for d in end.div:
            old, r = parents(source, end, d, m)
            routes = {"direct": direct*samples(source, r), "target": encoded}
            for name, mid in (("via13", a), ("via17", b)):
                inter, u = parents(mid, end, d, m)
                root, v = parents(source, mid, inter, u)
                mass = factor(source, mid)*factor(mid, end)
                assert root == old and abs(mass/direct-1) < 1e-14
                assert np.all(v[u == 0] == 0)
                routes[name] = mass*samples(source, v)
            for i, j in pairs:
                diff = routes[i]-routes[j]
                scores[i, j] += 2*diff.T @ diff
    print(f"levels {primes}  signed target rows {rows}")
    for pair, matrix in scores.items():
        ordinary = sqrt(eigvalsh(matrix, gram)[-1])
        assert ordinary > 0
        # I <= I+|D| <= (1+log P) I on the entire final translate space.
        print(f"  {pair[0]:6s} vs {pair[1]:6s}  terminal {ordinary:.8f}  "
              f"positive upper bound {ordinary*sqrt(1+log(end.p)):.8f}")
    wrong = (source.p/end.p)**.25*sqrt(len(source.div)/len(end.div))
    assert abs(wrong/direct-sqrt(192/221)) < 1e-14


def check():
    p = packet_columns(1, 6, [1, 2, 3])
    gram = p.T @ reference(1, 6, 5) @ p
    assert eigvalsh(gram)[0] > 0
    for primes in ((40151, 16071901, 16068401, 923094901),
                   (640151, 256035001, 256328551, 14410537051)):
        diamond(primes, gram)
    print("PASS  both orders, all marked rows, zero extension and telescoping masses")
    print(f"PASS  relative amplitude loss without density correction {1-sqrt(192/221):.10f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check()
