# Compact resolvent leaves freedom in every prime coefficient

**Answer to the rigidity question.** No. Keep the odd character
\(\chi(2)=i\) modulo 5 and the whole archimedean part of
[Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element).
Add **one** ordinary inner product. Use a single real multiplier
\(c_p\) on \(\log p\) for all powers of each \(p\ne5\).
There are choices with
\[
                  0\le c_p\le\frac{\log p}{2\sqrt p}\le 1/e
\]
for which the form is strictly positive on smooth compact waves
and the generator on its completion has compact resolvent. Any
finite initial segment of the \(c_p\) can be set to zero.
The discrepancy from the unit coefficients has divergent sum even
with weight \((\log p)/p\). This counterexample is unconditional.

## Two constructions

* [The first proof](counterexample.md) starts with the positive
  spectral density \((A(x)+1)/(2\pi)\), where
  \(A(x)=\log(5/\pi)+\Re\Psi(3/4+ix/2)\).
  Round it to a fine grid. Nearby primes offer all four phases,
  so the cost of the rounding error can be paid with nonnegative
  coefficients. The bound uses the positive part of each full
  prime-power sum. A compact convexity argument selects one choice
  for **all** test functions. The external prime input is the
  fixed-modulus short-interval theorem of
  [Thorner and Zaman, §1.2](https://arxiv.org/pdf/2108.10878#page=3).
  This grid has about \(T^2\log^6 T\) nodes below absolute height
  \(T\), with masses tending to zero. Its resolvent is compact
  and fails to be Hilbert–Schmidt.
* [The stronger proof](equal-masses.md) assumes RH for \(\zeta\)
  and Dirichlet GRH for the three nonprincipal characters modulo 5.
  For every sufficiently large real \(K\), each spectral mass is
  **exactly \(1/K\)**. The count in \([-T,T]\) is asymptotic to
  \((K/\pi)T\log T\), so the total mass is asymptotic to
  \(T\log T/\pi\) and the resolvent is Hilbert–Schmidt.
  One may take \(0\le c_p\le C e^{-cK}p^{-1/2+\varepsilon}\)
  for any fixed \(0<\varepsilon\le .01\), with the threshold and
  constants depending on the fixed data. The proof uses Poisson
  summation after changing the energy variable. The error can be
  replaced by genuine prime terms and a small analytic correction.
  A contraction determines the change of variable. The zero-line
  hypotheses enter the uniform estimate for the four prime averages.
  This proof gives a different sequence of coefficients from the
  first one.

The mass convention in both statements is
\(E(v,v)=\sum_\xi m_\xi |\widehat v(\xi)|^2\) in log coordinates
with \(\widehat v(\xi)=\int v(y)e^{i\xi y}dy\).
Every energy has one eigendirection. The second construction shows
why an unknown common unit of mass, or a lower bound on the masses,
still leaves a normalization problem.

**Near the proposed answer.** Under GRH for the chosen character,
mix a proportion \(0<\theta<1\) of the first example with
\(1-\theta\) of the original Bed 09 form. This gives
\[
       b=\theta,\qquad
       1-\theta\le c'_p=1-\theta+\theta c_p
                   \le 1-(1-1/e)\theta <1 .
\]
The union of two locally finite spectra is locally finite. Add the
masses at coincidences and use the same cyclicity argument.
Consequently the competing forms can have all coefficients strictly
positive and uniformly as close to one as desired, with arbitrarily
small positive scalar. The difference remains nonsummable. With
the hypotheses of the second proof one can mix that example instead,
taking \(K\) large enough for \(c_p\le 1/e\), and retain the
Hilbert–Schmidt property.

## Where a converse needs extra input

[The residue calculation](residues.md) obtains a genuine meromorphic
logarithmic derivative with the reflected functional equation.
Its residue at each spectral point is the packet mass. Continuation
of the completed function around such a point multiplies it by
\(e^{2\pi i m_\xi}\). This obstructs applying a single-valued
degree-one converse directly. The small prime coefficients themselves
satisfy \(\sum c_p/\sqrt p=\infty\) in both constructions.

The integrality requirement in
[Booker's Definition 1.3, axiom A3](https://arxiv.org/pdf/1308.3067#page=3)
is relevant here. [Bed 21](../21-integer-masses/converse.md) treats
integer masses in the original normalization. Multiplying the
equal-mass identity by an integer \(K\) to get unit masses also
multiplies the archimedean coefficient by \(K\). The degree changes.
The equal-mass result has implications at that larger degree which
warrant independent scrutiny. [Bed 23](../23-higher-degree/REPORT.md)
separates that proposed implication and its audit from these
two constructions. No higher-degree classification is assumed
or used here.

In particular the positivity and compactness checks on a limiting
metric cannot replace the local normalization or ordinary motion
tests on the marked lifts. These examples are forms on log waves.
We have not realized the modified coefficients by the
[Bed 17 arrays](../17-prime-completeness/packets.md) or by the
[Bed 18 clock](../18-rational-clock/REPORT.md). With the scalar
fixed to zero, [Bed 24](../24-fixed-conductor/REPORT.md) proves
rigidity for these tied real multipliers. With a shared contractive
response and the full principal sector, [Bed 25](../25-common-response/REPORT.md)
gives another restriction. The constructions here lack the
unweighted direction count with leading constant
\(1/\pi\). They give no practical estimate for the onset of the
large-grid or large-\(K\) bounds.

## An exact test and finite diagnostics

Take the cutoff \(P=13\) and any real smooth log wave \(v\) of
ordinary norm one supported in \((0,1/100)\). In the pair
\((v,U_{\log 13}v)\), the real-place term is real and the ordinary
mixed entry vanishes. The only possible prime power joining the
two supports is 13. Thus
\[
 \Im E(v,U_{\log 13}v)=c_{13}\frac{\log 13}{\sqrt{13}}.
\]
The original gives \(0.7113889559\ldots\), and either counterexample
gives zero. On the diagonal the counterexample with \(b=1\) exceeds
the original by exactly one. On the entire common window of length
\(\log 13+.01<\log 17\), all prime powers with base greater than
13 are absent. The counterexample there dominates
\((1+A(0))I=0.3788471468\ldots I\) in ordinary coordinates.
This tests sign, size and orientation without solving for any
large-prime coefficient.

Run the following from the repository root with Python, NumPy and
SciPy.

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B beds/20-prime-rigidity/checks/identities.py
~~~

[The script](checks/identities.py) and [saved output](checks/identities.out)
test (11) and (16) separately. At the finer truncation \(|x|<224\)
the shifted-contour and direct quadrature errors agree to
\(8.7\times10^{-10}\). In the prime correction the discrepancy is
\(2.2\times10^{-12}\) or less. Keeping only first powers raises
it to 0.1541, and reversing the character raises it to 1.9249.

The contour check uses \(K=8\), the initial density, a shift of
half a unit and a smooth compact Fourier test. The second check
uses a prescribed complex Fourier error supported in \([2.1,4.1]\),
so only finitely many prime bases participate and the higher
powers can be summed geometrically on the residual side. The initial
trial with \(|x|<96\) missed the \(10^{-7}\) contour tolerance
at \(1.27\times10^{-7}\). The saved runs use larger windows and
more Fourier quadrature nodes. These are floating-point diagnostics
of identities. They neither certify the contraction at \(K=8\)
nor evaluate the limiting fixed point or the convex selection.
