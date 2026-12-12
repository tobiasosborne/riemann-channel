# Two-record estimates

Use [the correspondence (1)–(2)](geometry.md) on any two records
as there, with the size assumptions of [Bed 14 §1](../14-dilation-metric/theorem.md#1-data-and-theorem)
on each. Write \(J=V_R,\ J'=V_{R'}\) for exactly Bed 14 (1) and
\(S=\sqrt2 C_2^*,\ S'=\sqrt2(C'_2)^*\) here for the **unweighted**
doubling actions. Their adjoints are for the unvaried pairing on
the respective marked spans. Write \(U f(y)=2^{-1/2}f(y/2)\).
Fix a finite-dimensional input space of piecewise smooth BV packets
with \(f,Uf\) supported in \(W\), using Bed 14's representatives.
Assume \(v_*/u\le13\) for the comparison with the full arithmetic
form \(G\). The vector estimates do not require this ratio.

All bounds below are for the entire ordinary \(L^2\) unit ball.
Take \(C\ge1\) as in Bed 14 on a space containing inputs and dilates.
Use its \(Z,\epsilon_1,\epsilon_2,K_F,H_F,a_k\) on this space
and primes for their target versions. Put \(\bar h=Bh\),
\(\bar h'=B'h'\) (both below \(1/32\) on records), and take
\(b_*=2B^2\) in [height (4)](height.md). In particular
\(Z=\sqrt{1+2C^2h}\le2\). Put
\[
 \begin{split}
 d&=\ell_2=4k+1,\qquad d'=4k'+1,\qquad
 q=\frac{\lfloor(d'-1)/d\rfloor}{d'}\le 1/d,\\
 A_0&=8C(1+v_*)^2,\qquad
 \delta=\text{right side of the height bound (4) with }A_0,\\
 \Delta&=\delta+3C L'\sqrt{\bar h'},\qquad
 K(r)=(2+K_F)\sqrt r+\sqrt{\epsilon_2'}.
 \end{split}                                                     \tag{6}
\]
Here \(L'=1+\log P'\) and \(K_F\) is the same at both records.
For reference-unit inputs divide all vector bounds by
\(\sqrt\lambda\), all bilinear bounds by \(\lambda\), where
\(G\ge\lambda I>0\) relative to ordinary \(L^2\) on the **input**.
Alternatively take the geometric mean for two different spaces.
Use [Bed 14 signs §1](../14-dilation-metric/signs.md#1-strict-positivity-of-the-target-on-fixed-spans)
under Dirichlet GRH only if needed for that sign. Numerical examples
below use proved lower bounds without GRH.

## The residuals

In the target let \(I=\{i'_2>0\}\),
\(H=\{i'_2\not\equiv0\pmod d\}\) and \(O=I\setminus H\).
Their fractions are \(1-1/d',1-1/d'-q,q\), respectively.
Use the full graph bound
\(\mathcal N(w)=\max(\|w\|_0,\|D'w\|_0)\).
We have
\[
 \begin{aligned}
 \mathcal N(TJf-J'f)&\le\delta,\\
 \mathcal N(TSJf-J'_H Uf)&\le\delta,\\
 \mathcal N(S'TJf-J'_I Uf)&\le\Delta,\\
 \mathcal N(S'J'f-J'_I Uf)&\le C L'\sqrt{h'} .
 \end{aligned}                                                    \tag{7}
\]
In particular, for \(L_s=TJ-J'\), \(L_c=TSJ-S'TJ\),
\[
 \boxed{\quad
 \|L_s f\|_+\le\sqrt2\,\delta,\qquad
 \|L_c f\|_+\le\sqrt2\,[K(q)+\delta+\Delta].\quad}                 \tag{8}
\]
One can set \(K(0)=0\).
Indeed \(L_c f=-J'_O Uf+e\), \(\mathcal N(e)\le\delta+\Delta\).
[Bed 14 §§3–4](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm)
gives \(\mathcal N(J'_O Uf)\le K(q)\) and
\(\|J'_O Uf\|_0=\sqrt q\|J'Uf\|_0\). Thus also
\[
 \left|\|L_c f\|_0-\sqrt q\,\|f\|_2\right|
 \le\delta+\Delta+2\sqrt q C^2h'.
\]
The same proof compares \(TSJ\) with the genuine \(S'J'\)
using the fourth line of (7). No assertion that \(S'\) is a
contraction in the positive norm is used.

In particular, on ordinary unit inputs the genuine image comparison is
\(\|TSJf-S'J'f\|_+\le\sqrt2[K(q)+\delta+CL'\sqrt{h'}]\).

The state bound decays faster than any power of \(\min(k,k')^{-1}\).
Indeed \(\log b_*\le\log P\), and the record bounds in
Bed 14 apply to the two meshes separately. For instance
\(\bar h\le P^{-.49}\) by \(B\le P^{760/10^{13}}\), so also
\(L\sqrt{\bar h}\le x^{-10^{12}}\). The commutator is
\(O_F(\min(k,k')^{-1/2})\), with no relative growth restriction.
When \(d'\le d\) even the extra mask is empty. In particular no
control of \((\log P')\sqrt h\) is implicit here.

## Proof on individual labels

Fix \(a'\) and its parent \(a\). Suppress that dependence on
profiles for now. Set \(g=D_a/\sqrt P\). For a unit \(c\bmod D_a\)
use the positive representative \(0<c<D_a\) and define on \(y>0\)
\[
 \begin{split}
 m(y)&=D_a\lceil y/g\rceil-c,\qquad z(y)=m(y)/\sqrt P,\\
 l&=\lceil m(y)/B\rceil,\qquad c_B=Bl-m(y),\\
 z_0(y)&=(B\lceil l/2\rceil-c_B)/\sqrt P .
 \end{split}
\]
Thus \(|z-y|<g\le\bar h,\ |z_0-z/2|\le h/2\).
By [Bed 13 (27)](../13-index-response/origins.md#2-a-compatible-average-at-every-index)
a doubled fine label with even denominator has precisely this
possible parent block \(\lceil l/2\rceil\) for its original
\(B\)-residue. It receives the parent coefficient divided by
\(\sqrt2\), with zero extension. The character is unchanged.
Define the first two profiles
\[
 F_c(y)=\mathbf1_W(y) f(z(y)),\qquad
 G_c(y)=\mathbf1_W(y)\mathbf1_W(z(y)) f(z_0(y))/\sqrt2.
\]
Here \(G_c\) denotes a function only. Substitution of (1)
and the mass factor (2) gives, in [height (3)](height.md),
\[
 TJf=J'[F],\qquad TSJf=J'_H[G].
\]
The profile modulus \(D_a=ab\) divides both \(a'B'\) and \(B^2\).
In particular the test for an even source denominator is made
*after* repeating the divisor chain. These two equalities include
missing parents at either endpoint.

For \(S'TJf\) take an even \(a'\). Let \(a_0\) be the source
denominator attached to \(a'/2\). The actual parent numerator is
\[
 m_0=m'-B'\lfloor\lceil m'/B'\rceil/2\rfloor .
\]
It has the same character. Its residue modulo \(D_{a_0}\) depends
only on \(m'\) modulo a divisor of **both** \(a'B'\) and \(2B^2\).
Indeed if \(D_{a_0}\mid B'\) use \(D_{a_0}\) itself. Otherwise
use \(2\,\operatorname{lcm}(D_{a_0},B')\), since a shift by this
modulus adds half that shift to \(m_0\). It divides \(a'B'\)
since \(D_{a_0}\mid (a'/2)B'\). In this case \(B'\mid B^2\)
as all record moduli are powers of the same integer. Thus it
divides \(2B^2\) as well.

At each such residue take the profile
\(H_c(y)=\mathbf1_W(y)F_{a'/2,-m_0\bmod D_{a_0}}(y/2)/\sqrt2\)
where \(c\) codes the negative fine residue. The sole change
from \(J'_I[H]\) to \(S'TJf\) is evaluation of this parent's
\(F\) at \(m_0/\sqrt{P'}\) in place of \(y/2\).
For each sign, residue modulo \(B'\) and offset in the pair of
child blocks, the intervals between these two arguments are
disjoint as the parent block varies. Further group by the parent
residue modulo \(D_{a_0}\). This costs at most
\(D_{a_0}/\gcd(D_{a_0},B')\le a_0\le B'\) groups since
\(b\mid B'\). Within each group, as in Bed 14 (8), the sum
of squared changes is at most \({\rm Var}(F)^2\le9C^2\).
Summing with the original squared factor including \(1/2\)
gives an ordinary error at most \(3C\sqrt{\bar h'}\). Its graph
cost is at most \(3C L'\sqrt{\bar h'}\). Using \(f\) directly gives the last line of (7).

We detail the hypotheses for [height (4)](height.md) on the three
differences \(F_c-f,G_c-Uf,H_c-Uf\). Their suprema are at most
\(2C\), bounding both absolute integrals by the stated \(A_0\).
For the second profile the map \(z_0\) runs through each parent
block twice in increasing order **on the list of all positive
integer numerators**, first on the odd and then on the even child.
The variation along that list is bounded by three times the variation
along the original increasing list, counting the return between the
two traversals. Taking the increasing subsequence \(m(y)\) can only
decrease the bound.
The two indicators restrict to one interval and add at most \(2C\).
The other profiles have variation at most \(3C,5C\) respectively.
Thus each difference has variation at most \(6C\).

For the squared integrals, if \(|x(y)-y/n|\le\bar h\), then
\[
 \int |f(x(y))-f(y/n)|^2\,dy\le 2n\bar h\,{\rm Var}(f)^2 .
\]
Bound the change by the variation measure on the radius \(\bar h\)
interval, use total variation for one factor and integrate the
other by Fubini. Apply this with \(n=1,2\), using that \(f,Uf\)
fit. In the second profile the extra test \(z(y)\in W\) can
delete wanted values only within \(\bar h\) of the two ends of \(W\),
at cost at most \(2\bar h C^2\) on the deleted set. For the third
profile restricting \(y/2\) to \(W\) loses no wanted value.
Each squared integral is therefore below \(A_0^2\bar h\).
This proves (7) by (4). All window restrictions in the argument
belong to the original maps. The residuals and their derivatives
are measured without projecting.

## Measured metric and a numerical bound

The following rule gives explicit estimates also for mixed entries.
Use the row of this table corresponding to each actual map.
The ideal vector is the indicated ordinary masked encoding at
that record. The column \(r\) is the removed fraction, \(t\)
bounds the graph norm of the error there.

| Map | Profile | \(r\) | \(t\) |
|---|---|---:|---:|
| \(J,J'\) | \(f\) | 0 | 0 |
| \(SJ\) | \(Uf\) | \(1/d\) | \(CL\sqrt h\) |
| \(S'J'\) | \(Uf\) | \(1/d'\) | \(CL'\sqrt{h'}\) |
| \(TJ\) | \(f\) | 0 | \(\delta\) |
| \(TSJ\) | \(Uf\) | \(1/d'+q\) | \(\delta\) |
| \(S'TJ\) | \(Uf\) | \(1/d'\) | \(\Delta\) |

For two rows at one record, with profiles \(f_1,f_2\) and parameters
\(r_i,t_i\), the measured pairing differs from \(G(f_1,f_2)\) by at
most
\[
 a_k+\epsilon_1+(r_1+r_2)H_F+Z(t_1+t_2)+t_1t_2,                \tag{9}
\]
using primed constants at the target. For a common upward closed
retained set use just \(r_1 H_F\) in the mask term.
Indeed Bed 14 (7) loses at most the stated mask cost by counting
endpoints, and self-adjointness moves the derivative onto each
error in the mixed terms. The ordinary pairing has the same estimate
against \(\langle f_1,f_2\rangle_2\) with the first three terms
replaced by \(2C^2 h+r_1+r_2\), by counting the common denominators.
The table allows \(J\) on dilated packets as well.

For example, to compare \(Q'(TSJf,TSJg)\) with \(Q(SJf,SJg)\)
add the bounds for the two records. To compare either with
\(Q(Jf,Jg)\) use \(G(Uf,Ug)=G(f,g)\). This proves preservation to
\(O_F(k^{-1}+(k')^{-1})\) for all these pairings. Each single map
has positive measured form eventually if \(G>0\), since the
ordinary-unit error then falls below \(\lambda\). For a relative
comparison using the measured source form divide the sum of errors
by \(\lambda\) minus the source error when positive. This compares
positive forms on inputs and genuine images. It does not give a
uniform metric on their combined span.

**Benchmark.** Use \(W=[1,12)\) and all ten fitting reciprocal
cells at resolution 2, or their subspace spanned by \(f_1,f_2,f_3\)
from [Bed 14 defects](../14-dilation-metric/defects.md#1-six-vectors-with-one-negative-direction).
Use \(\lambda=.06,.16\), respectively, by Bed 14's certificates.
Here \(C=25\) works even on all 22 window cells. The sum of squared
variation bounds is at most \(22\cdot12\), and
\(\|yf\|_1\le\sqrt{(12^3-1)/3}\) on the ordinary unit ball.
The formulas of Bed 14 §4 give \(K_F<120\) by substitution.
For \(m=\min(k,k')\), \(\delta,\Delta,\sqrt{\epsilon_2'},
2C^2 h' < 10^{-12} m^{-2}\) throughout the record range. Indeed
\(A_0=33800,\ \beta_*<14,\ |\log\bar h|,\log b_*\le\log P\).
Bound each mesh times its log as in Bed 14 §1, use
\(100 L'E'\le (x')^{-10^{12}}\) and \(k\le32\log x+6\) on each side. In detail let
\(t=\min(\log x,\log x')\ge1\). Each \(L\sqrt{\bar h}\)
and \(\sqrt{100LE}\) on either side is at most \(\exp(-5\cdot
10^{11}t)\). The coefficient after adding all these terms in
\(\Delta\) is below \(10^7\). Since \(m\le38t\), multiplication
by \(m^2\) costs at most \(38^2\) after using the decrease of
\(t^2\exp(-5\cdot10^{11}t)\) on this range.
[The rational check](checks/layers.py) verifies the rounded
constants, using the reference intervals from Bed 14.

On the triple this gives
\[
 \|L_s\|_{G\to+}<10^{-10}m^{-2},\qquad
 \|L_c\|_{G\to+}\le 28\sqrt q+10^{-10}m^{-2}.                    \tag{10}
\]
For the ten inputs use 46 in place of 28. To see the sharper
constant, the principal piece \(J'_O Uf\) has ordinary norm
at most \(Z'\sqrt q\) and derivative norm at most
\(120\sqrt q+\sqrt{\epsilon_2'}\). If the sampling error in the
derivative is larger than zero, one must retain its effect even for
very small \(q\). In fact \(q>0\) implies \(d'>d\) and
\(q\ge1/(2d)\) by counting the multiples. Hence
\(\sqrt{\epsilon_2'}\le .01\sqrt q\) then. Apply
\(\|w\|_+^2\le\|w\|_0(\|w\|_0+\|D'w\|_0)\) and (7).
For the opposite inequality the ordinary bound following (8)
on Bed 14's specific witness \(g\), with
\(\|g\|_2^2=17/16,\ G(g,g)<.298631\), gives
\(\|L_c\|_{G\to+}\ge1.88\sqrt q-10^{-10}m^{-2}\).
The same lower bound holds on the ten inputs.
