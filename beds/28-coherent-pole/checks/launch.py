"""Select actual layer amplitudes from the finite measured derivative only."""

from math import exp, isqrt, log, sqrt

import numpy as np
from scipy.fft import rfft


def prime_for(base, lower):
    p = (lower//base**2+1)*base**2+1
    while not all(p % j for j in range(2, isqrt(p)+1)):
        p += base**2
    return p


def level(B, P):
    ds = np.array([d for d in range(1, B+1) if B % d == 0])
    M = len(ds)
    flat = np.ones(M)/sqrt(M)
    mu = sum(np.gcd(np.arange(B), B) == 1)/B
    j = np.arange(P)*B % P
    j = np.minimum(j, P-j)
    height = np.zeros(P)
    height[1:] = np.log(j[1:]/(sqrt(P)*np.gcd(j[1:], B**2)))
    ms = np.arange(isqrt(P)+1, int(exp(.5)*sqrt(P))+1)
    ms = ms[np.gcd(ms, B) == 1]
    x = ms/sqrt(P)
    assert 2*B*x[-1] < sqrt(P)
    labels = np.array([(ms*pow(int(d), -1, P)) % P for d in ds])
    assert len(np.unique(np.r_[labels.flatten(), -labels.flatten() % P])) == 2*labels.size
    amp = P**(-.25)/sqrt(2*mu)
    u = 2/np.sqrt(x)*(np.log(x) < .25)
    v = 2/np.sqrt(x)*(np.log(x) >= .25)
    a = np.column_stack((u, v))
    # Coherent rank-two variation, using the sampled moments at finite P.
    m1 = a.sum(axis=0)/(mu*sqrt(P))
    m0 = (a/x[:, None]).sum(axis=0)/(mu*sqrt(P))
    pole = np.outer(m1, m0)+np.outer(m0, m1)
    height_fix = np.zeros(P)
    for p in (2, 3, 5):
        if B % p:
            continue
        height_fix[1:] += log(p)/p*(j[1:] % (p*p) == 0)
    assert np.max(height_fix[labels]) == 0
    results = []
    for corr in (0, 1):
        # Compress F* A F only after convolution on the full cyclic group.
        circ = rfft(height-corr*height_fix).real/P
        reduced = np.zeros((2, M, M))
        for i, t in enumerate(labels):
            for l, w in enumerate(labels[:i+1]):
                def kernel(y):
                    z = y % P
                    return circ[np.minimum(z, P-z)]
                mat = kernel(t[:, None]-w)+kernel(t[:, None]+w)
                if i == l:
                    mat += np.diag(height[t])
                pair = 2*amp**2*(a.T @ mat @ a)
                reduced[0, i, l] = reduced[0, l, i] = .5*(pair[0, 1]+pair[1, 0])
                reduced[1, i, l] = reduced[1, l, i] = .5*pair.sum()
        bare = reduced[0]
        if corr == 0:
            operator = bare+pole[0, 1]*np.outer(flat, flat)
            bare_gap = np.diff(np.linalg.eigvalsh(bare)[-2:])[0]
        else:
            operator = reduced[1]+.5*pole.sum()*np.outer(flat, flat)
        # Independently apply the rotation to a complex superposition.
        # This checks both the kernel compression and the pole factors.
        if P < 160000:
            state = np.exp(1j*np.arange(M)**2)/sqrt(M)
            def lift(f):
                z = np.zeros(P, complex)
                z[labels] = z[-labels] = amp*state[:, None]*f
                return z
            def signed(f, g):
                t = height-corr*height_fix
                first = np.vdot(f, t*g)
                second = np.vdot(np.fft.fft(f), t*np.fft.fft(g))/P
                inv = np.exp(-height[labels])
                def moments(z):
                    return z.sum(), np.sum((z[labels]+z[-labels])*inv)
                f1, f0 = moments(f)
                g1, g0 = moments(g)
                return first+second+(f1.conjugate()*g0+f0.conjugate()*g1)/(2*M*mu*sqrt(P))
            lu, lv = lift(u), lift(v)
            direct = signed(lu, lv).real if corr == 0 else signed(lu+lv, lu+lv).real/2
            assert abs(direct-np.vdot(state, operator @ state)) < 1e-10
        eig, vec = np.linalg.eigh(operator)
        top = vec[:, -1]
        dist = min(np.linalg.norm(top-flat), np.linalg.norm(top+flat))
        results.extend([eig[-1]-eig[-2], dist])
    print(f"{P:8}   {bare_gap:.8f}    {results[0]:.7f}  {results[1]:.7f}   "
          f"{results[2]:.7f}  {results[3]:.7f}")
    return results


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for B in (6, 30):
        print(f"B={B}. Synthetic levels, entire cyclic rotation.")
        print("       P   no-pole gap   mixed gap  distance    one digit  distance")
        start = 153001 if B == 30 else prime_for(B, 100000)
        for p in (start, prime_for(B, 500000), prime_for(B, 1500000)):
            gap, dist, single, other = level(B, p)
        # Report how both fixed bases fare against the same finite targets.
        reached = gap > .4 and dist < .08 and single > .35 and other < .25
        print("Finite targets (.4, .08, .35, .25):", "met" if reached else "missed")
    print("PASS  independent direct rotations versus cyclic kernel on both initial levels")
