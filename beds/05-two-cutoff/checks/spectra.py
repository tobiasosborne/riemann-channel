"""Reconstruct a four-level count from independent zeros of eight real characters."""
from math import log, pi, sqrt
import mpmath as mp
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.optimize import brentq
from scipy.special import loggamma
from sympy import factorint
from pairs import S, check, directed, quadratic

mp.mp.dps = 32


def kronecker_symbol(disc,n):
    if disc == 1:
        return 1
    if disc == -7:
        return [0,1,1,-1,1,-1,-1][n%7]
    if disc in (-4,8,-8):
        if n%2 == 0:
            return 0
        minus4 = 1 if n%4 == 1 else -1
        plus8 = 1 if n%8 in (1,7) else -1
        return {-4:minus4,8:plus8,-8:minus4*plus8}[disc]
    return kronecker_symbol(disc//(-7),n)*kronecker_symbol(-7,n)


def roots(chars):
    """Euler--Maclaurin on progressions, evaluated on the critical line."""
    q = len(chars)
    a = np.arange(1,q+1)
    coeff = np.asarray([chars[j%q] for j in a])
    n = np.arange(1,64*q+1)
    weights = coeff[(n-1)%q]/np.sqrt(n)
    logs = np.log(n)
    tail = n[-1]+a
    parity = int(chars[-1]<0)

    def hardy(t):
        s = .5+1j*t
        corr = tail**(-s)*(tail/(q*(s-1))+.5+q*s/(12*tail)
                 -q**3*s*(s+1)*(s+2)/(720*tail**3)
                 +q**5*np.prod([s+j for j in range(5)])/(30240*tail**5))
        value = weights@np.exp(-1j*t*logs)+coeff@corr
        phase = loggamma((s+parity)/2).imag + .5*t*log(q/pi)
        return (np.exp(1j*phase)*value).real

    mesh = np.arange(0,90.01,.18)
    values = [hardy(t) for t in mesh]
    return np.array([brentq(hardy,a,b) for a,b,y,z in zip(mesh,mesh[1:],values,values[1:]) if y*z<0])


def constants(chars):
    q = len(chars)
    if q==1:
        return -1-float(mp.euler), -float(mp.log(2*pi)), float(2+mp.euler-mp.log(4*pi))
    # L(1) and L'(1) by cancellation of the Hurwitz zeta poles.
    terms = [(i,mp.mpf(j)/q) for j,i in enumerate(chars) if i]
    L1 = -sum(i*mp.digamma(x) for i,x in terms)/q
    Lp = -mp.log(q)*L1-sum(i*mp.stieltjes(1,x) for i,x in terms)/q
    F1 = -Lp/L1
    # Hurwitz representation is regular near zero, including for even characters.
    def L(s):
        return q**(-s)*sum(i*mp.zeta(s,x) for i,x in terms)
    even = chars[-1]==1
    F0 = -mp.diff(L,0,2)/(2*mp.diff(L,0)) if even else -mp.diff(L,0)/L(0)
    B = mp.log(q/mp.pi)+mp.digamma(1 if not even else mp.mpf('.5'))-2*F1
    return float(F1),float(F0),float(B)


def background(x, chars, modulus, A0, F0):
    q = len(chars)
    even = q != 1 and chars[-1]==1
    # A0+D(infinity) and e contain opposite D(infinity).
    v0 = (1+log(x) if even else 0)-F0
    triv = range(-2 if q==1 or even else -1,-100,-2)
    D = 0.
    for p in factorint(modulus):
        if q % p == 0:
            continue
        power, value = p, chars[p%q]
        while power <= x:
            D -= log(p)*value*(1/power-1/x)
            power *= p
            value *= chars[p%q]
    return (log(x) if q==1 else 0)+A0+v0/x+D-sum(x**(v-1)/((v-1)*v) for v in triv)


# The four characters of the units mod 8 have primitive discriminants 1,-4,8,-8.
# Multiplication by the quadratic character mod 7 multiplies these by -7.
weights = {1:64.,3:4.,5:1.,7:16.}
direct = directed(8,weights,weights)
back, centered, budget, low, high, distance = 0.,0.,0.,0.,0.,0.
sectors = {}
times = np.log(list(weights.values()))
for base in (1,-4,8,-8):
    psi = lambda n: int(kronecker_symbol(base,n))
    z = np.array([sqrt(v)*psi(s) for s,v in weights.items()])
    parity = psi(-1)
    for sign,disc,modulus in ((1,base,8),(-1,-7*base,56)):
        q = abs(disc)
        chars = [int(kronecker_symbol(disc,j)) for j in range(q)]
        h = roots(chars)
        A,F0,B = constants(chars)
        masses = 2/(.25+h*h)
        sectors[disc] = (h,masses,B,A,F0,chars)
        missing = B-sum(masses)
        check("positive missing spectral mass",max(0,-missing,missing-.07),
              f"conductor={q} roots={len(h)} first={h[0]:.8f} missing={missing:.8f}")
        slot = sign*parity/8
        # This evaluates the full quadratic form on the detected spectral atoms.
        polynomial = lambda g: abs(np.exp(1j*np.outer(g,times))@z)**2 - z@z
        spectral = slot*(masses@polynomial(h))
        centered += spectral
        # Bound missing off-diagonal terms by the sum of their absolute coefficients.
        envelope = sum(abs(i*j) for k,i in enumerate(z) for l,j in enumerate(z) if k != l)
        budget += abs(slot)*missing*envelope
        direct_zero = 0.
        for s,w in weights.items():
            for r,v in weights.items():
                if w > v:
                    ratio = w/v
                    coeff = 2*slot*psi(s)*psi(r)
                    back += coeff*w*background(ratio,chars,modulus,A,F0)
                    direct_zero += coeff*sqrt(w*v)*(masses@np.cos(h*log(ratio)))
        check("ordered zeros against spectral square", abs(spectral-direct_zero),f"D={disc}")
        # The levels are integer powers of 4. The real-polynomial extrema in
        # u=cos(g*log 4) are determined by endpoints and stationary points.
        powers = [3,1,0,2]
        coeffs = np.zeros(4)
        for k,i in enumerate(z):
            for l,j in enumerate(z):
                if l != k:
                    coeffs[abs(powers[k]-powers[l])] += slot*i*j
        f = Chebyshev(coeffs)
        points = [-1,1] + [x.real for x in f.deriv().roots() if abs(x.imag)<1e-10 and abs(x.real)<1]
        lower,upper = min(f(points_i) for points_i in points),max(f(points_i) for points_i in points)
        low += B*lower
        high += B*upper
        check("sharp mass endpoints and spectral sample",
              max(0.,lower-min(slot*polynomial(h)),max(slot*polynomial(h))-upper),f"D={disc}")
        # Verify the two-state polarization underlying the star slack on each spectrum.
        y, w = 16, sign*.75
        K = masses@np.cos(h*log(y))
        d2 = abs(w)/2*(masses@(abs(1-np.sign(w)*np.exp(1j*h*log(y)))**2))
        distance += abs(d2-(abs(w)*sum(masses)-w*K))
check("signed two-state distances",distance)
err = abs(back+centered-direct)
check("four-scale zero reconstruction within omitted mass", max(0.,err-budget),
      f"prime={direct:.9f} zero={back+centered:.9f} discrepancy={err:.8f} budget={budget:.8f}")
check("optimal interval with masses alone",max(0,back+low-direct,direct-back-high),
      f"background={back:.9f} interval=[{back+low:.9f},{back+high:.9f}]")

# Complete long-source comparison on a small profile. Prime side computes each
# progression directly; the norm side uses zeros and the analytic backgrounds.
a, b, x, x1, f, m, count_A, count_B = 160, 8, 20, 80, 4, 2, 2, 1
baseline = f*a*log(b)**5
prime_slack = offset = baseline
distances = tail = 0.
c_one = None
for coeff,Q,y in ((m*a*count_B,4,x),(-m*a*count_B,4,x1),(m*a*count_A,1,x1)):
    bases = (1,-4) if Q==4 else (1,)
    phi = len(bases)
    const = 0.
    for base in bases:
        for sign,disc,modulus in ((1,base,Q),(-1,-7*base,7*Q)):
            h,masses,B,A0,F0,chars = sectors[disc]
            cond = len(chars)
            bad = [p for p in factorint(modulus) if cond%p != 0]
            Ac = A0 - sum(log(p)*chars[p%cond]/(p-chars[p%cond]) for p in bad)
            const += sign*Ac/phi
            e = background(y,chars,modulus,A0,F0)-Ac-(log(y) if disc==1 else 0)
            l = coeff*sign/phi
            w = l/sqrt(y)
            offset -= l*e + abs(w)*B
            distances += abs(w)/2*(masses@(abs(1-np.sign(w)*np.exp(1j*h*log(y)))**2))
            tail += 2*abs(w)*(B-sum(masses))
    if Q==1:
        c_one = const
    prime_R = S(lambda n: (n%Q==1%Q)*(1-quadratic(n)),y)-log(y)/phi-const
    prime_slack -= coeff*prime_R
self_weights = {1:2,3:2,5:2,7:8}
raw_long = directed(8,self_weights,{1:a,5:a})
main_prime = a*(log(a)-sum(map(log,self_weights.values()))/f+c_one)
check("centered long-source progression identity",
      abs(prime_slack-(baseline-m*(raw_long-count_A*main_prime))),
      f"raw long={raw_long:.9f} centered={raw_long-count_A*main_prime:.9f}")
check("complete three-slot star slack within omitted mass",
      max(0,-offset,abs(prime_slack-offset-distances)-tail),
      f"prime slack={prime_slack:.9f} norm estimate={offset+distances:.9f} omitted<={tail:.6f}")
