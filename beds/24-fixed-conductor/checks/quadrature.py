"""Independent floating-point checks of the moments used in the certificate."""
from math import pi
import numpy as np
from scipy.special import betainc, digamma, loggamma
from flint import arb
from certificate import base, matrix, primes


CHI = np.array([0, 1, 1j, -1j, -1])
OMEGA = np.sum(CHI * np.exp(2j*pi*np.arange(5)/5))/(1j*np.sqrt(5))
LAMBDA = 2*pi/5
C = 4*np.sqrt(pi/(2*LAMBDA))


def direct_density(x, size):
    # Average the ordinary sums through size + Binomial(size, 1/2).
    # This route uses neither the divisor convolution nor a Bessel function.
    n = np.arange(1, 2*size+1)
    weights = np.ones(2*size)
    k = n[size:] - size
    weights[size:] = betainc(k, size+1-k, .5)
    coef = weights * CHI[n % 5] / np.sqrt(n)
    out = np.empty(x.size)
    for start in range(0, x.size, 256):
        sl = slice(start, start+256)
        f = np.exp(-1j*np.outer(x[sl], np.log(n))) @ coef
        s = .5 + 1j*x[sl]
        gamma = np.exp(loggamma((s+1)/2) + (s+1)/2*np.log(5/pi))
        out[sl] = abs(f*gamma)**2
    return out


def data():
    ps = primes(181)
    a = arb(".60")
    mat, points = matrix(ps, a, arb(".66"), 64)
    rhs = base(ps, a)
    coeff = -(mat.transpose() * (mat * mat.transpose()).solve(rhs))
    vec = np.array([float(v) for v in coeff.entries()])
    v = np.array([complex(z) for z in points]) / LAMBDA
    # Compare one genuinely complex input, including its reflection.
    index = 6
    u = .57 - .31j
    target = np.array([float(mat[j, index])*u.real + float(mat[j, index+64])*u.imag
                       for j in range(len(ps))])
    ps = np.array(ps)
    scale = 2*C*np.sqrt(ps)*np.log(ps)*np.exp(-.60*ps)
    return ps, v, vec[:64]+1j*vec[64:], (v[index], u), target*scale


def run(settings, params):
    limit, step, size = settings
    ps, v, vec, (z, u), expected = params
    x = np.arange(-limit, limit, step)
    density = direct_density(x, size)*step/(2*pi)
    terms = np.exp(-1j*np.outer(x, np.log(v))) @ (OMEGA*vec/v)
    anchor = np.exp(-.17*x) + .01*np.cosh(1.03*x)
    initial = anchor + 2*terms.real
    probe = 2*(OMEGA*u/z * np.exp(-1j*x*np.log(z))).real
    weights = np.column_stack([density*initial, density*probe, density*anchor])
    loc = CHI[ps % 5]*np.exp(-np.outer(.5+1j*x, np.log(ps)))
    towers = 2*np.log(ps)*(loc/(1-loc)).real
    reversed_loc = CHI[ps % 5].conj()*np.exp(-np.outer(.5+1j*x, np.log(ps)))
    backwards = 2*np.log(ps)*(reversed_loc/(1-reversed_loc)).real
    zero, measured, nonzero = (weights.T @ towers)
    wrong = (weights[:, 1] @ backwards)
    first = weights[:, 1] @ (2*np.log(ps)*loc.real)
    arch = np.log(5/pi) + digamma(.75+.5j*x).real
    print(f"|x| < {limit}, step {step}, binomial size {size}")
    print(f"  maximum initial tower moment     {max(abs(zero)):.3e}")
    print(f"  uncorrected moment at 7          {nonzero[2]:+.9f}")
    print(f"  maximum complex probe mismatch   {max(abs(expected-measured)):.3e}")
    print(f"  first powers only                {max(abs(expected-first)):.6f}")
    print(f"  conjugate character              {max(abs(expected-wrong)):.6f}")
    print(f"  archimedean sum discrepancy      {max(abs(weights.T @ arch - (weights.T @ towers).sum(axis=1))):.3e}")
    assert max(abs(zero)) < 1e-10
    assert max(abs(expected-measured)) < 1e-10
    assert max(abs(expected-first)) > .01
    assert max(abs(expected-wrong)) > .01
    assert abs(nonzero[2]) > .0001
    assert max(abs(weights.T @ arch - (weights.T @ towers).sum(axis=1))) < 1e-10


if __name__ == "__main__":
    params = data()
    run((72, 1/16, 320), params)
    run((96, 1/32, 512), params)
