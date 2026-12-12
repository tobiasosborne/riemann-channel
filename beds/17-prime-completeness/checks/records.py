"""Exact parameter and diamond checks. Optional archive argument checks source markers."""

from fractions import Fraction
from math import gcd, isqrt, lcm, prod
import sys
import tarfile


# (witness of full order, factorization of n-1), with trial division at the leaves
PROOF = {
    9239: (19, (2, 31, 149)),
    3525377: (3, (2, 2, 2, 2, 2, 2, 2, 2, 47, 293)),
    5548943399: (19, (2, 787, 3525377)),
    32117: (2, (2, 2, 7, 31, 37)),
    8017: (5, (2, 2, 2, 2, 3, 167)),
    15963883319: (13, (2, 31, 32117, 8017)),
    1601: (3, (2, 2, 2, 2, 2, 2, 5, 5)),
    1753: (7, (2, 2, 2, 3, 73)),
    1009475569: (13, (2, 2, 2, 2, 3, 3, 3, 31, 43, 1753)),
    1201: (11, (2, 2, 2, 2, 3, 5, 5)),
    345889: (14, (2, 2, 2, 2, 2, 3, 3, 1201)),
    60184687: (3, (2, 3, 29, 345889)),
    81691125100976571612014551: (12, (2, 3, 5, 5, 11, 509, 1601, 1009475569, 60184687)),
    1671237037315778702038593684359: (29, (2, 53, 193, 81691125100976571612014551)),
}


def prime(n):
    assert n >= 2
    if n < 1000:
        assert all(n % d for d in range(2, isqrt(n) + 1))
        return
    a, factors = PROOF[n]
    assert prod(factors) == n - 1 and pow(a, n-1, n) == 1
    for p in set(factors):
        prime(p)
        assert pow(a, (n-1)//p, n) != 1
    # Order n-1 implies phi(n) >= n-1.


def records():
    bases, support, mass = {}, {}, {}
    for vertex, q, d in (
        ("R", 18480, 9239),
        ("A", 2219577360, 5548943399),
        ("C", 2902524240, 15963883319),
        ("H", 3342474074631557404077187368720, 1671237037315778702038593684359),
    ):
        prime(d)
        assert q % 18480 == 0 and d % q == q//2-1 and gcd(d, q) == 1
        assert (2*d+2) % q == 0 and (d+1) % q != 0
        if vertex == "R":
            primes = {2, 3, 5, 7, 11}
        elif vertex == "H":
            assert q == lcm(bases["A"], bases["C"])
            primes = support["A"] | support["C"]
        else:
            p = 13 if vertex == "A" else 17
            assert q == p*bases["R"]
            primes = support["R"] | {p}
        for p in primes:
            prime(p)
        assert q == 8*prod(primes)
        bases[vertex] = q*d
        support[vertex] = primes | {d}
        mass[vertex] = prod(Fraction(p-1, p) for p in support[vertex])
        print(vertex, "2(d+1)/q =", (2*d+2)//q, "support", sorted(support[vertex]))
        print("  mu =", mass[vertex])
    for a, b in ("RA", "RC", "AH", "CH", "RH"):
        assert bases[b] % bases[a] == 0 and support[a] < support[b]
        assert mass[b] / mass[a] == prod(Fraction(p-1, p) for p in support[b]-support[a])
    print("PASS  four prime certificates, parameter conditions and five support inclusions")


def markers(path):
    rev = "72fead102f663d5c7a407964a13dc0cf9d977207"
    prefix = f"grh-lean-{rev}/grh/src/"
    data = "New/Reduction/Data/"
    expected = [
        (data+"FieldsAndPlaces", 58, 74, ["New.Parameters", "q₀_dvd_and_not_dvd"]),
        (data+"FieldsAndPlaces", 173, 186, ["def q₂", "q₁_mul_d_dvd_q₂"]),
        (data+"AdmissibleData", 95, 148, ["towerExp_le", "exists_m_eq_two_pow",
                                       "levelPrime_mem", "levelPrime_modEq_one_q₂_sq"]),
        (data+"Magnitudes", 53, 84, ["le_constantBound", "scale_inequalities"]),
        (data+"Existence", 890, 906, ["theorem eventually_exists_data", "D.natX = x"]),
        ("Lib/Analytic/QuadraticTwist", 817, 835, ["not_summable_residueClass_prime_div"]),
    ]
    with tarfile.open(path) as archive:
        for name, lo, hi, keys in expected:
            lines = archive.extractfile(prefix+name+".lean").read().decode().splitlines()
            assert hi <= len(lines)
            assert all(key in "\n".join(lines[lo-1:hi]) for key in keys)
    print("PASS ", len(expected), "archive ranges and markers at", rev)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    records()
    if len(sys.argv) > 1:
        markers(sys.argv[1])
