"""Interval certificate for the two finite matrices in Bed 24.

Run with Python and python-flint. All decimal inputs are string literals.
The two analytic tail bounds used here are derived in the proof.
"""
from functools import lru_cache
from math import isqrt
import flint
from flint import acb, arb, arb_mat, ctx


ctx.prec = 256
PI = arb.pi()
L = 2 * PI / 5
THETA = arb("1.03")
I = acb(0, 1)
CHI = [acb(0), acb(1), I, -I, acb(-1)]
OMEGA = sum(CHI[j] * (I * j * L).exp() for j in range(5)) / (I * arb(5).sqrt())
ERR = arb(0, "1e-32")
ONE = arb(1)


def primes(n):
    return [p for p in range(2, n + 1) if p != 5
            and all(p % j for j in range(2, isqrt(p) + 1))]


def interval_error(z, eps):
    return z + acb(eps, eps)


def asymptotic_coefficients(count):
    # Terms for R(w) in powers of 1/w, with one extra for the error.
    values = [ONE]
    for j in range(count):
        values.append(-values[-1] * (2*j + 1)**2 / (8 * (j + 1)))
    return values


ASYM = asymptotic_coefficients(48)


def scaled_k(w):
    """Enclose sqrt(2w/pi) exp(w) K_0(w) in the right half-plane."""
    assert w.real > 0
    if abs(w) < 32:
        val = (2*w / PI).sqrt() * w.exp() * w.bessel_k(0)
        assert val.rel_accuracy_bits() > 100
        return val
    inv = 1/w
    polynomial = acb(0)
    for term in reversed(ASYM[:-1]):
        polynomial = term + inv * polynomial
    remainder = abs(ASYM[-1]) * abs(inv)**48
    assert remainder < arb("1e-25")
    return interval_error(polynomial, arb(0, remainder))


@lru_cache(None)
def multiplicity(p, k):
    value = sum(k % j == 0 for j in range(1, k+1))
    if k % p == 0:
        value += multiplicity(p, k // p)
    return value


def column(ps, z, a):
    """All normalized tower sums at one complex argument z."""
    # Callers use the exact line Re z = a or check Re z > a.
    assert a > arb(".5999")
    cache = {}
    out = []
    for p in ps:
        total = acb(0)
        last = 1 + (150 + p - 1) // p
        assert last <= 76
        for k in range(1, last + 1):
            if k % 5 == 0:
                continue
            n = k*p
            if n not in cache:
                w = n*z
                cache[n] = scaled_k(w) * (-w).exp()
            total += CHI[k % 5] * arb(k).sqrt() * multiplicity(p, k) * cache[n]
        value = CHI[p % 5] * (a*p).exp() * total
        out.append(interval_error(value, ERR))
    return out


def matrix(ps, a, beta, count):
    """Real matrix for sums of corrected real exponentials."""
    ts = [beta * (2*j + 1 - count) / (count-1) for j in range(count)]
    zs = [acb(a, t) for t in ts]
    columns = []
    for z in zs:
        assert (L**2/z.conjugate()).real > a
        assert abs(z.arg()) < THETA
        direct = column(ps, z, a)
        reflected = column(ps, L**2/z.conjugate(), a)
        phase = OMEGA**2 * (L/z)**2
        columns.append([u + phase*v.conjugate() for u, v in zip(direct, reflected)])
    rows = [[v.real for v in row] + [-v.imag for v in row] for row in zip(*columns)]
    return arb_mat(rows), zs


def check_pivots(gram, bound):
    """Sylvester's criterion through interval elimination."""
    rows = gram.tolist()
    dim = len(rows)
    margin = ONE
    for j in range(dim):
        rows[j][j] -= bound
    for j in range(dim):
        pivot = rows[j][j]
        assert pivot > 0
        if pivot.lower() < margin:
            margin = pivot.lower()
        for k in range(j+1, dim):
            factor = rows[k][j] / pivot
            for l in range(j+1, dim):
                rows[k][l] -= factor * rows[j][l]
    print(f"  minimum pivot lower endpoint  {margin.str(7)}")


def base(ps, a):
    result = [arb(0) for _ in ps]
    for theta, weight in [(arb("-.17"), ONE), (THETA, ONE/200), (-THETA, ONE/200)]:
        v = (I*theta).exp()
        assert (L*v).real > a
        for j, value in enumerate(column(ps, L*v, a)):
            result[j] += weight * (OMEGA.conjugate() * v * value).real
    return arb_mat([[r] for r in result])


def measure_mass(theta):
    # The untwisted inverse transform at i theta, including its factor C.
    z = L * (I*theta).exp()
    assert z.real > arb(".60")
    elements = []
    for k in range(1, 151):
        divisors = sum(k % j == 0 for j in range(1, k+1))
        elements.append(CHI[k % 5] * arb(k).sqrt() * divisors
                        * (-k*z).exp() * scaled_k(k*z))
    total = interval_error(sum(elements), ERR)
    return 4*(PI/(2*L)).sqrt() * (OMEGA.conjugate() * (z/L) * total).real


def finite_matrices():
    ps = primes(23)
    count = 16
    low, _ = matrix(ps, arb(".95"), arb(".70"), count)
    print(f"Low primes {ps}")
    print("  Gram matrix divided by 16, lower bound 1/12")
    check_pivots(low * low.transpose() * (ONE/count), ONE/12)

    ps = primes(181)
    a = arb(".60")
    count = 64
    mat, zs = matrix(ps, a, arb(".66"), count)
    gram = mat * mat.transpose()
    print(f"Initial correction at {len(ps)} primes through {ps[-1]}")
    print("  Gram matrix divided by 64, lower bound 1/8")
    check_pivots(gram * (ONE/count), ONE/8)
    rhs = base(ps, a)
    coeff = -(mat.transpose() * gram.solve(rhs))
    error = mat * coeff + rhs
    assert all(v.contains(0) and abs(v) < arb("1e-12") for v in error.entries())
    b = [acb(coeff[j, 0], coeff[j+count, 0]) for j in range(count)]
    for sign, x, upper in [(1, 0, ".020"), (1, 3, ".0028"), (-1, 3, ".0028")]:
        envelope = sum(2 * abs(u * L/z) * ((sign*z.arg() - THETA)*x).exp()
                       for u, z in zip(b, zs))
        print(f"  envelope at {sign*x:+d}   {envelope.str(10)} < {upper}")
        assert envelope < arb(upper)
    assert sum(abs(u) for u in b) < arb(".006")
    center = measure_mass(arb("-.17"))
    sides = measure_mass(THETA) + measure_mass(-THETA)
    print(f"  anchor mass              {center.str(9)} < 1.2")
    print(f"  sum of the tilted masses {sides.str(9)} < 13")
    assert center < arb("1.2")
    assert sides < 13
    selected_primes(mat, gram, zs, b)


def selected_primes(mat, gram, zs, b):
    """Sharper bounds by perturbing a single finite equation."""
    m = len(zs)
    print("Individual tower tests")
    for j, (p, step, cost) in enumerate([(2, ".017", 80), (3, ".011", 120), (7, ".026", 200)]):
        assert primes(181)[j] == p
        rhs = arb_mat([[arb(step) if i == j else arb(0)] for i in range(gram.nrows())])
        col = mat.transpose() * gram.solve(rhs)
        sizes = [abs(b[k]) + abs(acb(col[k, 0], col[k+m, 0])) for k in range(m)]
        assert sum(sizes) < arb(".04")
        margin = ONE
        for sign in (-1, 1):
            for i in range(101):
                x = arb(i)/10
                envelope = sum(2 * w * abs(L/z) * ((sign*z.arg() - THETA)*x).exp()
                               for w, z in zip(sizes, zs))
                anchor = ONE/200
                if i < 100:
                    anchor += ((-sign*arb(".17") - THETA)*(x + ONE/10)).exp()
                lower = (anchor - envelope).lower()
                assert lower > arb(".001")
                if lower < margin:
                    margin = lower
        C = 4*(PI/(2*L)).sqrt()
        moment = 2*C*arb(p).sqrt()*arb(p).log()*(-arb(".60")*p).exp()*arb(step)
        assert cost*moment > arb("3.4")
        print(f"  p = {p}, margin at least {margin.str(7)}, coefficient bound {cost} b")


def infinite_bounds():
    a, beta = arb(".38"), PI/5
    low, b = arb(".95"), arb(".70")
    d = low-a

    def major(p, r, width):
        t = r * L**2 / (r**2 + width**2)
        def series(y):
            q = (-p*y).exp()
            return 2*(1+q)/(1-q)**3 - 1
        return series(r) + (L/r)**2 * ((r-t)*p).exp() * series(t)

    assert (beta/a).atan() < THETA
    assert L**2*a/(a**2+beta**2) > arb("1.11")
    assert major(29, a, beta) - 1 < 9*(-29*a).exp()
    error = 1/(8*a*arb(28).sqrt()) + 9*(-29*a).exp()/(1-(-2*a).exp()).sqrt()
    assert error < arb(".063")
    assert (1-(PI/5).cos()).sqrt() - error > ONE/3
    loss = sum((major(p, a, beta) * (d*(p-23)).exp())**2 for p in primes(23)).sqrt()
    leakage = major(29, low, b)/(1-(-2*d).exp()).sqrt()
    print("Infinite estimates")
    print(f"  high row perturbation  {error.str(9)} < .063")
    print(f"  weighted low rows      {loss.str(9)} < 1.02")
    print(f"  leakage factor         {leakage.str(9)} < 1.3")
    assert loss < arb("1.02") and leakage < arb("1.3")
    loop = 3 * arb("3.5") * arb("1.02") * arb("1.3") * (-6*d).exp()
    print(f"  return operator bound  {loop.str(9)} < 1/2")
    assert loop < ONE/2
    assert 6*(1 + arb("3.5")*arb("1.3")*(-6*d).exp()) < 7
    norm = 7*7*(-23*d).exp() + 3*arb("3.5")*(1+7*arb("1.02"))
    assert norm < 90
    tail = 4*(23*d - arb(".22")*182).exp()/(1-(-arb(".44")).exp()).sqrt()
    print(f"  residual tail bound    {tail.str(9)} < 2e-11")
    assert tail < arb("2e-11")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(f"python-flint {flint.__version__}, {ctx.prec} bits")
    infinite_bounds()
    finite_matrices()
    print("All interval assertions passed")
