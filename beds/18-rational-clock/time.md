# A vanishing time step and a bounded action on the lifted arrays

Use [the rational maps (1)–(5)](ratios.md) and natural logarithms.
For this section fix a physical window \(W=[u,v)\). All operations
act on its entire marked array. The proofs use the upstream inputs
of Bed 17. No zero-line assertion is needed for the action estimates.

## Choose a step from the record

Put \(A=\log k,\ N=\lfloor A/(8\log3)\rfloor\). For \(N\ge2\)
choose \(1\le r,s\le N\) minimizing
\(|r\log 2-s\log 3|\), breaking ties lexicographically. Put the
larger of \(2^r,3^s\) over the smaller to obtain \(a/b>1\), and set
\[
 t=\log(a/b),\qquad V=V_R(a/b),\qquad \alpha=e^{-t/2}=\sqrt{b/a}.
\]
Comparisons of ratios can all be made by integer arithmetic.
By pigeonholing the \(N+1\) fractional parts of \(j\log2/\log3\)
in \(N\) equal bins, and by the integer gap between two distinct
powers,
\[
 k^{-1/8}\le 1/\max(a,b)\le t\le \log3/N,\quad
 a,b\le k^{1/8},\quad \Omega(ab)\le2N .                          \tag{6}
\]
The lower bound uses \(\log(a/b)\ge(a-b)/a\). Both primes are
present at every record. The expanded intermediate window fits
eventually by [Bed 17 (2)](../17-prime-completeness/records.md).
Although two primes suffice for the step, the **metric** needs
every prime below \(v/u\) on general tests.

A useful refinement of the endpoint estimate is
\[
                    b_R=O(\sqrt A\log(2A)).
                                                               \tag{7}
\]
Indeed \(2/(\sqrt p-1)\le7/\sqrt p\). For \(p\le A\) sum over
all integers with \(\log p\le\log A\). Above \(A\) use
\(\sum_{p\mid B}\log p\le\log Q\le2A\) from Bed 17. In particular
\(t b_R\to0\). No estimate for the distribution of primes is needed.

## A small profile estimate

For a family of functions \(z\) in \(W\) with the four uniform BV
bounds of Bed 17 and ordinary length at most \(C_0 e\),
\(0<e\le1/4\), put \(B_e=b_R+1+|\log e|\). With constants depending
on those bounds and \(W\),
\[
 \|J_Rz\|_0\ll e+P^{-1/5},\quad
 \mathcal N(J_Rz)\ll eB_e+P^{-1/5},\quad
 \|J_Rz\|_+\ll (e+P^{-1/5})\sqrt{B_e}.                            \tag{8}
\]
For the ordinary length and position part use rectangular summation
and bounded position log. For frequency apply the proof of
[Bed 15 height (4)](../15-record-transport/height.md) with the
squared integral parameter \(e^2\), enlarging the common BV bound
if necessary. The middle interval \(e^2\le |s|\le e^{-2}\) in
rescaled real frequency costs \(O(e|\log e|)\) in norm by
Plancherel. The two tails cost \(O(e(1+|\log e|))\) by integrating
\(\log^2|s|\min(1,|s|^{-2})\). At the finite places the only
nontrivial conductor is 5, and the trivial shell sums cost
\(O(e b_R)\) by orthogonality at each displacement. The square-root
sampling error is \(O(P^{-1/5})\) as in Bed 17 (5). The spectral
bound after Bed 17 (4) gives the last estimate. This reasoning uses
no uniform variation bound on \(z/e\).

## From time steps to translations

Write \(V^{[m]}=V^m\) for \(m\ge0\), and \((V^*)^{-m}\) for \(m<0\).
For \(s\) in a fixed bounded time interval take \(m\) nearest to
\(s/t\). When the desired translates fit in \(W\),
\[
 \sup_s\|V^{[m]}J_R f-J_R U_s f\|_+
 \ll_{F,W,T}
 \sqrt{b_R\,k^{-7/8} A}+\sqrt{t(b_R+1+|\log t|)}
                   +(1+k^{1/8})P^{-1/5}\sqrt{1+|\log t|+b_R}.
                                                               \tag{9}
\]
This holds on the whole ordinary unit ball of a fixed packet space.
Use (3)–(4) for \(O_T(1/t)\) steps. The missing fraction is at most
\(O_T(k^{-7/8} A)\). The remaining difference between the clipped
translation at \(mt\) and the desired one is \(O_F(\sqrt t)\)
in ordinary length. In log coordinates
\(u_f(y)=e^{y/2}f(e^y)\), a shift by \(d\) has squared change
at most \(|d|\,{\rm Var}(u_f)^2\) by integrating the variation
measure. Restriction back to \(W\) contracts the difference.
Apply (8). All terms vanish by (6)–(7). For continuous Lipschitz
log profiles one may use \(e=t\) in (8) and replace the second
term of (9) by \(t\sqrt{b_R+1+|\log t|}\).

The same proof compares any fixed number of consecutive positive
or negative time segments with the translate by their sum. Require
all desired intermediate translates to fit with a fixed margin, so
the rounded paths also fit eventually. If endpoints leave the
window and return, the products can lose mass. Enlarging \(W\)
before fixing the test avoids this loss. The estimates are uniform
on bounded ranges of segment times with that margin.

For smooth compact log tests in the interior there is even a
terminal-Hermitian generator calculation. With
\(H=i\partial_y\) in log coordinates,
\[
 \left\|\frac{V-V^*}{2it}J_R f-J_R H f\right\|_+
 \ll_{f,W} \frac{\sqrt{b_R A/k}+P^{-1/5}}{t}
                          +t^2\sqrt{b_R}\ \longrightarrow 0 .   \tag{10}
\]
Indeed use (4) for each ratio and Taylor's formula for
\([u_f(y-t)-u_f(y+t)]/(2it)\). For \(C_c^4\) log profiles the
remainder divided by \(t^2\) has uniformly bounded first derivative
and compact support, so Bed 17 (5) applies. Neither a sharp packet
nor an arbitrary vector in the marked window is a test of (10).

## A geometric Cayley map

Use the single step to define a bounded map **before** choosing
any trial vectors,
\[
 \mathcal C_R=(\alpha I-V)(I-\alpha V)^{-1}
      =\alpha I-(1-\alpha^2)\sum_{j\ge1}\alpha^{j-1}V^j .        \tag{11}
\]
The sum is finite. Each surviving forward step increases a
numerator prime exponent by a positive integer. If
\[
 D_* = 1+\min_{p\mid a}\lfloor v_p(B)/v_p(a)\rfloor ,
\]
then \(V^{D_*}=0\). The identity
\[
 I-\mathcal C_R^*\mathcal C_R
  =(1-\alpha^2)(I-\alpha V)^{-*}(I-V^*V)(I-\alpha V)^{-1}
\]
proves terminal contraction. The coefficients in (11) are
algebraic, independent of prime weights, frequency data and Gram
matrices. On integral marked modules \((ab)^{D_*}\) suffices to
clear (11). Indeed \(V\) has integral incidence divided by
\(\sqrt{ab}\), \(\alpha=b/\sqrt{ab}\), and multiplying each
coefficient by the indicated integer clears every radical
denominator. For a realization with one full-space projection
per composed arrow an extra \(P\) suffices as in (1). These are
upper bounds. The diagnostic derivative in (10) is Archimedean.

For a continuous compact log profile \(g\) with piecewise smooth
BV derivative set \(v_g=(\partial_y+1/2)g\), using right limits.
Use \(J_R\) on log profiles by undoing the log-coordinate change.
Assume both are supported in the window. Then
\[
 \boxed{\quad \|\mathcal C_R J_R v_g-J_R(v_g-g)\|_+
  \ll_{g,W} \sqrt{b_R k^{-7/8} A}
        +t\sqrt{b_R+1+|\log t|}
        +(1+k^{1/8})P^{-1/5}\sqrt{b_R+1+|\log t|}.\quad}        \tag{12}
\]
This bounds the distance to the intended vector and hence the
distance to any span containing it, without compressing \(D_R\).
It applies also to the triangular \(g\) of Bed 09. Constants are
uniform on fixed finite input families.

**Proof.** Put \(J_*=\lceil\log(v/u)/t\rceil+1\). Through \(J_*\)
replace each \(V^j J_Rv_g\) by the encoding of the clipped translate
using (4), with the same bound as the first and mesh terms of (9).
The ideal profile at \(J_*\) vanishes. In particular the ordinary
length there is \(O_{g,W}(J_*\sqrt h)\) by the **mesh** estimate
in (4), since even the masked ideal is zero. Every later power
has at most this ordinary length by contraction. Its positive and
graph costs are at most \(O_{g,W}(L J_*\sqrt h)\). The sum of
absolute coefficients in (11) is \(1+2\alpha<3\). This handles
the full inverse even if \(D_*\) is much larger than \(J_*\).

In the intended calculation,
\[
 \int_0^\infty e^{-s/2}v_g(y-s)\,ds=g(y)
\]
by integrating the negative derivative of \(e^{-s/2}g(y-s)\).
On the window only \(0\le s\le J_*t\) is needed. The weight
\((1-\alpha^2)\alpha^{j-1}\) equals \((1+\alpha)/2\) times
the exact integral of \(e^{-s/2}\) on the \(j\)-th time cell.
Right-endpoint sampling has uniform pointwise error \(O_{g,W}(t)\)
by bounded variation in \(s\), also for sampled jumps. Replacing
the prefactor by one and the initial \(\alpha\) by one costs the
same order. The total profile error on the window therefore has
ordinary length \(O_{g,W}(t)\) and uniform variation by the
coefficient sum. Apply (8) to that profile. This proves (12).

The estimate remains valid with input \(V^{[m]}J_Rv_g\) and
target \(J_R U_{mt}(v_g-g)\) for \(|mt|\le T\) when the initial
translation fits. Apply (4) directly to the word with that prefix,
including in the tail argument. The initial rounded time \(mt\)
can be replaced in the target by a desired \(s\) within \(t\)
using (8), with the Lipschitz rate for the smoother Bed 09 pair.
These arguments also give ordinary errors
\(O_{g,W,T}(\sqrt{k^{-7/8}A}+t+(1+k^{1/8})\sqrt h)\)
and graph errors \(O_{g,W,T}(b_R)\) for this smooth case, including
the translated input comparison. For example, for the graph bound
apply (4) and Bed 17 (5) to each clipped translate. No positive-norm
bound on arbitrary powers acting on arbitrary residuals was assumed.

The sign in (11) is determined by the limit \(v_g\mapsto v_g-g\).
With \(U_s=e^{isH}\) this is precisely
\(C=(H-i/2)(H+i/2)^{-1}\) on these inputs. At finite size
**all eigenvalues of (11) equal \(\alpha\)** by nilpotence.
The spectral construction below uses its action on cyclic trials.
Diagonalizing the raw map cannot produce the desired frequencies.

## Motion before or after a change of record

There is a stronger cutoff for (11) when \(W\) is fixed. Let
\(J=\lceil(1+\log(v/u))/t\rceil\). Along any nonzero term
of a length-\(J\) product of (2) the physical arguments satisfy
\[
 x_{j-1}\le e^{-t}x_j+2h,\qquad
 u\le x_0\le e^{-Jt}v+2h/(1-e^{-t}).
\]
The right side is at most \(u/e+o(1)\) by (6) and Bed 17 (2).
Thus \(V^J=0\) on the **whole window** eventually. One can also
replace \(D_*\) by \(\min(D_*,J)\) in the clearance bound there.
This fact avoids transporting a long tail of small residuals.

Take any separated transfer path of [equation (5)](ratios.md)
from record 0 to record \(l\), using the same fixed window.
Let \(A_0=\log k_0\) and require \(b_l=o(A_0)\) as \(k_0\to\infty\).
Consider either of the following insertions at any one vertex,
using **that** vertex's own step, leaving the rest of the transfers
unchanged.

* The nearest step power for a bounded time \(s\) on \(J_0 f\),
  when the desired translate fits with a margin.
* The full map \(\mathcal C\) of (11) on \(J_0 v_g\).

In the positive norm at the endpoint both results converge to the
encodings of \(U_s f\) and \(v_g-g\), respectively. In particular
the commutators across the path tend to zero on these inputs.
Quantitatively put
\[
 d_0=\sqrt{k_0^{-7/8}A_0}+(1+k_0^{1/8})P_0^{-1/5}.
\]
The mesh term here uses that \(k_j^{1/8}P_j^{-1/5}\) at a
later vertex is \(O(P_0^{-1/5})\), by Bed 17 (2) and
\(P_j\ge P_0^{16}\). For every power through \(J\), or through
\(|m|=O_T(1/t)\), (5) gives error \(O(\sqrt{b_l}\,d_0)\)
against the endpoint encoding of the rounded clipped translation.
Indeed partial times stay bounded, and the omitted fraction at
the chosen vertex costs \(O(k_j^{-7/8}\log k_j)\). The pure
transfer sum is \(O(P_0^{-1/5})\).

For translation the remaining rounding error is
\(O(\sqrt{(b_l+1+\log A_0)/A_0})\) by (8) at the endpoint.
For (11) sum the power estimates with absolute weights below 3,
using the finite cutoff just proved. The clipped ideal profiles at
the endpoint give exactly the quadrature argument of (12). The
remaining error is \(O(\sqrt{b_l+1+\log A_0}/A_0)\) by (8),
since the local step is \(O(1/A_0)\). Both bounds tend to zero.
The translation argument also works for any fixed number of
fitting time segments inserted at different vertices. Round each
time separately and apply (5) to the whole word.

Such endpoint control is attainable. For example, prescribe an
increasing cofinal sequence of bases first, including each whole
predecessor and \(j!\) at stage \(j\) as in Bed 17. Their \(b_j\)
are fixed independently of depths. At step \(j\) choose a
sufficiently large admissible depth for the separation conditions
and \(\log k_j\ge j^2 b_{2j}\). Then every stretch from \(j\)
through at most \(2j\) satisfies the required bound. This is a
condition on compared stretches. The unrestricted transport
counterexamples of Bed 17 are unaffected.
