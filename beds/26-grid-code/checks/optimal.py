"""Sharp constant diagnostics independent of the synthetic lift arrays."""

from fractions import Fraction as F
from math import comb, cos, log, pi, sin, sqrt


def check_stencil(r):
    # Derivative of the interpolation polynomial at zero, antisymmetric.
    c = {0: F(0)}
    for j in range(1, r+1):
        c[j] = F((-1)**(j+1)*comb(2*r, r+j), j*comb(2*r, r))
        c[-j] = -c[j]
    for k in range(2*r+1):
        assert sum(b*j**k for j,b in c.items()) == int(k==1)
    for k in range(2*r):
        assert sum(j*b*j**k for j,b in c.items()) == int(k==0)
    # Exact cancellations of the leading exponent of L in (17).
    assert 1-2*r*(1+F(1,r))+(2*r+1) == 0
    assert 20*r-2-2*(2*r+1) == 16*r-4


def run():
    T = log(3)
    for r in range(1, 17):
        check_stencil(r)
    print("Centered digit stencils r=1..16, exact derivative and commutator moments")
    print("n    twice length x error, discrete sine and translated continuous sine")
    for n in (16, 64, 256, 1024, 4096):
        w = n*T
        a = [0] + [sqrt(2/(n+1))*sin(pi*j/(n+1)) for j in range(1, n+1)] + [0]
        loss = sqrt(sum((x-y)**2 for x,y in zip(a,a[1:])))
        assert abs(loss-2*sin(pi/(2*(n+1)))) < 1e-14
        # Integral of the shifted, zero-extended unit sine envelope.
        t = 1/n
        overlap = (1-t)*cos(pi*t)+sin(pi*t)/pi
        actual = sqrt(2*(1-overlap))
        assert loss < actual <= pi*t
        print(f"{n:4}  {2*w*loss:.7f}   {2*w*actual:.7f}")
    print(f"Predicted common limit {2*pi*T:.7f}")
    assert abs(2*w*loss-2*pi*T) < .002
    print("PASS  exact moments and independent upper and lower profile checks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
