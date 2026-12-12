"""Rational bounds for the one-layer criterion. No floating point arithmetic."""

from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
from runpy import run_path


def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(24))


def atan_bound(q, terms):
    return sum((-1)**j*q**(2*j+1)/(2*j+1) for j in range(terms))


def main():
    # Machin's identity follows by the tangent addition formula.
    # tan(2a)=5/12 and tan(4a)=120/119 for a=atan(1/5).
    x = Q(1, 5)
    y = 2*x/(1-x*x)
    z = 2*y/(1-y*y)
    assert 0 < x < y < 1 and (z-Q(1, 239))/(1+z*Q(1, 239)) == 1
    lower = 16*atan_bound(Q(1, 5), 4)-4*atan_bound(Q(1, 239), 3)
    upper = 16*atan_bound(Q(1, 5), 5)-4*atan_bound(Q(1, 239), 2)
    assert Q(157, 50) < lower < upper < Q(22, 7)
    assert exp_lower(2*lower) > 500 and upper/12 < Q(13, 25)**2
    assert exp_lower(Q(7, 10)) > 2 and exp_lower(Q(11, 10)) > 3
    c = Q(7, 40)+Q(11, 90)+Q(21, 60)
    assert c < Q(13, 20)

    sign = run_path(str(Path(__file__).with_name("sign.py")))
    p = [[1]]
    for _ in range(3):
        q = sign["derivative"](p[-1])
        p.append(sign["add"](sign["derivative"](q), q))
    test = sign["add"](p[3], p[2], -25)
    coeff = [sum(comb(i, j)*6**(i-j)*t for i, t in enumerate(test) if i >= j)
             for j in range(len(test))]
    assert coeff == [-3696, -8092, -3634, -392, 73, 18, 1]
    moments = [Q(1), Q(1, 2), Q(3, 4), Q(15, 8)]
    mean = sum(-coeff[j]*comb(j, k)*Q(2, 7)**(j-k)*moments[k]
               for j in range(4) for k in range(j+1))
    norm = Q(4, 500)*Q(13, 25)*mean
    assert mean < 15200 and norm < 64
    gap = 50-64*Q(13, 20)
    assert gap == Q(42, 5) and 64/gap == Q(160, 21)
    print(f"Prime tail bound {c} < 13/20")
    print(f"Polynomial moment {mean} < 15200")
    print(f"Test squared norm bound {norm} < 64")
    print(f"Sign gap {gap}, boundary loss multiplier {64/gap}")
    print("PASS  rational constants for a single free outer layer")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
