# The cyclic sector and an observable scalar calibration

Use the plane of matrix units [in (3)–(5)](geometry.md)
and the unique least-distortion meter [in (6)–(7)](height.md).
Assume Dirichlet GRH in the order-four sector when identifying
the limiting form \(E\) with the discrete spectrum of Bed 09.
The finite statements and the comparison of coefficients do
not require GRH.

## Construct the packet without a seed or a designated launch

The integer lattice is part of the level arithmetic. Take its
overlattices between \(\mathbb Z\) and \(B^{-1}\mathbb Z\), once
each. They are \(d^{-1}\mathbb Z\) for \(d\mid B\).
Use the positive parameter on each together with its negative.
Discard the nonunit numerators. On a common physical window
\(W=[u,v)\), with \(2Bv<\sqrt P\), the labels
\(\epsilon m/d\) are disjoint, since the centered representative
of \(B\epsilon m/d\) recovers \(d\) by its gcd with \(B\).
Here \(m>0,\ (m,B)=1,\ \epsilon=\pm1,\ m/\sqrt P\in W\).

The following are explicit rules on the amplitude after factoring
out a freely specified real-variable profile \(f(m/\sqrt P)\).
No profile at any energy is singled out.

* A unit acting on **numerator residues** acts by the specified
  character \(\chi\) on their coefficient function. This is the
  place quotient of [Bed 11 §1](../11-doubling/REPORT.md#1-prescription-before-comparison).
  The unit action is transitive, so the function on units is
  proportional to \(\chi\). Impose invariance under simultaneous
  rational sign reversal of the real and finite factors. Since
  \(\chi(-1)=-1\), the real sign factor is odd. Together they
  give \(\epsilon\chi(\epsilon m)\).
* Match the same unit numerator across adjacent lattice inclusions.
  Equivalently minimize
  \[
       \sum_{p\mid B}\ \sum_{pd\mid B}|a_{pd}-a_d|^2
       \quad\text{for}\quad \sum_{d\mid B}|a_d|^2=1 .
  \]
  The minimum is zero and connectedness gives the constant vector
  \(M^{-1/2}\) up to common phase, \(M=\prod_{p\mid B}\ell_p\).
  The first nonzero eigenvalue is
  \(4\sin^2(\pi/(2\max_p\ell_p))\). In fact on an axis of length
  \(\ell\), the cosine vectors \(\cos(\pi j(i+1/2)/\ell)\),
  \(0\le i,j<\ell\), satisfy the path Laplacian including the
  two endpoint equations with eigenvalues \(4\sin^2(\pi j/(2\ell))\).
  The full Laplacian adds the commuting axes.
* Use ordinary real measure \(dx\), split equally between the
  two signs. Unit numerators have density
  \(\mu=\varphi(B)/B\) at spacing \(1/\sqrt P\).

Thus in the left ideal the map is
\[
 J^a f=\frac{P^{-1/4}}{\sqrt{2\mu}}\sum_{d,m,\epsilon}
     a_d\epsilon\chi(\epsilon m) f(m/\sqrt P)e_{\epsilon m/d,0}.
                                                               \tag{11}
\]
The constant choice gives Bed 17 exactly. Common phase drops
out of every measurement. The positive integer rays within
each residue have an intrinsic ordering. The \(l\)-th has
numerator \(Bl-c\), \(c=(-m)\bmod B\). The increasing division
into consecutive blocks of \(n\), starting with the first
positive element, assigns to it ranks \(n(l-1)+1,\ldots,nl\)
on the \(nd\)-ray when available. Thus the Bed 18 clock uses
the order from zero before clipping a window, without choosing
origins separately on each block. This uses the integer order
before reduction. An abstract cyclic group has no such linear
order.

Use the completion of **all fixed compact profiles** in the
limiting measured form. It equals the cyclic space of any
probe whose Mellin transform has no real-line zeros in this
coordinate, by [Bed 09 §2](../09-dilation/dilation.md#2-where-the-assumption-enters).
In particular both the sharp reciprocal packet and the smooth
probe of Bed 18 suffice. The launch affects the finite readout
and spectral masses but no preferred vector is needed to specify
this space. The complex-conjugate order-four choice reverses the
clock spectrum. If no orientation is given, keep the pair of
sectors. There is no claim that an unlabelled real structure
distinguishes one member. Allowing an envelope to vary arbitrarily
with the record could absorb the residue phases. Fixed profiles
and the specified character rule are essential.

## Dropping exact agreement between layers

Here is a stronger uniqueness statement concerning the possible
**limit**. Let \(a=a_R\) in (11) be any complex unit vector on
the divisor box, common to every packet in that record. Even
strong correlations between different prime axes are allowed.
Write \(T_p\) for the unilateral shift on this box, sending
\(d\mapsto pd\) and killing the top layer. Put
\[
 \eta_p=\|T_p a-a\|,\qquad
 \alpha_p=\sum_{d\mid B}|a_d|^2p^{v_p(d)-\ell_p},\qquad
 D_a=\sum_{p\mid B,\ p\ne5}(\log p)\alpha_p .
\]
This \(D_a\) is a scalar. The derivative operator remains
\(D=A_*+F^*A_* F\) on the label array.

Suppose **one ordinary motion test at each fixed prime** is
passed. For one fixed nonzero fitting packet at that prime,
\(\|S_p J^a f-J^a U_{\log p} f\|_0\to0\) along a cofinal
increasing sequence. Then \(\eta_p\to0\) for every fixed prime.
Indeed on retained output layers the actual action has amplitude
\(a_{d/p}\), and the parent argument differs from \(x/p\) by
at most \(h=B/\sqrt P\). The bounded-variation mesh estimate
of [Bed 17 (7)](../17-prime-completeness/packets.md#quantitative-estimates)
sums with weights \(|a_d|^2\) of total one. Consequently
\[
 \left|\|S_p J^a f-J^a U_{\log p}f\|_0
                    -\eta_p\|f\|_2\right|\ll_{p,f}\sqrt h .    \tag{12}
\]
For the ideal difference the ordinary squared norm is exactly
\(\eta_p^2\) times the one-layer sampled squared norm of the
dilate. Rectangular summation in the unit classes gives the
stated error. This reasoning also proves the converse of the
motion test in ordinary norm.

For a fixed fitting window and fixed \(f,g\), once it is prime
complete, write \(B_n(f,g)=\int\bar f(x)g(nx)\,dx\).
Put \(i_p=v_p(d)\) inside divisor sums and set
\[
 C_{p,r}=\sum_{p^r d\mid B}
       \bar a_d a_{p^r d}\big(1-p^{i_p+r-\ell_p}\big).
\]
Then the signed measurement \(q_R(f,g)=\langle J^a f,D J^a g\rangle_0\)
has the expansion
\[
 \begin{split}
 q_R(f,g)={}&E(f,g)+D_a\langle f,g\rangle_2\\
   &+\sum_{\substack{p^r<v/u\\p\ne5}}
       (\log p)\big[(1-C_{p,r})\chi(p^r)B_{p^r}(f,g)
       +(1-\overline{C_{p,r}})\overline{\chi(p^r)}
                                \overline{B_{p^r}(g,f)}\big]
       +O_{f,g,W}(P^{-1/5}).                                  \tag{13}
 \end{split}
\]
To see this retain both layer amplitudes in the computation of
[Bed 17 (6)](../17-prime-completeness/packets.md#quantitative-estimates).
Every real and conductor term forces the same divisor in both
slots and their weights sum to one. On an unramified axis the
finite-order correction of [Bed 11 §3](../11-doubling/REPORT.md#3-evaluation-of-the-integral)
adds \(p^{i_p-\ell_p}\log p\) on the diagonal and multiplies
a directed step of length \(r\) starting at \(i_p\) by
\(1-p^{i_p+r-\ell_p}\) relative to its original negative
coefficient. The other coordinates agree. The cross amplitude
is \(\bar a_d a_{p^r d}\), with the upper layer in the second
slot. Sampling uses the same four bounds on the real profiles
on each coset, increased at most to \(O_{f,g,W}(1/\sqrt\mu)\)
because \(|a_d|\le1\). Its bilinear cost is
\(O_{f,g,W}(E_{\rm samp}/\mu)\ll P^{-1/5}\) by
[Bed 17 (2)](../17-prime-completeness/records.md), using
\(1/\mu\le B\le P^{10^{-6}}\) and
\(100(1+\log P)E_{\rm samp}\le P^{-2/5}\).

In particular
\[
 \alpha_p\le\frac{2\eta_p}{p-1},\qquad
 |1-C_{p,r}|\le r\eta_p+\sqrt{\alpha_p}.                        \tag{14}
\]
For the first bound treat each \(p\)-layer \(a_i\) as a vector
in the other factors and set \(a_{-1}=0\). Telescope its squared
norm from below and use Cauchy–Schwarz on the differences and
sums of adjacent vectors. This gives
\(\max_i\|a_i\|^2\le2\eta_p\). Sum the geometric tail. For the
second, \(\|a-T_p^r a\|\le r\eta_p\) by contraction. Apply
Cauchy–Schwarz to the removed term using
\(p^{2(i_p+r-\ell_p)}\le p^{i_p+r-\ell_p}\).

Thus all nontrivial local coefficients are forced on each fixed
window by actual ordinary motion. The only possible change of a
finite limiting form is a constant multiple of the ordinary
metric. Even convergence on a single nonzero diagonal suffices
to give a limit to \(D_a\). The conclusion permits a scalar
shift in the varying metric as well, provided it has a bounded
coefficient or is first subtracted in the exact sampled units.

## A defect escaping to new primes

The scalar can be real and persistent even for perfect limiting
motion at every fixed prime. Fix \(c>0\). At stage \(j\) include
the preceding whole base and \(j!\). Add fresh primes, each
larger than the old base and \(j\), until
\(\sum_{\rm fresh}(\log p)/p\) first exceeds \(c\).
The sum diverges and the overshoot tends to zero. Use these
primes just once in the new parameter \(q_0\), then choose the
auxiliary prime and the record by
[Bed 17](../17-prime-completeness/records.md).
On each fresh axis concentrate \(a\) at the top layer. Use
constant unit vectors on all the remaining axes and take the
tensor product. At any fixed prime, eventually
\(\eta_p=1/\sqrt{\ell_p}\). The fresh axes contribute
\(c+o(1)\) to \(D_a\). The other axes contribute at most
\(\sum_{p\mid B}\log p/((p-1)\ell_p)=O((\log k)/k)\).
Thus (13) converges to \(E+c\langle\, ,\,\rangle_2\).
A fixed list of action tests cannot see this defect in ordinary
length.

## The scalar is observable from recurrences

For a compact nonzero packet \(f\), choose \(L\) at least its
support length in log coordinates. Use a positive \(L\), for
instance \(\log 2\) on the reciprocal packet. Ordinary translates
at \(0,mL\) are disjoint for integers \(m>0\). In the discrete
arithmetic space there are arbitrarily good returns to \(f\).
In fact if a set of \(N\) energies carries all but \(\tau_N\)
of its squared mass, pigeonhole the first \(H^N+1\) simultaneous
multiples of their phases in \(H^N\) boxes to obtain
\[
 \min_{1\le m\le H^N}
 E(f-U_{mL}f,f-U_{mL}f)
       \le 4\pi^2 E(f,f)/H^2+4\tau_N .                        \tag{15}
\]
This argument works in any pure point completion. It does not
require commensurate frequencies.

Write \(q=E+c\langle\, ,\,\rangle_2\) for a candidate limit,
now with either sign allowed. Then
\[
 \boxed{\quad c=\lim_{n\to\infty}
    \min_{1\le m\le n}\frac{q(f-U_{mL}f,f-U_{mL}f)}
                              {2\|f\|_2^2} .\quad}              \tag{16}
\]
The right side uses only the measured differences. First take
the record limit with finitely many fixed shifts in a fitting
window. The bound (15) then controls the remaining error. For
\(c<0\) some finite difference has negative length. For \(c>0\)
the distances between distinct members of this orbit are at
least \(\sqrt{2c}\|f\|_2\), so its closure is not compact. Thus
positivity and even **one** recurrent orbit of this kind force
\(c=0\). A compact-resolvent generator supplies such recurrence.
This removes the scalar ambiguity of
[Bed 11 §4.1](../11-doubling/REPORT.md#41-what-survives-a-scalar-change-of-metric)
without calibrating to a target overlap.

In the same way, if two pure point metrics differ on each pair
of smooth packets by a correlation tending to zero at infinity,
they agree. Their correlations are absolutely convergent
exponential series by Cauchy–Schwarz. Time averaging against
each individual exponential kills a decaying difference and
isolates its coefficient. This covers any absolutely summable
change of weighted shifts. It says nothing about a general
nonsummable change of prime prices.

The conclusions from (12)–(16) concern limiting forms on fixed
packets. They do not prove positive-norm stability of paths or
the growing trial schedule for arbitrary \(a_R\). For the exact
constant choice, (4)–(5) of the trace construction transfer
[Bed 18](../18-rational-clock/REPORT.md) including its full
positive error estimates and finite measured readout.
