"""Rational upper bounds for the code on the entire interval |t| <= log 3."""

from fractions import Fraction as F
from math import ceil, comb, factorial, isqrt


def bump():
    # The normalized t^4 (1-t)^4 bump used for the narrow strips.
    p = [0]*4 + [(-1)**j*comb(4,j) for j in range(5)]
    def squared(p):
        return sum(F(c*d,i+j+1) for i,c in enumerate(p) for j,d in enumerate(p))
    norm = squared(p)
    out = []
    for _ in range(3):
        p = [i*c for i,c in enumerate(p)][1:]
        out.append(isqrt(ceil(squared(p)/norm))+1)
    return out


def exponent(x):
    """An integer n such that x < 10**n, evaluated by integer comparisons."""
    assert x > 0
    return len(str(ceil(x)))


def bound(eps):
    d, E, A = 3, 2200, 1
    # T = log(3), e^T=3.  pi < 22/7.  The log bump is normalized
    # sin^2(pi t), with derivative norm 2 pi / sqrt(3) < 4.
    t, pi, cw = F(11,10), F(22,7), 4
    c1, c2, c3 = bump()
    assert sum(t**k / factorial(k) for k in range(7)) > 3
    L = ceil(t*cw*F(5,4)/eps)
    R = ceil(2*A*(1+cw+E+d*c1)/eps)
    # e < sum through 10 plus (12/11)/11! < 2.71829.
    e = F(271829,100000)
    assert sum(F(1,factorial(k)) for k in range(11)) + F(12,11*factorial(11)) < e
    xmax = R * e**L
    width = eps/(4*pi*A*xmax)
    ymax = (1+width)*xmax*3
    b1, b2, b3 = [c*(3*d/(R*width))**j for j,c in enumerate([c1,c2,c3],1)]
    D = (1+F(cw,L)+E+d*c1)/R
    # Solve the linear and quadratic parts of (8) separately.
    terms = (ymax+2)*b3/6+b2/4
    m = ceil(max(2*(ymax+A+3)+1, 20*(b1+pi*A)/eps,
                 isqrt(ceil(20*t*terms/eps))+1))
    m += m % 2
    h = F(1,m)
    assert ymax+A+3*h < F(m,2)
    rho2 = (h*b1)**2
    assert rho2 < 1 and width < 1
    motion = 2*rho2+t*(F(cw,L)+terms*h*h+h*b1/2)
    shift = A*D+2*rho2
    phase = 2*pi*A*width*xmax+pi*A*h+2*rho2
    energy = 9*pi/(1-rho2)*(xmax**2+(D+c1*d/(R*width))**2/36)
    assert max(motion, shift, phase) < eps
    def upper(x):
        return f"{ceil(100000*x)/100000:.5f}"
    print(f"{str(eps):>6} {L:4} {R:7} {upper(shift)}  {upper(phase)}  {upper(motion)}"
          f"       {exponent(m*m):4}       {exponent(energy):4}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Any 3-dimensional Hermitian clock of norm <= 2200, |t| <= log 3, |a|,|b| <= 1")
    print("Strip derivative upper bounds", *bump())
    print("   eps    L       R  shift    phase    motion    levels<10^  N+1/2<10^")
    for e in (F(1,4), F(1,10), F(1,20), F(1,100)):
        bound(e)
    print("PASS  rational upper bounds, including the margin, cell loss and generator error")
