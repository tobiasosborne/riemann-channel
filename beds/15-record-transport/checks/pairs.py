"""Bounds for both six-column tests, including the last incomplete copy."""

from fractions import Fraction as Q
from math import log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import block_diag, eigh, eigvalsh


def certify():
    # Bed 14 defects supplies the certified triple, two-column and missing-layer
    # eigenvalue bounds. All new inequalities below use rational arithmetic.
    logs = run_path(str(Path(__file__).resolve().parents[2] /
                        "10-lift-tests/checks/grid_bound.py"))["logs"]
    l2, l3 = logs(2)[1], logs(3)[1]
    assert l2 < Q(".6932") and l3 < Q("1.099")
    assert Q(".578")**2 > Q(1, 3) and Q(".708")**2 > Q(1, 2)
    other = sum(logs(p)[1]/(p-1) for p in (3, 7, 11, 9239))
    assert other < Q("1.12")
    # n = ceil(d'/d). Bound the last layer's weight per selected layer
    # using the smaller count (n-1) when the bottom layer is excluded.
    tail = l2/(1-Q(1, 2**113))
    for last, count in ((113, 1), (4, 1), (3, 2)):
        assert tail/(2**last*count) < Q(".0434")
    for last, count in ((2, 3), (1, 4)):
        assert tail/(2**last*count) < Q(".0867")
    # t=min(k,k')>=28. Multiplying the mesh terms by sqrt(2*(4t+1))
    # costs less than t for every such t.
    tiny = Q(1, 10**10)
    assert 8*28+2 < 28**2
    assert 2*Q(1, 10**12)/28 < Q(1, 10**12)
    assert 2*(2*Q(1, 10**12))*2 + Q(1, 10**24) + Q(1, 10**12) < tiny
    for cap, length in ((Q(".0434"), 29), (Q(".0867"), 86)):
        assert cap + (other+Q(3, 2)*l3*Q(".578"))/length + tiny < Q(".115")
    assert Q("-.1366953962") + Q(".115") < Q("-.021")*(1+tiny)
    print("PASS  normalized difference within 0.115 of the form without 2")
    print("PASS  a common direction has terminal Rayleigh quotient below -0.021")
    z = l2*(Q(".708")+Q(1, 2))
    r = Q(2, 113)
    loss = l2/2 + 2*z*(1+Q(3, 113))
    assert z < Q(".839") and loss < Q("2.07")
    assert Q(".16")*(1-r) - Q("2.07")*r - tiny > Q(".120")
    assert (2*Q(".839"))**2*r < (Q(".224")-tiny)**2
    assert Q(".46")-tiny > Q(".459")
    assert Q(".120")*Q(".459") > Q(".224")**2
    print("PASS  five positive directions by the two-block lower bound")
    assert (1+tiny)*(1+tiny+120+tiny) < Q("11.01")**2
    assert Q(".707")**2 < Q(1, 2)
    assert Q(".707")*(1-tiny)-tiny > Q("11.01")/16
    print("PASS  full commutator norm above 1/16 whenever k' > k")


def comparisons():
    # Independent quadrature for the real part. Sum every endpoint on the
    # target 2-axis instead of using the bounds on the last copy.
    bed = run_path(str(Path(__file__).resolve().parents[2] /
                       "10-lift-tests/checks/targets.py"))
    basis = bed["packet_columns"](1, 6, [1, 2, 3])
    mass = basis.T @ basis
    g = basis.T @ bed["reference"](1, 6, 5) @ basis
    t = {n: z*log(3 if n == 3 else 2)*basis.T @ bed["transfer"](n, 1, 6) @ basis
         for n, z in ((2, 1j), (3, -1j), (4, -1))}
    without = g+sum(t[n]+t[n].conj().T for n in (2, 4))
    eigen, vectors = eigh(without, mass)
    assert -.1366953963 < eigen[0] < -.1366953962
    neg = vectors[:, 0]
    print("Comparison integrals only, conditional on the indicated exponents")
    print(" k   k'  copies  last  min(TX,TY)  min(TX,S'TJ)  worst fixed-vector value")
    for k, kp in ((113, 28), (28, 28), (28, 29), (28, 57), (28, 85),
                  (28, 113), (28, 784), (113, 114)):
        d, dp, ell = 4*k+1, 4*kp+1, kp+1
        i = np.arange(dp)
        a = i % d == 0
        h = (~a).astype(float)
        o = a & (i > 0)
        tail = np.exp2(i-dp)
        other = sum(log(p)*(1-p**(-float(ell)))/((p-1)*ell) for p in (3, 7, 11, 9239))
        shift = (1.5-.5*3.**(-kp))/ell
        base = without+other*mass+shift*(t[3]+t[3].conj().T)

        def integral(l, r):
            shared = l*r
            result = shared.mean()*base + log(2)*(shared @ tail)/dp*mass
            for j in (1, 2):
                result -= ((l[:-j]*r[j:]) @ (1-tail[j:]))/dp*t[2**j]
                result -= ((r[:-j]*l[j:]) @ (1-tail[j:]))/dp*t[2**j].conj().T
            return result

        lows = []
        values = []
        for mask in (a, o):
            if not mask.any():
                lows.append("     n/a   ")
                continue
            z = mask/sqrt(mask.mean())
            q = integral(z, z)
            value = (neg.conj() @ q @ neg).real
            assert value < -.021
            values.append(value)
            joint = np.block([[integral(h, h), integral(h, z)], [integral(z, h), q]])
            ev = eigvalsh(joint, block_diag(h.mean()*mass, mass))
            assert ev[0] < -.021 and ev[1] > 0
            lows.append(f"{ev[0]:11.7f}")
        print(f"{k:3} {kp:4} {a.sum():6} {dp-i[a][-1]:5}  {lows[0]}  {lows[1]}  {max(values):12.7f}")
    print("PASS  five positive and one negative on each applicable integral")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    certify()
    comparisons()
