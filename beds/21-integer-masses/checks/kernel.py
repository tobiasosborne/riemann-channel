"""Check the real kernel, Euler signs and conductor in (6) by two methods."""

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import digamma


def check():
    mp.mp.dps = 35
    character = [0, 1, 1j, -1j, -1]
    q = 5
    bound = 50000
    table = np.ones(bound+1, dtype=bool)
    table[:2] = False
    for i in range(2, int(np.sqrt(bound))+1):
        if table[i]:
            table[i*i::i] = False
    primes = np.flatnonzero(table)
    print("Poisson test against the independent completed Dirichlet logarithmic derivative")
    for x, y in ((2.5, 1.375), (3.25, -2.), (4.5, 7.3), (3., -7.3)):
        z = x+1j*y
        s = .5+z
        def kernel(t):
            return 2*np.exp(-1.5*t)*np.expm1(-z*t).real/np.expm1(-2*t)
        real = quad(kernel, 0, 80, epsabs=1e-13, epsrel=1e-13, limit=200)[0]
        real += digamma(.75)+np.log(q/np.pi)
        assert abs(real-np.log(q/np.pi)-digamma(.75+z/2).real) < 1e-12
        u = np.array(character)[primes % 5]*np.exp(-s*np.log(primes))
        prime = -2*np.dot(np.log(primes), u/(1-u)).real
        def completed(t):
            return (q/mp.pi)**((t+1)/2)*mp.gamma((t+1)/2)*mp.dirichlet(t, character)
        rhs = 2*mp.re(mp.diff(completed, s)/completed(s))
        err = abs(float(rhs)-real-prime)
        # Compare discarded prime powers with the tail over all integers.
        a = s.real-1
        tail = 2*(np.log(bound)+1/a)*bound**(-a)/a
        assert err < tail+2e-12
        print(f"  x={x:4.2f} y={y:+6.3f}  real {real:.9f}  prime {prime:+.9f}  error {err:.2e}")
    print("PASS  signs, factors of two, digamma kernel and ordinary conductor")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    check()
