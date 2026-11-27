"""Explicit formula, finite parts, Mellin inversion and resonance checks."""
import math
import numpy as np
import mpmath as mp
from scipy.optimize import brentq
from scipy.special import bernoulli, loggamma

mp.mp.dps = 36
N = 10**6
prime = np.ones(N + 1, dtype=bool)
prime[:2] = False
for p in range(2, math.isqrt(N) + 1):
    if prime[p]:
        prime[p*p::p] = False
lam = np.zeros(N + 1)
for p in map(int, np.flatnonzero(prime)):
    v = p
    while v <= N:
        lam[v] = math.log(p)
        v *= p
terms = np.flatnonzero(lam)
failures = []


def check(name, ok, details):
    print(f"{'PASS' if ok else 'FAIL'} {name}  {details}")
    if not ok:
        failures.append(name)


class Character:
    def __init__(self, values):
        self.values = values
        self.q = len(values)
        self.parity = int(values[-1] == -1)
        self.principal = self.q == 1
        self.coeff = lam[terms] * np.array(values)[terms % self.q]
        # Euler--Maclaurin for each residue, after 192 whole periods.
        length = 192 * self.q
        n = np.arange(1, length + 1)
        self.logs = np.log(n)
        self.weights = np.array(values)[n % self.q] / np.sqrt(n)
        self.b = 192 + np.arange(1, self.q + 1) / self.q
        self.chi = np.array(values)[np.arange(1, self.q + 1) % self.q]
        self.em = [bernoulli(2*j)[-1] / math.factorial(2*j) for j in range(1, 14)]

    def L(self, s):
        if self.principal:
            return mp.zeta(s)
        if s == 1:
            return -sum(self.values[a % self.q]*mp.digamma(mp.mpf(a)/self.q) for a in range(1,self.q+1))/self.q
        # Hurwitz values are also regular at the trivial zeros.
        return sum(c * mp.zeta(s, mp.mpf(a)/self.q)
                   for a in range(1, self.q+1) if (c := self.values[a % self.q])) / self.q**s

    def F(self, s):
        if s == 1 and not self.principal:
            h = mp.mpf('1e-10')
            return -(self.L(1+h)-self.L(1-h))/(2*h*self.L(1))
        return -mp.diff(self.L, s) / self.L(s)

    def hardy(self, t):
        s = .5 + 1j*t
        b = self.b
        tail = b/(s-1) + .5
        term = s/b
        for j, c in enumerate(self.em, 1):
            tail = tail + c * term
            term = term * (s+2*j-1)*(s+2*j)/(b*b)
        val = sum(self.chi * tail * b**(-s)) * self.q**(-s)
        val += np.dot(self.weights, np.exp(-1j*t*self.logs))
        phase = loggamma((s+self.parity)/2).imag + .5*t*math.log(self.q/math.pi)
        return (val*np.exp(1j*phase)).real

    def roots(self, height=400):
        roots = []
        left = 0.
        f = self.hardy(left)
        for t in np.arange(.2, height+.1, .2):
            g = self.hardy(t)
            if g*f < 0:
                roots.append(brentq(self.hardy, left, t, xtol=2e-13))
            left, f = t, g
        return np.array(roots)

    def direct(self, s, x):
        n = terms[terms <= x]
        return np.sum(self.coeff[:len(n)] * n**(-complex(s)) * (1-n/x))

    def mass(self):
        if self.principal:
            return float(2+mp.euler-mp.log(4*mp.pi))
        return float(mp.log(self.q/mp.pi) + mp.digamma((1+self.parity)/2) - 2*self.F(1))


def compare(c, roots, s, x, at_zero=False):
    def K(w):
        return x**w/(w*(1+w))
    pair = roots
    if at_zero:
        rho = mp.findroot(c.L, .5+1j*roots[0])
        s = rho
        ans = -mp.diff(c.L, rho, 2)/(2*mp.diff(c.L, rho)) - mp.log(x) + 1
        zeros = np.concatenate((pair[1:], -pair))
    else:
        zeros = np.concatenate((pair, -pair))
        ans = mp.mpc(0)
        if c.principal and s == 1:
            ans = mp.log(x)-1-mp.euler
        else:
            ans += c.F(s)
    if c.principal and s != 1:
        ans += K(1-s)
    first = 2 if c.principal else c.parity
    if first == 0 and s == 1:
        fp = -mp.diff(c.L, 0, 2)/(2*mp.diff(c.L, 0))
        ans += (1+mp.log(x)-fp)/x
        first = 2
    else:
        ans -= c.F(s-1)/x
    for j in range(48):
        ans -= K(-first-2*j-s)
    w = .5+1j*zeros-complex(s)
    ans = complex(ans) - sum(x**w/(w*(w+1)))
    # Even an unscanned pair has mass 2/(1/4+gamma^2).
    # For the tested real characters L(1/2) != 0.
    remaining = c.mass() - sum(2/(.25+pair**2)) + 2e-11
    g = math.sqrt(2/remaining-.25)
    t = abs(float(mp.im(s)))
    assert g > t
    ratio = (1+.25/g**2)/(1-t/g)**2
    budget = remaining * x**(.5-float(mp.re(s))) * ratio + 3e-10
    err = abs(ans-c.direct(s, x))
    check("residue sum", err <= budget,
          f"q={c.q} s={complex(s):.6g} x={x:g} error={err:.3g} budget={budget:.3g}")


def resonance(c, t):
    def signal(s, x):
        pole = x**(1-s)/((1-s)*(2-s)) if c.principal else 0
        return -(c.direct(s, x)-pole).real
    for x in [10000, N]:
        h = math.log(x)
        profile = [signal(.5+1j*(t+y/h), x) for y in [-math.pi, 0, math.pi]]
        check("critical peak", profile[1]>max(profile[0],profile[2])+h*.6,
              f"q={c.q} gamma={t:.9f} x={x} wings/center={np.round(profile,4)}")
    s = mp.mpc(.8, t)
    limit = -float(mp.re(c.F(s)))
    val = signal(complex(s), N)
    check("off-line saturation", abs(val-limit)<.16,
          f"q={c.q} gamma={t:.6f} sigma=.8 value={val:.6f} limit={limit:.6f}")


def main():
    for values in [[1], [0,1,1,-1,1,-1,-1], [0,1,-1,-1,1]]:
        c = Character(values)
        roots = c.roots()
        check("zero scan", len(roots)>150 and abs(c.L(mp.mpf('.5')))>1e-4,
              f"q={c.q} positive roots found={len(roots)} height=400")
        for t in [14.2, 199.2, 399.8]:
            s = mp.mpc(.5, t)
            error = abs(abs(c.hardy(t))-float(abs(c.L(s))))
            check("Euler-Maclaurin evaluator", error<2e-11, f"q={c.q} t={t} error={error:.3g}")
        for s, x in [(mp.mpc(.67,.8), 3.5), (mp.mpc(.5,1.3), N), (1, 3.5), (1, N)]:
            compare(c, roots, s, x)
        if c.q != 5:
            compare(c, roots, 0, N, at_zero=True)
            for t in roots[:3]:
                resonance(c, t)
        # Integrate the x-Mellin transform of a finite polynomial to infinity
        # exactly per interval, independently of the transform of each jump.
        s = .5+.4j
        w = 1.4+.2j
        n = terms[terms<=53]
        z = c.coeff[:len(n)] * n**(-s)
        v = 0j
        for j,a in enumerate(n):
            b = n[j+1] if j+1<len(n) else math.inf
            end = lambda e: 0 if math.isinf(b) else float(b)**(-e)
            v += sum(z[:j+1])*(float(a)**(-w)-end(w))/w
            v -= sum(z[:j+1]*n[:j+1])*(float(a)**(-w-1)-end(w+1))/(w+1)
        err = abs(v-sum(z*n**(-w))/(w*(w+1)))
        check("Mellin converse kernel", err<1e-13, f"q={c.q} error={err:.3g}")
    # Synthetic double zero: F=-2/(s-v)-g'/g for (s-v)^2 exp(3s).
    # Double pole of the integrand at either kernel pole. Subtracting two
    # terms of size 1/e needs extra precision, especially when forming -1-e.
    mp.mp.dps = 60
    for x in [3.5,N]:
        e = mp.mpf('1e-14')
        kernel = lambda w: mp.power(x,w)/(w*(w+1))
        first = -2/e-3-2*kernel(-e)
        second = -(-2/e-3)/x-2*kernel(-1-e)
        err = max(abs(first-(-3-2*(mp.log(x)-1))),
                  abs(second-(3+2*(1+mp.log(x)))/x))
        check("multiplicity-two collision limits",err<2e-11,
              f"x={x:g} max error={float(err):.3g}")
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
