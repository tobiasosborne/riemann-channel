# A Hilbert–Schmidt resolvent and equal spectral masses

## 1. Stronger counterexample under Dirichlet GRH

Use the [notation of the unconditional construction](counterexample.md#2-a-real-space-of-tests).
Here we assume RH for \(\zeta\) and GRH for the three nonprincipal
Dirichlet characters modulo 5. We use them in §3 only. They are
assumptions on the ordinary Dirichlet functions.

**Theorem.** Fix \(b>-A(0)\), for instance \(b=1\), and set
\(w_0=(A+b)/(2\pi)\). Fix a finite cutoff \(P\) and
\(0<\varepsilon\le1/100\). For every sufficiently large real \(K\)
there are coefficients and a strictly increasing two-sided sequence
\((\xi_j)_{j\in\mathbb Z}\) with
\[
 \begin{aligned}
 &c_p=0\quad(p\le P),\qquad
 0\le c_p\le C e^{-cK}p^{-1/2+\varepsilon}\quad(p>P),\\
 &\int w_0(x)h(x)\,dx-\sum_p c_p M_p(h)
             =\frac1K\sum_{j\in\mathbb Z} h(\xi_j),\\
 &\xi_0=0,\qquad
   \xi_{j+1}-\xi_j\sim\frac{2\pi}{K\log|\xi_j|}
                     \quad(|j|\to\infty).
 \end{aligned}                                                    \tag{10}
\]
Here \(c,C>0\) are independent of \(K,p\). The identity is exact
for every real test of §2 of the first proof. In particular
\(E_{b,c}\) has the prescribed archimedean part, a positive scalar
and extremely small nonnegative prime coefficients, tied on each
whole tower. We may take \(c_p<1/2\) for all \(p\).

There are \(\sim (K/\pi)T\log T\) distinct energies in \([-T,T]\)
with total mass \(\sim T\log T/\pi\). All masses are exactly
\(1/K\). By [the same transform argument](counterexample.md#6-the-generator)
the form is strictly positive, the generator is diagonal with one
direction per energy and its resolvent is Hilbert–Schmidt. The
direction count has an extra factor \(K\) relative to a simple
spectrum at the usual weighted density. Neither compactness nor a
Hilbert–Schmidt bound prescribes that factor.

The proof has two steps. An analytic change of variable gives a
quadrature error with very small Fourier transform on bounded
intervals. Smooth averages of actual primes replace that transform
by the allowed prime terms and a small analytic error in the original
variable. Solving for the density used to place the nodes removes
this last error.

## 2. Analytic quadrature

Write \(Y=2+|x|\). Choose \(0<a\le\varepsilon\) small enough that
\(w_0\) has an analytic extension satisfying
\(\Re w_0(x+iy)\ge 2c_0\log Y\) on \(|y|\le a\), for some
\(c_0>0\). In (2) replace the real part of the digamma by the
half-sum of the two analytic functions with arguments
\(3/4\pm iz/2\). The positive minimum on the real axis, continuity
on compact sets and the uniform digamma asymptotic give the claim.

Use the real Banach space of functions continuous in the closed
strip, analytic inside it and real on the real axis, with norm
\[
             \|w\|_* = \sup_{x,\ |y|\le a}
                       \frac{|w(x+iy)|}{\log(2+|x|)} .
\]
Take its closed ball \(\|w-w_0\|_*\le c_0\). For \(w\) in this
ball set
\[
 F_w(z)=K\int_0^z w(v)\,dv,\qquad F_w(\xi_j)=j .
\]
On the real line \(F_w\) is an increasing bijection. For any test
\(h(x)=\int g(u)e^{ixu}\,du\) we have
\[
 \int wh-\frac1K\sum_j h(\xi_j)
                = 2\Re\int_0^\infty Q_w(u) g(u)\,du ,              \tag{11}
\]
where, with \(d=a/2\),
\[
 Q_w(u)=-\sum_{k\in\mathbb Z\setminus\{0\}}
       \int_{\mathbb R+i d\operatorname{sgn} k}
        w(z)e^{2\pi i k F_w(z)}e^{iuz}\,dz .
\]
Indeed apply Poisson summation in \(s=F_w(x)\) to
\(h(F_w^{-1}(s))/K\). The composed function is Schwartz.
The derivatives of \(w\) on the real axis are \(O_m(\log Y)\)
by Cauchy's estimate, \(F_w'\gg K\log Y\), and
\(|F_w(x)|\ll K Y\log Y\), which give this by the chain rule.
After changing back, shift each nonzero Fourier integral to its
indicated line **with \(h\) still present**. On the way the
oscillatory factor has modulus at most one since
\[
 \operatorname{sgn}(y)\Im F_w(x+iy)
      =K\operatorname{sgn}(y)\int_0^y\Re w(x+it)\,dt
      \ge Kc_0 |y|\log Y .
\]
The test decays rapidly on the strip by integration by parts.
On the shifted line the modulus is at most
\(Y^{-2\pi |k| K c_0 d}\). Now insert the compact Fourier integral
of \(h\) and sum absolutely for large \(K\). Reflection gives
\(Q_w(-u)=\overline{Q_w(u)}\), proving (11).

For complex \(C^1\) functions on \([0,\infty)\) use the norm
\[
 \|Q\|_a=\sup_{u\ge0}e^{-au}(|Q(u)|+|Q'(u)|).
\]
Uniformly on the ball,
\[
  \|Q_w\|_a\le C e^{-cK},\qquad
  \|Q_w-Q_v\|_a\le C e^{-cK}\|w-v\|_* .                            \tag{12}
\]
Differentiation costs \(|z|\) and the Fourier exponential costs
at most \(e^{du}\). For the second estimate interpolate along the
segment from \(v\) to \(w\). Differentiating the phase along it
costs at most \(C |k| K Y\log Y\,\|w-v\|_*\), while every intermediate
phase has the same decay bound. Integrating a fixed polynomial in
\(Y\) times \(Y^{-2\pi |k| K c_0 d}\) and summing over \(k\ne0\)
gives (12), decreasing \(c\) if needed.

## 3. A uniform estimate for the four prime phases

Choose a nonnegative smooth function \(\phi\) compactly supported
in \((0,1)\) with integral one. For \(u\ge u_0\) put
\[
 \Delta=e^{-u/4},\qquad k_u(v)=\phi((v-u)/\Delta),\qquad
 Z(u)=\tfrac14\int k_u(v)e^{v/2}\,dv\asymp e^{u/4}.
\]
Take \(e^{u_0}>\max(5,P)\) and \(u_0\ge 2\). For each fourth
root of unity \(\nu\), define
\[
 P_\nu(u,z)=\frac1{Z(u)}
       \sum_{\chi(p)=\nu}\frac{\log p}{\sqrt p}k_u(\log p)
                         e^{-iz(\log p-u)} .
\]
The reference integral is
\[
 D(u,z)=\frac{\int \phi(t)e^{\Delta t/2} e^{-iz\Delta t}\,dt}
              {\int \phi(t)e^{\Delta t/2}\,dt}.
\]
For \(z=x+iy\), \(|y|\le a\), the estimates we use are
\[
 |P_\nu(u,z)|+|D(u,z)|\ll1,\qquad
 |P_\nu(u,z)-D(u,z)|\ll
 \min\{1,e^{-u/4}((1+u)^2+\log Y)\}.                              \tag{13}
\]

Here is a derivation to specify the uniformity in \(x\). In the
Dirichlet explicit formula use the one-sided function
\[
       g(v)= k_u(v)e^{y(v-u)}e^{-ix(v-u)} .
\]
The formula holds by complex linearity. One can repeat the contour
in [Bed 07 §4.3](../07-theta-overlap/proof.md#43-the-corrected-kernel)
with \(\int g(v)e^{(s-1/2)v}dv\), rapidly decreasing on vertical
lines. Since \(g\) vanishes on the negative half-line and near 0,
only the forward prime-power sum occurs, and the real integral
is \(O(1)\) from the decaying kernel there. The principal character
uses \(\zeta\) with the powers of 5 removed. Its pole at 1 supplies
\(\int g(v)e^{v/2}dv\) and the term from 0 is bounded. Removal of
5 costs \(O(1)\). For all four sectors the transform at a nontrivial
zero \(1/2+i\gamma\) is bounded by
\[
                C\Delta(1+\Delta|\gamma-x|)^{-3}
\]
by scaling and integration by parts. The zero line is used here.
The unit-interval zero count \(O(\log(2+|\gamma|))\) bounds their
sum with multiplicity by \(O(1+u+\log Y)\), for example by grouping
in intervals of length \(1/\Delta\) about \(x\). Removing all
higher prime powers costs
\(O(\sum_{n\le e^{(u+1)/2}}(\log n)/n)=O((1+u)^2)\), by summing
their geometric tails for each base. Orthogonality of characters
now gives the main term \(Z D\) in each class and the claimed
error before division by \(Z\). The bound for \(P_\nu(u,0)\)
then gives the uniform trivial bound at all \(z\) by nonnegativity
and \(|e^{y(\log p-u)}|\le e^a\). This proves (13).

## 4. Correcting a Fourier error with tied prime coefficients

For any \(Q\) of finite \(\|\cdot\|_a\) norm, decompose
\[
 Q(u)=\sum_{\nu\in\{1,-1,i,-i\}} \nu q_\nu(u)
\]
using respectively the positive and negative parts of its real and
imaginary components. These four real nonnegative functions are
pointwise Lipschitz in \(Q\) with constant one. Assign to each prime
\[
 t_p(Q)=\int_{u_0}^\infty
            q_{\chi(p)}(u)\frac{k_u(\log p)}{Z(u)}\,du .
\]
Only \(0<\log p-u<e^{-u/4}\ll p^{-1/4}\) contributes, giving
\[
 0\le t_p(Q)\ll \|Q\|_a p^{-1/2+a},\qquad t_p(Q)=0\quad(p\le P).
                                                                    \tag{14}
\]
To retain all powers define
\[
 B_\nu(u,z)=\frac1{Z(u)}\sum_{\chi(p)=\nu}
       \frac{\log p}{\sqrt p} k_u(\log p)
       \sum_{r\ge2}\nu^r p^{-(r-1)/2} e^{-izr\log p}.
\]
These geometric tails satisfy
\(|B_\nu|\ll e^{-(1/2-2a)u}\) throughout the strip by (13) at zero.

The residual density on the real axis is \(R(Q)(x)=\Re J_Q(x)/\pi\),
where
\[
 \begin{aligned}
 J_Q(z)={}&\int_0^{u_0} Q(u)e^{-izu}\,du\\
 &+\int_{u_0}^{\infty} Q(u)e^{-izu}(1-D(u,z))\,du\\
 &+\int_{u_0}^{\infty}\sum_\nu q_\nu(u)
   \left[\nu e^{-izu}(D(u,z)-P_\nu(u,z))-B_\nu(u,z)\right]du .
 \end{aligned}                                                       \tag{15}
\]
Extend by \(R(Q)(z)=(J_Q(z)+\overline{J_Q(\bar z)})/(2\pi)\).
For bounded \(z\), \(1-D=O(|z|e^{-u/4})\), so all integrals
converge absolutely locally uniformly on the closed strip by
\(2a<1/4\), (13) and the geometric estimate. This gives
analyticity inside and continuity up to the boundary.

For every real test,
\[
 2\Re\int_0^\infty Qg
       =\sum_p t_p(Q) M_p(h)+\int R(Q) h .                            \tag{16}
\]
To verify it, cut (15) at a finite upper limit larger than \(u_0\).
Combine the two terms containing \(D\) using
\(\sum\nu q_\nu=Q\). Pair with \(h\) and use
\(\int h(x)e^{-ixv}dx=2\pi g(v)\). The \(P_\nu\) part gives
the first powers with the forward character, and \(B_\nu\)
supplies every higher power with the **same** \(t_p\). All
arithmetic contributions stabilize once the cutoff exceeds the
support of \(g\). In the combined residual the absolute integral
in \(u\) is bounded by \(C\|Q\|_a(1+|x|+\log Y)\) on the real
line, from \(|1-D|\ll |x|e^{-u/4}\) and (13). Thus the limit
against \(h\) is justified. No infinite prime series was evaluated
pointwise on the critical line.

## 5. The strip estimate and the fixed point

The crucial bound is
\[
 |R(Q)(z)-R(\widetilde Q)(z)|
      \le C\|Q-\widetilde Q\|_a(1+\log Y)^{8a}
                   \quad(|\Im z|\le a).                            \tag{17}
\]
In particular \(R(0)=0\) and the Lipschitz constant into
\(\|\cdot\|_*\) is finite. We give details because a polynomial
bound in \(Y\) here would be insufficient.

The first integral in (15) and all \(B_\nu\) terms cost a bounded
multiple of the norm difference. For \(D-P_\nu\), put
\(V=1+\log Y\). It suffices by (13) to bound
\[
 \int_{u_0}^\infty e^{2au}
    \min\{1,e^{-u/4}((1+u)^2+\log Y)\}\,du
       \ll 1+V^{8a}.
\]
Integrate the polynomial part with the exponential decay, and for
the remaining minimum split at \(4\log V\). This proves the bound.

For the second integral in (15) use linearity and write \(Q\) for
the difference. On the whole strip
\[
 |1-D|\ll\min(1,Y e^{-u/4}),\qquad
 |\partial_u D|\ll (1+Y)e^{-u/4}
\]
by its integral formula. For bounded \(x\) this suffices directly.
For large \(|x|\) split at \(U=8\log Y\). Beyond \(U\) the cost
divided by \(\|Q\|_a\) is \(O(Y e^{-(1/4-2a)U})=O(1)\).
Below \(U\) integrate \(e^{-ixu}\) by parts against
\(Q(u)e^{yu}(1-D)\). Including the endpoints, the normalized cost
is bounded by a constant times
\[
 \frac{1}{|x|}\left(e^{2aU}
       +\int_{u_0}^U e^{2au}\big(1+(1+Y)e^{-u/4}\big)\,du\right)
       =O(1)
\]
since \(16a<1\). This proves (17), also for the reflected term.

Now the map
\[
                  w\longmapsto w_0+R(Q_w)
\]
takes the closed ball of §2 to itself and is a strict contraction
for sufficiently large \(K\), by (12) and (17). Its fixed point
satisfies \(w-R(Q_w)=w_0\). Combining (11) and (16) gives (10)
with \(c_p=t_p(Q_w)\), and (12), (14) prove the claimed upper
bound. This construction uses the location of the nodes as an
unknown. Once the fixed point is taken it specifies the same nodes
and coefficients for every wave.

Finally (17) gives
\[
 w(x)=\frac{\log |x|}{2\pi}
                 +O(1+(1+\log Y)^{8a})
                     \quad(|x|\to\infty).
\]
Integrating \(F_w'=K w\) gives the count and applying the mean
value theorem between consecutive nodes gives the stated spacing.
This completes the proof.

## 6. A version with the nodes fixed in advance

One can instead prescribe the grid from \(F_{w_0}\) and allow
the masses to vary. In (11) keep \(F_{w_0}\) in the phase for
all \(w\) and use the summand
\(w(\xi_j)h(\xi_j)/(K w_0(\xi_j))\) in place of \(h(\xi_j)/K\).
This follows from Poisson summation with that extra ratio, whose
derivatives have polynomial bounds. The estimates (12) become
simpler since only the amplitude changes. The same fixed point gives
the prescribed grid with masses
\[
   \frac{w(\xi_j)}{K w_0(\xi_j)}
         =\frac1K\left(1+O\left(e^{-cK}
            (1+\log(2+|\xi_j|))^{8a-1}\right)\right).
\]
Both constructions keep the real term and the character of the
question. The changes to the density and the sampling grid inside
the proof cancel from the final identity except for the discrete
measure on its right.
