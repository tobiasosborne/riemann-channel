"""Independent exact checks for Bed 08. Run with Python 3 and SymPy.

The analytic estimates are proved in the notes. These checks cover bookkeeping
and the sign in the formal exponential, including a nonreal overlap example.
"""
from fractions import Fraction as F
import sympy as sp


def check_slacks():
    n, D, M, H, L, m, c, I, P = sp.symbols("n D M H L m c I P")
    upper = n * (M - m * P + H) - c
    lower = c + 2 * I - D * (M - 3 * H)
    rest = (D - n) * M + n * L * H - (n + 3 * D) * H - 2 * I
    assert sp.expand(upper + lower + rest - n * (L * H - m * P)) == 0
    x, y, z, A, B, a = sp.symbols("R_x R_x1 R_1 A B a")
    total = a * (B * (x - y) + A * z)
    normalized = (L * H - m * total) / (m * a * B)
    assert sp.cancel(normalized - (L * H / (m * a * B) + y - A * z / B - x)) == 0
    print("I.2/I.3  both Gram and index slacks have positive sign, including the 2I term")


def check_transform():
    s, h, c, u, alpha, C, W, A_log, B_log = sp.symbols(
        "s h c u alpha C W A_log B_log"
    )
    # A_log and B_log denote the two logarithmic derivatives in the s variable.
    primes = (B_log - A_log + 1 / (s - 1)) / h
    integral = primes / (s * (s - 1)) - 1 / (h * (s - 1) ** 2) - c / (s - 1)
    diff = sp.solve(sp.Eq(integral, C / (alpha - u) - W), B_log)[0] - A_log
    K = 1 + h * (1 - u) * c - h * u * (1 - u) * C / (alpha - u)
    assert sp.cancel(diff.subs(s, 1 - u) - K - h * u * (1 - u) * W) == 0
    print("I.4/(9)  prime transform and pole subtraction give +h u(1-u) W")
    # Local Green identity at the smooth regularization before any limit.
    x, y, epsilon = sp.symbols("x y epsilon", real=True)
    D = x + sp.I * y
    log = sp.log(D * sp.conjugate(D) + epsilon ** 2)
    lhs = sp.diff(log, x, 2) + sp.diff(log, y, 2)
    assert sp.cancel(lhs - 4 * epsilon ** 2 / (x*x + y*y + epsilon**2)**2) == 0
    print("(2)  projective curvature normalization checked for D(s) = s")
    # Treat a holomorphic value, its conjugate and its derivative as symbols.
    # The first partial derivative below uses d/d(bar s) of the conjugate.
    val, conj, slope, slope_conj, e = sp.symbols("D Dbar dD dDbar e")
    denom = val * conj + e**2
    regularized = conj * slope / denom
    assert sp.cancel(sp.diff(regularized, conj) * slope_conj
                     - e**2 * slope * slope_conj / denom**2) == 0
    assert sp.cancel(slope / val - regularized - slope / val * e**2 / denom) == 0
    t = sp.Symbol("t", nonnegative=True)
    assert sp.expand((t + e**2)**2 - 4*e**2*t - (t - e**2)**2) == 0
    print("(14)-(15)  smooth derivative, replacement error and quarter bound checked")


def check_formal():
    # A test slack with Laplace transform W(u) = 2/(2-u) + 1/(3-u).
    # Build exp(h integral u(1-u)W(u) du) in u, then directly substitute p.
    # Compare independently with the differential recurrence in r.
    N, h = 32, 7

    def times(a, b):
        return [sum((a[i] * b[k-i] for i in range(k+1)), F(0)) for k in range(N+1)]

    one = [F(1)] + [F(0)] * N
    var = [F(0)] + one[:-1]
    p = [F(0)] + [F(sp.catalan(i)) for i in range(N)]
    assert [a-b for a, b in zip(p, times(p, p))] == var

    def compose(a):
        result = [F(0)] * (N+1)
        for coeff in reversed(a):
            result = times(result, p)
            result[0] += coeff
        return result

    def solve_exp(derivative):
        z = [F(1)]
        for k in range(1, N+1):
            z.append(sum(derivative[i] * z[k-1-i] for i in range(k)) / k)
        return z

    W = [F(1, 2 ** k) + F(1, 3 ** (k+1)) for k in range(N+1)]
    direct = solve_exp(times([h * (a-b) for a, b in zip(var, times(var, var))], W))
    # The unmodified exponential already has a negative coefficient.
    assert direct[3] < 0
    p_prime = [i*p[i] for i in range(1, N+1)] + [F(0)]
    lower = [h * v for v in times(var, compose(W))]
    Z = solve_exp(times(p_prime, lower))
    assert compose(direct) == Z
    assert all(v >= 0 for v in Z)
    assert all((k+1) * Z[k+1] >= lower[k] for k in range(N))
    # Truncated weighted norms for a small nonconstant perturbation of 1.
    err = [F(1, 4) * (-1) ** k for k in range(N+1)]
    P = [a-b for a, b in zip(Z, times(err, Z))]
    for n in range(N+1):
        def norm(a):
            return sum(abs(a[k]) * F(6, 25) ** k for k in range(n+1))
        assert norm(err) < F(1, 2)
        assert norm(Z) <= 2 * norm(P)
    print(f"(10)-(13)  Catalan substitution, derivative majorant and finite norms through degree {N}")
    print("           original cubic coefficient", direct[3], "transformed", Z[3])


def check_direction():
    # Work in dx, with the half-open endpoints giving zero-width contacts.
    def overlap(r, t, n):
        lo, hi = max(F(r), F(t, n)), min(F(2*r), F(2*t, n))
        if hi <= lo:
            return 0
        return sp.sqrt(r*t) * sp.Rational((1/lo - 1/hi)/n)

    h, k = sp.symbols("log2 log3", real=True)
    coeff = {2: sp.I * h, 3: -sp.I * k, 4: -h, 5: 0}
    forward = -sum(c * overlap(1, 3, n) + sp.conjugate(c) * overlap(3, 1, n)
                   for n, c in coeff.items())
    assert sp.expand(forward - sp.sqrt(3) * (h + sp.I*(2*k - h))/12) == 0
    assert overlap(1, 1, 2) == 0
    print("§5.2  mod-5 prime entry at (1,3) is sqrt(3)/12 * (log 2 + i log(9/2))")


if __name__ == "__main__":
    check_slacks()
    check_transform()
    check_formal()
    check_direction()
