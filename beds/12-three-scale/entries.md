# From the four rows to the three directed entries

We use [Bed 11, §§1–4](../11-doubling/REPORT.md) at the prescription of commit
`0521cfb5dd0cbc66354fe72993125af0b8a8d0e2`. This calculation concerns just the
triples \((\rho,2\rho,3\rho)\) with \(\rho=1,2\). Matrix indices \(r,s\)
always run from 1 to 3. The actual packets are
\[
 f_{\rho r}(x)=\frac{\sqrt{\rho r}}{x}\mathbf1_{[\rho r,2\rho r)}(x),
 \qquad f^-(x)=2^{-1/2}\operatorname{sgn}(x) f(|x|).
\]
Pairings are antilinear in the first slot. We take \(\chi(2)=i\) modulo 5.
The conjugate character also has odd parity.

## 1. Exact measurement

**Inputs from the chain.** Use Bed 11's admissible records with \(x\ge e\),
\(q_0=18480,\ d_0=9239\),
\[
 k=\texttt{towerExp}+6,\quad B=(q_0d_0)^k,\quad
 P=\texttt{levelPrime 0},\qquad B^2\mid P-1 .
\]
We take as hypotheses the declarations pinned in
[Bed 11, geometry §§1–3](../11-doubling/geometry.md) at upstream
`72fead102f663d5c7a407964a13dc0cf9d977207`, and the record and existence
inputs in [Bed 11, §1](../11-doubling/REPORT.md#1-prescription-before-comparison).
Here is the geometric implication used in the proof.

* An integer multiple of a nonzero fixed-weight ramified Poincaré column
  belongs to the simultaneous integral module \(I\). The chosen level group
  acts there. By (G1) it acts on each lifted image through compact right
  translation preserving the terminal metric. Fix one twist \(\xi\) throughout.
* On the orbit span, a good tuple has a primitive component over \(P\).
  Vanishing of its radical sum forces a nontrivial transvection
  \(1+E_{14}\) there, by conjugation. In those four rows use exactly (G2),
  writing \(\mathcal R=\operatorname{diag}(1,J,1)\) for Bed 11's rotation
  \(W\), with \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
  For \(\zeta=e^{2\pi i/P}\), (G3) gives a nonzero \(v\in I\) with
  \(C(c)v=\zeta^c v,\ Z(s)v=v\). This uses the unnormalized joint
  character sum on a translate. No division at the level prime is required.
* Since \(Z(s)X(t)=C(st)X(t)Z(s)\), the \(X(t)v\) have distinct
  \(Z(1)\)-labels \(t\) and equal terminal lengths. Write \(E_t\) for
  the corresponding spectral projections on the full image.
  Now \(\mathcal R X(t)=Z(t)\mathcal R\), and \(\mathcal R v\) is fixed by
  \(X\), which permutes its \(Z\)-labels transitively. Hence
  \(\|E_t\mathcal R v\|_\xi^2=\|v\|_\xi^2/P\), where
  \(\|y\|_\xi=\|\Theta_\xi y\|_{\rm last}\). The rotated vector need
  not lie in the initial span.

**Columns.** Put \(M=\#\{a>0:a\mid B\}\), \(\mu=\varphi(B)/B\).
Use the same unit-character projection as Bed 11, with coefficients
\(\chi(n)\) pulled through the conductor quotient, independently of \(\xi\).
Use the level dilations \(D(a)^{-1}X(n)D(a)=X(n/a)\).
The coefficients \(u_t(f)\) of \(X(t)v\) are defined by
\[
 Y(f)=\frac{P^{-1/4}}{\sqrt{M\mu}}\sum_{a\mid B}
  \sum_{\substack{0<|n|<P/2\\(n,B)=1}}
  \chi(n) f^-(n/\sqrt P) X(n/a)v .
 \tag{1}
\]
Here \(n/a\) is in \(\mathbb F_P\). For all our packets, removing the
common factor \(P^{1/4}/(C_P\sqrt{2M\mu})\), with
\(C_P=\operatorname{lcm}(1,\ldots,(P-1)/2)\), leaves coefficients
\(\chi(n)\sqrt{\rho r}\,C_P/n\) on their supports. They are algebraic
integers, so the resulting representatives belong to \(I\). Only the
complex span is used for metric measurements. Every integer cell resolution
\(N\ge1\) gives the same function and column, including on the shared
interval of packets 2 and 3 for \(\rho=1\).

**Variation.** On each \(Z(1/B)\)-eigenvalue take the log of \(\sqrt P\)
times the order of the nearest \(B^2\)-th root times the angular distance
in cycles, with weight zero at 1. For the \(Z(1)\)-label \(t=j/B\)
with \(|j|<P/2\), the eigenvalue is
\(e^{-2\pi i j/B^2}e^{2\pi i j/(B^2P)}\). Thus this is exactly
\[
 A(t)=\log\frac{|j|}{B\sqrt P}+\log\frac{B}{\gcd(j,B^2)}
 \quad(j\ne0), \qquad A(0)=0.
\]
Transport \(A_Z=\sum_t A(t)E_t\) and \(\mathcal R\) by (G1) and form
\[
 U_z=e^{zA_Z/2}\mathcal R e^{zA_Z/2},\qquad
 H_R^{(\rho)}(z)_{rs}=
 \frac{\langle U_z\Theta_\xi Y(f_{\rho r}),U_z\Theta_\xi Y(f_{\rho s})\rangle_{\rm last}}
      {\|v\|_\xi^2},\qquad
 \widetilde G_R^{(\rho)}=(H_R^{(\rho)})'(0).
\]
There is no scalar shift of either height. For \(u=u(f_{\rho r})\),
\(u'=u(f_{\rho s})\), the projection of the rotated column onto label
\(t\) has coefficient \(\sqrt P(Fu)_t\) on \(E_t\mathcal R v\), where
\((Fu)_t=P^{-1/2}\sum_b\zeta^{tb}u_b\). Differentiating gives (G5),
\[
 \widetilde G_{rs}=\sum_{t\in\mathbb F_P} A(t)
   (\overline{u_t}u'_t+\overline{(Fu)_t}(Fu')_t).                 \tag{2}
\]
This finishes the construction. All the computations below evaluate it.

## 2. Uniform comparison for both triples

Write \(S=\{p:p\mid B\}\), \(m_p=v_p B\), \(\ell_p=m_p+1\). In the
comparison integral of [Bed 11, sampling](../11-doubling/sampling.md)
use the function
\[
 g_f(t,x)=M^{-1/2}\sum_{a\mid B} f^-(at)\prod_{p\in S}\varphi_p(a x_p),
 \quad
 \varphi_p(y)=(1-p^{-1})^{-1/2}\mathbf1_{\mathbb Z_p^\times}(y)\chi_p(y)
\]
with \(\chi_5=\chi\) on units and the other unit characters trivial.
The function is constant in the finite coordinates modulo \(B\prod\mathbb Z_p\) on
\(B^{-1}\prod\mathbb Z_p\). At most one divisor is selected by the
valuations there. For \(x_p=j/B\), the condition is precisely
\(j=(B/a)n\), \((n,B)=1\).
Put \(h=B/\sqrt P\), \(\delta=1/(B\sqrt P)\). For \(h\le1/32\)
we have \(|j|<12B\sqrt P<P/2\) on the samples, so this labeling is
collision-free and \(P^{-1/4}g_f(j\delta,j/B)\) gives (1).
The phase in (2) splits exactly as
\[
 \zeta^{(j/B)(l/B)}=\exp(2\pi i j\delta\,l\delta)\exp(-2\pi i jl/B^2).
\]
In particular the finite Fourier sign is negative.

Here is the extension of (S3) needed for the larger supports. Since
\(30\mid B\), \(M\mu=\prod_{p\mid B}\ell_p(1-1/p)\ge32/15>2\).
On any residue coset the real function, if nonzero, is a constant of
modulus \((M\mu)^{-1/2}\) times \(f_b^-(at)\), \(b=\rho r\le6\).
Its support has \(1/B\le|t|\le12\), its supremum is at most 1,
its variation at most 4, and its \(L^1\) norm is
\(\sqrt{2b}\log 2/(a\sqrt{M\mu})<4\). Its first absolute moment is
\(b\sqrt{2b}/(a^2\sqrt{M\mu})\). Consequently the derivative bound on
the transformed function in (S5) is still at most
\(2\pi B\cdot6\sqrt6<128B\).
The cutoff \(1/(2h)\ge16\) covers the support, and on the two enlarged
position intervals the log weight still has magnitude at most
\(2(1+\log P)\) and variation including endpoint jumps at most
\(12(1+\log P)\). These cover all uses of the old support bound in (S3).

Let \(K^{(\rho)}\) denote (S2) with the actual residue height
\(\beta^\circ_\lambda=\log(B/\gcd(\lambda,B^2))\). Then
\[
 |\widetilde G_{rs}-K^{(\rho)}_{rs}|\le
 E=10^4 B^4(1+\log P)^2/\sqrt P.                                   \tag{3}
\]
At zero deformation the same rectangular rule on products costs
\(8h\) per coset, each of mass \(1/B\). The integral of each product is
the ordinary overlap after summing cosets, by disjoint shells and
cancellation of the real and finite dilation factors. Thus
\[
 |H_R^{(\rho)}(0)_{rs}-T_{rs}|\le8Bh,\qquad
 T=\begin{pmatrix}1/2&0&0\\0&1/2&u\\0&u&1/2\end{pmatrix},
 \quad u=\sqrt6/12.                                                \tag{4}
\]
More explicitly, equal labels force the same divisor and numerator.
The \(M\) choices of divisor and two choices of sign give exactly
\[
 H_R^{(\rho)}(0)_{rs}=\frac{\rho\sqrt{rsP}}{\mu}
 \sum_{\substack{\rho\max(r,s)\sqrt P\le n<2\rho\min(r,s)\sqrt P\\(n,B)=1}}
      \frac1{n^2}.
\]
Thus slots 12 and 13 vanish exactly. Slot 23 comes from the common
labels on \([3\rho,4\rho)\) and is real and positive on the records
by (4) and \(8Bh<E<10^{-6}\).

## 3. Finite coordinates and the order correction

Temporarily use the conditional means \(\beta_\lambda\) of (S1). By
[the coset Fourier calculation](../11-doubling/sampling.md#3-interpretation-of-the-comparison-integral)
these give the integral of log size in position plus log size in frequency
at each place, with \(\mathbb Z_p\) of measure one. We restore
\(\beta^\circ_\lambda-\beta_\lambda\) below.

Index the divisor \(a\) by \(i_p=v_p a\). Its tensor in \(g_f\), apart
from \(M^{-1/2}\), is
\[
 \chi(a/5^{i_5})\ \sqrt a f^-(at)\prod_{p\in S}e_{p,i_p}(x_p),
 \qquad e_{p,i}(y)=p^{-i/2}\varphi_p(p^i y).
\]
The finite factors at each place are orthonormal by valuation. In a log
pairing at one place, isometry on the other factors forces equality of
all other finite indices. Simultaneous normalized dilation of both inputs
preserves the sum of the two log pairings at a place, since the changes
in log size cancel.

We recall the local computation of [Bed 11, §3](../11-doubling/REPORT.md#finite-places).
At 5 the transform of \(e_{5,i}\) is supported on valuation \(i-1\)
by the unit character sum, so the two logs give \(\log5\) times the
identity. This contributes \((\log 5)T\), including its 23 entry.
At \(p\ne5\) put \(d_p=1-1/p\). Then
\[
 \widehat e_{p,0}(y)=d_p^{-1/2}
  (\mathbf1_{\mathbb Z_p}(y)-p^{-1}\mathbf1_{p^{-1}\mathbb Z_p}(y)),
 \qquad
 \widehat e_{p,i}(y)=p^{i/2}\widehat e_{p,0}(p^{-i}y).
\]
The negative and positive valuation moments of \(|\widehat e_{p,0}|^2\)
cancel, so the local diagonal is zero. For an increment \(j>0\), reduce
to indices \(0,j\). The position supports are disjoint. On the frequency
support of the second factor the first is \(\sqrt{d_p}\). Since
\(\int\widehat e_{p,0}=0\) and
\(\int v_p(y)\widehat e_{p,0}(y)\,dy=1/\sqrt{d_p}\) by geometric summation,
the log coefficient is \(-p^{-j/2}\log p\).

**Finite orders.** The conditional mean includes a further mean
valuation \(1/(p-1)\) when the numerator is zero modulo \(p^{2m_p}\).
Thus restoring the actual height adds
\[
 \sum_{p\in S}\frac{\log p}{p-1}\mathbf1_{p^{m_p}\mathbb Z_p}(y_p).
\]
It vanishes in position, and in frequency at 5. For \(p\ne5\) the
frequency functions on that ball are \(p^{i/2}\sqrt{d_p}\) for
\(0\le i\le m_p\). The correction at indices \(i,i+j\) is therefore
\[
       +(\log p)\,p^{-\ell_p+i+j/2}\qquad (0\le j\le m_p-i).        \tag{5}
\]
In particular its same-index contribution summed over places is
\(2C_k T\), where
\[
 C_k=\frac12\sum_{p\mid B,\ p\ne5}
       \frac{(1-p^{-\ell_p})\log p}{(p-1)\ell_p}.
\]
It would be incorrect to add only \(C_k I\) on this triple.

**Directed shifts.** For \(p\in S\setminus\{5\}\), \(j>0\) and \(n=p^j\),
changing \(a\) to \(an\) in the second slot contributes the phase
\(\chi(n)\) and the real factor
\[
 \sqrt n\,B_n(r,s),\qquad
 B_n(r,s)=\int_0^\infty f_{\rho r}(x) f_{\rho s}(nx)\,dx
   =\frac{\sqrt{rs}}{n}
     \left(\frac1{\max(r,s/n)}-\frac1{\min(2r,2s/n)}\right)_+ .
\]
The square root cancels the old \(p^{-j/2}\). The fraction of starting
indices is \(1-j/\ell_p\). For (5) the extra positive coefficient
after removing \(\chi(n)(\log p)B_n\) is
\[
 \frac1{\ell_p}\sum_{i=0}^{m_p-j}p^{-\ell_p+i+j}
   =\frac{1-p^{-(\ell_p-j)}}{(p-1)\ell_p}.
\]
Consequently the combined forward contribution is
\(-\tau_{p,j}\chi(p^j)(\log p) B_{p^j}(r,s)\), where
\[
 \tau_{p,j}=1-\frac{j}{\ell_p}-
      \frac{1-p^{-(\ell_p-j)}}{(p-1)\ell_p}
      \quad(1\le j\le m_p),\qquad \tau_{p,j}=0\quad(j>m_p).         \tag{6}
\]
The backward contribution is the conjugate of the forward one with
\(r,s\) interchanged. For \(r\le s,\ n\ge2\) it vanishes since
\(ns\ge2r\). Even for the overlap 23 the forward shift at 3 has only
an endpoint and gives zero. The only possible unramified shifts have
\(n<6\), yielding the full table
\[
\begin{array}{c|ccc|c}
 (r,s)&B_2&B_3&B_4&T_{rs}\\ \hline
 (r,r)&0&0&0&1/2\\
 (1,2)&\sqrt2/4&\sqrt2/12&0&0\\
 (2,3)&\sqrt6/12&0&0&\sqrt6/12\\
 (1,3)&\sqrt3/12&\sqrt3/6&\sqrt3/12&0
\end{array}
\]
The two-step shift has phase \(\chi(4)=-1\) and the same log factor
\(\log 2\) as the one-step shift. Both came from the local Fourier
moments. All formulas here are independent of \(\rho\).

## 4. Real integral, including the overlap

At the real place all divisor indices must agree. Their normalized
real dilations drop out. Include the term \((\log 5)T\) from §3 in the
following real symmetric form \(R\). Put
\[
 c_0=\log(5/(2\pi))-\gamma_{\rm E},\qquad
 L(t)=t\log t,\quad L(0)=0.
\]
Let \(Q(a,b)\) be the value of \(R\) on \(x^{-1}\mathbf1_{[a,b)}\)
paired with itself for \(0<a<b\), with the odd extension as in (1).
Set \(Q(b,a)=Q(a,b)\), \(Q(a,a)=0\). For \(A=1/a\ge D=1/b\),
\[
 \begin{aligned}
 Q(a,b)={}&(A-D)c_0+L(A)-L(D)-L(A-D)\\
          &+\tfrac12\{L(2A)+L(2D)-2L(A+D)\}.
 \end{aligned}                                                      \tag{7}
\]

Indeed use the regularized Fourier kernel of
[Bed 11, (8)](../11-doubling/REPORT.md#real-place), valid for these
compactly supported functions of bounded variation away from zero.
With cutoff \(\varepsilon\), half the same-sign double integral is
\[
 \int_a^{b-\varepsilon}\frac1{x^2}
       \log\frac{(b-x)(x+\varepsilon)}{b\varepsilon}\,dx .
\]
Subtract it, add the counterterm \(-\log\varepsilon\,(A-D)\), the
position log and half the opposite-sign integral. After removing the
constant \((A-D)c_0\) the result in the limit is
\[
 \int_a^b\frac1{x^2}
  \left[\log\frac b{b-x}+\tfrac12\log\frac{b(x+a)}{a(x+b)}\right]dx.
\]
The lost strip costs \(O_{a,b}(\varepsilon|\log\varepsilon|)\).
Putting \(t=1/x\) gives the integrand
\(\log(t/(t-D))+\tfrac12\log((t+A)/(t+D))\) on \([D,A]\), proving (7).

Differences of interval primitives \(x^{-1}\mathbf1_{[1,a)}\) give by
polarization
\[
 R_{rs}=\frac{\sqrt{rs}}2
  [Q(r,2s)+Q(2r,s)-Q(r,s)-Q(2r,2s)] .                              \tag{8}
\]
Here common dilation removes \(\rho\). In particular the 23 bracket
is \(Q(2,6)+Q(3,4)-Q(2,3)-Q(4,6)\). This keeps the singular contribution
on the entire shared interval. Substituting (7), with \(L_p=\log p\),
gives
\[
\begin{aligned}
 R_{rr}=d&=\tfrac12(\log(320/(27\pi))-\gamma_{\rm E}),\\
 R_{12}&=\sqrt2(3L_3/4-5L_5/8),\\
 R_{23}&=\sqrt6(c_0/12-L_2/6-L_3/4-7L_7/24+5L_5/8),\\
 R_{13}&=\sqrt3(7L_2/2-5L_5/6-7L_7/12).
\end{aligned}
\]

## 5. Evaluated entries

The two comparison matrices are identical. Write \(K_k=K^{(1)}=K^{(2)}\),
\(t=\tau_{2,1}\), \(v_3=\tau_{3,1}\), \(w=\tau_{2,2}\).
Combining §§3–4 in loop order gives
\[
\boxed{\begin{aligned}
 (K_k)_{rr}&=d+C_k,\\
 (K_k)_{12}&=R_{12}-i\sqrt2(tL_2/4-v_3L_3/12),\\
 (K_k)_{23}&=R_{23}+2u C_k-i u t L_2,\\
 (K_k)_{31}&=R_{13}+\tfrac{\sqrt3}{12}
                    [w L_2+i(t L_2-2v_3L_3)] .
\end{aligned}}                                                     \tag{9}
\]
The remaining slots follow by Hermitian symmetry. In particular slot
31 is the **conjugate** of the forward slot 13. Equation (9) is exact
for (S2) at the finite orders. Equation (3) bounds the difference from
the derivative on the lifted columns.

For the limit \(K_\infty\) set \(C_k=0,\ t=v_3=w=1\) in (9).
To identify the score, [Bed 07, (8) and §4.1](../07-theta-overlap/proof.md#41-the-real-place-and-the-limit)
give precisely the real log pairing with odd parity, the conductor
term and the directed shifts with fractions 1. Reversing the additive
Fourier sign at the real place preserves the log pairing by reflection.
There is no pole term here. The table exhausts the contributing shifts
and \(B\) already includes both 2 and 3. Thus \(K_\infty\) equals the
arithmetic form on these three packets. This comparison uses no
assertion about the location of zeros.
