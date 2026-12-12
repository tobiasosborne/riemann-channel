"""Bernstein certificates for two joint spans, uniformly for k >= 28."""

from fractions import Fraction as Q
from math import comb

import numpy as np

from certificate import SCALE, ZERO, log_int, matrices, mid_rad, zeros

# Entry n-1 describes the divisor mask for the new group supported on [n,7).
MASKS = [{}, {2: 0}, {3: 0}, {2: 1}, {5: 0}, {2: 0, 3: 0}]
PRIMES = (2, 3, 7, 11, 9239)
DEGREE = 6


def bernstein(j, degree, power):
    """Coefficient j of t^degree (4-3t^2)^power on 0 <= t <= 3/16."""
    def monomial(d):
        assert 0 <= d <= DEGREE
        return Q(3, 16)**d * Q(comb(j, d), comb(DEGREE, d))

    assert power in (0, 1)
    if power == 0:
        return monomial(degree)
    return 4*monomial(degree) - 3*monomial(degree+2)


def weight(j, left, right, prime=0, shift=0):
    """prime=0 for R, positive prime with shift=0 for its extra diagonal."""
    common = left.keys() & right.keys()
    fixed = left.keys() | right.keys()
    if any(left[p] + (shift if p == prime else 0) != right[p] for p in common):
        return Q(0)
    if prime in right and right[prime] < shift:
        return Q(0)
    degree = len(fixed) - len(common)
    power = int(2 not in fixed)
    if prime and not shift:
        if prime in fixed:
            return Q(0)
        return bernstein(j, degree+2, power-int(prime == 2))/(prime-1)
    mass = bernstein(j, degree, power)
    if shift and prime not in fixed:
        mass -= (shift+Q(1, prime-1))*bernstein(j, degree+2, power-int(prime == 2))
    return mass


def certify(a):
    """Propose integer L, check A - LL^T strictly diagonally dominant and positive."""
    mid, rad = mid_rad(a)
    aux = mid.astype(float)/float(2*SCALE) - 1e-8*np.eye(len(a))
    l = np.linalg.cholesky(aux)
    scale = 10**13
    cols = np.array([round(float(x)*scale) for x in l.flat], dtype=object).reshape(l.shape)
    residual = mid*scale**2 - (cols @ cols.T)*(2*SCALE)
    assert all(2*residual[i, i] > sum(abs(residual[i])) + sum(rad[i])*scale**2
               for i in range(len(a)))


def check(resolution):
    w, r, edges = matrices(resolution, 7*resolution)
    cells = np.tile(np.arange(resolution, 7*resolution), 2)
    if resolution == 6:
        groups = {i: cells >= 6*(i+1) for i in range(6)}
        size = 126
    else:
        # Union of output ranges [b,7b/6) for b a multiple of the group index.
        assert resolution == 12
        indices = (1, 2, 3, 6)
        groups = {n-1: np.logical_or.reduce([(cells >= 12*b) & (cells < 14*b)
                                             for b in indices if b % n == 0])
                  for n in indices}
        size = 70
    forward = {n: np.where(cells[:, None] < cells[None, :], edge, ZERO)
               for n, edge in edges.items()}
    for n, t in forward.items():
        assert all(x.lo == y.lo and x.hi == y.hi
                   for x, y in zip((t+t.T).flat, edges[n].flat))
    diagonals = {}
    for p in PRIMES:
        a = zeros(len(w))
        np.fill_diagonal(a, [log_int(p)*Q(1, int(i*(i+1))) for i in cells])
        diagonals[p] = a

    def block(j, i, l):
        left, right = MASKS[i], MASKS[l]
        ix = np.ix_(groups[i], groups[l])
        a = r[ix]*weight(j, left, right)
        if i == l:
            a = a - w[ix]*Q(1, 100)
        for p in PRIMES:
            c = weight(j, left, right, p)
            if c:
                a = a + diagonals[p][ix]*c
        for n, t in forward.items():
            p, d = (2, 2) if n == 4 else (n, 1)
            a = a - t[ix]*weight(j, left, right, p, d)
            a = a - t.T[ix]*weight(j, right, left, p, d)
        return a

    for j in range(DEGREE+1):
        a = np.block([[block(j, i, l) for l in groups] for i in groups])
        assert a.shape == (2*size, 2*size)
        certify(a)
        print(f"PASS  N={resolution}  Bernstein coefficient {j} of 6 exceeds 0.01 I "
              f"on {size} complex columns")


def tails():
    # Each same-index or shift factor dropped from a normalized block is bounded
    # by 4 * max(p**(low+d-ell), p**(d-ell)/(p-1)), low <= 1 at 2, else 0.
    # ell>=113 at 2, >=29 elsewhere. Use norm <= 1 for every transfer.
    tail = ZERO
    for p in PRIMES:
        for d in range(3 if p == 2 else 2 if p == 3 else 1):
            bound = Q(1, p**((112 if p == 2 else 29)-d))
            tail = tail + log_int(p)*bound*(4 if d == 0 else 8)
    assert 6*tail.hi < SCALE//10**10
    print("PASS  joint norm cost of the dropped prime tails < 1e-10")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the certificates")
    check(6)
    check(12)
    tails()
