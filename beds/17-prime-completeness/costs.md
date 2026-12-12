# Finite-place and normalization costs

Use [the exact arrows](arrows.md). Work over the integers of
a common number field for the displayed coefficients of a finite
diagram, on the free modules with basis the chosen integral
translates. Orthogonality gives injective realization in the
columns. The marking includes the vector on the seed line.
Normalize valuations by \(v_p(p)=1\) and divide log indices
by the local degree, so that one elementary divisor of
valuation \(a\ge0\) contributes \(a\log p\). We count the
domain required for an integral image, and its image in its
saturation, ignoring unused target directions.

## Exact mass on paths

For a path prefix through vertex \(j\) write \(n^{(j)}\)
for its total action index, equal to 1 without actions,
and \(I_j^0\) for the set of live **source coordinates** in
the prefix product. Take \(I_0^0\) to be all source coordinates.
By (13) the valuation of its common scalar at a place over \(p\) is
\[
 \begin{split}
 \nu_j={}&\tfrac14(\mathbf1_{p=P_0}-\mathbf1_{p=P_j})
       +\tfrac12\big[v_p(M_0\mu_0)-v_p(M_j\mu_j)
                               -v_p(n^{(j)})\big],\\
 v_p(M\mu)={}&\sum_{q\in S}\left[
            v_p(\ell_q)+v_p(q-1)-\mathbf1_{q=p}\right].
 \end{split}                                                     \tag{24}
\]
In particular a prime outside the new support can occur in the
density correction through a factor \(q-1\).

Every product incidence has disjoint columns of ones on its
live coordinates. Subtracting one selected child row from the
others in a column leaves a unit pivot. For two products with
the same ends and total action index the scalar is the same.
Every minor of their raw difference is 0 or \(\pm1\), by
expanding a row with at most one nonzero entry, or using the
constant kernel vector if every row has both a 1 and a \(-1\).
Thus the two endpoint log indices for either product or the
difference, of the actual rank \(r\), are
\[
                r(-\nu_l)_+\log p,\qquad r(\nu_l)_+\log p .
 \tag{25}
\]
If all intermediate outputs must be integral, the minimum valuation
of a source coefficient \(t\) is
\[
 b_p(t)=\max_{j:\,t\in I_j^0}(-\nu_j),\qquad
 \text{domain cost}=(\log p)\sum_t b_p(t).
 \tag{26}
\]
Include all prefixes of all routes if needed. The maximum is
nonnegative because \(j=0\) occurs. No cancellations are possible
within a row. The final image cost for one such path is
\((\log p)\sum_{t\in I_l^0}(b_p(t)+\nu_l)\).
For a common scalar take the maximum of \(b_p(t)\), rounding up
for rational integer clearing. These are the prefix rules of
[Bed 16 (24)–(25)](../16-path-independence/integrality.md#endpoint-and-intermediate-integrality)
with the **new** valuations.

At a new larger \(P_j\) on a transfer prefix, all the factors
in the second line of (24) at its two endpoints are \(<P_j\)
before taking valuations, and preceding supported actions
are prime to \(P_j\). Hence its cost per live coordinate is
exactly \((\log P_j)/4\). Later supports need not avoid this
prime. Do not remove that prefix from (26). A primitive packet
with a unit live coefficient pays the scalar denominator there
already, irrespective of how much support the vector has. For
example the reciprocal test \(\sqrt{301}\,\mathbf1_I/y\)
has such coefficients at a new level on its integral
representative below, and live samples for sufficiently deep
adjacent records by (15)'s ordinary bound. There is zero excess
over the mass and index factors in (24), and no vanishing
absolute cost per active coordinate for this exact choice.

## What was cleared separately

* At each seed use [Bed 11 geometry §1](../11-doubling/geometry.md#1-the-module-on-which-to-operate),
  with available exponent
  \(\lceil(\dim\mathtt{SourceForm})\,\mathtt{divisibilityError}(p)\rceil\)
  independently for that record. The unnormalized sum (G3)
  introduces no denominator. On marked modules \(E_t\)
  is coordinate selection, and the pointed identification
  has coefficient 1. Within one record \(P E_t\) preserves the
  full simultaneous intersection by (G1), and \(P\sqrt n\)
  suffices for the displayed extension of \(S_n\) by shifts
  and projections. On marked translates \(\sqrt n\) suffices.
  An extension of the seed bridge between full twisted lattices
  is not provided.
* In the rational parameter before reduction, write
  \(A_a=a^{-1}\mathbb Z,\ L_{a,d}=(d/a)\mathbb Z\).
  The local log index of \(L_{a,d}\) in \(A_a\) is
  \(v_p(d)\log p\). On a transfer split the target \(B'\)-blocks
  into \(B\)-blocks, cost \(v_p(B'/B)\) in exponents, then group
  \(a\) such blocks on each side, cost \(v_p(a)\) each.
  The inclusions \(A_a\subset A_{a'}\) and
  \(L_{a,aB}\subset L_{a',aB}\) cost \(v_p(a'/a)\) each.
  A within-record index step uses
  \(L_{a,B}\subset L_{na,B}\), cost \(v_p(n)\).
  Multiply by \(\log p\) and add for the operations performed.
  These are pre-reduction lattice indices. The finite root
  groups have prime order.
* On normalized reciprocal cells of resolution \(N_j\) the
  [external multiplier](../14-dilation-metric/theorem.md#5-geometry-cost-and-support)
  is
  \[
     s_j=\frac{P_j^{1/4}}{C_{P_j}\sqrt{2N_j M_j\mu_j}},\qquad
     C_P=\operatorname{lcm}(1,\ldots,(P-1)/2).
  \]
  For the six packets take \(N_j=1\) and coefficients
  \(\chi(\epsilon m)\sqrt{301r}\,C_{P_j}/(\epsilon m)\)
  on the scaled intervals of scale \(r\), algebraic integers.
  On the \(s_j\)-scaled translate modules add \(v_p(s_0/s_j)\)
  to (24), where \(v_p(C_P)=\lfloor\log_p((P-1)/2)\rfloor\).
  This cancels the \(M\mu\) terms for the exact mass. At a new
  larger prime away from the resolutions the cost becomes
  \((\log P_j)/2\) per live coordinate. There is no small-height
  claim for \(C_P\) or integrality statement about arbitrary
  complex or reference-unit superpositions.

## A unit chosen once per record

The integer in [Bed 16 (29)](../16-path-independence/integrality.md#units-chosen-once-per-record)
must be reconsidered. Here
\(A_R=P_R(M_R\mu_R)^2\ge P_R\) is **rational** and need not be
integral. Keep (4), the metric and all incidences and actions.
Choose once at each record
\[
 h_R^*=A_R^{1/4},\quad a_R^*=\lfloor A_R+1/2\rfloor,\quad
 v_R=\left(\frac{a_R^*+\sqrt{(a_R^*)^2-4}}2\right)^{1/4},\quad
 \widehat T_{R'R}=(v_R/v_{R'})N_{R'R}.
\]
The real roots are positive. Each \(v_R\) and its inverse satisfy
\(X^8-a_R^* X^4+1=0\). Since \(a_R^*\ge5\),
\(|v_R^4-A_R|\le1/2+2/a_R^*<1\). Consequently
\(|\beta_R-1|\le1/A_R\) for \(\beta_R=v_R/h_R^*\).
With identical actions on the path this gives
\[
 \widehat T_\pi=\frac{\beta_{R_0}}{\beta_{R_l}}\,T_\pi,\qquad
 \left|\frac{\beta_{R_0}}{\beta_{R_l}}-1\right|
              \le\frac{3}{\min(A_{R_0},A_{R_l})}.
 \tag{27}
\]
This follows by telescoping since the original transport scalar
is \(h_R^*/h_{R'}^*\). Each transport product scalar has degree
at most 64 and largest conjugate modulus at most \(v_{R_0}v_{R_l}\).
An action contributes its separate \(1/\sqrt{N_*}\) (at most
another factor two in degree). Neither a bounded field for the
whole diagram nor bounded conjugates are promised.

On the raw marked modules every transport prefix and every
common-end difference has zero domain and image cost. With
actions retain only \(-v_p(n^{(j)})/2\) in (24). On scaled
modules still add \(v_p(s_0/s_j)\), leaving a new-prime cost
\((\log P_j)/4\) away from the resolutions. A unit cannot
absorb a nonzero scaled valuation. For path comparisons with
common ends the difference is multiplied by exactly the same
positive factor in (27). For the state estimate in (15) use
\((1+\varepsilon)e_\pi+\varepsilon\|J_l U_{N_*} f\|_+\),
where \(\varepsilon\) is the right side of (27). By (5) the
last norm is \(O_F(\sqrt{b_l})\). Thus the growth conditions
and summable refinements in [limits](limits.md) suffice for
this alternative too. Signed forms scale by the two endpoint
ratios, tending to one on the same sequences.
