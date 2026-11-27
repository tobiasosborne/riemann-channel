"""Discriminant 11 via norms, point counts, eta coefficients and a Mellin integral."""
import math
import numpy as np
import mpmath as mp
from scipy.signal import fftconvolve
from scipy.optimize import brentq
from scipy.special import roots_legendre, digamma

N = 10**6
bad = []
def check(label, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}")
    if not ok:
        bad.append(label)


def coefficients(n):
    # Euler's pentagonal theorem. Convolutions are rounded only after
    # checking the entire array's distance from integer coefficients.
    e = np.zeros(n)
    for k in range(-math.isqrt(n)-1, math.isqrt(n)+2):
        i = k*(3*k-1)//2
        if i < n:
            e[i] = 1-2*(k%2)
    e2 = fftconvolve(e,e)[:n]
    v = np.zeros(n)
    v[::11] = e2[:len(v[::11])]
    a = fftconvolve(e2,v)[:n]
    err = max(abs(a-np.rint(a)))
    check("eta product integer rounding",err<1e-7,f"max error={err:.3g}")
    return np.r_[0,np.rint(a).astype(int)]


def primes(n):
    b = np.ones(n+1,dtype=bool)
    b[:2] = False
    for p in range(2,math.isqrt(n)+1):
        if b[p]:
            b[p*p::p] = False
    return np.flatnonzero(b)


def brandt(a):
    largest = 103
    # Norm Q=(a+c/2)^2+11c^2/4+(b+d/2)^2+11d^2/4.
    h = np.zeros(largest+1,dtype=int)
    for c in range(-math.isqrt(4*largest//11),math.isqrt(4*largest//11)+1):
        for v in range(-20,21):
            n = v*v+v*c+3*c*c
            if n<=largest:
                h[n] += 1
    counts = np.convolve(h,h)
    for p in map(int,primes(largest)):
        if p==11:
            continue
        diag = counts[p]//4
        off = p+1-diag
        A = np.array([[diag,off],[3*off//2,p+1-3*off//2]])
        tally = [0]*p
        for y in range(p):
            tally[(y*y+y)%p] += 1
        affine = sum(tally[(x**3-x*x-10*x-20)%p] for x in range(p))
        ap = p-affine
        ok = counts[p]%4==0 and off%2==0 and ap==np.trace(A)-(p+1)==a[p]
        check("norm Brandt / point count / eta",ok,f"p={p} A={A.tolist()} a_p={ap}")

        # Independently form the integer power-sum matrix from the adjacency.
        C0,C1 = 2*np.eye(2,dtype=object),A.astype(object)
        b0,b1 = 2,int(ap)
        for k in range(2,6):
            C0,C1 = C1,A@C1-p*C0
            b0,b1 = b1,ap*b1-p*b0
            P = p**k
            Pi = np.array([[.6,.4],[.6,.4]])
            actual = np.asarray(C1,dtype=float)/(P+1)
            expected = Pi+(np.eye(2)-Pi)*b1/(P+1)
            error = np.max(abs(actual-expected))
            distance = np.max(abs(actual-Pi)*np.sqrt(np.array([.6,.4])[:,None]/[.6,.4]))
            if error>2e-14 or actual.min() < -1e-14 or distance>2*math.sqrt(P)/(P+1)+2e-14:
                raise AssertionError((p,k,error,distance))
    check("quotient matrices by integer recurrence and weighted entry bound",True,
          "all good primes <=103, k=2..5, tolerance=2e-14")


def mellin_rule(nodes):
    # Independent evaluation via the product itself, not its coefficients.
    v,w = roots_legendre(nodes)
    v,w = 2*(v+1),2*w
    q = np.exp(-2*np.pi*np.exp(v)/math.sqrt(11))
    f = q.copy()
    for k in range(1,35):
        f *= ((1-q**k)*(1-q**(11*k)))**2
    def evaluate(z, derivative=False):
        if derivative:
            return sum(w*f*v*(np.exp(z*v)-np.exp((2-z)*v)))
        return sum(w*f*(np.exp(z*v)+np.exp((2-z)*v)))
    return evaluate


def independent_zeros():
    quadrature = mellin_rule(128)
    roots = []
    for lo in np.arange(0,16,.1):
        fun = lambda t: quadrature(1+1j*t).real
        if fun(lo)*fun(lo+.1)<0:
            roots.append(brentq(fun,lo,lo+.1))
        if len(roots)==3:
            break
    mp.mp.dps = 30
    for j,t in enumerate(roots):
        # mpmath quadrature with the analytically identical infinite product.
        def integrand(v, height, deriv=False):
            q = mp.exp(-2*mp.pi*mp.exp(v)/mp.sqrt(11))
            phase = -v*mp.sin(height*v) if deriv else mp.cos(height*v)
            return 2*mp.exp(v)*phase*q*(mp.qp(q)*mp.qp(q**11))**2
        def integral(height, deriv=False):
            return mp.quad(lambda v: integrand(v,height,deriv),[0,1,2,4])
        slope = integral(t,True)
        t = float(t-integral(t)/slope)
        roots[j] = t
        err = float(abs(integral(t)/slope))
        check("independent Mellin zero",err<2e-13,f"t={t:.10f} residual/slope={err:.2g}")
    assert len(roots)==3
    return roots,quadrature


class Sums:
    def __init__(self,a):
        p = primes(N)
        p = p[p!=11]
        self.p = p
        self.lp = np.log(p)
        self.ap = a[p]
        self.q,self.logp,self.b,self.shell,self.k,self.r,self.minentry = [],[],[],[],[],[],[]
        for P,ap in zip(map(int,p),self.ap):
            val = ap/math.sqrt(P)
            power = P
            prev,b = 2.,val
            old,h = 1.,val
            k = 1
            while power<=N:
                normalized = b*math.sqrt(power)/(power+1)
                projection = np.array([[.6,.4],[.6,.4]])
                entries = projection+(np.eye(2)-projection)*normalized
                self.minentry.append(entries.min())
                self.q.append(power)
                self.k.append(k)
                self.logp.append(math.log(P))
                self.b.append(b)
                # h_{k-2}=val*h_{k-1}-h_k for k>=2; for k=1 it's 0.
                self.shell.append((h-(val*old-h)/P)/(1+1/P))
                self.r.append(1+1/power)
                prev,b = b,val*b-prev
                old,h = h,val*h-old
                power *= P
                k += 1
        for name in ('q','logp','b','shell','k','r'):
            setattr(self,name,np.asarray(getattr(self,name)))
        check("all quotient power kernels stochastic",min(self.minentry)>-2e-14,
              f"pairs={len(self.q)} min entry={min(self.minentry):.2g}")

    def data(self,x,t,sigma):
        s = sigma+1j*t
        taper = np.maximum(0,1-self.q/x)
        weights = self.logp * self.q**(-s) * taper
        full = np.sum(weights*self.b)
        square = np.sum((weights*self.b)[self.k==2])
        shell = np.sum(weights*self.shell)
        prime = np.sum(self.lp*self.ap/(self.p+1)*
                       self.p**(-(s-.5))*np.maximum(0,1-self.p/x))
        return prime,full,square,shell


def main():
    a = coefficients(N)
    brandt(a)
    roots,Lambda = independent_zeros()
    data = Sums(a)
    t = 1.2
    z = 2+1j*t  # classical argument = unitary 1.5 + it
    F = math.log(math.sqrt(11)/(2*math.pi))+digamma(z)-Lambda(z,True)/Lambda(z)
    F -= math.log(11)/(11**z-1)  # remove the bad Euler factor a_11=1
    p = data.p
    prime,full,_,_ = data.data(N,t,1.5)
    powtail = data.k>=2
    weights = data.logp*data.q**(-1.5-1j*t)*np.maximum(0,1-data.q/N)
    denom = np.sum(data.lp*(data.ap/np.sqrt(p))*p**(-1.5-1j*t)*(1-p/N)/(p+1))
    err = abs(prime-(full-np.sum((weights*data.b)[powtail])-denom))
    check("ordinary-rate decomposition",err<1e-12,f"error={err:.3g}")
    check("analytic good logarithmic derivative",abs(F-full)<.01,
          f"F={F:.8f} smoothed={full:.8f} error={abs(F-full):.3g}")
    for x in [10000,100000,N]:
        R = np.sum(data.lp*np.maximum(0,1-p/x))
        Rex = np.sum(data.logp*data.r*np.maximum(0,1-data.q/x))
        check("critical jump rates",max(abs(2*R/x-1),abs(2*Rex/x-1))<.035,
              f"x={x} prime={R:.3f} quotient={Rex:.3f} x/2={x/2:g}")
        prime,full,sq,sphere = data.data(x,0,.5)
        logx = math.log(x)
        check("central squares",abs(sq.real+.5*logx)<2.4 and abs((sphere-full).real-.5*logx)<3.,
              f"x={x} full square={sq.real:.4f} sphere-full={(sphere-full).real:.4f} half log x={logx/2:.4f}")
        for t in roots:
            values = np.array([data.data(x,t+y/logx,.5)[:2] for y in [-math.pi,0,math.pi]])
            decay = -values.real
            ok = np.all(decay[1]-np.maximum(decay[0],decay[2]) > .5*logx)
            check("critical prime and exact quotient peaks",ok,
                  f"x={x} gamma={t:.8f} prime wings/center={np.round(decay[:,0],3)} exact={np.round(decay[:,1],3)}")
    raise SystemExit(bool(bad))


if __name__ == "__main__":
    main()
