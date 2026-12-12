"""Finite exact algebra and an independent Fourier check of the added residual."""

from fractions import Fraction as Fr
from math import cos, exp, log, pi, sqrt

from scipy.integrate import quad


def local(K, trace):
    # Coefficients in ascending powers from the division in (9).
    assert K % 4 == 2 and abs(trace) <= 1
    poly = [Fr(0)] * (K+1)
    for i in range(K//2):
        for j, b in enumerate([1, -trace, 1]):
            poly[2*i+j] += (-1)**i * b
    assert poly == poly[::-1] and poly[0] == poly[-1] == 1
    # Compute A^{-1} and -X A'/A, without using the roots.
    recip, sums = [Fr(1)], [Fr(K)]
    for r in range(1, 3*K+2):
        recip.append(-sum(poly[j]*recip[r-j] for j in range(1, min(r, K)+1)))
        sums.append(-sum(j*poly[j]*recip[r-j] for j in range(1, min(r, K)+1)))
    # The moving pair has power sums given by a two-term recurrence.
    moving = [Fr(2), trace]
    for r in range(2, len(sums)):
        moving.append(trace*moving[-1] - moving[-2])
    for r in range(1, len(sums)):
        baseline = K*(-1)**(r//K) if r % K == 0 else 0
        old_pair = 0 if r % 2 else 2*(-1)**(r//2)
        assert sums[r] == baseline + moving[r] - old_pair
        assert abs(sums[r]) <= K
        assert abs(recip[r]) <= (r % K == 0) + r*r*abs(trace)
    assert sums[1] == trace == recip[1]
    return sums


def run():
    traces = list(map(Fr, (-1, '-2/3', '-1/8', 0, '1/8', '2/3', 1)))
    for K in (6, 10, 22, 42):
        data = [local(K, t) for t in traces]
        for j in range(1, len(traces)):
            for r in range(1, len(data[j])):
                assert abs(data[j][r]-data[j-1][r]) <= 2*r*(traces[j]-traces[j-1])
        print(f"K={K:2d}  {len(data)} rational traces, exact identities through r={3*K+1}")
    # Deliberately small K and large prescribed traces make the higher powers
    # and the change at p_* easy to detect in this test of the signs.
    K, star = 6, 3
    terms = []
    for p, tr in zip((2, 3, 5, 7, 11), map(Fr, (0, '-1/8', '2/3', 0, '-1/3'))):
        for r, s in enumerate(local(K, tr)[1:], 1):
            if r >= 2 or p == star:
                terms.append((r*log(p), log(p)*float(s)/K * p**(-r/2)))
    sigma = .7
    g = lambda u: sigma/sqrt(2*pi)*exp(-.5*(sigma*u)**2)
    arithmetic = 2*sum(g(t)*a for t, a in terms)
    def density(x):
        return sum(a*cos(x*t) for t, a in terms)/pi
    paired = 2*quad(lambda x: exp(-.5*(x/sigma)**2)*density(x), 0, 10,
                    epsabs=1e-14, epsrel=1e-12)[0]
    assert abs(paired - arithmetic) < 1e-13
    assert abs(paired + arithmetic) > 1e-3
    print(f"Finite power correction {paired:.10f}, independent Gaussian integral agrees within 1e-13")
    print(f"Error if subtracted with reversed sign {abs(paired+arithmetic):.9f}")
    print("PASS  local polynomials, power sums, Lipschitz bounds, coefficient envelope and sign")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
