"""Finite shell oracles and a direct two-index calculation for the six-vector test."""

from fractions import Fraction as Q
from math import gcd, isqrt, lcm, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigvalsh, norm


def adj(x):
    return x.conj().T


def peak(x):
    return abs(x).max()


def constants():
    # Bound ln(n) from above by powering out 2, then a short atanh series.
    def upper(y):
        x = (y-1)/(y+1)
        assert 0 <= x <= Q(1, 3)
        return 2*(sum(x**j/j for j in range(1, 23, 2))+x**23/(23*(1-x*x)))

    def log_upper(n):
        exponent = n.bit_length()-1
        return exponent*upper(Q(2))+upper(Q(n, 2**exponent))

    beta = 0
    for p in (2, 3, 5, 7, 11, 9239):
        x = Q(10**7, isqrt(p*10**14))
        beta += log_upper(p)*(x+(1-Q(1, p))*x/(1-x)**2)
    assert beta < Q("13.58") and 2*log_upper(12)+100+beta < 120
    # t=min(log x,log x')>=1, m<=38t. Each weighted mesh and sqrt(100LE)
    # is bounded by exp(-5*10^11 t) from the record inequalities.
    c = 25
    a = 8*c*(1+12)**2
    assert a == 33800 and 22*12 < c*c and Q(12**3-1, 3) < c*c
    # sqrt(bar h+2 bar h') <= sqrt(bar h)+2 sqrt(bar h')
    mesh_factor = a*(3*(1+log_upper(12))+1+4*2+1+beta)+3*c
    assert mesh_factor < 10**7
    # exp(-5*10^11 t)*m^2 <= 38^2/2^100, by monotonicity on [1,infinity).
    tiny = Q(1, 10**12)
    assert 10**7*38**2*Q(1, 2**100) < tiny
    assert Q(2*c*c, 4) < 10**7
    # For q>0 we have d<=5m and q>=1/(2d), so sqrt(epsilon2')/sqrt(q)<.01.
    assert 10*tiny**2 < Q(".01")**2
    for lower, coefficient in ((Q(".16"), 28), (Q(".06"), 46)):
        assert (1+tiny)*(1+tiny+Q("120.01")) < lower*coefficient**2
        assert 2*(2*tiny)**2 < lower*Q(1, 10**10)**2
    assert Q(17, 16) > Q("1.88")**2*Q(".298631")
    assert (3*tiny)**2 < Q(".06")*Q(1, 10**10)**2
    print("PASS  rational benchmark constants beta < 13.58, K < 120, lower 1.88, upper 28 and 46")


def signed_profiles():
    chi = np.array([0, 1, 1j, -1j, -1])
    tested = 0
    for b in (10, 20, 40):
        for a in range(1, b+1):
            if b % a:
                continue
            for m in range(1, 2*a*b):
                if gcd(b, m) != 1:
                    continue
                for sign in (-1, 1):
                    # Recover the finite unit using the full phase residue.
                    residue = ((b//a)*sign*m) % (b*b)
                    z = residue//(b//a)
                    assert sign*chi[z % 5] == chi[m % 5]
                    assert (-sign*z) % (a*b) == -m % (a*b)
                    assert (b*(sign*m+a*b)//a) % (b*b) == residue
                    tested += 1
    print(f"PASS  {tested} signed unit probes, full residues and phase convention")
    # Use powers of one base so the cases in the theorem all occur.
    for source, target in ((10, 10), (10, 100), (100, 10), (100, 100)):
        for fine in range(2, target+1, 2):
            if target % fine:
                continue
            coarse = fine//2
            # At base 10 the two divisor-chain lengths are equal.
            def parent(a):
                out = 1
                for p in (2, 5):
                    s = 0
                    while a % p == 0:
                        s += 1
                        a //= p
                    out *= p**(s % (len(str(source))))
                return out
            step = parent(coarse)*min(source, target)
            period = step if target % step == 0 else 2*lcm(step, target)
            assert fine*target % period == 0 and 2*source**2 % period == 0
            def offset(m):
                return (m-target*(((m+target-1)//target)//2)) % step
            for m in range(1, 2*fine*target):
                if gcd(m, target) == 1:
                    assert offset(m+period) == offset(m)
    print("PASS  parent residues in the second path, including nontrivial doubled periods")


def local(p, m):
    # Direct additive DFT on p^(-m)Z_p / p^m Z_p. The logarithm is in units log p.
    size = p**(2*m)
    indices = np.arange(size)
    v = sum((indices % p**j == 0).astype(int) for j in range(1, 2*m+1))-m
    dft = np.exp(-2j*np.pi*((np.outer(indices, indices) % size)/size))/sqrt(size)
    # In each position shell of valuation -j, multiplicative conductor
    # exponent is the sum of complements of residue-averaging projections.
    residuals, columns = [], []
    top = 0.0
    for j in range(m+1):
        ids = np.flatnonzero(v == -j)
        units = ids//p**(m-j)
        n = len(ids)
        w = dft[:, ids]
        conductor = np.zeros((n, n))
        for d in range(m+j):
            same = (units[:, None]-units) % p**d == 0
            conductor += np.eye(n)-same/same.sum(axis=1, keepdims=True)
        residual = (j-v[:, None])*w-w @ conductor
        # The entire nonconstant part must cancel. Only the trivial shell remains.
        top = max(top, peak(residual-residual.mean(axis=1, keepdims=True)))
        residuals.append(residual.sum(axis=1)/sqrt(n))
        columns.extend(ids)
    assert len(set(columns)) == len(columns)
    q = p**(-.5)
    bound = q+(1-1/p)*q/(1-q)**2
    measured = norm(np.column_stack(residuals), 2)
    assert top < 1e-12 and measured < bound
    print(f"p={p} m={m}   full DFT size {size:4}   nontrivial error {top:.2e}   "
          f"trivial remainder norm {measured:.8f} < {bound:.8f}")


def layers():
    bed10 = run_path(str(Path(__file__).resolve().parents[2]/"10-lift-tests/checks/targets.py"))
    basis = bed10["packet_columns"](1, 6, [1, 2, 3])
    ordinary = basis.T @ basis
    g = basis.T @ bed10["reference"](1, 6, 5) @ basis
    edge = {}
    for n, z in ((2, 1j), (3, -1j), (4, -1)):
        edge[n] = log(3 if n == 3 else 2)*z*basis.T @ bed10["transfer"](n, 1, 6) @ basis
    real = g+sum(e+adj(e) for e in edge.values())
    deleted = real-edge[3]-adj(edge[3])
    witness = np.array([1, (1+.5j)/sqrt(2), 1j/sqrt(3)])
    assert abs(adj(witness) @ ordinary @ witness-17/16) < 1e-14
    assert .298630 < (adj(witness) @ g @ witness).real < .298631
    limit = (adj(witness) @ deleted @ witness).real
    assert -.105706 < limit < -.105705
    assert -.1366953963 < eigvalsh(deleted, ordinary)[0] < -.1366953962
    joint_limit = np.kron(np.diag([1, 0]), g)+np.kron(np.diag([0, 1]), deleted)
    print("Direct integral masks at k'=k^2, without sampling. No occurrence of these k is assumed.")
    print("   k    d*q      ||joint-limit||   joint min/mass   d Q(square g)   ||TZ-Z'||0")
    for k in (28, 64, 128, 256, 512):
        d, dp, side = 4*k+1, 4*k*k+1, k*k+1
        i = np.arange(dp)
        first = (i == 0)
        a = (i % d == 0)
        h = (~a).astype(float)
        z = sqrt(d)*a
        miss = a & ~first
        q = miss.mean()
        assert abs(q-((dp-1)//d)/dp) < 1e-16
        assert .5 <= d*q <= 1
        # Sum over the entire 2-axis. At other primes use the geometrical sums.
        other = sum(log(p)*(1-p**(-float(side)))/(p-1)/side for p in (3, 7, 11, 9239))
        tail = np.exp2(i-dp)
        tau = 1-(1+(1-3**(1.-side))/2)/side
        base = real+other*ordinary-tau*(edge[3]+adj(edge[3]))

        def block(s, t):
            pair = s*t
            result = pair.mean()*base+log(2)*(pair*tail).mean()*ordinary
            for jump in (1, 2):
                coeff = 1-tail[jump:]
                result -= (s[:-jump]*t[jump:]*coeff).sum()/dp*edge[2**jump]
                result -= (t[:-jump]*s[jump:]*coeff).sum()/dp*adj(edge[2**jump])
            return result
        joint = np.block([[block(s, t) for t in (h, z)] for s in (h, z)])
        assert peak(joint-adj(joint)) < 1e-13
        mass = np.kron(np.diag([h.mean(), (z*z).mean()]), ordinary)
        ev = eigvalsh(joint, mass)
        assert ev[0] < 0 < ev[1]
        sq = d*(adj(witness) @ block(miss, miss) @ witness).real
        gap = norm(joint-joint_limit, 2)
        distance = sqrt(((z-sqrt(dp)*first)**2).mean())
        assert abs(distance**2-(d*a.mean()+1-2*sqrt(d/dp))) < 1e-12
        assert abs(sq-limit)*k < 3 and gap*sqrt(k) < 3
        print(f"{k:4d}  {d*q:.6f}    {gap:12.8f}   {ev[0]:13.9f}    {sq:12.9f}    {distance:.8f}")
    print(f"limit                                {eigvalsh(deleted, ordinary)[0]:.9f}"
          f"    {limit:12.9f}    {sqrt(2):.8f}")
    print("PASS  both orientations of the masked edges, six-column inertia and normalized differences")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    constants()
    signed_profiles()
    for prime, exponent in ((2, 4), (3, 3), (5, 2)):
        local(prime, exponent)
    layers()
