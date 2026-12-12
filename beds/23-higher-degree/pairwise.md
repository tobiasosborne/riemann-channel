# A proposed sharp separation test for two members

Assume the fixed point and bounds of the [polynomial variant](polynomials.md).
Keep \(K,Q\), the designated prime \(p_*\), the bump, the cutoff
and the omissions fixed. Vary only the parameter
\(\tau\in[-1,1]\). For two different values put
\(A_p=a_p(\tau)-a_p(\tau')\). The following further conditional
calculation predicts, as \(\delta\downarrow0\),
\[
 \begin{split}
 \sum_p(\log p)|A_p|^2p^{-1/K-\delta}&\asymp \delta^{-3},\\
 \sum_p         |A_p|^2p^{-1/K-\delta}&\asymp \delta^{-2}.       \tag{18}
 \end{split}
\]
The constants can depend on the pair, including their separation.
Both estimates also apply to a **single** member with
\(A_p=a_p(\tau)\). These statements address cancellation between
the two tails. Their proof needs the prime replacement and analytic
fixed point, without taking any Selberg-class consequence as an
input. The sharp rates go beyond the earlier AI review and are
themselves provisional.

The idea is to move the negative Fourier harmonics close to their
square-integrability boundary. Two such harmonics cannot be
nearly identical on a whole dyadic interval because their
logarithmic derivatives differ at one known frequency. Uniform
exponential moments of the density correction on these intervals
allow division by a harmonic.

## 1. Mean estimates inside the strip

Use \(a,d=a/2\) as in Bed 20, and write \(w\) for the fixed point
and \(W=w-w_0\). Let \(T\) tend to infinity and use the normalized
measure \(dx/T\) on \(I=[T,2T]\) or its negative. For
\(|y|\le d\), the following estimates are uniform in \(y\).
For each fixed \(B>0\),
\[
 \begin{split}
 &\sup_{x\in I}|W(x+iy)|\ll 1+(\log T)^{8a},\\
 &\frac1T\int_I\exp(B|W(x+iy)|)\,dx\ll_B1.                       \tag{19}
 \end{split}
\]
The first bound is Bed 20 (17) with the bounded correction (15)
of the variant. We prove the second, including the effect of
the prime cutoff.

Set \(U=8\log T,\ V=Q_w\). Cut the integral for \(R_1(V)\)
at \(U\) before expanding it. By (13)–(14) of the variant and
\(|1-D|\ll T e^{-u/4}\) on \(I\), the omitted part is
\(O(T^{-1+16a})\). The remaining expression is the sum of

* the symmetrized integral of \(V(u)e^{-izu}\) on \([0,U]\),
* the **negative** of the first-prime polynomial with coefficients
  \((\log p) l_p^{(U)}(V)/(\pi\sqrt p)\) multiplying
  \(\cos(z\log p)\), where the integral for \(l_p\) stops at \(U\).

Here \(z=x+iy\) and symmetrization includes \(1/(2\pi)\).
The first item has normalized \(L^2(I)\) norm
\(O(T^{-1/2+16a})\) by Plancherel and \(|V(u)|\ll e^{au}\).
All coefficients of the second, expressed in \(e^{\pm ix\log p}\),
are \(O((\log p)p^{-1+2a})\), and \(p\le e^{U+1}\).
In a dyadic block \(M\le p<2M\), the normalized \(L^2\) norm is
\[
       \ll (\log(2M))(1+M/T)^{1/2}M^{-1/2+2a}.
\]
Indeed the logarithms are separated by \(1/(2M)\). Majorize
the interval by a constant times a squared sinc of width
\(10(T+M)\), leaving just the diagonal in each sign. Summing
over blocks above \(X=\exp(\sqrt{\log T})\) costs
\(O(e^{-c\sqrt{\log T}})\), since \(16a<1/2\).
Consequently \(W(x+iy)=P_T(x)+O(1)+E_T(x)\), where \(P_T\)
is the signed prime polynomial through \(X\),
\(\|E_T\|_{2,I}\ll e^{-c\sqrt{\log T}}\), and the bounded term
is the analytic correction \(-B_w\) of (15). For large \(T\)
none of the retained coefficients is truncated.

Here is a moment comparison with independent prime phases.
For \(1\le j\le J=\lfloor\sqrt{\log T}/10\rfloor\), every
frequency of \(P_T^j\) is the log of a positive rational with
numerator and denominator at most \(X^j\). Two distinct such
logarithms are separated by at least \(X^{-2j}\), by taking
a ratio and using \(\log(m/n)\ge(m-n)/m\) for \(m>n\).
The same squared-sinc majorant, now of width \(10T\), gives
\[
       \|P_T\|_{2j,I}^{2j}\le C\,\mathbb E |P_T|^{2j}
                                     \le C(C_1 j)^j .           \tag{20}
\]
The expectation uses independent uniform circle variables in
place of \(p^{ix}\). Equal frequencies are collected first.
Unique factorization identifies the remaining sum of squares
with the torus integral. For the second bound each prime term
has mean zero and absolute value bounded by
\(B_p\ll(\log p)p^{-1+2a}\), with \(\sum B_p^2<\infty\)
uniformly. For a real or imaginary component \(Z_p\), convexity
on \([-B_p,B_p]\) gives
\(\mathbb E e^{vZ_p}\le\cosh(vB_p)\le e^{v^2B_p^2/2}\).
Multiply and optimize in \(v\) for both signs, then integrate
the resulting Gaussian tail. This proves (20) for complex sums.

On the set \(|E_T|\le1\), \(|P_T|\ll1+(\log T)^{8a}=o(J)\).
For fixed \(B\), the exponential \(e^{B|P_T|}\) on this set is
bounded by twice its Taylor sum through order \(2J\) eventually
(for example use the Poisson tail or the ratio of successive
terms). Integrating that sum costs a bounded amount by (20)
and Cauchy–Schwarz for intervening odd moments, since the
factorials dominate \((C_1j)^j B^{2j}\). On the complementary
set the pointwise bound on \(W\) in (19) bounds the exponential
and the exceptional measure is \(O(e^{-2c\sqrt{\log T}})\).
As \(8a<1/2\) this proves (19).

## 2. A frequency that cannot disappear

Set \(t_0=1/(2K)\) and take \(K\) large enough for \(t_0<d/2\).
Use \(t\in[t_0,d/2]\), and write
\[
 E_{w,t}(x)=\exp(-2\pi i F_w(x-it)),\qquad
 H_{w,t}(x)=w(x-it)\frac{E_{w,t}(x)}{1-E_{w,t}(x)} .
\]
This is the sum of the negative harmonics on that line.
The strip lower bound gives \(|E_{w,t}|<1\). Uniformly on the
dyadic intervals its modulus is
\[
 |E_{w,t}|=T^{-Kt}
 \exp\left(O_K(1)-2\pi K\int_0^t\Re W(x-iv)\,dv\right).
\]
Here the digamma contribution to \(w_0\) was integrated vertically.
In particular \(|E_{w,t}|=o(1)\) by the pointwise bound in (19),
and \(|w(x-it)|\asymp\log T\). Jensen's inequality for the
vertical integral and (19) give for each fixed \(1\le q<\infty\)
\[
 \|H_{w,t}\|_{q,I}\ll_q T^{-Kt}\log T,\qquad
 \|1/H_{w,t}\|_{q,I}\ll_q T^{Kt}/\log T .                         \tag{21}
\]
All norms on \(I\) are normalized. For a single member the
second inequality also gives the reverse \(L^2\) bound by
Cauchy–Schwarz.

Now let \(v\) denote the second fixed point. On \(I=[T,2T]\)
write \(R=H_{w,t}/H_{v,t}\). Differentiating gives
\[
          R'/R=-2\pi i K(w-v)(x-it)+o(1).                         \tag{22}
\]
Indeed the omitted terms are \(w'/w-v'/v\) and
\(-2\pi i K(H_{w,t}-H_{v,t})\). The first pair is \(o(1)\)
by Cauchy's estimate on an interior disk after subtracting
\(\log|x|/(2\pi)\) and using the first bound of (19) on
a slightly wider interior strip. The second pair is uniformly
\(o(1)\). In particular \(\|R'/R\|_{4,I}=O(1)\) by (19).

Let \(\ell=\log p_*\). Choose a smooth \(\phi\) supported in
\((1,2)\) with integral one and put \(\eta_T=e^{-i\ell x}\phi(x/T)\).
Both \(\eta_T\) and its derivative are uniformly bounded. The
first section's decomposition gives
\[
 \frac1T\int_I\eta_T(x)(w-v)(x-it)\,dx
   =-\frac{e^{t\ell}\ell}{2\pi\sqrt{p_*}}\,
           (\tau-\tau')e^{-K}+o(1),                              \tag{23}
\]
uniformly in \(t\). The primes through \(X\) in \(P_T\) exclude
\(p_*\), since the averaging starts above it. All their frequencies
are a fixed distance from \(\ell\). Integrating by parts against
the smooth scaled cutoff costs \(O(T^{-1})\) per unit coefficient
there, and even the sum of absolute coefficients is \(T^{o(1)}\).
The \(L^2\) error goes to zero. In (15) the higher powers converge
absolutely and uniformly on the strip, with no frequency equal
to \(\ell\). The first cosine in (15) gives exactly (23).
Neither the grid parameter nor the test is varied in taking
the large-\(T\) limit.

By (22)–(23) the absolute mean pairing of \(\eta_T\) with
\(R'/R\) is bounded below by a positive constant for large \(T\).
Write \(R'/R=R'+(1-R)R'/R\), integrate the first term by
parts against \(\eta_T\) using \(R-1\), and use Hölder on the
second. This bounds the pairing by \(C\|R-1\|_{4/3,I}\).
Since the latter norm is at most
\(\|H_{w,t}-H_{v,t}\|_{2,I}\|1/H_{v,t}\|_{4,I}\), (21) gives
\[
        \|H_{w,t}-H_{v,t}\|_{2,I}\asymp T^{-Kt}\log T.            \tag{24}
\]
All constants are uniform up to \(t=t_0\). Only the upper
bound is needed on the negative dyadic intervals.

## 3. Transfer to prime coefficients

Use \(\Delta H_t\) for this difference, or \(H_{w,t}\) for the
single-member assertion. For \(t>t_0\) summing (24) with the
interval lengths restored gives
\[
 \|\Delta H_t\|_{L^2(\mathbb R)}^2
             \asymp \sum_{j\ge j_0} j^2 2^{-2K(t-t_0)j}
             \asymp (t-t_0)^{-3}\qquad(t\downarrow t_0).
\]
Write \(V=Q_w-Q_v\), or \(Q_w\) in the single case. With
\(\mathcal F_+ f(u)=\int f(x)e^{iux}dx\), horizontal translation
of the negative harmonics gives
\[
 \mathcal F_+\Delta H_t(u)=e^{(d-t)u}\mathcal F_+\Delta H_d(u).
\]
This identity holds on compact frequency tests by shifting the
contour with the Fourier test present, whose rapid decay controls
the connecting sides. The summed geometric factor is analytic
and bounded on the intervening strip. For \(u<0\) the displayed
right side has uniformly bounded \(L^2\) norm since
\(\Delta H_d\in L^1\) and \(d-t\ge d/2\). For \(u>0\) it is
\(-e^{-tu}V(u)\) plus a term bounded by \(C e^{-(t+d)u}\)
from the positive harmonics on \(+id\). Thus Plancherel yields
\[
       \int_0^\infty |V(u)|^2 e^{-2tu}\,du\asymp(t-t_0)^{-3}.
\]

The upper transfer bound for the logarithmically weighted
prime sum is [the Cauchy–Schwarz estimate for (8)](abscissa.md#upper-bounds-from-a-smaller-contour-shift)
with \(Z_1\) in place of \(Z\). For the reverse bound put
\(L_p(u)={\bf1}_{u\ge u_0}k_u(\log p)/Z_1(u)\). For large primes
\(m_p=\int L_p\asymp p^{-1/2}\), by the change of variable
\(r=(\log p-u)e^{u/4}\), which has
\(|dr/du|\asymp p^{1/4}\) on the support. Since
\(|V'|\ll e^{au}\), on that support
\[
             V(u)=l_p(V)/m_p+O(p^{a-1/4}).
\]
Multiply the squared bound by the nonnegative weights
\((\log p)L_p(u)/\sqrt p\), sum and integrate against
\(e^{-2tu}\). The weights sum to \(P_1(u,0)=1+o(1)\)
as \(u\to\infty\) by (13). The error is uniformly integrable,
\(p^{-2t}\asymp e^{-2tu}\) there and \(K l_p(V)=A_p\)
for large primes. This proves the reverse bound up to a bounded
additive constant. Setting \(\delta=2(t-t_0)\) proves the first
line of (18). Integrate in \(\delta\) from the indicated positive
value to any fixed small positive cutoff to get the second,
by Tonelli. In particular the weighted difference series in
[Farmer et al. (2.20)](https://arxiv.org/pdf/1305.3972#page=11)
already diverges inside its required open range.
