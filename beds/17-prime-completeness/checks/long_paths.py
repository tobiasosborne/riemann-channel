"""Finite controls for (29)–(30). These use comparison integrals and integer labels."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, log, prod, sqrt


def overlap(p, x):
    # F = +1 on [1,3/2), -1 on [3/2,2). Integrate F(y) F(p*y/x)
    # by exact endpoints, before the 1/sqrt(x) of the real dilation.
    pieces = ((1, F(3, 2), 1), (F(3, 2), 2, -1))
    r = F(x, p)
    return sum(a*b*max(0, min(v, r*t)-max(u, r*s))
               for u, v, a in pieces for s, t, b in pieces)


def coherent():
    # A model with old residue modulus 25, no assumption of an admissible
    # record here. Only the added prime contribution, excluding real terms.
    print("Model integrals for a signed step function, primes 1 mod 25")
    print("        X    count      V_X       added cross term    unit density loss")
    for x in (10000, 100000, 1000000, 10000000):
        primes = [p for p in range(x+1, 21*x//20, 50)
                  if all(p % j for j in range(3, isqrt(p)+1, 2))]
        assert primes and all(p % 25 == 1 for p in primes)
        weight = cross = 0.
        for p in primes:
            hit = overlap(p, x)
            assert hit == 5*F(x, p)-4
            assert hit > 0 and hit**2*p >= F(9, 16)*x
            # Enumerate eight directed edges on a side of length nine.
            tau = sum(1-F(1, p**(8-j)) for j in range(8))/9
            assert tau == 1-(1+(1-F(1, p**8))/(p-1))/9
            assert tau > F(7, 8)
            weight += log(p)/sqrt(p)
            cross -= log(p)*float(tau*hit)/sqrt(x)
        assert -weight < cross < -weight/2
        loss = 1-prod(F(p-1, p) for p in primes)
        assert 0 < loss <= sum(F(1, p) for p in primes)
        assert float(loss) < weight/(sqrt(x)*log(x))
        print(f"  {x:7d}  {len(primes):7d}  {weight:9.6f}  {cross:17.6f}    {float(loss):13.9f}")
    print("PASS  exact signed correlations and coherent direction, finite density bound")


def offsets():
    # Moduli grow by divisibility. On A's old axes the side lengths 2,4,6,8
    # all preserve reduction modulo 2. They need not divide one another.
    primes = (2, 5, 13, 17, 19)
    sides = [(1, 2, 1, 1, 1), (2, 2, 1, 1, 1), (4, 4, 2, 1, 1),
             (6, 6, 3, 2, 1), (8, 8, 4, 3, 2)]

    def divisor(indices):
        return prod(p**i for p, i in zip(primes, indices))

    bases = [divisor([l-1 for l in side]) for side in sides]
    tests = 0
    for last in product(*(range(l) for l in sides[-1])):
        a = divisor(last)
        for residue in (1, 7, 11, 23):
            final = a*bases[-1]*3 + residue
            assert gcd(final, bases[-1]) == 1
            old = last
            m = final
            for h in (3, 2, 1):
                old = tuple(i % l for i, l in zip(old, sides[h]))
                step = divisor(old)*bases[h]
                # Arbitrary earlier block choices must preserve the offset at A.
                assert gcd(m, bases[h]) == 1
                if h == 1:
                    direct = tuple(i % l for i, l in zip(last, sides[1]))
                    assert old == direct and (m-final) % step == 0
                m = (h+1)*step+m % step
            root = tuple(i % l for i, l in zip(old, sides[0]))
            assert (m-final) % (divisor(root)*bases[0]) == 0
            tests += 1
    # An intermediate side not divisible by the old one breaks the argument.
    assert 3 % 3 % 2 != 3 % 2
    print(f"PASS  {tests} prefix exponent and offset comparisons, plus nondivisible control")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    coherent()
    offsets()
