"""Evaluate the extra operation by its rank-one factors on synthetic levels."""

from math import exp, gcd, isqrt, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np

CHARS = run_path(str(Path(__file__).resolve().parents[2]/"09-dilation/checks/clock.py"))["CHARACTERS"]


def check(p):
    b = 35
    assert (p-1) % (b*b) == 0 and all(p % j for j in range(2, isqrt(p)+1))
    divs = [j for j in range(1, b+1) if b % j == 0]
    mu = sum(gcd(j, b) == 1 for j in range(b))/b
    h = b/sqrt(p)
    height = exp(3+sqrt(log(4)))
    assert 2*height*h < 1
    m = np.arange(1, isqrt(36*p)+1)
    m = m[(np.gcd(m, b) == 1) & (m*m >= p)]
    x = m/sqrt(p)
    r = np.array([1., 2., 3.])
    f = np.sqrt(r)/x[:, None]*((r <= x[:, None]) & (x[:, None] < 2*r))
    lam = sqrt(p)/(2*len(divs)*mu)
    labels = np.concatenate([(sign*pow(d, -1, p)*m) % p for d in divs for sign in (-1, 1)])
    assert len(np.unique(labels)) == len(labels)
    t = labels*pow(b, -1, p) % p
    near = (t*b**2+p//2)//p
    order = b**2//np.gcd(near, b**2)
    gap = abs(t*b**2-near*p)/(p*b**2)
    inverse = 1/(sqrt(p)*order*gap)
    assert np.max(abs(inverse-np.tile(1/x, 2*len(divs)))) < 1e-14
    # The window is much larger than the packet support. Keep the missing
    # directions in the rank-one exponential and in the operator norm.
    all_m = np.arange(1, int(height*sqrt(p))+1)
    all_m = all_m[(np.gcd(all_m, b) == 1) & (all_m*height >= sqrt(p))]
    vacuum_norm2 = len(all_m)*2*len(divs)/p
    vacuum_inverse2 = np.sum(p/all_m**2)*2*len(divs)/p
    trace_b = lam*np.sum(sqrt(p)/all_m)*2*len(divs)/p
    op = trace_b+lam*sqrt(vacuum_norm2*vacuum_inverse2)
    assert op < 4*height
    print(f"P={p}, window H={height:.5f}, correction norm {op:.7f}")
    for q in (1, 5, 7):
        chi = np.array(CHARS[q])
        odd = int(chi[-1] == -1)
        res = np.concatenate([sign**odd*chi[(sign*m) % q]
                              for d in divs for sign in (-1, 1)])
        coeff = p**(-.25)/sqrt(2*len(divs)*mu)
        u = coeff*res[:, None]*np.tile(f, (2*len(divs), 1))
        v = u.sum(axis=0)/sqrt(p)
        w = (inverse @ u)/sqrt(p)
        correction = lam*(np.outer(v.conj(), w)+np.outer(w.conj(), v))
        # Differentiate exp(z B0)^* exp(z B0) without discarding the
        # constant vector's support outside the three packets.
        def curve(z):
            delta = np.expm1(trace_b*z)/trace_b * lam*w
            return (u.conj().T @ u + np.outer(v.conj(), delta)
                    + np.outer(delta.conj(), v)+vacuum_norm2*np.outer(delta.conj(), delta))
        tau = 1e-6
        assert np.max(abs((curve(tau)-curve(-tau))/(2*tau)-correction)) < 1e-8
        raw = chi[m % q]/(mu*sqrt(p))
        l0, l1 = (raw/x) @ f, raw @ f
        exact = np.outer(l1.conj(), l0)+np.outer(l0.conj(), l1)
        assert np.max(abs(exact-correction)) < 1e-11
        t1 = np.sqrt(r)*log(2)*(q == 1)
        t0 = .5/np.sqrt(r)*(q == 1)
        target = np.outer(t1, t0)+np.outer(t0, t1)
        err = np.max(abs(correction-target))
        assert np.max(abs(l1-t1)) < 2*h and np.max(abs(l0-t0)) < 2*h
        assert err < (12*h if q == 1 else 8*h*h)
        print(f"  q={q}  entry (1,1) {correction[0,0].real:.10f}  maximum error {err:.3e}")
        if q == 1:
            assert err < .005
            assert np.linalg.eigvalsh(correction)[0] < -.01
        else:
            assert err < .00001


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    for p in (20837251, 122507351):
        check(p)
    print("PASS  independent angles, both signs, full window, zero mode and norm derivative")
