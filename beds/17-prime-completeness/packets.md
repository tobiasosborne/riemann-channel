# Single-record response and the 13 extension

## Prescription

At each of the [records](records.md) choose a successful place
over \(P\), four ordered rows, the root coordinates, the cleared
seed **vector** \(v_0\) of
[Bed 11 (G3)](../11-doubling/geometry.md#3-rotation-and-mixed-entries)
and one twist (1 suffices). Use the same orientation throughout.
Write \(e_t=\Theta_\xi X(t)v_0\), \(t\in\mathbb F_P\), and divide
the original terminal norm by \(\|e_0\|_{\rm last}\).
By (G1)–(G4) these vectors are orthonormal. The argument there
uses the good primitive label, the integral Poincaré column,
injectivity and right translation through the chain for the
given data. It requires no equality of weights, fields or
automorphic spaces across records. The character is pulled back
from the [place quotient](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L275-L293)
at 5 since \(5\mid q_1\mid B\). Use \(\chi(2)=i\), with no
dependence on the quadratic character defining the new field.

Fix \(W=[u,v)\), \(0<u<v<\infty\), and a finite space \(F\) of
right-continuous piecewise smooth BV functions supported there,
extended by zero. Include any desired dilates
\(U_n f(y)=n^{-1/2}f(y/n)\) when they fit. Let \(C\ge1\) bound
supremum, variation, \(L^1\) and absolute first moment on the
ordinary \(L^2(dy)\) unit ball. Write \(c_W=\max(|\log u|,|\log v|)\).
Use the sampling hypotheses \(2vh<1,\ u/B\ge 1/P,\ h\le1/32,\
2C^2h\le 3\), automatic eventually by (2) of [records](records.md).
A closed compact subinterval fits inside a slightly larger such
window. All estimates are on entire ordinary unit balls.

Mark all labels \(t=\epsilon m/a\) for \(a\mid B,\ \epsilon=\pm1,\
m>0,\ (m,B)=1,\ y=m/\sqrt P\in W\). The centered representative of
\(Bt\) is \(\epsilon Bm/a\), with gcd \(B/a\) against \(B\).
Use the original encoding and angular height
\[
 Jf=\frac{P^{-1/4}}{\sqrt{2M\mu}}
       \sum_{a,m,\epsilon}\epsilon\chi(\epsilon m)f(y)e_{\epsilon m/a},
 \qquad
 A(j/B)=\log\frac{|j|}{\sqrt P\gcd(j,B^2)}
 \quad(0<|j|<P/2),\qquad A(0)=0 .
 \tag{4}
\]
The height measures distance to the nearest \(B^2\)-th root with
the order factor of [Bed 11 (3)](../11-doubling/REPORT.md#1-prescription-before-comparison).
Vary by the same \(e^{zA_Z/2}\mathcal R e^{zA_Z/2}\) with the
four-row rotation and no scalar change. Write
\[
 D=A+\mathcal F^*A\mathcal F,\quad
 \mathcal F_{st}=P^{-1/2}\exp(2\pi ist/P),\quad
 Q_R(w,z)=\langle w,Dz\rangle_0,\quad
 \|w\|_+^2=\|w\|_0^2+\langle w,|D|w\rangle_0 .
\]
This is (G5), antilinear in the first slot. Conjugating the
\(Z\)-multipliers by the rotation gives \(X\)-translations, so
the full \(P\)-span reduces the derivative by
[Bed 14 (2)](../14-dilation-metric/theorem.md#1-data-and-theorem).
Use that span for \(D,|D|\), also on residuals. Write
\(\mathcal N(w)=\max(\|w\|_0,\|Dw\|_0)\), so
\(\|w\|_+^2\le\|w\|_0(\|w\|_0+\|Dw\|_0)\le 2\mathcal N(w)^2\).

For every positive integer use the same sublattice action
\(S_n=\sqrt n\, C_n^*\) of [Bed 13 (27)](../13-index-response/origins.md#2-a-compatible-average-at-every-index).
In \(m=Bl-c,\ 0<c<B,\ (c,B)=1\), send
\((a,c,l,\epsilon)\) to the sum of
\((na,c,nl-q,\epsilon)\), \(0\le q<n\), with coefficient
\(1/\sqrt n\) on each, requiring \(na\mid B\) and window
membership. The adjoint uses the original pairing. Offsets in
a product run once through the whole product block. Magnitudes
never decrease along an arrow, so clipping is consistent.
Consequently \(S_n S_m=S_{nm}\) exactly on the marked window
and the ordinary operator norm is at most one by disjoint columns.
The action at 5 is unweighted.

## Quantitative estimates

Set \(R_\infty=A_\infty+(\log 5)\langle\, ,\,\rangle_2\), the
odd real term and conductor of [Bed 07](../07-theta-overlap/proof.md#41-the-real-place-and-the-limit),
and define
\[
 \begin{split}
 B_j(f,g)&=\int_0^\infty\overline{f(y)}g(jy)\,dy,\\
 E_{p,r}&=(\log p)(\chi(p^r)B_{p^r}+\overline{\chi(p^r)}B_{p^r}^*),\\
 \mathcal P_W&=\{(p,r):p\ne5\text{ prime},\ r\ge1,\ p^r<v/u\},\\
 G_S&=R_\infty-\sum_{\mathcal P_W,\ p\in S} E_{p,r},\qquad
 G=R_\infty-\sum_{\mathcal P_W} E_{p,r}.
 \end{split}
\]
Equality at the ratio endpoint contributes zero. These are comparison
forms. Neither their entries nor any prime weights occur in (4)
or in the maps.

For any mask \(I\) of divisors use the original normalization
in \(J_I\). Define
\[
 \begin{split}
 Z&=\sqrt{1+2C^2h},\quad \epsilon_1=C^2 E,\quad
 \epsilon_2=100L\epsilon_1,\quad K=2c_W+4C+\beta(S),\\
 H&=\|R_\infty|_F\|+\sum_{p\in S,\ p\ne5}\frac{\log p}{p}
              +2\sum_{\mathcal P_W}p^{-r/2}\log p,\\
 a_R&=\frac{1}{k+1}\left(\sum_{p\in S,\ p\ne5}
       \frac{\log p}{p-1}
       +2\sum_{\mathcal P_W}p^{-r/2}\log p\,(r+1/(p-1))\right).
 \end{split}
\]
For \(I,T\) of omitted fractions \(r_I,r_T\) the bounds are
\[
 \begin{split}
 |Q_R(J_I f,J_T g)-G_S(f,g)|
     &\le a_R+\epsilon_1+(r_I+r_T)H,\\
 \|J_I f\|_0^2&=(1-r_I)\|Jf\|_0^2,\qquad
 |\|Jf\|_0^2-\|f\|_2^2|\le 2C^2 h,\\
 \|D J_I f\|_0&\le K\sqrt{1-r_I}+\sqrt{\epsilon_2}.
 \end{split}                                                     \tag{5}
\]
In particular \(K,H=O_F(b(S)),\ a_R=O_W(b(S)/k)\) with (3)
of [records](records.md). For the unmasked pairing a more precise
formula, with error \(\le\epsilon_1\), is
\[
 R_\infty+
 \left(\sum_{p\in S,\ p\ne5}\frac{(1-p^{-\ell_p})\log p}
                                  {(p-1)\ell_p}\right)\langle\, ,\,\rangle_2
  -\sum_{\mathcal P_W,\ p\in S}\tau_{p,r} E_{p,r},\quad
 \tau_{p,r}=1-\frac{r+(1-p^{r-\ell_p})/(p-1)}{\ell_p}
 \quad(r<\ell_p)
 \tag{6}
\]
with \(\tau=0\) for \(r\ge\ell_p\).

Here are the dependencies in applying
[Bed 14 §§2–4](../14-dilation-metric/theorem.md#2-restricting-the-divisor-sum-in-the-proof).
The real function on each coset modulo \(B^2\) comes from at most
one divisor by valuations. Its bounds after division by \(C\)
are those of that proof since \(M\mu\ge1\).
The additive phase splits exactly by \(B^2\mid P-1\).
The first- and second-moment sampling costs \(\epsilon_1,\epsilon_2\)
therefore have no extra factor counting primes. In the integral,
valuation shells and the real transform give the real term,
\(\log 5\) from disjoint transformed shells at the conductor,
and only single-coordinate changes elsewhere. On the \(p\)-axis
at exponent \(j\), the finite-order diagonal correction is
\(p^{j-\ell_p}\log p\). An upward edge of length \(r\) carries
the multiplier \(1-p^{j+r-\ell_p}\) on its directed summand
of \(-E_{p,r}\). Summing those geometric series gives (6).
Removing either endpoint loses at most its fraction times \(H\)
since a shift is injective and \(\|B_j\|\le j^{-1/2}\).
Bounding \(1-\tau\) by \((r+1/(p-1))/(k+1)\), also when
\(r\ge\ell_p\), proves the first line of (5).
Rectangular summation in each unit class gives the second line.
For the third line the displacement split of Bed 14 (9) costs
\(4C\) for the real transform and the sum of local shell bounds
in (3) for the finite coordinates, all times the square root
of retained fraction. At 5 the coefficient 1 there is bounded
by \(2/(\sqrt5-1)\). Position costs at most \(c_W Z\) times
that square root. This verifies (5) with varying parameters.

Let \(I_n=\{a:n\mid a\}\),
\(\rho_n=1-\prod_{p\mid n}(1-v_p(n)/\ell_p)_+\).
At a retained child the parent block is \(\lceil l/n\rceil\)
and the residue is unchanged. Its scaled real argument differs
from \(y/n\) by less than \(h\). For each residue and offset the
intervals of discrepancy are disjoint as the parent block varies.
Thus [Bed 14 (8)](../14-dilation-metric/theorem.md#3-action-on-every-label-and-proof-of-45)
gives \(S_nJf=J_{I_n}U_n f+d_n f\), \(\|d_n f\|_0\le C\sqrt h\),
including a missing parent by zero extension. Use (5) on the
complement and \(\|D\|\le\log P\) only on the mesh error. This gives
\[
 \begin{split}
 \|S_nJf-JU_n f\|_+
 &\le \sqrt{Z(Z+K)\rho_n+Z\sqrt{\rho_n\epsilon_2}}+CL\sqrt h,\\
 \big|\|S_nJf-JU_n f\|_0^2-\rho_n\|f\|_2^2\big|
 &\le (2\rho_n+1)C^2 h .
 \end{split}                                                     \tag{7}
\]
For fixed supported \(n\), \(\rho_n\le\Omega(n)/(k+1)\) with
\(\Omega(n)=\sum_p v_p(n)\). Thus the first bound is
\(O_{F,n}(\sqrt{b(S)/k})\). Signed isometry, mixed and residual
errors are \(O_{F,n}(b(S)/k)\) by the same masks and (5), using
invariance of \(G_S\) under simultaneous dilation. More explicitly
use the omitted fractions in (5) and charge each mesh replacement
by expanding the pairing with \(\|D\|\le\log P\), at most
\((\log P)C\sqrt h(2Z+C\sqrt h)\) for a pair. This needs neither
positivity nor a bound on \(S_n\) in the positive norm.

## First new prime and compositeness tests

Take an ordinary unit \(f\) on a narrow \(I\), with \(13I\) in
the window and only 13 joining these intervals by integer dilation.
For the pair \((f,U_{13}f)\) one has \(B_{13}=1/\sqrt{13}\),
zero reversed overlap and zero ordinary mixed entry. Since
\(\chi(13)=-i\), the difference of the limiting mixed entries
at \(A,R\) in the [diamond](records.md#an-explicit-diamond) is
\[
                 +i\,\log(13)/\sqrt{13}.
\]
At finite records the difference of the two measurements is that
quantity times \(\tau_{13,1}(A)\) up to
\(\epsilon_{1,R}+\epsilon_{1,A}\). This statement subtracts the
same possibly nonzero real-place entry on both sides. At \(A\)
the loss fraction is \(1/(k_A+1)\), so (7) is
\(O_F(k_A^{-1/2})\) in the **full** positive norm.
At \(R\), \(S_{13}=0\) while the intended packet has ordinary
length tending to one. The response on any old space for which
the newly admitted sum vanishes, in particular on **all**
windows \(v/u\le13\), changes by at most the two unmasked
errors in (5). Extra auxiliary primes beyond a fixed ratio
affect the finite diagonal and sampling, and never yield a shift
inside that window.

A useful test without GRH takes all six scales
\[
              1,\ 13,\ 17,\ 169,\ 221,\ 289
\]
on \(I=[1,301/300)\), with \(f\) any ordinary unit there,
e.g. \(\sqrt{301}\,\mathbf1_I/y\).
For \(s>r\) in the list, \(nr I\) meets \(s I\) only if
\(nr=s\), since distinct positive integers with the smaller
at most 289 are separated by more than its \(1/300\).
The prime part of the limiting first row at \(H\), starting
after the diagonal, is
\[
 i\,\log(13)/\sqrt{13},\quad -i\,\log(17)/\sqrt{17},\quad
 \log(13)/13,\quad 0,\quad \log(17)/17 .
\]
At \(A\) only the 13 powers occur, at \(C\) only the 17 powers.
The same rule applies to every directed pair by ratio. The
composite \(221\) has zero direct prime entry although
\(S_{13}S_{17}=S_{17}S_{13}=S_{221}\) at \(H\) and converges
on fitting inputs by (7). No assertion that \(H\) contains every
prime below 290 is needed for this family.

In fact on the union of the six intervals, for **every** \(S\)
the form \(G_S\) and the integral (6) dominate \(.9 I\)
in ordinary coordinates, as does \(G\). To see this, on one
interval of length \(w=r/300\) the same-sign term in
[Bed 11 (8)](../11-doubling/REPORT.md#real-place), cut at \(a<w\),
costs at most \(\log(w/a)\) times squared norm by the row sum
bound. The opposite-sign term costs at most \(w/(4r)\).
Combining the subtraction \(-\log a\), position and conductor
gives a diagonal lower bound
\(\log(1500)-\gamma_{\rm E}-\log(2\pi)-1/1200>4-1/1200\).
For \(s>r\) the combined real kernels have absolute value at
most \(1/[2(s-301r/300)]\), hence cross norm at most
\(\sqrt{rs}/[600(s-301r/300)]<.01\) since \(s/r\ge17/13\).
The prime blocks have norm at most \((\log p)/p^{d/2}\) for
ratio \(p^d\), by dilation and \(0\le\tau\le1\). Each row has
at most three such neighbors except the first with two primes
and two squares. Its sum is also below 3 since \(\log 17<3\)
and both primes exceed 9. Now sum the cross bounds by
\(2ab\le a^2+b^2\), retaining the nonnegative diagonal correction.
This proves the claim. In particular reference-unit bounds here
cost at most \(1/\sqrt{.9}\) on vectors.

## Completeness on fixed windows

A cofinal tail contains all primes below \(v/u\), so there
\(G_S=G\) on the whole window. The unmasked error is
\(O_{F,W}((1+\log k)/k)\) on that tail by (2)–(5). Every fixed
integer is eventually supported with arbitrarily many layers
at each of its prime divisors. For fitting \(n\) the error in
(7) tends to zero, uniformly through changes of all auxiliary
parameters. This proves directed convergence of the single-record
quantities. Independence of auxiliary choices on a smaller list
of packets requires just vanishing of the omitted sum on that list.

Whenever \(G\ge\lambda I>0\) on the input, divide vector estimates
by \(\sqrt\lambda\), form estimates by \(\lambda\).
The relative Gram error on a complete window is at most
\((a_R+\epsilon_1)/\lambda\), giving eventual positivity there.
For arbitrary independent finite families we assume Dirichlet GRH
for this character **only for that sign**, using
[Bed 14 signs §1](../14-dilation-metric/signs.md#1-strict-positivity-of-the-target-on-fixed-spans).
The signed convergence and every ordinary-input vector estimate
are independent of this assumption. None of these assertions
makes \(D\) positive on joint spans of packets and their errors.
