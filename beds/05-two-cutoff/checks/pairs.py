"""Prime side, character projection, directed counts and Hermitian completion."""
from cmath import exp
from math import cos, gcd, log, pi, sqrt
from random import Random
from sympy import primerange, primitive_root


def check(label, error, message=""):
    print("PASS" if error < 2e-8 else "FAIL", label, message, f"error={error:.3g}")
    if not error < 2e-8:
        raise AssertionError(label)


def prime_powers(x):
    for p in primerange(2, int(x)+1):
        n = p
        while n <= x:
            yield n, log(p)
            n *= p


def quadratic(n):
    return [0,1,1,-1,1,-1,-1][n % 7]


def directed(q, weights, sources):
    total = 0.
    for s,y in sources.items():
        for n,v in prime_powers(y/min(weights.values())):
            partner = (-n*s) % q if gcd(n,q) == 1 else s
            total += v*(1-quadratic(n))*max(y/n-weights[partner],0)
    return total


def S(char, x):
    return sum(v*char(n)*(1/n-1/x) for n,v in prime_powers(x))


def comparison(q, weights):
    f = len(weights)
    root = int(primitive_root(q))
    labels = {pow(root,i,q): i for i in range(f)}
    total, diagonal_check, obstruct = 0j, 0j, 0j
    for h in range(f):
        def psi(n):
            return exp(2j*pi*h*labels[n % q]/f) if n % q in labels else 0
        parity = psi(-1).real
        def twist(n):
            return psi(n)*quadratic(n)
        z = {log(v):sqrt(v)*sum(psi(s) for s in weights if weights[s]==v)
             for v in set(weights.values())}
        # An asymmetric spectrum detects complex-conjugation errors within a sector.
        def K(t):
            return .7*exp(1.3j*t) + .4*exp(-2.8j*t)
        oriented = 0j
        for s, w in weights.items():
            for r, v in weights.items():
                if w > v:
                    phase = psi(s)*psi(r).conjugate()
                    total += parity*phase*w*(S(psi,w/v)-S(twist,w/v))/f
                    oriented += phase*sqrt(w*v)*K(log(w/v))
        full = sum(a.conjugate()*b*K(v-u) for u,a in z.items() for v,b in z.items())
        diag = K(0)*sum(abs(a)**2 for a in z.values())
        diagonal_check += abs(2*oriented.real-(full-diag))
        # A perturbation which preserves each mass and cancels between paired slots.
        common = lambda t: 37*(1-cos(t))
        for sign in (1,-1):
            obstruct += sign*parity*sum(a.conjugate()*b*common(v-u)
                                         for u,a in z.items() for v,b in z.items())/f
    direct = directed(q, weights, weights)
    check("prime projections", abs(direct-total), f"q={q} levels={len(set(weights.values()))} P={direct:.9f}")
    check("Hermitian completion including ties", abs(diagonal_check), f"q={q}")
    check("common zero-diagonal perturbation invisible", abs(obstruct), f"q={q}")


if __name__ == "__main__":
    rng = Random(1976)
    for q in (5,11,13):
        units = [s for s in range(q) if gcd(s,q)==1]
        for trial in range(4):
            w = dict(zip(units, rng.sample(range(2,230),len(units))))
            w[1] = .75
            if trial % 2:
                w[units[-1]] = w[units[-2]]
            comparison(q,w)
    q = 9
    units = [1,2,4,5,7,8]
    A, B = {1,4,7}, {2,8}
    a, b, off = 108,27,2
    w = {s: b if s in B else off for s in units}
    prime = lambda Q,x: S(lambda n: (n % Q == 1 % Q)*(1-quadratic(n)),x)
    raw = directed(q,w,dict.fromkeys(A,a))
    formula = a*(len(B)*(prime(3,4)-prime(3,54))+len(A)*prime(1,54))
    check("long-order reduction", abs(raw-formula), f"long={raw:.9f} self={directed(q,w,w):.9f}")
    bad = 1-37*(1-cos(pi))
    check("fixed positive diagonal can have a negative eigenvalue", abs(bad+73), f"lambda_min={bad}")
    check("ramified local correction",abs(.5*2*log(7)*sum(max(a/n-off,0) for n in (7,49))-
              sum(v*(1-quadratic(n))*max(a/n-off,0) for n,v in prime_powers(54) if n%7==0)))

    # Raw S can be Hermitian-completed after rescaling too. With the external
    # long source this checks the polarization, independently of root finding.
    q = 8
    orders = {1:160,5:160}
    targets = {1:2,3:2,5:2,7:8}
    raw = directed(q,targets,orders)
    cross = 0j
    for values in ((1,1,1,1),(1,-1,1,-1),(1,-1,-1,1),(1,1,-1,-1)):
        table = dict(zip((1,3,5,7),values))
        psi = lambda n: table.get(n%q,0)
        long_vector = {160:sqrt(160)*sum(psi(s) for s in orders)}
        z = {v:sqrt(v)*sum(psi(s) for s in targets if targets[s]==v) for v in set(targets.values())}
        def raw_Q(vector):
            answer = 0j
            char = lambda n: psi(n)*(1-quadratic(n))
            for v,bv in vector.items():
                for u,bu in vector.items():
                    ratio = max(v,u)/min(v,u)
                    positive_lag = sqrt(ratio)*S(char,ratio)
                    kernel = positive_lag if v>=u else positive_lag.conjugate()
                    answer += bu.conjugate()*bv*kernel
            return answer
        plus = z | long_vector
        minus = z | {160:-long_vector[160]}
        cross += psi(-1)*(raw_Q(plus)-raw_Q(minus))/(4*len(targets))
    check("long-source polarization",abs(raw-cross),f"q=8 direct={raw:.9f}")
    # Witness the forbidden short arc independently of its size hypotheses.
    check("sparsity example",max(abs(pow(3,i,13)-v) for i,v in enumerate((1,3,9))),
          "modulus=13 prime=3 steps=0,1,2")
