# Scoring the fixed first variation

We use [Bed 11, (1)–(4)](../11-doubling/REPORT.md#1-prescription-before-comparison)
and [Bed 12, entries §§1–2](../12-three-scale/entries.md#1-exact-measurement)
as of 6f57ee3. In particular we assume the upstream declarations at
72fead102f663d5c7a407964a13dc0cf9d977207 identified in
[Bed 11, geometry](../11-doubling/geometry.md), and its record and
existence hypotheses. Take any such record with \(x\ge e\), any successful
choices in (G3) and any one fixed twist. Write
\[
 k=\texttt{towerExp}+6,\quad B=(18480\cdot9239)^k,\quad
 P=\texttt{levelPrime 0},\quad M=\#\{a>0:a\mid B\},\quad \mu=\varphi(B)/B .
\]
Then \(B^2\mid P-1\), \(k\ge28,\ k\ge11\log_2 x+6\), and
by [Bed 11, §4](../11-doubling/REPORT.md#4-error-sign-and-doubling)
\[
 h=B/\sqrt P<1/32,\qquad
 E=10^4 B^4(1+\log P)^2/\sqrt P\le x^{-10^{12}} .
\]
The estimates here are uniform in those choices. There is no assumption
on the zeros.

## What is measured

Use the primitive character modulo 5 with \(\chi(2)=i\). Put
\[
 b_j(t)=s_j t^{-1}\mathbf1_{[j/6,(j+1)/6)}(t),\quad
 s_j=\sqrt{j(j+1)/6},\qquad 6\le j<42 .
\]
Suppress the injective lift \(\Theta_\xi\) in the notation and divide the
original terminal pairing by \(\|\Theta_\xi v\|^2\), with the first slot
antilinear. Then \(e_t=X(t)v\) for \(t\in\mathbb F_P\) are orthonormal by
(G2)–(G4). The column map \(J\) has columns
\[
 Y(b_j)=\frac{P^{-1/4}}{\sqrt{2M\mu}}
 \sum_{a\mid B}\sum_{\substack{0<|u|<P/2\\ \gcd(u,B)=1}}
      \chi(u)\operatorname{sgn}(u)b_j(|u|/\sqrt P)e_{u/a}.
 \tag{1}
\]
Divisors are positive. Removing the common scalar
\(P^{1/4}/(C_P\sqrt{12M\mu})\), where \(C_P=\operatorname{lcm}(1,\ldots,(P-1)/2)\),
gives algebraic integer coefficients \(\chi(u)\sqrt{j(j+1)}\,C_P/u\)
on the supports. These representatives belong to the simultaneous module
\(I\) of (G1). There is no small-height assertion.

At the label \(t=d/B\) with \(|d|<P/2\) take the unchanged angular weight
\[
 A(t)=\log\frac{|d|}{B\sqrt P}+\log\frac B{\gcd(d,B^2)}
 \quad(d\ne0),\qquad A(0)=0 .
\]
With \(A_Z\) the corresponding spectral multiplier and \(W\) the four-row
rotation, measure
\[
 \widetilde G=\left.\frac d{dz}\right|_{0}
       (U_zJ)^*(U_zJ),\qquad U_z=e^{zA_Z/2}We^{zA_Z/2}.
\]
There is no scalar shift or division by packet lengths. For coefficient
arrays \(u,u'\) from (1), (G5) gives exactly
\[
 \widetilde G_{jr}
 =\sum_t A(t)\left(\overline{u_t}u'_t+
                  \overline{(Fu)_t}(Fu')_t\right),\qquad
 (Fu)_t=P^{-1/2}\sum_y e^{2\pi i ty/P}u_y .                 \tag{2}
\]
This identity is on the terminal image, even if \(Wv\) leaves the span
of the \(e_t\). The unvaried metric on the cells is \(H=J^*J\).

## Sampling and background

Since \(|Bu/a|<7B\sqrt P<P/2\), the centered integer \(d\) at a
nonzero coefficient is \(Bu/a\). Its gcd with \(B\) determines \(a\),
then \(u\). In particular \(H\) is diagonal. For the comparison integral
use precisely [Bed 11, (5)](../11-doubling/REPORT.md#2-passing-from-the-measured-pairing-to-an-integral).
On each residue coset of the numerator \(d\bmod B^2\) at most one divisor
occurs. The real input there is zero or a phase times
\(\operatorname{sgn}(t)b_j(a|t|)/\sqrt{2M\mu}\).
It is supported in \(1/B\le |t|\le7\), has supremum at most 1 since
\(\|b_j\|_\infty\le\sqrt7\) and \(M\mu\ge4\), variation at most 4,
integral of its modulus at most \(1/3\), and first absolute moment at
most \(7/3\). Thus the support, transform derivative and logarithm
estimates in [Bed 12, entries §2](../12-three-scale/entries.md#2-uniform-comparison-for-both-triples)
apply. With \(K\) denoting [the integral (S2)](../11-doubling/sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient)
using the **actual** residue weight \(\beta^\circ\), this gives
\[
                    |\widetilde G_{jr}-K_{jr}|\le E .             \tag{3}
\]

Write \(R=A_\infty+(\log 5)I_{36}\) for the continuous background
including the conductor. There is no pole. The common unitary dilation
to resolution 1 and [Bed 12, entries (7)–(8)](../12-three-scale/entries.md#4-real-integral-including-the-overlap)
give the following formula, valid also on the diagonal. For \(a<b\),
\(A=1/a,\ D=1/b,\ L(t)=t\log t,\ L(0)=0\), put
\[
 Q(a,b)=(A-D)(\log(5/(2\pi))-\gamma_{\rm E})+L(A)-L(D)-L(A-D)
             +\tfrac12(L(2A)+L(2D)-2L(A+D)).
\]
Extend symmetrically with \(Q(a,a)=0\). Then
\[
 R_{jr}=\frac{\sqrt{j(j+1)r(r+1)}}2
 [Q(j,r+1)+Q(j+1,r)-Q(j,r)-Q(j+1,r+1)] .                 \tag{4}
\]

## A count from the finite Fourier transform

Let \(S=\{2,3,5,7,11,9239\}\), \(m_p=v_p B,\ \ell_p=m_p+1\).
In (S2) the finite coordinate \(y_p\) at \(p\) ranges over
\(p^{-m_p}\mathbb Z_p\) modulo \(p^{m_p}\mathbb Z_p\).
Its contribution to \(\beta^\circ\) is exactly
\(-(\log p)\min(v_p(y_p),m_p)\), including on the zero coset.
For divisor \(a\) the normalized tensor factors are
\(\sqrt a\,b_j^-(at)\) at infinity, with the odd extension divided
by \(\sqrt2\), and
\[
 e_{p,i}(y)=p^{-i/2}(1-1/p)^{-1/2}
       \mathbf1_{\mathbb Z_p^\times}(p^i y)\chi_p(p^i y),
 \qquad i=v_p a ,
\]
with \(\chi_5=\chi\) on units and the others trivial. There is a scalar
\(\chi(a/5^{v_5a})/\sqrt M\). This is the decomposition of
[Bed 12, entries §3](../12-three-scale/entries.md#3-finite-coordinates-and-the-order-correction).
The local factors are orthonormal in \(i\). Logs add, so a change of
divisor in a single log pairing can change just one coordinate.
The real logs give the real place of (4) by common dilation. At 5 the
Fourier supports have distinct valuations \(i-1\) by the unit character
sum. The two logs give \(\log5\) on the diagonal and no shift.

Here is a direct count with the cutoff retained from the start. Fix
\(p\ne5\) in \(S\), write \(m=m_p,\ d_p=1-1/p\). By integrating a
difference of two balls,
\[
 \widehat e_{p,i}(y)=p^{i/2}d_p^{-1/2}
  (\mathbf1_{v_p(y)\ge i}-p^{-1}\mathbf1_{v_p(y)\ge i-1}).
\]
For \(i<b\le m\) the position cross term vanishes. In the frequency
valuation write \(\min(v_p(y),m)=-1+\sum_{s=0}^{m}\mathbf1_{v_p(y)\ge s}\)
on the support. All terms with \(s<b\) and the constant drop out by
orthogonality. For \(s\ge b\) the ball integral of the product is
\(p^{(i+b)/2}d_p p^{-s}\). Thus the local log cross term is
\[
 -(\log p)\,p^{-(b-i)/2}
      \sum_{t=0}^{m-b} d_p p^{-t}
 =-(\log p)\,p^{-(b-i)/2}(1-p^{b-\ell_p}).                 \tag{5}
\]
On the diagonal the expected truncated frequency valuation is
\(i-1+\sum_{s=i}^m d_p p^{i-s}=i-p^{i-\ell_p}\), while the position
valuation is \(-i\). The net same-divisor contribution beyond (4) is
\[
 c_B I_{36},\qquad
 c_B=\sum_{p\in S\setminus\{5\}}
       \frac{(1-p^{-\ell_p})\log p}{(p-1)\ell_p}.
\]

For \(n=p^d,\ d=b-i>0\), the second divisor is \(an\).
The scalar quotient is \(\chi(n)\) and the real integral gives
\(\sqrt n\,(T_n)_{jr}\), cancelling \(p^{-d/2}\) in (5). Indeed
integrating \(b_j(x)b_r(nx)\) on the shrunk cell gives
\[
 (T_n)_{jr}=\mathbf1_{\lfloor r/n\rfloor=j}
                \sqrt{j(j+1)/(r(r+1))}.
\]
The opposite orientation gives the adjoint, strictly below the diagonal.
Averaging (5) over divisors gives the forward coefficient
\[
 \tau_{p,d}=\frac1{\ell_p}\sum_{i=0}^{m_p-d}(1-p^{i+d-\ell_p})
 =1-\frac{d+(1-p^{d-\ell_p})/(p-1)}{\ell_p}
 \quad(1\le d\le m_p),                                      \tag{6}
\]
and zero for larger \(d\). In particular the finite order term *reduces*
the size of the directed response. For every \(n\ge7\), \(T_n=0\).

## Strict upper triangle and maximum error

Combining the terms, with \(L_p=\log p\), gives
\[
 \begin{split}
 K&=R+c_B I_{36}-D_B-D_B^*,\\
 D_B&=i L_2\tau_{2,1}T_2-i L_3\tau_{3,1}T_3-L_2\tau_{2,2}T_4,\\
 D_{\rm out}&=\operatorname{triu}_{>0}(R-\widetilde G),\qquad
             |(D_{\rm out}-D_B)_{jr}|\le E .
 \end{split}                                                  \tag{7}
\]
The diagonal of \(R-\widetilde G\) is \(-c_B\) up to \(E\).
There is no factor of two on the upper triangle. Equations (4) and (7)
specify all 630 strict upper entries. They use the original basis even
when \(H\ne I_{36}\).

In row 6 multiply column \(r\) by \(\sqrt{r(r+1)/42}\). For each row
of this table the actual scaled result differs from the middle expression
by at most \(\sqrt{41}\,E\).

| \(n\) | columns \(r\) | scaled comparison | limit |
|---:|:---|:---|:---|
| 2 | 12–13 | \(i L_2\tau_{2,1}\) | \(i L_2\) |
| 3 | 18–20 | \(-i L_3\tau_{3,1}\) | \(-i L_3\) |
| 4 | 24–27 | \(-L_2\tau_{2,2}\) | \(-L_2\) |
| 5 | 30–34 | \(0\) | \(0\) |
| 6 | 36–41 | \(0\) | \(0\) |

These intervals are disjoint, and the indicated index is the only
possible one in each interval. For the maximum complex error \(\Delta_R\)
against the last column, over **all 20** probes,
\[
 \boxed{\displaystyle
 \left|\Delta_R-\frac{\log3}{k+1}
                   \left(\frac32-\frac12\,3^{-k}\right)\right|
              \le \sqrt{41}\,E .}                               \tag{8}
\]
Indeed \(\ell_2=4k+1,\ \ell_3=k+1\), and both losses at 2 are at
most \(3\log2/(4k+1)<\log3/(k+1)\). The maximum before sampling is
the loss at 3. Apply the reverse triangle inequality also at a maximizing
probe. In particular \(\Delta_R<0.056825\) throughout the stated range,
and \(\Delta_R\to0\) as \(x\to\infty\). The vanishing at 6 in (7) is
locality of a first variation. The index calculation gives a separate
cancellation mechanism for that same zero.
