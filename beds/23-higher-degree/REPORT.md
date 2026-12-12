# What fractional masses would imply in high degree

**Provisional research result for specialist review.** This is
a side question about the abstract Selberg class. It is logically
independent of the geometric lift theorems. Neither the existence
of the proposed functions nor a contradiction to a conjecture
should be treated as independently established.

Suppose the quadrature argument in [Bed 20](../20-prime-rigidity/equal-masses.md)
works. Multiply the entire spectral identity by a large integer
\(K\). A mass of \(1/K\) becomes one. So does every other mass,
and the real-place factor is now raised to the \(K\)-th power.
The degree-one converse no longer applies. This is the reason
to examine the higher-degree axioms separately.

| Proposed example | Zero-line input to prime averaging | Local factors | What is free |
|---|---|---|---|
| [First deduction](implication.md) | Zeta and the three nonprincipal characters modulo 5 | Fractional exponents in the logarithmic Euler axiom | A real conductor scale and any fixed initial prime cutoff |
| [Polynomial variant](polynomials.md) | Zeta only | Reciprocal degree-\(K\) polynomials with unit parameters at every unomitted prime | Even at fixed degree and conductor, a continuous choice of one prime coefficient after the initial cutoff, with the tail recomputed |

The polynomial variant uses **signed** first coefficients and
unties the higher powers. It is no longer the original prime
response problem. In both cases the proposed completion has
degree \(K\), conductor \(Q^K\) and simple zeros on the middle
line. The threshold on \(K\) depends on the fixed data and is
not numerically determined. The variant takes \(K=2\bmod 4\).

For \(Q=25/2\) the proposed conductor is nonintegral. For
\(Q=10\) it is integral. Both cases would have a convergent
prime square sum with weight \(1/p\). These consequences conflict
with the [integer-conductor conjecture](https://www.impan.pl/shop/en/publication/transaction/download/product/114902#page=1)
and the [positive prime mean-square conjecture](https://www-math.nsysu.edu.tw/~pjwong/stuff/SOC.pdf#page=2)
in the respective cases described [here](implication.md#why-this-merits-scrutiny).
No primitivity conclusion is needed for the latter.

The [boundary calculation](abscissa.md) gives a quantitative
consistency test. The abscissa of absolute convergence would be
\(1/2+1/(2K)\) and the abscissa of the prime square series
\(1/K\), with divergence at both endpoints. The first example
also gives a character twist singular at the former point.

## Verification scope

Read the [audit](audit.md) before relying on the result.
A separate AI review found no fatal gap in the original construction.
A second AI review found no fatal gap in the polynomial variant.
Both require outside review. The [pairwise calculation](pairwise.md)
also predicts inverse-square divergence of the prime square
series of differences at the boundary, addressing a possible
strong multiplicity-one obstruction. Those quantitative rates
have not been independently reviewed. The finite checks do not
compute the infinite fixed point.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/20-prime-rigidity/checks/identities.py
python3 -B beds/23-higher-degree/checks/polynomials.py
python3 -B beds/23-higher-degree/checks/modulation.py
~~~

The [new checks](checks/polynomials.out) use exact rational
arithmetic for the polynomial identities at four degrees through
42, including the terms at multiples of the degree. A separate
Gaussian integral checks the sign of the higher-power correction
on a finite list, with error below \(10^{-13}\). Reversing the
sign misses by 0.009078. These are deliberately small tests of
the formulas, outside any claimed large-degree threshold.

The [modulated prime check](checks/modulation.out) uses SciPy,
NumPy and mpmath. It computes its comparison zeros locally
and tests the one-sided formula on 12 configurations. The bound
uniform over all real modulations is analytic.
