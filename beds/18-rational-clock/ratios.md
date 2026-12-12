# A rational change of scale on lifted columns

## Fixed construction

Use the marked lifts, assumptions on the pinned geometric inputs, sign,
character \(\chi(2)=i\) modulo 5 and all the conventions of
[Bed 17 (1)–(7)](../17-prime-completeness/packets.md). In particular
\(J_R\) is the original packet encoding, \(Q_R=\langle\, ,D_R\,\rangle_0\)
is the signed variation, and the positive error norm is given by
\(1+|D_R|\) on **all** translates. Both use the terminal seed
normalization. Put \(h=B/\sqrt P,\ L=1+\log P\),
\(\ell_p=1+v_p(B)\) and
\[
 b_R=1+\sum_{p\mid B}\frac{2\log p}{\sqrt p-1}.
\]
Write \(U_t f(x)=e^{-t/2}f(e^{-t}x)\) with **log time** \(t\).
Fix a physical window \(W=[u,v)\). All inputs are compact, piecewise
smooth BV functions as in Bed 17, extended by zero. Estimates are
uniform on the ordinary unit ball of a fixed finite space \(F\).
A reference lower bound \(G\ge\lambda I>0\) on this space converts
vector bounds to reference-unit bounds by division by \(\sqrt\lambda\).

For coprime positive integers \(a,b\) with supported primes, use a
common intermediate window \([u/2,2\max(a,b)v)\). Require
\(4\max(a,b)vh<1\) and the sampling assumptions on \(W\). Let \(E_n\)
be the Bed 17 forward index action from the marked window into this
intermediate window, for \(n=a,b\). It sends each label
\((d,c,l,\epsilon)\), standing for
\(\epsilon(Bl-c)/d\), to the \(n\) labels
\((nd,c,nl-q,\epsilon)\), \(0\le q<n\), with weight \(1/\sqrt n\)
when \(nd\mid B\), and to zero otherwise. Increase the record if
necessary so \(h<v\). The fine magnitude lies between the original
one and \(n(v+h)\), so no child is clipped at this intermediate
step. Set
\[
                 V_R(a/b)=E_b^*E_a .                         \tag{1}
\]
The adjoint is in the **unvaried** terminal norm. The common space
makes the definition independent of any further padding. No
projection onto a packet basis occurs. These are contractions in
terminal norm, \(V_R(1)=I\), \(V_R(r)^*=V_R(1/r)\), and \(V_R(n)\)
equals the original \(S_n\) on \(W\).

Indeed the columns of each \(E_n\) have disjoint supports. At output
\((d,c,l,\epsilon)\) the row for (1) is zero unless \(bd\mid B\)
and \(a\mid d\). Otherwise it is
\[
 \frac1{\sqrt{ab}}\sum_{q=0}^{b-1}
 w\left(\frac{bd}{a},c,\left\lceil\frac{bl-q}{a}\right\rceil,\epsilon\right).
                                                               \tag{2}
\]
Keep all multiplicities and use zero for an absent input. This
formula uses only shifts and selection on actual lifted translates
as in [Bed 14 §5](../14-dilation-metric/theorem.md#5-geometry-cost-and-support).
In particular \(\sqrt{ab}\) clears each step on the marked integral
modules. On the full simultaneous intersection one may extend the
raw incidence directly as a sum of shifts times a single projector
per arrow, with \(P\sqrt{ab}\) clearing. This does not identify two
full twisted modules. Parameter indices before reduction cost
\(v_p(ab)\log p\) for the two elementary inclusions together.

## A word is a partial translation of the divisor box

Take a word in chronological order \(r_j=a_j/b_j\), \(1\le j\le m\),
with \(t_j=\sum_{i\le j}\log r_i,\ t_0=0\). Denote its actual product
by \(V_\pi=V_R(r_m)\cdots V_R(r_1)\). Define
\[
 s_{p,j}=\sum_{i\le j}v_p(r_i),\quad
 w_p=\max_{0\le j\le m}s_{p,j}-\min_{0\le j\le m}s_{p,j},
 \qquad \rho_\pi=1-\prod_{p:w_p>0}(1-w_p/\ell_p)_+ .             \tag{3}
\]
The partial sums include zero. A surviving initial exponent \(i_p\)
must satisfy \(0\le i_p+s_{p,j}<\ell_p\) at every step. Conversely
these conditions suffice for the divisor part of (2) by coprimality.
The surviving exponents translate injectively by \(s_{p,m}\).
The final mask \(I_\pi\) therefore omits exactly the fraction
\(\rho_\pi\), before real clipping. In particular
\[
 \rho_{(3/2)}=1-(1-1/\ell_2)(1-1/\ell_3),\qquad
 \rho_\pi\le\frac{\sum_j\Omega(a_j b_j)}{k+1}
\]
for supported indices, counting prime factors with multiplicity.
The two orders \(2^{-1},3\) and \(3,2^{-1}\) have the same box
loss as \(3/2\). The real averages can still disagree.

Let \(f_0=f,\ f_j=\mathbf1_W U_{\log r_j}f_{j-1}\).
If \(\max_j |t_j|\le T\), each \(f_j\) is \(U_{t_j}f\) restricted
to one interval, since the window tests intersect intervals.
All four BV and integral bounds of Bed 17 are \(O_{F,W,T}(1)\).
When the intermediate intended packets fit, \(f_m=U_{t_m}f\).
For a monotone sequence of times starting at zero it suffices to
clip once at the end, even when the final packet has left the window.

## A quantitative full-vector bound

For such words at one record,
\[
 \begin{split}
 V_\pi J_R f&=J_{R,I_\pi} f_m + d_\pi,\qquad
 \|d_\pi\|_0\le C_{F,W,T} m\sqrt h,\\
 \|V_\pi J_R f-J_R f_m\|_+
 &\ll_{F,W,T} \sqrt{b_R\rho_\pi}+ (1+m)P^{-1/5},\\
 \mathcal N(V_\pi J_R f-J_R f_m)
 &\ll_{F,W,T} b_R\sqrt{\rho_\pi}+ (1+m)P^{-1/5},
 \qquad \mathcal N(z)=\max(\|z\|_0,\|D_R z\|_0).
                                                               \tag{4}
 \end{split}
\]
These estimates allow the integers and length to grow. For fitting
packets the squared terminal error differs from
\(\rho_\pi\|f\|_2^2\) by \(O_{F,W,T}((1+m^2)h)\).

Here are details of the mesh bound. For fixed residue write
\(x_l=(l-c/B)h\). The average in (2) samples \(f_{j-1}\) at
\(x_{\lceil(bl-q)/a\rceil}\), within \((1+b/a)h\) of
\((b/a)x_l\). The amplitude in front of this **mean** is
\(\sqrt{b/a}\). For each \(q\), every point belongs to at most
\(3+2(1+b/a)/(b/a)\) of the corresponding closed neighborhoods,
since their centers have spacing \((b/a)h\). Bound one factor of
each squared change by total variation and the other by variation
on that neighborhood. Sum over \(l\), then use Jensen on the mean.
The squared sampling mass after signs for this residue and divisor
is \(h/(M\varphi(B))\). Summing over residues and retained divisors
gives \(O_{F,W,T}(h)\), since \(b/a\in[e^{-2T},e^{2T}]\).
This works with any incoming divisor mask. Propagate mesh errors in
ordinary norm using contraction. They are supported on the final
mask, orthogonal to its complement in that norm. Apply
\(\|D_R\|\le\log P\) only to the mesh and use
[Bed 17 (5)](../17-prime-completeness/packets.md#quantitative-estimates)
on the missing mask. The estimates there apply to any single profile
with the four uniform bounds, by rescaling or directly using the
proof for bounded \(L^2\) norm. Use \(L\sqrt h,\sqrt{100LE}\le P^{-1/5}\)
and \(\|z\|_+^2\le\|z\|_0(\|z\|_0+\|D_Rz\|_0)\). This proves (4).

For fixed fitting rational words the products therefore give the
group law, inverse and equality of alternative paths asymptotically
on packets by comparison at the same endpoint. The signed isometry
and mixed errors are \(O_{F,\pi,W}(b_R/k)\) by the two-mask estimate
of Bed 17 (5) with the mesh error charged as above. The latter
comparison with the full target uses records containing every
prime below \(v/u\). The positive error norm measures leakage.
The signed variation is the arithmetic form used to complete
the limiting space.

## Comparing different records

For clarity one can insert rational words even on the controlled
refinements of Bed 17. Require \(Q\mid Q',\ k'\ge k^2,\ P'\ge P^{16}\)
on transfers, so \(B^2\mid B'\). Here \(Q=q_0d_{\rm aux}\).
Use (8)–(9) of [Bed 17](../17-prime-completeness/arrows.md) unchanged.
Count one step per transfer or ratio. For a fixed finite list of
ratios interspersed anywhere among the transfers, with all intended
intermediate packets fitting, the positive state error against the
final intended encoding is
\[
 O_{F,W,\pi_{\rm ratios}}\left(
 \sqrt{b_{\rm end}}\left[
     \sum_{j\ {\rm visited}}P_j^{-1/5}+
     \sqrt{\frac{\sum_j\Omega(a_j b_j)}{k_{\rm start}+1}}
                         \right]\right).                       \tag{5}
\]
Count repetitions of a vertex in the sum. In particular this covers
squeezing before or after a marked refinement, with vanishing errors
for \(b_{\rm end}=o(k_{\rm start})\). It also covers paths of growing
length with a fixed list of rational operations under the same bound.

To verify (5), expand (2) as an average over offsets \(q\) and fix
one choice at each ratio. Divisor survival is independent of these
choices. Each backwards ratio translates one exponent, discarding
failures. The maximum atom argument of Bed 17 (14) bounds the
final omitted fraction by \(O(\sum\Omega(a_jb_j)/(k_{\rm start}+1))\).
Indeed the relative multiplicity factors on any old axis are at most
\(1+2/k_j\) per transfer and their product is bounded. The scalar
after stripping off sampling masses is the product of \(\sqrt{b_j/a_j}\)
for this average.

Here is why the changing numerator residues cause no extra conductor
cost. At a ratio use the real argument map
\(y\mapsto x_{\lceil(b\lceil y/h\rceil-q)/a\rceil}\) at fixed \(c\).
It is nondecreasing, agrees at actual samples and moves \(y\) from
\((b/a)y\) by \(O_T(h)\). It preserves the residue modulo \(B\).
An incoming transfer profile uses only residues modulo the **previous**
\(B_{\rm prev}^2\), which divides the current \(B\). Thus the choices
at all ratios in this record depend only on units modulo \(B\).
On transfer out of this record the new block uses modulus \(dB\)
for its parent divisor \(d\), dividing \(B^2\). Every future
transfer reduces those residues, and every future ratio preserves
them. No dependence on a later unit conductor is introduced.

Now apply the proof of [Bed 17 (16)–(18)](../17-prime-completeness/paths.md)
to this branch. Specifically replace the amplitude there by
\(\sqrt{b/a}\) on ratio steps and use the argument map just given.
The clipped profiles have uniformly bounded variation by monotonicity.
The squared integral of each increment is \(O_{F,W,T}(\delta_j)\)
by integrating variation on a neighborhood of radius \(O_T(\delta_j)\),
where \(\delta_j=B_j^2/\sqrt{P_j}\). Its conductor divides \(B_j^2\),
so \(2\log B_j\) suffices in (18). The total variation bound on
the final difference pays quadrature once. This gives ordinary and
graph errors against the retained mask of orders
\(\sum P_j^{-1/5}\) and \(b_{\rm end}\sum P_j^{-1/5}\), respectively.
Average the bounds and add the missing mask as in (4). This proves
(5) without propagating a small positive error through a possibly
unbounded product of positive operator norms. The endpoint condition
matters by [Bed 17 (28)](../17-prime-completeness/long-paths.md).
