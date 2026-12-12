"""Direct small tensor checks and a separate calculation of the escaping price."""

from math import log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np

POWERS = run_path(str(Path(__file__).with_name("coherence.py")))["powers"]


def quadratic(p, ell):
    return {0: 0, 1: 1, ell-1: -1}[pow(p, (ell-1)//2, ell)]


def local(p, ell, depth, fresh):
    u = np.ones(depth)/sqrt(depth)
    if p == ell or p in fresh:
        v = np.zeros(depth)
        v[0 if p == ell else -1] = 1
    else:
        v = u*quadratic(p, ell)**np.arange(depth)
    return np.stack((u, v))


def check_tensor(ell, primes, depth, theta, fresh):
    rows = [local(p, ell, depth, fresh) for p in primes]
    mix = np.sqrt([1-theta, theta])
    state = np.array([1., 1.])[:, None]
    for row in rows:
        state = (state[:, :, None]*row[:, None, :]).reshape((2, -1))
    v = mix @ state
    original = sqrt(np.sum(v*v))
    v /= original
    kappa = v.sum()**2/len(v)
    axes = v.reshape((depth,)*len(primes))
    assert abs(kappa-1+theta) < 1e-12
    # Compare every coefficient and the diagonal against a separate
    # contraction of two-by-two matrices, retaining all cross terms.
    def product(which, op):
        gram = np.ones((2, 2))
        for i, row in enumerate(rows):
            gram *= row @ (row if i != which else row @ op.T).T
        return mix @ gram @ mix / original**2
    acc = {}
    drift = 0.
    for i, p in enumerate(primes):
        z = np.moveaxis(axes, i, 0).reshape((depth, -1))
        weight = np.power(float(p), np.arange(depth)-depth)
        diag = np.sum(weight[:, None]*z**2)
        assert abs(diag-product(i, np.diag(weight))) < 1e-12
        drift += log(p)*diag
        for r in (1, 2, 3):
            c = ((1-weight[r:])[:, None]*z[:-r]*z[r:]).sum()
            assert abs(c-product(i, np.diag(1-weight[r:], k=r))) < 1e-12
            acc[p**r] = c
    print(f"l={ell:2} layers={depth:2}  amplitudes={v.size:7}  pole={kappa:.6f}  "
          f"D={drift:.6f}  C2={acc[2]:.6f}  C4={acc[4]:.6f}  C{ell}={acc[ell]:.6f}")
    return acc


def escaping():
    # Finite blocks of prices only. No level primes or automorphic data.
    primes = np.flatnonzero(sieve(100000))
    goal = log(13)
    for lower in (127, 1024, 4096):
        block = primes[primes > lower]
        sums = np.cumsum(np.log(block)/block)
        end = np.searchsorted(sums, goal)
        assert 0 < end < len(block) and 0 <= sums[end]-goal <= log(lower)/lower
        print(f"Fresh primes above {lower:4}   count={end+1:5}   sum={sums[end]:.7f}   "
              f"excess={sums[end]-goal:.7f}")


def sieve(n):
    v = np.ones(n, dtype=bool)
    v[:2] = False
    for p in range(2, int(sqrt(n))+1):
        if v[p]:
            v[p*p::p] = False
    return v


def twists():
    # Compare the predicted prime part in the principal, quartic mod 5,
    # quadratic mod 7 and quartic mod 13 sectors including ramification.
    theta = .25
    checked = 0
    for q, root in ((1, [1]), (5, [0, 1, 1j, -1j, -1]),
                    (7, [0, 1, 1, -1, 1, -1, -1]),
                    (13, [0]+[1j**[pow(2, j, 13) for j in range(12)].index(i)
                               for i in range(1, 13)])):
        assert all(root[a]*root[b] == root[(a*b) % q]
                   for a in range(q) for b in range(q))
        for p, r in POWERS(1000):
            chi = root[p % q]
            psi = quadratic(p, 13)
            candidate = chi**r*(1-theta+theta*psi**r)
            reference = (1-theta)*root[(p**r) % q]+theta*(chi*psi)**r
            assert candidate == reference
            checked += 1
        lifted = log(q)+theta*log(13)
        ordinary = (1-theta)*log(q)+theta*log(13*q if q != 13 else q)
        assert abs(lifted-ordinary-(theta*log(13) if q == 13 else 0)) < 1e-14
    print(f"{checked} prime powers over four sectors, q=13 residual {theta*log(13):.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Finite tensor controls at theta=1/4. The 13 boxes use one fresh axis only.")
    for depth in (8, 24):
        check_tensor(13, (2, 3, 13, 127), depth, .25, {127})
    for depth in (8, 64):
        result = check_tensor(5, (2, 3, 5), depth, .25, set())
    assert result[4]-result[2] > .45
    escaping()
    twists()
    print("PASS  direct layer contractions, conductor shift and broken ties")
