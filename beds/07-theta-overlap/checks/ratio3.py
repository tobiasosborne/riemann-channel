"""Finite rational certificate for section 6 of proof.md. No L-values or roots of L-functions."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, gcd

# Error allowances used below are absolute. No floating point enters the checks.
def require(test):
    if not test:
        raise ArithmeticError("failed certificate")


def arctan_bounds(x):
    # First 12 terms end in a negative term.
    lo = sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(12))
    return lo, lo + x**25 / 25


a, b = arctan_bounds(Q(1, 5))
c, d = arctan_bounds(Q(1, 239))
pi0 = Q(3141592653589, 10**12)
require(pi0 < 16*a - 4*d < 16*b - 4*c < pi0 + Q(1, 10**12))


def log_unit(x):
    require(1 <= x <= 2)
    u = (x - 1) / (x + 1)
    require(2*u**41 / (41*(1-u*u)) < Q(1, 10**19))
    return 2 * sum(u**(2*j+1) / (2*j+1) for j in range(20))


@lru_cache(None)
def log_approx(x):
    # For 1 <= x <= 200 this underestimates log(x) by less than 10^-17.
    require(1 <= x <= 200)
    x = Q(x)
    n = 0
    while x > 2:
        x /= 2
        n += 1
    return n*log_unit(Q(2)) + log_unit(x)


h200 = sum(Q(1, j) for j in range(1, 201))
# H_n - log(n) - 1/n < gamma < H_n - log(n).
require(Q(574, 1000) < h200-log_approx(200)-Q(1, 200)-Q(1, 10**17))
require(h200-log_approx(200) < Q(58, 100))

l2, l3, l5, l7, lpi = map(log_approx, [2, 3, 5, 7, pi0])
# log(pi) differs from lpi by less than 10^-12.
j_even = 22*l2 - 7*l7
j_odd = 10*l5 + 7*l7 - 42*l2
slack = Q(1, 10**6)


@lru_cache(None)
def phase(k, order):
    if k is None:
        return Q(0), Q(0)
    if 2*k > order:
        k -= order
    x = 2*pi0*k/order
    # True angle differs by <= 10^-12. Each Taylor error is < 10^-16.
    require(abs(x)**33 / factorial(33) < Q(1, 10**16))
    re = sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(17))
    im = sum((-1)**j * x**(2*j+1) / factorial(2*j+1) for j in range(16))
    return re, im


def primitive(q):
    units = [a for a in range(q) if gcd(a, q) == 1]
    order = len(units)

    def extend(values):
        if len(values) == order:
            for d in range(1, q):
                if q % d == 0 and all(values[u] == 0 for u in units if (u-1) % d == 0):
                    return
            yield values
            return
        gen = next(x for x in units if x not in values)
        # Homomorphisms to Z/order are the exponents of all complex characters.
        powers = [1 % q]
        while powers[-1]*gen % q not in values:
            powers.append(powers[-1]*gen % q)
        old = powers[-1]*gen % q
        for k in range(order):
            if k*len(powers) % order == values[old]:
                new = {x*u % q: (values[x]+j*k) % order
                       for x in values for j, u in enumerate(powers)}
                yield from extend(new)

    yield from extend({1 % q: 0})


def entry(q, values, inv_m):
    order = len(values)
    odd = values[(-1) % q] != 0
    log_c = 6*l2 - 3*l3 if odd else 3*l3 - 4*l2
    log_base = (log_approx(q)-lpi+log_c)/2 + (q == 1)*l2
    diag_lo = log_base - Q(58, 200) - slack
    diag_hi = log_base - Q(574, 2000) + slack
    re, im = (q == 1)*8*l2 - (j_odd if odd else j_even), Q(0)
    for n, weight in [(2, l2), (3, 2*l3), (4, l2), (5, Q(2, 5)*l5)]:
        re_n, im_n = phase(values.get(n % q), order)
        coeff = weight * max(0, 1-(2 if n == 4 else 1)*inv_m)
        re -= coeff*re_n
        im -= coeff*im_n
    # Each component error before the sqrt(3)/12 factor is < 10^-6.
    upper_sq = ((abs(re)+slack)**2 + (abs(im)+slack)**2)/48
    lower_sq = (max(0, abs(re)-slack)**2 + max(0, abs(im)-slack)**2)/48
    return diag_lo, diag_hi, upper_sq, lower_sq


print("q   primitive characters   verified minimum gap in thousandths (rounded down)")
for q in range(1, 19):
    count = 0
    gap = 1000
    for values in primitive(q):
        count += 1
        for inv_m in (Q(0), Q(1, 6)):
            lo, _, upper, _ = entry(q, values, inv_m)
            require(lo > 0 and lo*lo > upper)
            while gap > 0 and (lo <= Q(gap, 1000) or (lo-Q(gap, 1000))**2 <= upper):
                gap -= 1
        if q == 1:
            for m in range(1, 6):
                _, hi, _, lower = entry(q, values, Q(1, m))
                require(lower > hi*hi)
    if count:
        print(f"{q:2}  {count:3}                     {gap}")
print("q = 1 fails for all m from 1 through 5.")
lo19 = (log_approx(19) - lpi + 3*l3 - 4*l2 - Q(58, 100))/2 - slack
bound = max(abs(j_even), abs(j_odd)) + 2*l2 + 2*l3 + Q(2, 5)*l5 + slack
require(lo19 > Q(87, 100) and bound**2 / 48 < Q(85, 100)**2)
print("q >= 19 has diagonal > 0.87 and absolute mixed entry < 0.85 at every m.")
