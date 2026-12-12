"""Exact polynomial signs and independent numerical checks of the test identity."""

from math import comb, cosh, exp, fsum, log, pi, sqrt

from mpmath import mp
from scipy.integrate import quad


def derivative(poly):
    # e^v D(e^-v P) with coefficients in ascending order
    return [k*c-poly[k-1] if k else 0 for k, c in enumerate(poly+[0])]


def add(a, b, scale=1):
    return [(a[i] if i < len(a) else 0)+(b[i]*scale if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def shift(poly):
    return [sum(c*comb(i, j)*12**(i-j) for i, c in enumerate(poly) if i >= j)
            for j in range(len(poly))]


def certificate():
    p = [[1]]
    for _ in range(3):
        q = derivative(p[-1])
        p.append(add(derivative(q), q))
    test = add(p[3], p[2], -25)
    assert test == [0, 92, -250, 16, 73, -18, 1]
    assert shift(test) == [13488, 132332, 63398, 12160, 1153, 54, 1]
    assert min(shift(test)) > 0 and min(shift(p[2])) > 0
    print("Exact coefficients in ascending order after translation by 12")
    print("P2     ", shift(p[2]))
    print("P3-25P2", shift(test))


def on_line():
    # One shared quadrature, without using the prime data. The frequency
    # cutoff and Gauss rule are floating-point diagnostics only.
    import numpy as np
    from scipy.special import digamma, roots_legendre
    mp.dps = 30
    x, w = roots_legendre(320)
    x = 25*(x+1)
    w *= 25/pi
    def xi(t):
        s = mp.mpc(.5, t)
        val = s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
        assert abs(val.imag) < mp.mpf("1e-27")
        return float(val.real)
    weight = w*np.array([xi(t) for t in x])**2
    arch = -log(pi)+digamma(.25+.5j*x).real
    def eval_test(c):
        z = weight*(x*x+.25+c)
        return z@arch, np.cos(np.outer(np.log(np.arange(1, 13)), x)) @ z
    return eval_test


def inverse(n, c):
    def term(m):
        def integrand(u):
            x = 2*pi*m*n*cosh(u)
            p2 = x*((x-8)*x*x+14*x-4)
            p3 = x*(((((x-18)*x+98)*x-184)*x+100)*x-8)
            return (p3-c*p2)*exp(-x)
        return quad(integrand, 0, 6, epsabs=1e-17, epsrel=5e-14)[0]
    return -4*sqrt(n)*fsum(term(m*n1) for m in range(1, 17)
                            for n1 in range(1, 16//m+1))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    certificate()
    line = on_line()
    print("Numerical comparisons of inverse transforms and contour cancellation")
    print("     c        g(0)      g(log 2)   max inv err   contour err")
    for c in (-.25, 0, 25):
        real, values = line(c)
        bessel = [inverse(n, c) for n in range(1, 13)]
        assert all(z < 0 for z in bessel[1:])
        err = max(abs(a-b) for a, b in zip(values, bessel))
        prime = sum(2*log(p)*bessel[n-1]/sqrt(n)
                    for n, p in ((2, 2), (3, 3), (4, 2), (5, 5), (7, 7),
                                 (8, 2), (9, 3), (11, 11)))
        gap = abs(real+2*c-prime)
        assert err < 1e-9 and gap < 1e-9
        print(f"{c:6.2f} {values[0]:12.7f} {values[1]:12.7f}    {err:.2e}      {gap:.2e}")
    print(f"At c=25 the pole penalty in ordinary units is {50/bessel[0]:.9f}")
    print("PASS  exact signs and independent numerical normalizations")
