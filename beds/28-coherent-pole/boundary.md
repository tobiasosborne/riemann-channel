# A single signed probe if one outer layer is left free

Use the original coherent measurement and notation of
[the geometric calculation](geometry.md). Define the weighted
mass on the last divisor layers
\[
  H_R^{\rm top}=\sum_{p\mid B}\frac{\log p}{p}
        \sum_{v_p(d)=\ell_p-1}|a_d|^2
       =\sum_{p\mid B}\frac{\log p}{p}(1-\|T_p a_R\|^2).          \tag{12}
\]
The right expression uses the loss under the ordinary divisor
shift, entirely before any signed measurement. A simple way to
ensure this cost is zero is to use any unit vector on
\(d\mid B/\operatorname{rad}(B)\), extended by zero to the full
box. The height, group sum, pole normalization, Fourier rotation
and ambient space still use **all** layers of the original record.
Only the input support changes.

**Theorem.** Suppose \(H_R^{\rm top}\to0\). Then the following
are equivalent, without a zero-line or spectral assumption.

* The single theta probe of [equation (6)](geometry.md#what-the-two-tests-read)
  satisfies \(\liminf_{L\to\infty}\liminf_R G_R(w_L,w_L)\ge0\).
* Up to a common phase the whole vector \(a_R\) tends in norm
  to \(u_R\).

In either case \(D_R\to0\) automatically. All fixed entries and
ordinary prime motions are then the standard ones as in
[Bed 28 (5)](geometry.md). No comparison of the measured real
term with an external calibration is needed. This is a selection
theorem within the stated class of preparations. The proof does
not derive the boundary condition from the original lattice.

If the inputs omit all the last layers, the retained fraction of
coordinates is
\(\prod_{p\mid B}(1-1/\ell_p)\ge1-|S|/(k+1)\to1\).
Here \(|S|=O(\log k)\) by Bed 17. Thus the normalized flat vector
on the smaller box is a permitted example approaching the full
flat vector. The class also includes arbitrary correlated vectors
on that smaller box. The condition makes a real difference:
the [hidden twist](twist.md) places nonvanishing weighted mass
on last layers at primes tending to infinity. In that example
every **fixed** prime eventually loses vanishing mass under
its ordinary shift.

## How much scalar is available off the last layers?

Write \(\delta_R=1-\kappa_R\). Decompose \(a_R\) into its
projection on \(u_R\) and its orthogonal complement of squared
norm \(\delta_R\). In the diagonal defining \(D_R\), separate
exactly the summands in (12), prime by prime. At each remaining
coordinate the sum is at most
\[
 c_*=\sum_{p}\frac{\log p}{p^2}
 \le\frac{\log2}4+\frac{\log3}9+
             \frac12\int_3^\infty\frac{\log x}{x^2}\,dx
 <\frac{13}{20}.                                                  \tag{13}
\]
For the tail use the decreasing integrand and the odd integers
from 5 onwards. The last inequality follows from
\(\log2<7/10,\ \log3<11/10\). The flat vector has total cost
\(d_0=O((1+\log k)/k)\) by Bed 22. Hence the triangle inequality
in the remaining positive diagonal gives
\[
 D_R\le H_R^{\rm top}+(\sqrt{d_0}+\sqrt{c_*\delta_R})^2
         \le H_R^{\rm top}+\tfrac{13}{20}\delta_R+o(1).           \tag{14}
\]
It is important to use the orthogonal residual. Comparing to
a unit flat vector by a phase distance instead could cost a
factor two.

## An elementary upper bound on the test norm

In [equation (3)](test.md#a-sign-certificate-on-the-whole-half-line)
at \(t=0\) the terms with \(m\ge2\) are negative. For \(m=1\)
write \(a=2\pi,\ v=a\cosh u=a+t\), so
\(du=dt/\sqrt{t^2+2at}\le dt/\sqrt{12t}\). The integer identity
\[
 P(6+w)=w^6+18w^5+73w^4-392w^3-3634w^2-8092w-3696
\]
gives \(-P(v)\le R(t+2/7)\), where
\(R(x)=3696+8092x+3634x^2+392x^3\). Use
\(6<a<6+2/7\) and \(e^{-a}<1/500\). It follows that
\[
 g(0)\le\frac4{500}\sqrt{\frac{\pi}{12}}\,
    \int_0^\infty R(t+2/7)\frac{e^{-t}}{\sqrt{\pi t}}\,dt
       <\frac4{500}\frac{13}{25}\,15200 <64 .                     \tag{15}
\]
The four moments of the displayed probability measure are
\(1,1/2,3/4,15/8\) by integrating by parts. The small rational
estimates including bounds on \(\pi\) and the exponentials are
[checked exactly](checks/boundary.py). No floating-point
integration is needed.

## A quantitative sign gap

If the top cost is bounded, so is \(D_R\). Drop the nonnegative
prime deficits on the left of (7) and combine (14)–(15). For
each fixed \(L\ge1\),
\[
 G_R(w_L,w_L) \le 64 H_R^{\rm top}
               -\frac{42}{5}\delta_R
               +O(e^{-c'e^{2L}})+o_{R\to\infty,L}(1).             \tag{16}
\]
Under the sign condition this gives
\[
 \limsup_R (1-\kappa_R)
        \le \frac{160}{21}\limsup_R H_R^{\rm top}.
\]
Indeed take a subsequence realizing the upper limit on the left,
then let \(L\) grow. With vanishing boundary cost we obtain
\(\delta_R\to0\), hence flatness up to phase and \(D_R\to0\).
Conversely flatness and the boundary condition give \(D_R\to0\)
by (14), and the reverse implication of the two-test theorem
gives the limiting signed reading zero.

The proof uses the order of limits in the statement. A fixed
nonnegative reading on one preassigned compact interval need
not imply exact flatness. At fixed truncation (16) retains the
truncation error as well as the sampling error.
