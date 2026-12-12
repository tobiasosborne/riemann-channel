# A correspondence between two marked orbits

## Records and markings

Assume the record and chain inputs of [Bed 11](../11-doubling/geometry.md)
at its pinned revision, including the paper argument (G1)–(G5).
Use the notation of [Bed 14 §1](../14-dilation-metric/theorem.md#1-data-and-theorem)
on each side independently. In particular
\[
 S=\{2,3,5,7,11,9239\},\quad B=(18480\cdot9239)^k,\quad
 \ell_p=1+v_p(B),\quad M=\prod_{p\in S}\ell_p,\quad
 \mu=\varphi(B)/B,\quad h=B/\sqrt P .
\]
Primes on symbols denote the second record. Use either admissible
level prime in each, with \(P\ne P'\). Keep the same real orientation,
residue representatives, character \(\chi(2)=i\bmod 5\), angular rule
and scalar of Bed 11. No relationship between the ambient fields, ranks
or weights is required.

At each record choose a successful place, four ordered rows, the root
coordinates and central character of (G2)–(G3), an integral seed \(v\)
as there, and one twist \(\xi\) (one may always take 1). The seed uses
the cleared nonzero Poincaré column from Bed 11 §1 and the **sum**
in (G3). We assume exactly the existence and simultaneous integrality
proved there. Mark the actual lifted vectors
\[
 e_t=\Theta_\xi X(t)v,\qquad t\in\mathbb F_P .
\]
In the original last pairing divided by \(\|e_0\|^2\) these are
orthonormal by distinct \(Z\)-characters and (G1). In particular
a prescription on these lines is well defined even if the group orbit
has multiplicities. The marking includes the vector on the line, hence
its phase. The measured operator on their full span is
\(D=A+\mathcal F^* A\mathcal F\), with the exact angular height and
positive-exponential transform of Bed 14 (2). The full span reduces
the derivative since conjugating the \(Z\)-multipliers by the rotation
uses only \(X\)-translations. This also identifies its absolute value
on that span, even if the rotation by itself leaves it.

Choose a common window \(W=[u,v_*)\) with \(0<u<v_*\) and
\(2v_*h,2v_*h'<1\). Use *all* signed unit numerators in it. Thus
a source label is \((a,m,\epsilon)\), with \(a\mid B,\ m>0,\ (m,B)=1,\
m/\sqrt P\in W,\ \epsilon=\pm1\), standing for
\(t=\epsilon m/a\) in the field. The centered representative of
\(Bt\) is \(\epsilon Bm/a\), with gcd \(B/a\) against \(B\).
Hence the labels are independent and recognizable by the level
symmetry. Write \(V_0\) for this marked span. All maps below are fixed
before choosing any packets. They can be extended by zero to the other
translates. Neither the derivative nor the norm has this window cut.

## Incidence

Let \(b=\gcd(B,B')=\min(B,B')\). For **each target label**
\((a',m',\epsilon)\) take the following parent.
\[
 \begin{split}
 i_p&=v_p(a')\bmod\ell_p\quad(0\le i_p<\ell_p),\qquad a=\prod p^{i_p},\\
 D_a&=ab,\qquad c=(-m')\bmod D_a\quad(0<c<D_a),\\
 y&=m'/\sqrt{P'},\qquad j=\lceil y\sqrt P/D_a\rceil,\qquad m=D_a j-c .
 \end{split}                                                     \tag{1}
\]
Keep the sign. If \(m/\sqrt P\notin W\), leave that row zero.
The choice of the right endpoint makes a complete block
\(((j-1)D_a,jD_a]\) select its unit representatives once each.
The same primes occur on both sides, so \(m>0\) is a unit and
\(m\equiv m'\pmod5\). In particular this rule does not even need
the values of the character. The ceiling can be decided by comparing
squares of integers.

Let \(N\) have a 1 on each surviving arrow from parent to child and
zeros elsewhere. Use
\[
 T=\sigma N,\qquad \sigma=(P/P')^{1/4}\sqrt{M/M'}.                  \tag{2}
\]
This is the square root of the ratio of target to source sampling
masses per label. Each source translate is sent to the indicated
sum of target translates, possibly empty. Arbitrary coefficients on
distinct residues, signs, blocks and divisor layers remain independent
input data. For example a single sign and a single residue feed only
that sign and that residue modulo \(D_a\). Even the two signs are never
averaged. There is no inversion of a packet map.

### Before reduction

Use the [rational translation parameters of Bed 13](../13-index-response/restriction.md#1-which-sublattice).
The lattice \(A_a=a^{-1}\mathbb Z\) carries numerator steps and
\(L_{a,d}=(d/a)\mathbb Z\) carries blocks of length \(d\). Replacing
\(B\)-blocks by \(b\)-blocks means taking all the classes in
\(L_{a,b}/L_{a,B}\), and likewise on the other side. Group \(a\)
successive such blocks on **both** sides, retaining each unit
offset. This uses the common translation step \(b\) on the source
parameter itself. For \(B\mid B'\) this preserves the full source
finite residue of Bed 11 (S4), since
\((B/a)m\bmod B^2\) determines \(m\bmod aB\).
Retaining this information is useful for [operator stability](stability.md).
The two endpoints are in the signed cosets with origins \(-\epsilon c/a\)
and \(-\epsilon c/a'\). In each recentered block lattice use the
real coordinate given by scaling numerator units by \(1/\sqrt P\)
or \(1/\sqrt{P'}\), respectively, including the offset. Formula (1)
takes the cell containing the target point and follows the same unit
offset inside it. The square-root scales come from the two self-dual
level pairings. This is a sampling correspondence. The real ratio
need not take one lattice into another.

The divisor rule repeats the source chains of intermediate lattices
from their bottom, with a final incomplete copy allowed. More explicitly
\(a'=a\prod_p p^{q_p\ell_p}\) for \(q_p=\lfloor v_p(a')/\ell_p\rfloor\).
In each copy the change of generators uses that one dilation.
Thus \(A_a\subset A_{a'}\) and \(L_{a,D_a}\subset L_{a',D_a}\).
At any rational prime \(r\) the local indices are
\[
 \begin{array}{c|c}
 \text{inclusion}&\text{index}\\ \hline
 L_{a,d}\subset A_a & r^{v_r(d)}\\
 L_{a,B}\subset L_{a,b},\quad L_{a',B'}\subset L_{a',b}
       & r^{v_r(B/b)},\quad r^{v_r(B'/b)}\\
 L_{a,D_a}\subset L_{a,b},\quad L_{a',D_a}\subset L_{a',b}
       & r^{v_r(a)}\quad\text{each}\\
 A_a\subset A_{a'},\quad L_{a,D_a}\subset L_{a',D_a}
       & r^{v_r(a'/a)}\quad\text{each}.
 \end{array}
\]
For doubling add index 2 on its own block lattice. These indices
refer to rational parameters before reduction. In particular a
\(D_a\)-block step on the target can be fractional. The original
\(B'\)-block step is integral. Denominators in labels are units at
the relevant level, and the half in the root matrix is as in Bed 13.
There is no subgroup of either prime order root group realizing
these indices, or homomorphism of the two root groups implementing
the sampling.

### On the lifts

There is one extra bridge between records. Use the pointed line map
\(\eta:\mathbb C e_0\to\mathbb C e'_0,\ e_0\mapsto e'_0\).
For each arrow \(t\to t'\), use the operator
\[
 X'(t')\,\eta\, X(-t)E_t,\qquad
 E_t=P^{-1}\sum_s\exp(-2\pi i st/P)Z(s).                           \tag{3}
\]
On the source translate span \(X(-t)E_t\) lands on that very
seed line. Bed 11 (G1) gives the corresponding right translations
through each chain. Summing (3) and multiplying by (2)'s scalar
proves the formula for actual lifted vectors. One can equally apply
the incidence to the integral domain translates and lift at the
target, by injectivity. On a larger multiplicity space \(X(-t)E_t\)
need not land on the marked line.

This uses a pointed identification of **one** line, the ordered root
parameters and a choice of how to continue divisor chains. It gives
no preferred morphism between unmarked automorphic spaces. In
particular independent rescaling of the two seeds changes the map on
the old vectors. Between two choices at a given level, sending each
marked translate to its counterpart is an isometry after seed
normalization, intertwines the derivative by (G5) and Bed 14 (2),
and conjugates all these formulas. Thus the results are uniform in
successful seeds, rows, auxiliary places and twists. Equivariance
under independently forgetting the phases would be impossible for
a nonzero linear map.

## Sizes without packets

Different source columns of \(N\) have disjoint supports. For the
unvaried operator norm,
\[
 \|T\|_0^2=\sigma^2\max_t\#\{\text{children of }t\}\le
 \Gamma=\sigma^2\lceil\sqrt{P'/P}\rceil
       \prod_{p\in S}\lceil\ell'_p/\ell_p\rceil .                 \tag{4}
\]
Indeed each real block contains at most this many target points
per fixed residue and sign, and the factors count exponent copies.
For \(P'\ge P,\ k'\ge k\) this is at most
\((1+\sqrt{P/P'})\prod_p(1+\ell_p/\ell'_p)\le128\).
Always \(\|T\|_{+\to+}\le\sqrt{(1+\log P')\Gamma}\).
On increasing pairs [a stronger estimate](stability.md) is uniform
for the whole marked input space, with the input norm using the
full derivative.
Conversely, as soon as one arrow survives, testing a parent gives
\(\|T\|_{+\to+}\ge\sigma/\sqrt{1+\log P}\). An arrow exists
eventually on any fixed nonempty window since both meshes shrink.
For fixed target and arbitrarily large source the latter bound
diverges. It also diverges on reversed pairs with both records
growing if the larger is chosen sufficiently far out each time.
This instability is for this choice of decimation. Dimension loss
alone forces a kernel in sufficiently large reverse size ratios.

## Nonempty range

By [Bed 11 §§1,4](../11-doubling/REPORT.md#1-prescription-before-comparison)
assume upstream \(\mathtt{eventually\_exists\_data}\) at every
sufficiently large integer \(x\), with \(k\ge 11\log_2 x+6\)
and \(P\ge x^{10^{13}}\). Once one record is fixed we may choose
the next integer so large that these **lower** bounds exceed any
prescribed finite functions of the old record, even both old level
primes. For example take \(k'\ge k^2,\ P'\ge P^2\). This gives
distinct records with changing \(k,B,P\), even with bounded products
of the ordinary bounds in (4), since the excesses are summable.
No upper bound on the next prime, density of possible exponents
or special congruence between records is assumed.
