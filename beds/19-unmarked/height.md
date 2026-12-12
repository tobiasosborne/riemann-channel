# Which angular meter can stay stable?

This gives a selection rule for the first variation in
[the trace construction (5)](geometry.md#vary-the-output-before-taking-a-trace).
We separate hypotheses on a **single axis before rotation** from
any test of the final arithmetic form. The distinction matters
since large changes before rotation can cancel between conjugate
axes. No overlap, prime weight or spectral location is supplied
to the selection rule.

## Geometric data and locality

Keep the parameter lattice \(\mathbb Z\), its enlargement by
\(1/B\), and the dual quotient
\((B^{-1}\mathbb Z)/(B\mathbb Z)\) of order \(B^2\).
Use the same units on the two exchanged axes. For \(t=j/B\)
with centered integer \(j\ne0\) the eigenvalue of \(Z(1/B)\)
is
\[
  \lambda=\exp(-2\pi i j/B^2)\exp(2\pi i j/(B^2P)).
\]
Read its nearest \(B^2\)-th root \(\eta\), the order \(o\)
of that root, and the scaled residual length \(x\). Explicitly
\[
 o=B^2/\gcd(j,B^2),\qquad
 x=B\sqrt P\,d_{\rm cyc}(\lambda,\eta)=|j|/(B\sqrt P).
\]
The root is unique by \(|j|<P/2\). The real spacing here follows
also by factoring the group pairing into
\(\exp(-2\pi i jk/B^2)\exp(2\pi i jk/(B^2P))\) and taking
equal real units on both axes. The neutral finite subgroup has
order \(B\), the image of the intermediate lattice \(\mathbb Z\).
The zero label has no direction of dilation. Freeze its multiplier
at zero, treating changes common to all labels separately.

Consider the following class of infinitesimal log-length responses.

1. For a real change of scale \(r>0\), the increment depends only
   on \(r\), is locally bounded, and adds under composition.
   Measure time so the increment at \(e\) is 1.
2. On changing the finite cyclic subgroup by an inclusion of
   prime index, the increment depends only on the quotient up
   to isomorphism, with the opposite sign on reversing the arrow.
   It adds along flags. Allow a different price for every prime,
   initially even at every record. The real and finite changes
   are measured independently.
3. Use the same response on both axes of (5). Allow a common
   scalar on the final pairing derivative. First use the
   representative zero at the neutral pair \((x,o)=(1,B)\).

These are assumptions of a local comparison by ratios and finite
indices. They are stronger than invariance under the level group.
The response is defined on lengths and subgroups, then evaluated
at the sampled values. No ratios across a wrap of the finite
field are used. The first rule gives the locally bounded additive
function of \(\log r\), hence \(\log r\) by rational approximation.
Each finite cyclic subgroup is determined by its order. Factor
a comparison through the intersection of the subgroups and use
prime steps on either side. The three rules therefore give
precisely
\[
 A_w(j/B)=\log\frac{|j|}{B\sqrt P}
   +\sum_{p\mid B} w_{p,R}\big[m_p-\min(v_p(j),2m_p)\big],
 \qquad m_p=v_p B,\quad\ell_p=m_p+1 .                         \tag{6}
\]
Conversely all real prices in (6) satisfy the rules. Even the
sign of a price has not yet been specified. Shifting the whole
axis by a constant is handled by the scalar in rule 3.

## A variance identity before the Fourier operation

Use one positive numerator \(m\) prime to \(B\) with
\(Bm<P/2\). There is always the algebraic test \(m=1\).
Its equivalent presentations on the available intermediate
lattices have labels \(t=m/d,\ d\mid B\). The \(m\)-dependence
of (6) separates exactly:
\[
 A_w(m/d)=\log(m/\sqrt P)+
              \sum_{p\mid B} v_p(d)(w_{p,R}-\log p).
\]
Measure the dispersion of the position response on this orbit
with ordinary counting measure. Equivalently for
\(u=M^{-1/2}\sum_{d\mid B}e_{m/d,0}\) in the left ideal,
\(M=\#\{d:d\mid B\}\), take the squared ordinary distance of
\(A_w u\) from the line of \(u\). This is also the squared
speed, up to the factor \(1/4\), of the normalized one-axis
state under \(\exp(zA_w/2)\). The coordinates \(v_p(d)\) are
independent uniforms on \(0,\ldots,m_p\). Thus
\[
 \boxed{\quad
 \sigma_R^2=\min_c\|(A_w-c)u\|_0^2=
 \frac1{12}\sum_{p\mid B}(\ell_p^2-1)(w_{p,R}-\log p)^2 .
 \quad}                                                       \tag{7}
\]
The identity is exact even at small levels with a fitting orbit.
The same variance occurs conditionally at **every** fitting
numerator and sign, so it is a lower bound for the dispersion
on any ordinary-normalized packet with equal layer amplitudes.
It does not require the variation to have a sign.

Three consequences follow.

* The unique least distortion meter in this class has
  \(w_{p,R}=\log p\) at every prime, including the conductor.
  Its minimum is zero. It gives the entire angular function of
  Bed 11, including the orders invisible in the position packet
  but sampled after rotation. Explicitly
  \[
                 A_*(j/B)=\log\frac{|j|}{\sqrt P\,\gcd(j,B^2)}.
  \]
  The rule of constant increments along subgroup inclusions is
  what extends the answer to those other orders.
* Suppose instead that each prime-index quotient has a price
  independent of the record. It suffices that the standard
  deviation on one such orbit is \(o(k)\) on a cofinal family.
  Since \(m_p\ge k\) once \(p\) occurs, any single wrong price
  violates the bound. No distortion minimization is then needed.
* For moving prices, let \(\delta_p=w_{p,R}-\log p\). Then
  \[
     \|\delta\|_{\ell^2}\le\sqrt{12}\,\sigma_R/k,\qquad
     \|A_w-A_*\|_{\rm op}\le
       \sum_{p\mid B}m_p|\delta_p|\le\sqrt{12|S|}\,\sigma_R ,
                  \qquad S=\{p:p\mid B\}.                     \tag{8}
  \]
  For example, an error of \(0.01\) at an axis with \(m_p=k\)
  alone forces standard deviation at least \(k/(100\sqrt{12})\).
  The speed unit in rule 1 matters. At speed \(a\) replace
  \(\log p\) in the price test by \(a\log p\).

## Stability after rotation

The second bound of (8) alone need not vanish. Nevertheless the
**measured entries** on each fixed compact packet family differ
from the canonical ones by
\[
     O_{F,W}\left(\frac{\sigma_R}{k}+P^{-1/5}\right)
                 \quad\text{if }\ \sigma_R=o(k).              \tag{9}
\]
This estimate concerns equal divisor amplitudes and the same
scalar in rule 3. It includes a comparison against every
nontrivial prime power visible on the window.

Here are details. Use the notation \(B_{p^r},E_{p,r},\tau_{p,r}\)
of [Bed 17 (5)–(6)](../17-prime-completeness/packets.md#quantitative-estimates).
For \(E_{p,r}^0\) omit the factor \(\log p\) from \(E_{p,r}\).
Changing the prices adds to the unmasked integral exactly
\[
 \left(\delta_5+\sum_{\substack{p\in S\\p\ne5}}
          \frac{\delta_p(1-p^{-\ell_p})}{(p-1)\ell_p}\right)
      \langle f,g\rangle_2
    -\sum_{\substack{(p,r)\in\mathcal P_W\\p\in S}}
                \delta_p\tau_{p,r} E_{p,r}^0(f,g).             \tag{10}
\]
Indeed the \(p\)-term in (6) is the same truncated valuation
as the original local term divided by \(\log p\). By linearity
the shell calculation of Bed 17 applies to each such summand,
including its finite-order correction. The conductor contribution
is the single shell at 5. For sampling, the residue weights
in (6) have absolute value at most
\(\log B+\sum m_p|\delta_p|\le2\log B\) eventually by (8),
\(m_p\ge k\) and \(\log B\ge k|S|\log2\).
The proof of [Bed 11 (S3)](../11-doubling/sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient)
uses only this bound, with the window and profile bounds as in
Bed 17. Both zero samples retain weight zero. This costs
\(O_{F,W}(P^{-1/5})\) in the difference. Apply Cauchy–Schwarz
to the diagonal sum using \(\sum_{n\ge2}(n-1)^{-2}<\infty\).
Only finitely many prime powers occur in the second sum at fixed
\(W\), and \(|E_{p,r}^0|\le2p^{-r/2}\) in ordinary operator
units. This proves (9).

If \(\sigma_R=O(1)\), even the measured trial schedule of
[Bed 18 (13)–(19)](../18-rational-clock/spectrum.md) remains
valid, at the same scalar. To check the uniform estimates put
\(A=\log k\) as there. By (8) the graph cost of the new term is
\(O(\sqrt{|S|})=O(\sqrt A)\) times ordinary norm. Thus in
(14)–(15) of Bed 18 replace \(b_R\) by \(b_R+O(\sqrt A)\).
The position and frequency estimates on the *intended* vectors
also follow by this bounded-operator comparison. In (9)–(10)
the constants grow at most \(e^{O(n)}\) on the indicated
windows, by the same prime-power count as in Bed 18. Hence the
largest entry error is still \(A^{-1/2+o(1)}\), since
\(b_R=O(\sqrt A\log(2A))\). The proof of the measured cutoff
and the polar estimate goes through. For positive errors use
\(\|z\|_{+,w}^2\le\|z\|_0(\|z\|_0+\|D_w z\|_0)\), with
\(D_w=A_w+F^*A_w F\). No operator monotonicity of the absolute
value under perturbations is needed.

An arbitrary order-dependent charge outside the prime-increment
class can be zero on every sampled input and large on its Fourier
image. For example, each position label here has \(B\mid o\).
A charge supported on orders with \(B\nmid o\) evades (7).
Thus the single-orbit measurement cannot select an unrestricted
angular function. This is a genuine boundary of the argument.
