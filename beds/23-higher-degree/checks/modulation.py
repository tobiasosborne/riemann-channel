"""Reproduce the direct-prime versus explicit-formula check from the second review.

This is a truncated numerical comparison. Nothing in the construction reads
the zeros below. There is no certified remainder bound in this diagnostic.
"""

from math import exp, isqrt, log, sqrt

import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre


def ordinates():
    def z(x):
        return float(mp.siegelz(x))
    zeros = []
    with mp.workdps(23):
        left = z(10)
        for x in np.arange(10.125, 721, .125):
            right = z(x)
            if right*left < 0:
                zeros.append(brentq(z, x-.125, x, xtol=5.e-13))
            left = right
        assert len(zeros) == mp.nzeros(721) == 430
    return np.array(zeros)


def bump(t):
    s = (t-.02)/.96
    return np.where((s > 0) & (s < 1), np.exp(4.-1./np.maximum(s*(1.-s), 1e-8)), 0.)


def compare(zeros, u, z, order, cutoff):
    delta = exp(-u/4)
    t, w = roots_legendre(order)
    t = (t+1)/2.
    v = u + delta*t
    # The bump normalization cancels in the quotients.
    base = w*delta*.5*bump(t)
    osc = base*np.exp(-1j*z*(v-u))
    norm = base @ np.exp(v/2)
    main = osc @ np.exp(v/2)
    other_pole = osc @ np.exp(-v/2)
    arch = -osc @ (np.exp(-v/2)/(1.-np.exp(-2.*v)))
    use = zeros[zeros <= cutoff]
    zeta = 2*np.cos(use[:, None]*v[None, :]).sum(axis=0) @ osc
    upper = int(exp(u+delta))
    first, higher = 0j, 0j
    for p in range(2, upper+1):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        n = p
        while n <= upper:
            dv = log(n)-u
            if 0 < dv < delta:
                term = log(p)/sqrt(n)*bump(dv/delta)*np.exp(-1j*z*dv)
                if n == p:
                    first += term
                else:
                    higher += term
            n *= p
    discrepancy = abs(main + other_pole + arch - zeta - higher - first)/norm
    return discrepancy, abs(higher)/norm


def run():
    zeros = ordinates()
    print(f"{len(zeros)} positive ordinates and their reflections, independent prime sums")
    print("   u    real modulation      error to 570    error to 720     higher powers")
    totals = []
    for u in (2.03, 3., 4.7):
        for z in (0., 14.134725+.01j, -53.3-.01j, 130+.01j):
            early, _ = compare(zeros, u, z, 420, 570)
            late, higher = compare(zeros, u, z, 320, 720)
            totals.append((early, late, higher))
            print(f"{u:5.2f} {z.real:15.6f}  {early:15.3e} {late:15.3e} {higher:16.3e}")
    assert max(x[1] for x in totals) < 5e-9
    assert min(x[2] for x in totals) > .001
    print("PASS  modulated positive and negative frequencies and higher powers")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
