"""Independent prime-power sieve and critical-line root brackets. No zero list input."""
import math
import numpy as np
import mpmath as mp
from scipy.optimize import brentq
from scipy.special import loggamma
from scipy.integrate import quad
from sympy import primerange

mp.mp.dps = 38
chi7 = [0,1,1,-1,1,-1,-1]
def check(label, ok, message):
    print("PASS" if ok else "FAIL", label, message)
    if not ok:
        raise AssertionError(label)

def ordinates(q):
    # Euler-Maclaurin on each progression, starting the tails at q*N+a.
    N = 100
    aa = np.arange(1,q+1)
    coeff = np.ones(1) if q==1 else np.array([chi7[a%7] for a in aa])
    terms = np.arange(1,q*N+1)
    weights = coeff[(terms-1)%q]/np.sqrt(terms)
    logs = np.log(terms)
    tails = q*N+aa
    def hardy(t):
        s = .5+1j*t
        rem = tails**(-s)*(tails/(q*(s-1))+.5+q*s/(12*tails)
                           -q**3*s*(s+1)*(s+2)/(720*tails**3)
                           +q**5*np.prod([s+j for j in range(5)])/(30240*tails**5))
        value = weights@np.exp(-1j*t*logs)+coeff@rem
        phase = np.imag(loggamma((s+(q==7))/2)) + t/2*math.log(q/math.pi)
        return (np.exp(1j*phase)*value).real
    grid = np.arange(0,100.01,.2)
    vals = [hardy(t) for t in grid]
    return np.array([brentq(hardy,l,r,xtol=1e-12) for l,r,a,b in zip(grid,grid[1:],vals,vals[1:]) if a*b<0])

def prime_sum(q,x):
    s = 0.
    for p in primerange(2,int(x)+1):
        n = p
        while n<=x:
            s += math.log(p)*(1 if q==1 else chi7[n%7])*(1/n-1/x)
            n *= p
    return s

def special(q):
    if q==1:
        return float(-1-mp.euler),float(-mp.log(2*mp.pi)),float(2+mp.euler-mp.log(4*mp.pi))
    # Hurwitz-zeta sums are regular at one after cancellation. Use digamma and
    # generalized Stieltjes constants there.
    L1 = -sum(c*mp.digamma(mp.mpf(j)/q) for j,c in enumerate(chi7) if c)/q
    Lp = -mp.log(q)*L1-sum(c*mp.stieltjes(1,mp.mpf(j)/q) for j,c in enumerate(chi7) if c)/q
    F1 = -Lp/L1
    L = lambda s: mp.dirichlet(s,chi7)
    F0 = -mp.diff(L,0)/L(0)
    return float(F1),float(F0),float(mp.log(q/mp.pi)+mp.digamma(1)-2*F1)

for x in (4., 31.5, 256.):
    L = math.log(x)
    for u in (.5,1.,2.,x,2*x):
        t = math.log(u)
        lo,hi = max(0.,-t),min(L,L-t)
        square = quad(lambda v: math.exp(-(v+t)/2-v/2),lo,hi)[0] if lo<hi else 0.
        a = math.exp(-abs(t)/2)-math.exp(abs(t)/2)/x
        check("reflected convolution",abs(square-max(a,0))<1e-12,f"x={x} u={u} residual={abs(square-max(a,0)):.2g}")
    z = .38+.83j
    k = lambda u: min(1,1/u)
    f = lambda v: np.exp(v*z)*(k(np.exp(v))-k(np.exp(v)/x)/x)
    numeric = sum(quad(lambda t: part(f(t)), -110,L,points=[0])[0]*fac for part,fac in [(np.real,1),(np.imag,1j)])
    expected = (1-x**(z-1))/(z*(1-z))
    check("one-sided completion Mellin",abs(numeric-expected)<1e-10,abs(numeric-expected))

records = {}
for q in (1,7):
    h = ordinates(q)
    mass0 = 2*np.sum(1/(.25+h*h))
    c,F0,B = special(q)
    miss = B-mass0
    check("root scan and missing mass", len(h)>20 and 0<miss<.03,
          f"q={q} roots={len(h)} first={h[0]:.11f} B={B:.10f} uncovered={miss:.8f}")
    rho = .5+1j*h
    for x in (4.,31.5,256.,1000.):
        C = 2*np.real(np.sum(x**(rho-1)/(rho*(1-rho))))
        triv = range(-2 if q==1 else -1,-80,-2)
        e = -F0/x -sum(x**(v-1)/((v-1)*v) for v in triv)
        p = prime_sum(q,x)
        rem = p-(math.log(x) if q==1 else 0)-c
        err = abs(rem-C-e)
        sq = 2*sum(abs((1-x**(rho-1))/(1-rho))**2)
        identity = (1+1/x)*mass0-2*C
        check("explicit formula",err<=miss/math.sqrt(x)+1e-9,
              f"q={q} x={x} prime={p:.9f} centered={rem:.9f} tail_error={err:.8g} budget={miss/math.sqrt(x):.8g}")
        check("square and coefficient bound",abs(sq-identity)<1e-12 and abs(C)<=B/math.sqrt(x),
              f"q={q} W_partial={sq:.9f} scaled coefficient={math.sqrt(x)*C:.9f}")
        records[q,x] = (rem,C,e,miss,B,sq)
for x in (4.,31.5,256.,1000.):
    r,c,e,tail,B,sq = np.subtract(records[1,x],records[7,x])
    budget=(records[1,x][3]+records[7,x][3])/math.sqrt(x)
    check("signed R, not a positive functional",abs(r-c-e)<=budget+1e-9 and
          sq+records[1,x][3]*(1+1/math.sqrt(x))**2<0,
          f"x={x} R={r:.9f} R_from_zeros={c+e:.9f} budget={budget:.8g} signed square={sq:.9f}")

# Deleted Euler factors, including a nonreal character (mod 5, induced to 10).
def raw(char,x):
    total=0j
    for p in primerange(2,int(x)+1):
        n=p
        while n<=x:
            total += math.log(p)*char(n)*(1/n-1/x)
            n*=p
    return total

for x in (4.,31.5,256.):
    chi=lambda n: [0,1,1j,-1j,-1][n%5]
    bad=-math.log(2)*sum(chi(2)**j*(2.**-j-1/x) for j in range(1,math.floor(math.log2(x))+1))
    exact=raw(lambda n: chi(n) if n%2 else 0,x)-raw(chi,x)
    check("imprimitive missing powers",abs(exact-bad)<1e-14,(x,exact,bad))
    for u in (.2,.8,1.4):
        conv=quad(lambda v: 1.,u,1.)[0] if u<=1 else 0.
        check("one-sided factorization",abs(conv-max(1-u,0))<1e-14,(u,conv))
    # Double-pole finite part at a trivial zero, using an independent meromorphic toy F.
    w=mp.mpf('1e-12')
    h=mp.mpf('1.7')
    residue=(-(-1/w+h)/x - x**(-1-w)/((-1-w)*(-w)))
    check("even trivial-zero finite part",abs(residue-(1+mp.log(x)-h)/x)<1e-9,
          (x,float(residue)))

# Three cutoffs/coefficient signs as in (5), q0=1 for a small identity test.
# The records here are analytical test inputs, not admissible Lean data.
baseline=10.
slack=baseline
background=baseline
distances=0.
budget=0.
for A,x in ((3.,31.5),(-3.,256.),(5.,256.)):
    for sign,q in ((1,1),(-1,7)):
        rem,C,e,missing,B,sq=records[q,x]
        w=A*sign/math.sqrt(x)
        slack-=A*sign*rem
        background-=A*sign*e+abs(w)*B
        roots=ordinates(q)
        weights=2/(.25+roots**2)
        phase=np.exp(1j*roots*math.log(x))
        distances+=abs(w)/2*sum(weights*abs(1-np.sign(w)*phase)**2)
        budget+=2*abs(w)*missing
check("fixed-space star norm",background>0 and abs(background+distances-slack)<budget,
      f"prime slack={slack:.10f} known offset={background:.10f} truncated squared distances={distances:.10f} omitted budget={budget:.8f}")
