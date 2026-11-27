"""Square lattice, normalized to g2=4. Each row gives an exact Taylor numerator."""
from fractions import Fraction as F
from functools import cache
from math import factorial
import mpmath as mp
from sympy import primerange


def check(name, condition, details):
    print("PASS" if condition else "FAIL", name, details)
    if not condition:
        raise AssertionError(name)


@cache
def hurwitz(m, n):
    """NIST DLMF 23.9.8. Every recursive call lowers 4m+6n."""
    if m < 0 or n < 0:
        return F(0)
    if m == n == 0:
        return F(1)
    return (3 * (m + 1) * hurwitz(m + 1, n - 1)
            + F(16, 3) * (n + 1) * hurwitz(m - 2, n + 1)
            - F((2*m + 3*n - 1) * (4*m + 6*n - 1), 3) * hurwitz(m - 1, n))


def valuation(number, p):
    exponent = 0
    while number % p == 0:
        number //= p
        exponent += 1
    return exponent


def digits_floor(a, p, step):
    power = p
    total = 0
    while power <= a:
        total += a // power
        power *= p**step
    return total


primes = list(primerange(3, 51))
primes = [p for p in primes if p % 4 == 3]
rows = []
# c[m] multiplies z^(4m-2) in wp. f[m] multiplies z^(4m+1) in sigma.
c, f = [F(0), F(1, 5)], [F(1)]
print("a, normalized derivative (Taylor coefficient is this divided by a!), valuations", primes)
for m in range(101):
    a = 4*m + 1
    if m >= 2:
        c.append(F(6, (4*m-2)*(4*m-3)-12) * sum(c[j]*c[m-j] for j in range(1, m)))
    if m:
        f.append(-sum(c[j]*f[m-j]/(4*j-1) for j in range(1, m+1))/(4*m))
    derivative = hurwitz(m, 0) * 2**m
    check("two exact recurrences", derivative == factorial(a)*f[m] and
          derivative.denominator == 1 and derivative != 0, f"a={a}")
    values = {p: valuation(abs(derivative.numerator), p) for p in primes}
    check("exact divisibility and first failing power",
          all(derivative.numerator % (p**e) == 0 and derivative.numerator % (p**(e+1)) != 0
              for p,e in values.items()), f"a={a} primes={len(primes)}")
    rows.append((a, values))
    print(a, derivative, *values.values())
check("symmetry and initial coefficients", f[:3] == [1, F(-1,60), F(-1,10080)],
      "orders 1,5,9; all other residue classes vanish by rotation")
# Independent analytic check at an actual argument of the unit square lattice.
mp.mp.dps = 65
omega = mp.beta(mp.mpf(1)/4, mp.mpf(1)/2)/2
z = mp.mpc('.21','.12')
qtheta = mp.exp(-mp.pi)
def theta_sigma(z):
    return (mp.exp(mp.pi*z*z/2)*mp.jtheta(1,mp.pi*z,qtheta)
            /(mp.pi*mp.jtheta(1,0,qtheta,1)))
series = sum(mp.mpf(c.numerator)/c.denominator*omega**(4*j)*z**(4*j+1)
             for j,c in enumerate(f))
check("unit square lattice theta evaluation",abs(series-theta_sigma(z)) < mp.mpf('1e-60'),
      f"period={float(omega):.12f} residual={mp.nstr(abs(series-theta_sigma(z)),5)}")
check("quarter rotation",abs(theta_sigma(1j*z)-1j*theta_sigma(z)) < mp.mpf('1e-60'),
      f"residual={mp.nstr(abs(theta_sigma(1j*z)-1j*theta_sigma(z)),5)}")
for p in primes:
    odds = [v[p] - F(a*p,p*p-1) for a,v in rows]
    alls = [v[p] - F(a,p-1) for a,v in rows]
    of = [v[p] - digits_floor(a,p,2) for a,v in rows]
    af = [v[p] - digits_floor(a,p,1) for a,v in rows]
    def interval(xs):
        return f"[{min(xs)},{max(xs)}]"
    check("valuation residual ranges", all(v[p] >= 0 for _,v in rows) and min(odds) < 0 and min(alls) < 0,
          f"p={p} odd={interval(odds)} all={interval(alls)} "
          f"odd-floor={interval(of)} all-floor={interval(af)} "
          f"last a=401 v={rows[-1][1][p]}")
