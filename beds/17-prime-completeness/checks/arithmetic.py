"""Exact finite checks of costs, mask counts, density normalization and prefix bounds."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def val(x, p):
    def order(n):
        assert n > 0
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        return e
    return order(x.numerator)-order(x.denominator)


class Record:
    def __init__(self, base, prime, primes):
        self.p = prime
        self.s = primes
        self.sides = {p: 1+val(base, p) for p in primes}
        assert prod(p**(self.sides[p]-1) for p in primes) == base
        self.count = sum(base % d == 0 for d in range(1, base+1))
        self.mass = F(self.count*sum(gcd(m, base) == 1 for m in range(base)), base)
        self.a = self.mass**2*prime
        # The positive root y of y^2 - ny + 1 lies strictly between a-1 and a+1.
        n = (self.a+F(1, 2))//1
        assert n >= 5 and self.a-1 > 1
        assert (self.a-1)**2-n*(self.a-1)+1 < 0 < (self.a+1)**2-n*(self.a+1)+1

    def v(self, p):
        return sum(val(self.sides[q], p)+val(q-1, p)-int(p == q) for q in self.s)

    def transfer(self, other, p, dilation=1):
        a = F(int(self.p == p)-int(other.p == p), 4)
        a += F(self.v(p)-other.v(p)-val(dilation, p), 2)
        assert a == F(val(self.a/other.a/dilation**2, p), 4)
        return a


def costs():
    r, a, c, h = [Record(b, p, s) for b, p, s in (
        (5, 1601, (5,)), (65, 16901, (5, 13)), (85, 28901, (5, 17)),
        (1105, 4884101, (5, 13, 17)))]
    assert r.a.denominator > 1 and h.a.denominator > 1
    assert (h.mass/r.mass)*F(r.count, h.count) == F(192, 221)
    print("Synthetic 13,17 transfers, exact valuations per surviving coordinate")
    print("  p            R-A      R-C      R-H     max prefix need    R-H after 221")
    for p in [2, 3, 5, 13, 17, r.p, a.p, c.p, h.p]:
        ra, rc, rh = (r.transfer(level, p) for level in (a, c, h))
        assert ra+a.transfer(h, p) == rc+c.transfer(h, p) == rh
        both = r.transfer(h, p, 221)
        assert ra+a.transfer(h, p, 13)-F(val(17, p), 2) == both
        assert rc+c.transfer(h, p, 17)-F(val(13, p), 2) == both
        need = max(0, -ra, -rc, -rh)
        if p in (a.p, c.p):
            assert need == F(1, 4) and rh == 0
        if p == h.p:
            assert rh == -F(1, 4)
        print(f"  {p:7d}  {str(ra):>7s}  {str(rc):>7s}  {str(rh):>7s} "
              f"         {str(need):>7s}          {str(both):>7s}")
    print("PASS  density, unit bracketing, exact mass and action valuations on both routes")


def layers():
    # A single old axis through two transfers and actions. Enumerate all fine exponents,
    # applying the two subtractions and both remainder maps.
    count = 0
    for old, mid, last in product(range(2, 7), range(7, 12), range(12, 30)):
        for v1, v2 in ((1, 0), (1, 1), (2, 1)):
            def valid(x):
                i = x % mid
                return i >= v2 and (i-v2) % old >= v1
            lost = sum(not valid(x) for x in range(last))
            upper = F(v1, old)*(1+F(old, mid))*(1+F(mid, last))+F(v2, mid)*(1+F(mid, last))
            assert F(lost, last) <= upper
            count += 1
    print(f"PASS  masked exponent losses on {count} paths")
    # Check that a child residue determines an action parent's old residue
    # even when an old profile modulus no longer divides B.
    tests = 0
    for b in (5, 10, 15, 30, 65, 85):
        for a in range(1, b+1):
            if b % a:
                continue
            for n in (2, 3, 5, 6, 13, 17):
                if b % (a*n):
                    continue
                for c in range(5, a*b+1, 5):
                    if a*b % c:
                        continue
                    d = c if b % c == 0 else n*c*b//gcd(c, b)
                    assert (n*a*b) % d == 0

                    def parent(m):
                        l = (m+b-1)//b
                        return m-b*(l-(l+n-1)//n)
                    for m in range(1, 2*n*b+1):
                        if gcd(m, b) == 1:
                            assert (parent(m+d)-parent(m)) % c == 0
                            tests += 1
    print(f"PASS  {tests} residue tests for actions after a transport")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    costs()
    layers()
