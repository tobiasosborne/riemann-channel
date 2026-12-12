"""Exact checks for arbitrary returns, prefix indices and algebraic-unit rounding."""

from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt

MOD = (10, 20, 40, 80)
PRIME = (57601,)+(tuple(25*u*(1 << r)+1 for r, u in (
    (80, 103), (300, 571), (1000, 457))))
DIV = [[a for a in range(1, b+1) if b % a == 0] for b in MOD]


def check_primes():
    assert all(PRIME[0] % i for i in range(2, isqrt(PRIME[0])+1))
    for p, b in zip(PRIME, MOD):
        assert (p-1) % (b*b) == 0 and p > (24*b)**2
    for p in PRIME[1:]:
        # At every prime divisor the order of 3 contains the full 2-part of p-1.
        # This exceeds sqrt(p), excluding a proper prime factor below sqrt(p).
        two_part = (p-1) & -(p-1)
        assert two_part**2 > p and pow(3, (p-1)//2, p) == p-1
    print("PASS  synthetic primes with bit lengths", [p.bit_length() for p in PRIME])


def pull(path, m, a):
    """Integer-only action from the last row, including every window test."""
    for x, y in zip(path[-2::-1], path[:0:-1]):
        count = (MOD[x] & -MOD[x]).bit_length()
        exponent = (a & -a).bit_length()-1
        a = (1 << (exponent % count))*(5 if a % 5 == 0 else 1)
        step = a*gcd(MOD[x], MOD[y])
        block = isqrt(m*m*PRIME[x]//(step*step*PRIME[y]))
        m = step*block+m % step
        assert gcd(m, MOD[x]) == 1
        if not PRIME[x] <= m*m < 144*PRIME[x]:
            return None
    return m, a


def probes(j):
    p = PRIME[j]
    left, right = isqrt(p)+1, isqrt(144*p)
    for center, direction in ((left, 1), (right, -1), (isqrt(2*p), 1)):
        m = next(z for z in range(center, center+10*direction, direction) if gcd(z, 10) == 1)
        for a in (1, MOD[j]//2, MOD[j]):
            yield m, a


def words():
    count, closed, longest = 0, 0, 0
    for length in range(2, 8):
        for path in product(range(len(MOD)), repeat=length):
            if path[0] != min(path) or any(x == y for x, y in zip(path, path[1:])):
                continue
            # Keep all strict right-to-left minima, independently of any arithmetic.
            simple = tuple(j for i, j in enumerate(path) if all(j < k for k in path[i+1:]))
            for m, a in probes(path[-1]):
                expected = pull(simple, m, a)
                assert pull(path, m, a) == expected
                if path[0] == path[-1]:
                    assert expected == (m, a)
                    closed += 1
                count += 1
    walk = (0,)+(3, 1, 2, 3, 2, 1, 3, 0)*1024
    for m, a in probes(0):
        assert pull(walk, m, a) == (m, a)
        longest = len(walk)-1
    print(f"PASS  {count} signed-symmetric row tests including {closed} returns, "
          f"longest extra loop {longest} steps")


def prefix_costs():
    # A small integral model. A unit incidence has a single parent per live row.
    # Work in units of one uniformizer to test both signs of intermediate valuations.
    arrows = [(0, 0, 1, 2, 3), (0, 2, 1, -1), (0, 1, 0), (1, -1, 0)]
    changes = (-1, -1, 3, -2)
    indices = list(range(4))
    need = [0]*4
    val, paths = 0, []
    for edge, change in zip(arrows, changes):
        val += change
        indices = [indices[i] if i >= 0 else -1 for i in edge]
        for i in indices:
            if i >= 0:
                need[i] = max(need[i], -val)
        paths.append(indices)
    assert need == [2, 2, 1, 1]
    prime = 3
    total, valid = 0, 0
    for x in product(range(prime**max(need)), repeat=4):
        total += 1
        values = list(x)
        for edge, change in zip(arrows, changes):
            out = [values[i] if i >= 0 else 0 for i in edge]
            scale = prime**max(0, -change)
            if any(y % scale for y in out):
                break
            values = [y//scale*prime**max(0, change) for y in out]
        else:
            valid += 1
    assert total == valid*prime**sum(need)
    print(f"PASS  exhaustive integral prefixes, index {total//valid}, "
          f"endpoint-only index {prime**(len(set(paths[-1])-{-1})*max(0, -val))}")


def unit_check():
    # Floor P log_{1+sqrt(2)}(sigma) by comparing (1+sqrt(2))^j with sigma^P.
    # Test small primes 101,401 using rational fourth powers and integer pairs.
    def above(e, r):
        a, b = 1, 0
        for _ in range(abs(e)):
            a, b = a+2*b, a+b
        if e < 0:
            return not above(-e, 1/r)
        return a > r or 2*b*b > (r-a)**2

    numer = Q(101*4**2, 401*6**2)
    exponent = Q()
    for p, ratio in ((101, numer), (401, 1/numer)):
        target = ratio**p
        lo, hi = -p, p
        assert not above(4*lo, target) and above(4*hi, target)
        while lo+1 < hi:
            mid = (lo+hi)//2
            if above(4*mid, target):
                hi = mid
            else:
                lo = mid
        exponent += Q(lo, p)
    assert -Q(1, 101)-Q(1, 401) < exponent < 0
    print(f"PASS  exact return mass 1, unit variant (1+sqrt(2))^({exponent})")


def vertex_units():
    # x = v^4 is the larger root of x^2-A*x+1. Bracket x exactly,
    # then multiply fourth powers in Z[x]/(x^2-A*x+1) for each vertex.
    sizes = [p*len(div)**2 for p, div in zip(PRIME, DIV)]
    for a in sizes:
        lower = a*(1-Q(1, a*a))**4
        assert Q(a, 2) < lower < a and lower**2-a*lower+1 < 0

    def product_fourth(path):
        state = [(1, 0)]*len(sizes)
        for i, j in zip(path, path[1:]):
            u, v = state[i]
            state[i] = -v, u+sizes[i]*v            # multiply by x
            u, v = state[j]
            state[j] = sizes[j]*u+v, -u            # multiply by A-x
        return state

    identity = [(1, 0)]*len(sizes)
    direct = product_fourth((0, 3))
    assert direct == [(0, 1), (1, 0), (1, 0), (sizes[3], -1)]
    for j in (1, 2):
        assert product_fourth((0, j, 3)) == direct
    loop = (0,)+(3, 1, 2, 3, 2, 1, 3, 0)*1024
    assert product_fourth(loop) == identity
    assert product_fourth(loop+(3,)) == direct
    print("PASS  vertex units, exact root bounds, both routes and 8192-step return mass 1")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check_primes()
    words()
    prefix_costs()
    unit_check()
    vertex_units()
