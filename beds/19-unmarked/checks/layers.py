"""Independent integer orders, variance, graph gap and finite Fourier shells."""

from itertools import product
from math import gcd, log, pi, sin, sqrt

import numpy as np


def orders(p, fac):
    base = np.prod([q**m for q, m in fac]).item()
    assert (p-1) % base**2 == 0
    assert all(p % j for j in range(2, int(sqrt(p))+1))
    layers = np.array(list(product(*(range(m+1) for q, m in fac))))
    ps = np.array([q for q, m in fac])
    ds = np.prod(ps**layers, axis=1)
    # Work in cycles using an integer numerator over P. Recover order
    # from the nearest torsion point independently of the gcd height.
    costs = np.log(ps)+np.linspace(-.11, .13, len(fac))
    errors = costs-np.log(ps)
    def meter(t):
        j = (t*base+p//2) % p-p//2
        k = t*pow(base, -1, p) % p
        near = (k*base**2+p//2)//p
        order = base**2//gcd(near, base**2)
        gap = abs(k*base**2-near*p)/(p*base**2)
        length = base*sqrt(p)*gap
        signeds = []
        for q, m in fac:
            i, h = 0, order
            while h % q == 0:
                i, h = i+1, h//q
            signeds.append(i-m)
        exact = log(abs(j)/gcd(j, base**2)/sqrt(p))
        assert abs(log(length)+np.dot(signeds, np.log(ps))-exact) < 1e-12
        return log(length)+np.dot(signeds, costs)

    for t in range(1, p):
        meter(t)
    pred = sum(((m+1)**2-1)*e**2/12 for (_, m), e in zip(fac, errors))
    result = []
    for m in (1, base-1):
        assert 2*m*base < p
        sample = np.array([meter(m*pow(int(d), -1, p) % p) for d in ds])
        assert np.max(abs(sample-log(m/sqrt(p))-layers @ errors)) < 1e-12
        result.append(np.var(sample))
    assert np.max(abs(np.array(result)-pred)) < 1e-12
    adj = np.sum(abs(layers[:, None]-layers[None]), axis=2) == 1
    gap = np.linalg.eigvalsh(np.diag(adj.sum(axis=1))-adj)[1]
    expected = 4*sin(pi/(2*max(m+1 for q, m in fac)))**2
    assert abs(gap-expected) < 1e-12
    print(f"B={base}, P={p}, {len(ds)} layers, price variance {pred:.8f}, graph gap {gap:.8f}")


def shells(p, m):
    # All p^(2m) residue classes, without a sampled real factor.
    n = p**(2*m)
    j = np.arange(n)
    v = np.zeros(n, dtype=int)
    for k in range(1, 2*m+1):
        v += (j % p**k == 0)
    size = m+1
    w = np.zeros((n, size), complex)
    for i in range(size):
        keep = v == m-i
        if p == 5:
            unit = j[keep]//p**(m-i)
            w[keep, i] = np.array([0, 1, 1j, -1j, -1])[unit % 5]
        else:
            w[keep, i] = 1
    w /= np.linalg.norm(w, axis=0)
    dual = np.fft.fft(w, axis=0, norm="ortho")
    h = (m-v)[:, None]
    local = w.conj().T @ (h*w)+dual.conj().T @ (h*dual)
    i = np.arange(size)
    r = abs(i[:, None]-i)
    expected = -p**(-.5*r)*(1-p**(np.maximum(i[:, None], i)-size+0.0))+np.eye(size)
    if p == 5:
        expected = np.eye(size)
    assert np.max(abs(local-expected)) < 2e-11
    rng = np.random.default_rng(p)
    for _ in range(64):
        a = rng.normal(size=size)+1j*rng.normal(size=size)
        a /= np.linalg.norm(a)
        distance = np.linalg.norm(a-np.r_[0, a[:-1]])
        alpha = abs(a)**2 @ p**(i-size+0.)
        assert alpha <= 2*distance/(p-1)+1e-12
        if p == 5:
            continue
        for r in range(1, size):
            directed = -p**(.5*r)*np.diag(local, r)
            coefficient = np.vdot(a[:-r], a[r:]*directed)
            assert abs(1-coefficient) <= r*distance+sqrt(alpha)+1e-11
    print(f"p={p}, {n} classes, {size} shells, local diagonal endpoints "
          f"{local[0,0].real:.8f} {local[-1,-1].real:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    orders(6301, [(2, 1), (3, 1), (5, 1)])
    orders(259201, [(2, 3), (3, 2), (5, 1)])
    for p, m in [(2, 6), (3, 4), (5, 3), (7, 3)]:
        shells(p, m)
    print("PASS  every nonzero angular label, independent orbit variances and full shell matrices")
