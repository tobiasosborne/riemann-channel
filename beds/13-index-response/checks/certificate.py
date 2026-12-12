"""Rational enclosures of the maximum errors for the record exponent pattern."""

from fractions import Fraction as Q
from math import log2


def logarithm(n):
    """2 atanh(u) with a geometric tail, n = 2 or 3."""
    u = Q(n-1, n+1)
    lo = 2*sum(u**j/j for j in range(1, 100, 2))
    return lo, lo + 2*u**101/(101*(1-u*u))


def rounded(lo, hi):
    """Prove that the two endpoints round to the same 12-place decimal."""
    scale = 10**12
    r = round(lo*scale)
    assert 2*r-1 < 2*scale*lo <= 2*scale*hi < 2*r+1
    return f"{r//scale}.{r%scale:012}"


def check():
    logs = {p: logarithm(p) for p in (2, 3)}
    # E <= exp(-10^12) < 10^-100. Also h <= E.
    e = Q(1, 10**100)
    delta = 1526*e/(1-14*e)
    product_error = 3*delta + delta*delta
    output_error = 7*e
    index_error = 7*42*e*(2*logs[2][1]+logs[3][1])
    assert 3*logs[3][1]/(2*29) + output_error < Q("0.056825")
    assert product_error < Q(1, 10**96)
    print("Maximum errors if the indicated k occurs, rounded to 12 places")
    print("   k      variation        raw index             2,2   output rate")
    previous = None
    for k in (28, 50, 94, 182, 358, 710, 1414):
        losses, raw = [], []
        for n in range(2, 7):
            if n in (5, 6):
                limits = index = (Q(0), Q(0))
            else:
                p = 3 if n == 3 else 2
                d = 2 if n == 4 else 1
                ell = (k if n == 3 else 4*k) + 1
                # Count the layer sizes in (5) with integer arithmetic.
                count = ell-d
                missing = Q(p**count-1, (p-1)*p**count)
                limits = tuple(x*(d+missing)/ell for x in logs[p])
                index = tuple(x*d/ell for x in logs[p])
            losses.extend([limits]*n)
            raw.extend([index]*n)
        assert len(losses) == len(raw) == 20
        lo, hi = (max(ends) for ends in zip(*losses))
        ilo, ihi = (max(ends) for ends in zip(*raw))
        assert lo == logs[3][0]*(3-Q(1, 3**k))/(2*(k+1))
        assert ilo == logs[3][0]/(k+1)
        square = Q(1, 2*(4*k+1)**2)
        out = rounded(lo-output_error, hi+output_error)
        ind = rounded(ilo-index_error, ihi+index_error)
        defect = rounded(square-product_error, square+product_error)
        rate = "-" if previous is None else f"{log2(previous/lo):.5f}"
        print(f"{k:4} {out}   {ind}  {defect}     {rate:>7}")
        previous = lo
    print("PASS  uniform maximum variation error below 0.056825")
    print("PASS  both mixed product defects below 1e-96")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    check()
