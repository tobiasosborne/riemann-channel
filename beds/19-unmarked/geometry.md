# Which objects survive forgetting the frame?

## Input and meaning of naturality

Use [Bed 11 (G1)–(G4)](../11-doubling/geometry.md) at the pin
given there and the cofinal records of [Bed 17](../17-prime-completeness/records.md).
In particular the nonzero good space \(V\) has a finite level group
image \(K=\rho(G)\) preserving every pulled-back terminal metric
\(h_\xi\) and the simultaneous intersection \(I\). Take the **image**
so that a group element is an actual operator on \(V\). Keep the
integer data \(B,P\) and the complex embedding. Either level prime
works, and the smaller works if the pair is unordered. Specifying
a character sector is a separate operation.

An isomorphism of these data transports \(V,I,K\) and the family
of terminal forms, allowing conjugation of the level group. In
particular each \(k\in K\) gives an automorphism. This is the
meaning of unmarked here. Fixing every matrix of a named presentation
pointwise would prohibit some of these automorphisms. Forgetting
the level group itself would give a different problem.

## A sharp obstruction on the original columns

Suppose \(q\) is any natural sesquilinear form on \(V\), including
the derivative of a natural metric. It is invariant under \(K\).
Temporarily choose any successful frame of Bed 11. For \(v,v'\)
in its joint space \(C(c)=\zeta^c,\ Z(s)=1\), put \(v_t=X(t)v\),
\(v'_u=X(u)v'\). Then
\[
 q(v_t,v'_u)=\zeta^{s(u-t)}q(v_t,v'_u)
           ={\bf1}_{t=u}\,q(v,v') .                            \tag{1}
\]
Indeed average the first equality over \(s\) and use \(X(-t)\)
on equal indices. All \(P\) translates are present and \(P\) is
odd. Thus on every one-seed slice the form is a scalar times the
ordinary pairing. It has **zero doubling entry** on the disjoint
packets of Bed 11 for every applicable record. This holds even
for an indefinite derivative or a singular metric. A positive
normalized overlap misses the limiting magnitude by
\(0.7516560474\ldots\). A natural endomorphism that commutes with
the group cannot move a \(Z\)-eigenvalue either. Within the
central block it acts only on the multiplicity factor.

There is a quantitative version requiring no hypothesis of exact
invariance. Compress any Hermitian derivative, with operator \(D'\)
in terminal units, to the two ordinary-normalized packets
\(u_1,u_2\). The average over \(Z(s)\) kills the off-diagonal.
Hence
\[
 \max_s\left|\langle Z(s)u_1,D' Z(s)u_2\rangle
                  -\langle u_1,D'u_2\rangle\right|
       \ \ge\ |\langle u_1,D'u_2\rangle| .                     \tag{2}
\]
To reach the Bed 11 mixed derivative in these units the right
side tends to \(0.5641468618\ldots\), independent of a scalar
shift. Approximate invariance with a uniformly vanishing defect
also fails. The obstruction concerns the **same packet encoding
inside \(V\)**. It does not classify other automorphic sectors.

## The full multiplicity space supplies matrix units

Use all tuples \(\tau=(X,Z,C,W)\) of elements and one-parameter
subgroups in \(K\) obeying the relations of
[Bed 11 (G2)](../11-doubling/geometry.md#3-rotation-and-mixed-entries)
for \(X,Z,C,W\), with \(C\) commuting with the others and \(W^4=1\).
Here \(X,Z,C\) are homomorphisms of \((\mathbb F_P,+)\).
Keep exactly those with
\[
 p_\tau=P^{-2}\sum_{c,s\in\mathbb F_P}\zeta^{-c}C(c)Z(s)\ne0,
 \qquad \zeta=e^{2\pi i/P}.
\]
This finite set \(\mathcal T\) is nonempty by (G3) and permuted
by every isomorphism of the input. It requires no selected place,
basis, ordered plane, Poincaré form, phase or vector. It can also
be restricted to all successful conjugate four-row constructions
when that extra structure is retained. The formulas give the same
values on each component.

Write \(M_\tau=p_\tau V,\ r_\tau=\dim M_\tau\).
Take the following **operators on the good forms** in each frame,
with adjoints for any \(h_\xi\):
\[
 e^\tau_{tu}=X(t)p_\tau X(-u),\qquad
 (e^\tau_{tu})^*=e^\tau_{ut},\qquad
 e^\tau_{tu} e^\tau_{vw}={\bf1}_{u=v}e^\tau_{tw}.              \tag{3}
\]
Indeed \(p_\tau\) is the joint orthogonal projection,
and \(p_\tau X(a)p_\tau=0\) for \(a\ne0\) by the \(Z\)-characters.
The sum of the diagonal projections equals the full central
projection \(\pi_\tau\) for \(C(c)=\zeta^c\). Each \(Z\)-eigenspace
there is carried back to \(M_\tau\) by the inverse \(X\)-shift.
Thus \(e_t\otimes v\mapsto X(t)v\) gives an isometric identification
\(\mathbb C^P\otimes M_\tau\simeq\pi_\tau V\), for each terminal
form. The adjoints used in (3) and the algebra do not depend on
which form was used. At finite places \(P^2e^\tau_{tu}\) preserves
the simultaneous integral intersection by (G1), over the same
cyclotomic extension as (G3).

Take the families \(e_{tu}=(e^\tau_{tu})_\tau\) with pointwise
product in \(\prod_\tau\operatorname{End}(V)\). Their span
\(\mathcal B\) is a copy of the full matrix algebra with unit
\(\pi=(\pi_\tau)_\tau\). Use the left ideal
\[
 \mathcal L=\mathcal B e_{00},\qquad
 L(u)=\sum_t u_t e_{t0},\qquad
 L(u)^* L(v)=\langle u,v\rangle_0 e_{00}.                     \tag{4}
\]
This is a space of maps **out of the whole joint space**. A
change of frame acts simultaneously on the index and the operator
by conjugation. Each displayed family is invariant under that
action. Left multiplication by the \(e_{tu}\) realizes every
array operation, before any packet has been chosen. The ideal
contains no free multiplicity vector. Its unvaried metric can be
read as the coefficient in (4), or as the trace of either component
of that product divided by \(r_\tau\).

One can work on the terminal images throughout by sending \(T\)
to \(\Theta_\xi T\Theta_\xi^{-1}\) on the image, using injectivity.
Equivalently sum all polarized output pairings on an orthonormal
basis of \(M_\tau\) and divide by \(r_\tau\). This normalized
trace needs no choice of basis. Independent phases of two records
already cancel in (4). In particular a matrix of incidences \(N\)
between two label sets acts by \(L(u)\mapsto L'(Nu)\) on these
ideals, without identifying \(M_\tau\) and \(M'_{\tau'}\).
On integer combinations of the families \(P^2e_{t0}\) the raw
integer incidence uses the corresponding primed families. If the
unscaled \(e_{t0}\) are used on both sides, the above factors are
clearing bounds for their actual actions on \(I\) separately.
The external mass and square-root factors still have the costs
of [Bed 17](../17-prime-completeness/arrows.md) and
[Bed 18](../18-rational-clock/ratios.md). No linear arrow between
the two original unpointed spaces \(V,V'\) is being inferred.

## Vary the output before taking a trace

For now let \(A:\mathbb F_P\to\mathbb R\) be arbitrary.
In frame \(\tau\) use the \(Z\)-spectral multiplier \(A_Z\) of
(G5) and
\[
 T_\tau(z)=\exp(zA_Z/2)W\exp(zA_Z/2),\qquad
 D_\tau=A_Z+W^*A_ZW .
\]
Measure \(L(u),L(v)\) by the normalized trace of
\(L(u)_\tau^* T_\tau(z)^*T_\tau(z)L(v)_\tau\). The same operation
is used on every frame. In fact **each** trace gives the same
function of \(z\). On the central block \(A_Z=A\otimes I\).
Since \(W^*Z(s)W=X(s)\), the second multiplier is
\((F^*AF)\otimes I\), where \(F_{st}=\zeta^{st}/\sqrt P\).
This follows first for the characters \(t\mapsto\zeta^{st}\),
then by their linear span. The two formulas imply
\[
 \begin{split}
 T_\tau(z)^*T_\tau(z)|_{\pi_\tau V}
   &=\big(e^{zA/2}F^* e^{zA}F e^{zA/2}\big)\otimes I,\\
 L(u)^*D L(v)&=\langle u,(A+F^*AF)v\rangle_0\, e_{00},\\
 L(u)^*|D| L(v)&=\langle u,|A+F^*AF|v\rangle_0\, e_{00}.
                                                               \tag{5}
 \end{split}
\]
Here \(D=(D_\tau)_\tau\). The last identity uses reduction of
the **entire** central block, before any compression to windows
or to the ideal's packet subspace. This also proves equality of
the full positive error measurements. There is no need to assume
that \(W\) fixes any preferred vector of \(M_\tau\).

Averaging the rotated metrics on \(V\) first would give an
invariant form and invoke (1). Equation (5) instead keeps the
state and the apparatus in the same frame until their pairing
has been taken. The difference is experimentally visible in (2).
It lets one realize the matrices and errors of Bed 18 with
isomorphism-invariant observables of the input. The angular
function and packet law still need a selection principle.

## A tensor realization with no independent frame coordinate

For completeness the indexed calculation embeds equivariantly
in finite tensor operations on the original representation. This
is an existence bound, potentially very expensive. Give
\(\operatorname{End}(V)\) the Hilbert–Schmidt structure of a
terminal form. For \(\tau\) let
\[
 b_\tau=(1,X(1),Z(1),C(1),W)\in
 \mathbb C\oplus\operatorname{End}(V)^{\oplus4}=\mathcal E .
\]
The components here denote the operators in that frame. Distinct
tuples give distinct points with first coordinate 1, since the
additive groups are cyclic. Put \(d=|\mathcal T|-1\). The
vectors \(b_\tau^{\otimes d}\) are independent. For fixed \(\tau\)
and each other \(\sigma\) there is a linear form vanishing on
\(b_\sigma\) with value one at \(b_\tau\). The tensor product of
these forms separates the indicated vector. The empty product
works for one tuple. The synthesis map \(S\) of these tensors has
an isometric polar factor \(S(S^*S)^{-1/2}\). Write \(q_\tau\)
for its columns. These are equivariant under permutation of
the frames and conjugation on the representation. All entries
of \(S^*S\) use only traces of products of level operators and
the dimension, even if the terminal form changes.

Realize (4) by
\[
 u\ \longmapsto\
 |\mathcal T|^{-1/2}\sum_\tau q_\tau\otimes
              r_\tau^{-1/2}L(u)_\tau
 \quad\text{in}\quad
 \mathcal E^{\otimes d}\otimes\operatorname{End}(V).
\]
Act on the second factor by left multiplication by \(T_\tau(z)\)
conditional on the orthogonal projection onto \(q_\tau\), and
by identity off their span in the first factor. The resulting
operation commutes with the simultaneous group action. By
orthogonality it realizes exactly the trace in (5) on invariant
tensors, including the unvaried metric. Only the frame tensors
were orthogonalized, before specifying any angular function,
test packet or character. The construction uses no desired
overlaps. It is a complex tensor realization, with no assertion
of a small integral lattice cost for this last orthogonalization.
