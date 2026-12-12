# What remains after normalizing the dilation error?

The [action bounds](theorem.md#1-data-and-theorem) send the residual
to zero. Its direction can still have a negative first variation of
fixed size per unit of the original terminal norm. On the three packets
of Bed 12 the intended and actual doubled triples together have
**five positive and one negative direction** at every admissible record.
The minimum of the variation relative to the original norm on this
six-dimensional span tends to a number in
\[
                 (-0.1366953963,-0.1366953962).
\]
We first prove this sign count, then give a general way of determining
the limiting form on normalized differences. We use the notation and
pinned inputs of the theorem. Neither conclusion needs GRH.

## 1. Six vectors with one negative direction

In \(W=[1,12)\) let \(F=\operatorname{span}(f_1,f_2,f_3)\) with
\(f_j(y)=\sqrt j\,y^{-1}\mathbf1_{[j,2j)}(y)\). Put
\[
 X f=S_2 J f,\qquad Y f=JU_2 f,\qquad
 Z f=\sqrt{\ell_2}(Y-X)f,\qquad \ell_2=4k+1.
\]
The two groups \(X,Z\) span the same space as \(X,Y\). By (8) of
[the theorem](theorem.md#3-action-on-every-label-and-proof-of-45),
\(X\) uses the denominators with \(i_2\ge1\), and \(Z\) those with
\(i_2=0\), up to mesh errors. Their ordinary Gram therefore tends to
the direct sum of two copies of the \(L^2\) Gram of \(F\).
In the first variation the corresponding limit is
\[
       G|_F\ \oplus\ G_{\ne2}|_F,\qquad
       G_{\ne2}=R-(\log3)(\chi(3)B_3+\overline{\chi(3)}B_3^*).
                                                               \tag{11}
\]
Indeed in (7) the fixed valuation precludes every shift at 2 in
the second block. Both slots have support ratio 6, so only 3 remains.
The normalized mixed block tends to zero by the estimate below.
Common dilation preserves the integral.

Here are finite bounds proving the sign count even at the smallest
allowed exponent. All norms on the input side are ordinary \(L^2\).
Use \(E_0=\operatorname{span}(f_2,f_3)\).

* \(Q(Xf,Xf)>.058\|f\|_2^2\) for nonzero \(f\in F\), by the
  [fitting input bound](signs.md#explicit-isometry-bounds-on-fitting-inputs)
  \(.06(1-.016)>.058\). All three packets lie in the indicated
  resolution-2 input space.
* \(Q(Zg,Zg)>.45\|g\|_2^2\) for nonzero \(g\in E_0\).
  The support ratio is at most 3 on \(E_0\), so the remaining shift
  at 3 has zero overlap. The normalized integral in (7) is \(R\)
  plus a nonnegative scalar times the ordinary Gram. The
  [rational check](checks/defects.py) gives \(R|_{E_0}>.46 I\).
* \(|Q(Xf,Zg)|\le .08\|f\|_2\|g\|_2\). The two denominator sets
  are disjoint, so only a shift from \(i_2=0\) to \(i_2=1\) or
  \(2\) can link them, in one orientation. By (7), the integral
  norm is bounded by
  \[
       \frac{\log2}{\sqrt{\ell_2}}
                 \left(\frac1{\sqrt2}+\frac12\right)<.0795 .
  \]
  The factor is \(\sqrt{\ell_2}/\ell_2\) because the lower endpoint
  is fixed. For both this and the previous bound, sampling and mesh
  costs are at most \(\ell_2 e<10^{-10}\) from (5), using \(C=128\).

Since \(.058\cdot.45>.08^2\), the form on \(XF+ZE_0\) is strictly
positive in all five coordinates. The [negative witness](signs.md#4-a-negative-residual-on-a-supported-window)
in \(ZF\) supplies a sixth independent vector. There are exactly
five positive directions and one negative direction in this span.

The same rational calculation gives \(G|_F>.16 I\) and encloses the
minimum of \(G_{\ne2}|_F\) in the interval above. It uses the interval
basis \(f_j/\sqrt j\) and compares to its **ordinary Gram**, including
the overlap between the last two packets. By (11) and convergence of
the ordinary Gram to a positive definite matrix, this proves the
claimed limit of the minimum Rayleigh quotient on the joint span.

In particular, making this joint form positive semidefinite by any
Hermitian perturbation costs at least \(0.13669\) in operator norm
relative to the terminal pairing for all sufficiently large records.
Evaluate the perturbation on a terminal unit vector of minimum quotient.
This statement concerns uniform control on the joint span. The error
on each fixed input in test 4b still goes to zero.

## 2. A limit for several indices at once

Choose a fixed finite set of supported indices closed under divisors.
For each \(n\), let \(F_n\) be a finite-dimensional output packet space
with \(h,U_n^{-1}h\) supported in the window, and \(F_n\subset F_d\)
if \(d\mid n\). Work within the fixed-function hypotheses of the theorem
including all the preimages. Write \(A_n h=S_nJU_n^{-1}h\),
\(P_n=\{p:p\mid n\}\), \(b_n=\prod_{p\in P_n}p\). Change the columns to
\[
 Z_n h=
 \left(\prod_{p\in P_n}\sqrt{\ell_p}\right)
 \sum_{d\mid b_n}\mu_{\rm Mob}(d)\, A_{nd/b_n}h .               \tag{12}
\]
Here \(\mu_{\rm Mob}\) is the Möbius function. The change is invertible
by divisibility order, with \(Z_1=J\). In (8) the inclusion-exclusion
in (12) selects exactly
\[
               i_p=v_p(n)-1\quad (p\in P_n).
\]
For example \(Z_6=\sqrt{\ell_2\ell_3}(A_1-A_2-A_3+A_6)\) selects
the simultaneous bottom layers at 2 and 3. This generalizes the
[benchmark change of basis](signs.md#3-joint-positivity-on-the-benchmark-including-unprojected-images).

The ordinary Gram tends to the direct sum of the ordinary Grams of
the \(F_n\). The first variation has the following limiting blocks
in the same coordinates, with rows \(n\), columns \(m\).

1. If \(P_n\ne P_m\), the block vanishes in the limit.
2. On the diagonal, use \(G_S\) with all shifts at primes in \(P_n\)
   deleted. Keep the conductor and real place unchanged.
3. For distinct indices with the same prime set, if \(m=np^j\)
   for \(p\in P_n\) and \(j>0\), the block is
   \(-(\log p)\chi(p^j)B_{p^j}\) restricted to \(F_n,F_m\).
   Use the adjoint for the reverse order. All other blocks vanish.

To see this, in any same-index or directed term of (7) the two sets
of fixed valuations require at most one value of the lower coordinate
at every prime in \(P_n\cup P_m\). After multiplying by the two factors
of (12), the mass is bounded by
\(\prod_{p\in P_n\triangle P_m}\ell_p^{-1/2}\).
This gives the first rule. For matching prime sets and equal indices
the fixed coordinates have unit normalized mass, their diagonal
corrections decay exponentially, and only the free primes can shift.
Their coefficients have the usual full-box limits. Distinct indices
with matching prime sets can pair only via a shift that connects their
fixed valuations in a single coordinate. Its normalized mass tends to
one, including the cutoff factor in (7). The ordinary pairing uses
only matching denominators, giving the stated ordinary limit.

For each fixed collection the errors are \(O(k^{-1/2})\) in operator
norm, improving to \(O(k^{-1})\) within each common prime set.
Indeed the free-prime corrections are \(O(1/k)\), and the mesh and
sampling errors from (5) remain negligible after the fixed polynomial
factors in (12). The ordinary estimate follows from label orthogonality,
(8) and the rectangular rule. Thus whenever the limiting blocks have
no zero eigenvalues, their signs determine the eventual sign counts
on the entire joint space. A zero eigenvalue requires finer estimates.
These changes of coordinates diagnose the original operators without
modifying their action or the measured form.

The [saved checks](checks/defects.out) include the independent Bed 10
quadrature for (11) and a floating-point test of (12) on all 66 columns
from indices 1 through 11 with unit resolution on \([1,12)\) and
\(F_n\) supported on \([n,12)\). At \(k=28\) they also compare direct
restriction of the divisor sums with the inclusion-exclusion of all
ordered image pairings. These last tests evaluate the integrals.
