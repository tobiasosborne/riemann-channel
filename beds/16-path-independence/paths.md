# Records, paths and subdivision

## Which records can occur?

Use the geometric and existence inputs of
[Bed 11](../11-doubling/geometry.md) at revision
`72fead102f663d5c7a407964a13dc0cf9d977207`, including its paper proof of
(G1)–(G5). No Lean rebuild is assumed here. At each vertex use
[Bed 14 §1](../14-dilation-metric/theorem.md#1-data-and-theorem)
with either admissible level prime. Write
\[
 Q_0=18480\cdot9239,\quad S=\{2,3,5,7,11,9239\},\quad
 B=Q_0^k,\quad \ell_p=1+v_p(B),\quad M=\prod_{p\in S}\ell_p,
 \quad \mu=\varphi(B)/B .
\]
Thus \(\ell_2=4k+1\) and the other five sides equal \(k+1\).
Here \(k\ge28,\ B^2\mid P-1\). Put
\[
 h=B/\sqrt P,\quad \delta=B^2/\sqrt P,\quad
 L=1+\log P,\quad E=10^4B^3 hL^2,\quad u_R=P^{-1/5}.
\]

Two useful additional consequences of the pinned inputs follow.

1. The [fields of the record](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L95-L148)
   give \(k=22t+6\), with \(2^t\) in
   \([\sqrt x,2\sqrt x]\). For the weight \(b_{\rm wt}\) they give
   \((\log b_{\rm wt})^{100}\le x\) and \(P\le b_{\rm wt}^{11}\).
   In particular \(L\le1+11x^{1/100}\le e^k\).
   This last bound matters on a downward step. Together with
   \(P\ge x^{10^{13}},\ k\le38\log x,\ B\le x^{760}\) it gives
   \[
   B\le P^{10^{-6}},\quad L\le P^{.01},\quad
   \delta\le P^{-.49},\quad
   L\sqrt{\delta},\ \sqrt{100LE}\ \le u_R\le e^{-10^{10} k}.
   \tag{1}
   \]
   For the square root use \(100LE=10^6 B^4 L^3/\sqrt P\)
   and \(10^6\le P^{.01}\).
2. In fact **every sufficiently large integer \(t\)** occurs. Set
   \(x=2^{2t-1}\), so the only power in the indicated interval is
   \(2^t\). Apply
   [eventually_exists_data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906)
   at this integer with any one fixed \(0<\varepsilon<1/100\).
   In that construction \(x^\varepsilon\le\log b_{\rm wt}
   \le x^\varepsilon+1\), hence
   \(10x^\varepsilon\le\log P\le11(x^\varepsilon+1)\).
   In particular we may take \(t\) as large as desired in any
   specified infinite progression **of \(t\)**. We can require
   both level primes to exceed any finite bound fixed so far.
   We make no choice of their exact values or extra congruences.

For example allow any step increasing depth strictly and increasing
prime, or impose the stronger inequalities \(k'\ge k^2,\ P'\ge
P^{16}\). Both relations are transitive and any finite set has a
common strict successor even for the stronger relation. They allow
arbitrary subsequences, diamonds and arbitrarily many steps. Only
the second relation is needed for some of the stronger operator
results below. One may also take two distinct primes in a single
record at constant depth. The external cell resolution is free,
whereas \(B\) is fixed by \(k\), and neither the depth nor the
prime is a free subdivision variable.

## Lifted arrows at every vertex

Fix \(W=[u,v)\subset(0,\infty)\) and the sampling and support
conditions of Bed 14 on every vertex. Choose independently a
successful place, ordered four rows, root coordinates with central
character as in (G2)–(G3), cleared seed **vector** and twist \(\xi\).
Use the same orientation, signs, residue convention, \(\chi(2)=i\)
modulo 5 and frozen angular height and scalar everywhere.
Write \(e_t=\Theta_\xi X(t)v_{\rm seed}\). The original last norm
divided by the seed length makes the \(P\) translates orthonormal.
The marked window consists of
\[
 e_{\epsilon m/a},\qquad a\mid B,\quad m>0,\quad (m,B)=1,\quad
 y=m/\sqrt P\in W,\quad \epsilon=\pm1 .
\]
The centered numerator of the label times \(B\) recovers this
description uniquely. Use Bed 14 (1) on packets,
\[
 J_R f=V_R f=\frac{P^{-1/4}}{\sqrt{2M\mu}}
 \sum \epsilon\chi(\epsilon m) f(y)e_{\epsilon m/a}.
\]
The positive norm and a convenient stronger bound are
\[
 \|w\|_+^2=\|w\|_0^2+\langle w,|D|w\rangle_0
 \le 2\mathcal N(w)^2,\qquad
 \mathcal N(w)=\max(\|w\|_0,\|Dw\|_0).
\]
Here \(D=A+\mathcal F^* A\mathcal F\) on **all** translates,
\(\mathcal F_{st}=P^{-1/2}\exp(2\pi i st/P)\),
\(A(d/B)=\log(|d|/(\sqrt P\gcd(d,B^2)))\) for centered nonzero
\(d\), \(A(0)=0\). Bed 14 (2) proves reduction to this full span.
The signed measurement remains \(\langle w,Dw'\rangle_0\).

On a path \(\pi=(R_0,\ldots,R_n)\) use different level primes
on each adjacent pair. At a final label run the following
recursion **backwards**, for \(j=n-1,\ldots,0\).
\[
 \begin{split}
 i_{pj}&=i_{p,j+1}\bmod\ell_{pj},\qquad a_j=\prod_p p^{i_{pj}},\\
 b_j&=\gcd(B_j,B_{j+1}),\qquad D_j^{\rm blk}=a_j b_j,\qquad
 g_j=D_j^{\rm blk}/\sqrt{P_j},\\
 m_j&=D_j^{\rm blk}\lceil y_{j+1}/g_j\rceil
               -((-m_{j+1})\bmod D_j^{\rm blk}),\qquad y_j=m_j/\sqrt{P_j}.
 \end{split}                                                     \tag{2}
\]
Start with the exponents of \(a_n\). Keep the sign and kill the row
if **any** \(y_j\notin W\). All numerators stay units with the
same residue modulo 5. We have \(a_j\mid a_{j+1}\) and
\(|y_j-y_{j+1}|<g_j\le\delta_j\). Write \(N_\pi\) for the matrix
with a single 1 at the surviving source in each live row. Then
\[
 T_\pi=T_{R_n R_{n-1}}\cdots T_{R_1 R_0}
       =(P_0/P_n)^{1/4}\sqrt{M_0/M_n}\,N_\pi .                  \tag{3}
\]
Indeed these are the literal pointed
[Bed 15 arrows](../15-record-transport/geometry.md#on-the-lifts)
\(X_{j+1}(t')\eta_{j+1,j}X_j(-t)E_{j,t}\), with \(\eta\)
sending the marked lifted seed to the next marked lifted seed.
The intermediate projections select unique parents and the
positive mass factors telescope. This proves (3) on individual
lifted translates including dead rows. In particular a route
and a shortcut are identical on the marked window **if and only
if** their partial parent functions agree, including their domains.
One cannot generally replace iterated remainders by a single one.

The outgoing and incoming marking at a vertex must agree. For
a change of marking use the counterpart map \(e_t\mapsto\tilde e_t\)
from Bed 15. It is unitary in the seed-normalized norm and intertwines
the full \(D\) and hence \(|D|\). It conjugates the adjacent maps,
so changes at intermediate vertices cancel exactly and those at
the endpoints just change coordinates. This works also for an
independent successful row choice or twist. Identifying unpointed
lines while forgetting phases would not define these compositions.
No map on the ambient simultaneous modules is implicit.

## The 2, 3 and 6 comparison

Use the normalized reciprocal cells \(b_{N,j}\) in
[Bed 10 §2](../10-lift-tests/bounds.md#2-a-finite-cell-calculation)
and its refinement matrix \(R_a(N)\) to resolution \(aN\).
On aligned ranges
\[
 R_3(2N)R_2(N)=R_2(3N)R_3(N)=R_6(N),\qquad
 J_{R,aN}R_a(N)=J_{R,N}.
\]
The first identity follows by telescoping the square roots and
nesting floors. The second follows pointwise from the half-open
cells, including at sample endpoints. These exact changes of basis
on the same functions hold at **each** vertex.

For an actual diamond take \(R\) at \(N\), \(A\) at \(2N\),
\(\mathsf B\) at \(3N\) and \(R'\) at \(6N\). Choose four records,
for instance in increasing order for the stronger relation above.
Use the three outputs
\[
 T_{R'A}T_{AR}J_{R,N},\qquad
 T_{R'\mathsf B}T_{\mathsf B R}J_{R,N},\qquad T_{R'R}J_{R,N}.
\]
The comparison function in the final basis has coefficients
\(R_6(N)c\) for source coefficients \(c\). No intermediate vector
is projected onto cells or turned back into a function. The three
differences are scored [on packets](packets.md) and can be large
[on other inputs](defects.md). Taking \(N=1\) includes all three
benchmark packets. These integers describe cell subdivision.
Literal doubling and tripling of \(k\) are impossible since
\(k=6\bmod 22\). If a simultaneous change of record size on
comparable ratios is wanted, take the four values \(t,2t,3t,6t\)
in the construction above. All primes increase between successive
choices for large \(t\) by the displayed bounds for fixed
\(\varepsilon\), and the corresponding depth ratios tend to the
indicated factors. This realization uses no hypothesis on gaps
between eligible primes.
