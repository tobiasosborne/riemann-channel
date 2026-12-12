# A proposed variant with full polynomial Euler factors

**Status.** This is a separate, stronger conditional claim for
adversarial review. It uses the analytic quadrature of
[Bed 20](../20-prime-rigidity/equal-masses.md), with different
prime terms. It has not been checked by an independent specialist.
A second AI review checked this variant separately. Its scope and
remaining questions are in [the audit](audit.md).

## Proposed statement

Assume RH for zeta. Fix \(Q>0\) with
\(\log(Q/\pi)+\psi(3/4)>0\), a finite cutoff \(P\ge2\), and
\(0<\varepsilon\le1/100\). For all sufficiently large integers
\(K\equiv2\pmod4\) the argument below gives a continuum of
Dirichlet series \(F(s)=\sum a_n n^{-s}\) with the following
properties.

* They satisfy the five Selberg-class axioms used in
  [the first implication](implication.md#checking-the-axioms).
  Their entire completions
  \(\Phi(s)=(Q/\pi)^{Ks/2}\Gamma((s+1)/2)^K F(s)\)
  have simple zeros on the middle line, real coefficients in the
  Dirichlet series, and sign \(-1\). Their conductor is \(Q^K\).
* At **every** prime their Euler factor is \(1/A_p(p^{-s})\),
  where \(A_p\) is real reciprocal of degree \(K\), constant and
  leading coefficients one, with all roots on the unit circle.
  The polynomial is \(1+X^K\) for \(p\le P\). One may instead
  omit an arbitrary fixed finite set of primes from the assertion
  about local degree and give them factor 1.
* For constants independent of \(p,K\) and family member,
  \(|a_p|\le C K e^{-cK}p^{-1/2+\varepsilon}\). In particular
  \(\sum_p |a_p|^2/p<\infty\).

Take \(Q=25/2\) for a nonintegral conductor, or \(Q=10\) for an
integer conductor. In the latter option one may omit 2 and 5.
The member parameter changes a single designated coefficient
beyond \(P\) and allows the construction to select infinitely many
others in response. It does not assert that a finite modification
alone preserves the functional equation.

There are two changes to the earlier argument. A real, signed
first coefficient can be assigned at every prime, so only an
ordinary zeta estimate is needed. A conjugate pair of roots
produces that coefficient. All remaining powers, including
the pre-existing ones at multiples of \(K\), have to be charged
to the fixed point.

## 1. The local calculation

Write \(K=4j+2\) and let \(|K t|\le1\) for real \(t\). Set
\[
 A_t(X)=(1+X^K)\frac{1-KtX+X^2}{1+X^2}.
                                                               \tag{9}
\]
The denominator divides the first factor. Among the \(K\) unit
parameters of \(1+X^K=\prod(1-\alpha X)\), replace \(i,-i\)
by \(e^{i\theta},e^{-i\theta}\), with
\(\theta=\arccos(Kt/2)\). The resulting multiset is invariant
under inversion and conjugation and has product one. Its
normalized power sums are
\[
 S_r(t)={\bf1}_{K\mid r}(-1)^{r/K}
       +\frac2K\{\cos(r\theta)-\cos(r\pi/2)\}.                  \tag{10}
\]
The first term means zero for \(K\nmid r\). Thus \(S_1(t)=t\),
\(|S_r(t)|\le1\) and
\[
             |S_r(t)-S_r(t')|\le 2r|t-t'|                     \tag{11}
\]
by differentiation on the allowed interval. For omitted primes
put \(t_p=0\) and use zero for **all** their power sums, including
the first term of (10).

## 2. A real signed replacement

Use \(w_0=(\log(Q/\pi)+\Re\psi(3/4+ix/2))/(2\pi)\).
Take \(a,c_0,d,F_w,Q_w\) and the two norms as in
[Bed 20 §2](../20-prime-rigidity/equal-masses.md#2-analytic-quadrature),
restricting to the closed **even** real subspace. This choice
of \(Q\) gives the positive strip lower bound used there.
By oddness of \(F_w\), replacing \(z,k\) by \(-z,-k\) in the
shifted integrals gives even \(Q_w\), real on the real axis.
For \(g\) smooth of compact support with
\(g(-u)=\overline{g(u)}\), let \(h(x)=\int g(u)e^{ixu}du\).
With \(F_w(\xi_j)=j\) the input identities are
\[
 \int wh-\frac1K\sum_j h(\xi_j)
     =2\Re\int_0^\infty Q_w(u)g(u)\,du,\qquad
 \|Q_w\|_a+\operatorname{Lip}(w\mapsto Q_w)\le Ce^{-cK}.         \tag{12}
\]
The Lipschitz bound is for the ball in the strip norm. No
estimate about primes is used to get (12).

Choose a prime \(p_*>P\) outside the omitted set. Fix \(u_0\ge2\)
with \(e^{u_0}\) greater than \(p_*,P\) and all omitted primes.
Use the same smooth bump \(k_u\), \(\Delta=e^{-u/4}\) and
reference \(D(u,z)\) as in Bed 20 §3, replacing \(Z\) by the full
integral \(Z_1(u)=\int k_u(v)e^{v/2}dv\). Use
\[
 P_1(u,z)=Z_1(u)^{-1}
   \sum_p (\log p)p^{-1/2} k_u(\log p)e^{-iz(\log p-u)} .
\]
This sum includes all primes. The bound
\[
 |P_1-D|\ll\min(1,e^{-u/4}((1+u)^2+\log(2+|\Re z|)))
                 \qquad(|\Im z|\le a)                          \tag{13}
\]
uses only RH for zeta. For details let \(z=x+iy\), \(Y=2+|x|\)
and
\[
  f(v)=k_u(v)e^{-iz(v-u)},\qquad h_f(\xi)=\int f(v)e^{i\xi v}dv.
\]
Use the [Guinand–Weil formula in Carneiro, Milinovich and
Soundararajan, Lemma 6](https://arxiv.org/pdf/1708.04122#page=17).
The entire transform is rapidly decreasing in any fixed horizontal
strip. With their cycles convention its Fourier transform at
\(v/(2\pi)\) is \(2\pi f(v)\). The negative half-line and the
value at zero vanish. With RH the resulting identity is
\[
 \begin{split}
 Z_1(P_1-D)={}&\int f(v)e^{-v/2}dv
     -\int_0^\infty f(v)\frac{e^{-v/2}}{1-e^{-2v}}\,dv\\
   &-\sum_\gamma h_f(\gamma)
     -\sum_p\sum_{r\ge2}(\log p)p^{-r/2}f(r\log p).
 \end{split}
\]
The last sum is over primes \(p\) and exponents \(r\ge2\).
The first pole contribution \(\int f(v)e^{v/2}dv=Z_1 D\)
has already been subtracted. The second integral follows from
the even digamma difference, or [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
with a one-sided test by linearity. Both remaining integrals are
\(O(1)\). Summing the tail at each base \(p\le e^{(u+1)/2}\)
bounds the last term by \(O((1+u)^2)\).

In the zero term use
\[
 h_f(\gamma)=\Delta e^{i\gamma u}\int_0^1\phi(t)
                e^{y\Delta t}e^{i(\gamma-x)\Delta t}\,dt .
\]
Three integrations by parts cost no power of \(x\) besides
the combination \(\Delta(\gamma-x)\). In each of the two bands
\(j\le\Delta|\gamma-x|<j+1\) there are
\(O(\Delta^{-1}\log(Y+(j+1)/\Delta))\) zeros by the unit-interval
count. Thus the whole cost is
\[
 \ll\sum_{j\ge0}(1+j)^{-3}\log(Y+(j+1)/\Delta)
 \ll 1+u+\log Y .
\]
Divide by \(Z_1\asymp e^{u/4}\). At \(z=0\) this gives
\(P_1(u,0)=1+o(1)\). Positivity of the bump bounds
\(|P_1(u,z)|\le e^a P_1(u,0)\), and \(|D|\le e^a\), giving
the other side of the minimum. No residue classes have to
be resolved.

For a real error \(V\) of finite \(\|\cdot\|_a\) norm define
\[
 l_p(V)=\int_{u_0}^\infty V(u)\frac{k_u(\log p)}{Z_1(u)}\,du,
 \qquad |l_p(V)|\ll\|V\|_a p^{-1/2+a}.
\]
It vanishes for \(p\le e^{u_0}\). Let \(R_1(V)(z)\) be the
analytic symmetrization \((J(z)+\overline{J(\bar z)})/(2\pi)\)
of
\[
 J(z)=\int_0^{u_0} V(u)e^{-izu}du+
       \int_{u_0}^\infty V(u)e^{-izu}
                  [(1-D(u,z))+(D(u,z)-P_1(u,z))]du .
\]
Then \(R_1\) is even and linear over the reals, and
\[
 \begin{split}
 \|R_1(V)\|_*&\le C\|V\|_a,\\
 2\Re\int_0^\infty Vg
 &= 2\Re\sum_p\frac{\log p}{\sqrt p}l_p(V)g(\log p)
                           +\int R_1(V)h .                     \tag{14}
 \end{split}
\]
These are the first-power parts of Bed 20 (16)–(17).
Here is a direct global bound. Divide all costs by \(\|V\|_a\).
On multiplying (13) by \(e^{2au}\), the polynomial in \(u\)
has finite integral against \(e^{-u/4}\) with that weight.
For the remaining minimum split at \(4\log(1+\log Y)\), which
gives \(O((1+\log Y)^{8a})\). For the \(1-D\) part use
\[
 |1-D|\ll\min(1,Y e^{-u/4}),\qquad
 |\partial_u D|\ll (1+Y)e^{-u/4}
\]
by differentiation of the quotient of bump integrals.
For large \(Y\) the tail beyond \(U=8\log Y\) costs
\(O(Y e^{-(1/4-2a)U})=O(Y^{-1+16a})\).
Below \(U\), integrate \(e^{-ixu}\) by parts against
\(V(u)e^{yu}(1-D)\). The endpoint and derivative cost is
\[
 \ll |x|^{-1}\left(e^{2aU}+
     \int_{u_0}^U e^{2au}(1+(1+Y)e^{-u/4})\,du\right)=O(1).
\]
For bounded \(Y\) use the first bound on \(1-D\) directly.
The integral through \(u_0\) costs a fixed constant. This gives
the stated strip norm since \(8a<1\). The identical bounds on
compact subsets by absolute integration before parts give
analyticity inside and continuity to the boundary.

For the identity truncate the integrals, pair against \(h\) by
inversion, then pass to the limit. The real-axis integrand after
integration in \(u\) is dominated by
\(C\|V\|_a(1+|x|+\log Y)|h(x)|\) independently of the cutoff,
using the absolute bound on \(1-D\) and (13).
Only finitely many prime terms meet the support of \(g\).

## 3. Account for all remaining powers

Fix any \(\tau\in[-1,1]\). For each \(w\) in the ball set
\[
       t_p=l_p(Q_w)+{\bf1}_{p=p_*}\tau e^{-K}.
\]
For \(K\) large, \(|Kt_p|\le1\) uniformly. Define on the strip
\[
 B_w(z)=\frac1\pi\left[
    \frac{\log p_*}{\sqrt{p_*}}\tau e^{-K}\cos(z\log p_*)+
    \sum_{p\ \mathrm{not\ omitted}}\sum_{r\ge2}
       \frac{\log p}{p^{r/2}} S_r(t_p)\cos(zr\log p)\right].
                                                               \tag{15}
\]
This is even and real on the real line. Crucially its strip sup
norm and its Lipschitz constant in \(w\) are exponentially small
in \(K\). To see this, the baseline \(S_r(0)\) contributes at most
\[
    C\sum_{n\ge2}(\log n)
       \frac{n^{-K(1/2-a)}}{1-n^{-K(1/2-a)}}\ll e^{-c'K}.
\]
For the changes from the baseline, (11) gives the majorant
\[
 C e^{-c'K}\sum_p(\log p)p^{-1/2+a}
             \sum_{r\ge2}r p^{-(1/2-a)r}
   \ll e^{-c'K}\sum_{n\ge2} (\log n)n^{-3/2+3a}<\infty .
\]
The designated \(p_*\) is fixed. The same majorant times
\(\|w-v\|_*\) bounds differences, by the Lipschitz estimate
in (12). Both series converge uniformly on the closed strip,
justifying analyticity and the estimates there.

Let \(M_w(h)=2\Re\sum_{p,r}(\log p)p^{-r/2}S_r(t_p)g(r\log p)\),
with omissions understood. Fourier inversion gives
\[
   2\Re\int_0^\infty Q_w g = M_w(h)+\int (R_1(Q_w)-B_w)h ,
\]
because \(\int \cos(vx)h(x)dx=2\pi\Re g(v)\).
The minus sign in front of \(B_w\) removes the extra terms added
to \(M_w\). Thus
\[
                  w\longmapsto w_0+R_1(Q_w)-B_w                 \tag{16}
\]
maps the closed even ball into itself and is a strict contraction
for sufficiently large \(K\), uniformly in \(\tau\). Combining
(12) and (14) at its fixed point yields
\[
              \int w_0 h-M_w(h)=\frac1K\sum_j h(\xi_j).          \tag{17}
\]
The ordinates are distinct with \(\xi_0=0\) and
\(\xi_{-j}=-\xi_j\), and their count to absolute height \(T\)
is \(O_K(T\log(2+T))\) by the strip bound. The parameter enters
the first coefficient at \(p_*\) exactly, since that prime is
below the replacement cutoff.

## 4. Completion and convergence tests

Form \(F(s)=\prod_p A_{t_p}(p^{-s})^{-1}\) with the stated
omissions. On \(\Re s>1\) its log series has coefficients
\(K S_r(t_p)/r\) on prime powers, bounded by \(K/r\).
Its multiplicative coefficients satisfy
\(|a_{p^r}|\le {K+r-1\choose r}\) by the unit parameters,
hence \(|a_n|\le d_K(n)\ll_{K,\eta} n^\eta\) for every
\(\eta>0\). For example use the bound \(K^r\) at sufficiently
large primes and absorb the polynomial growth in \(r\) on the
finitely many remaining primes. These estimates give absolute
convergence in \(\Re s>1\) and the logarithmic Euler axiom.
Also \(a_p=K t_p\), in particular \(a_{p_*}=K\tau e^{-K}\).
Different choices of \(\tau\) give different Dirichlet series.

Multiply (17) by \(K\) and apply the Poisson test and product
argument of [the first implication (3)–(5)](implication.md#checking-the-axioms).
Its proof uses the log coefficients and counting bound and does
not need a common multiplier on the powers. Thus the series has
an entire finite-order completion with the asserted symmetry and
simple zero set, giving the other two axioms.

The [two abscissa conclusions](abscissa.md) also transfer.
The contour proof is unchanged by the bounded analytic addition
(15). For the square sum one must replace the old local estimate.
The reciprocal of (9) is
\[
   (1+X^K)^{-1}
        \left(1+\frac{K t_p X}{1-Kt_p X+X^2}\right).
\]
The second denominator has unit parameters, so
\(|a_{p^r}|\le {\bf1}_{K\mid r}+r^2|Kt_p|\) for \(r\ge1\)
by taking coefficients. Therefore the prime square bound above
\(1/K\) transfers to all integers. At the endpoint itself the
term \(p^{-K/K}\) precludes the earlier automatic transfer.
Instead, if \(\sum_p |a_p|^2p^{-1/K}<\infty\), the full square
series at \(1/K+\delta\) is \(O_K(1/\delta)\), which alone is
too weak for the earlier contradiction. The **prime** endpoint
needs a separate argument below.

For this purpose isolate the terms \(a_{p^r}\) with \(r\ge2\)
in the **absolute** sum at \(s_*\). We have
\(\sum_{p,r\ge2}|a_{p^r}|p^{-rs_*}<\infty\) simply because
\(2s_*>1\) and \(K\) is fixed. If the prime square series
converged at \(1/K\), Cauchy–Schwarz would give
\[
 \sum_p |a_p|p^{-s_*-\delta}
 \le C\left(\sum_p p^{-1-2\delta}\right)^{1/2}
 \le C(\log\zeta(1+2\delta))^{1/2}.
\]
Hence the absolute Euler product there would be at most
\(\exp(O_K(1+\sqrt{\log(1/\delta)}))=o(1/\delta)\).
This contradicts the standard twist pole exactly as in the
first example. The same reasoning for a finite set of omitted
primes is unchanged. This establishes divergence at both
endpoints, with separate reasons for handling the higher powers.

The construction claims neither a realization on the theta
lifts nor the functional equations of any twisted family.
Finite tests of (9)–(16) cannot verify existence of the infinite
fixed point.
