# A discrete spectrum with arbitrarily small prime coefficients

## 1. Statement

Use [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
with the odd character modulo 5 specified by \(\chi(2)=i\).
Keep the entire real-place term, including \(\log(5/\pi)\).
Add \(b\) times the ordinary inner product and replace \(\log p\) on
**all** the powers of \(p\ne5\) by \(c_p\log p\). Write the result as
\(E_{b,c}\).

**Theorem.** Take \(b=1\). For every \(\eta>0\) and every finite cutoff
\(P\) there are real coefficients with
\[
 c_p=0\quad(p\le P),\qquad
 0\le c_p\le \eta\frac{\log p}{\sqrt p}\quad(p>P)                 \tag{1}
\]
for which the form is positive on compact smooth waves and log
translation on its completion has compact-resolvent generator.
In particular \(\eta=1/2\) gives \(c_p\le 1/e\) everywhere. The
perturbation of the unit coefficients is nonsummable even with
weight \((\log p)/p\). This result is unconditional.

The spectrum can be prescribed as the grid below, with a positive mass
on **every** grid point. Its number of distinct points up to height
\(T\) in absolute value is of order \(T^2\log^6 T\). Their total
mass has order \(T\log T\). Compactness counts directions while
the explicit formula counts mass. The distinction permits the example.

Here and below primes always exclude 5. We prove a slightly more
general assertion. Prescribe initial real coefficients \(d_p\) with
\(\sum_p |d_p|(\log p)/(\sqrt p-1)<\infty\). Write
\[
 \begin{split}
 A(x)&=\log(5/\pi)+\Re\Psi(3/4+ix/2),\\
 z_p(x)&=\chi(p)p^{-1/2-ix},\qquad
 V_p(x)=2(\log p)\Re\frac{z_p(x)}{1-z_p(x)},\\
 w(x)&=\frac1{2\pi}\left(A(x)+b-\sum_p d_p V_p(x)\right).
 \end{split}                                                     \tag{2}
\]
Assume \(w>0\) everywhere. Then (1) holds for the **increments**
\(c_p-d_p\). In particular one may freeze any finite list of prime
coefficients if the scalar makes this starting density positive.
One may also take a sufficiently small positive multiple of \(1/p\)
as a strict lower bound, adjusting the upper bound by that amount.

Indeed \(w(x)\asymp\log(2+|x|)\) by continuity, uniform absolute
convergence in (2) and the digamma asymptotic. For \(d=0\), any
\(b>-A(0)\) works. The integral in Bed 09 adds a nonnegative multiple
of \(1-\cos(xs)\) to \(A(0)\). Also
\[
 A(0)=\log(5/\pi)-\gamma_{\rm E}+\pi/2-3\log 2
      =-0.62115285\ldots .
\]

## 2. A real space of tests

Use real-valued \(h(x)=\int_{\mathbb R}g(u)e^{ixu}\,du\) with
\(g\in C_c^\infty(\mathbb R)\), so \(g(-u)=\overline{g(u)}\) and
\(g(u)=(2\pi)^{-1}\int h(x)e^{-ixu}\,dx\).
Put
\[
 M_p(h)=2(\log p)\Re\sum_{r\ge1}
       \chi(p)^r p^{-r/2}g(r\log p),\qquad
 D(h)=\sum_{p>P}\frac{\log p}{\sqrt p}\,[M_p(h)]_+ .              \tag{3}
\]
Here \([a]_+=\max(a,0)\). For each test these sums are finite.
The power sum in (3) also equals the pairing
\(M_p(h)=\int h V_p\,dx/(2\pi)\) by the absolutely convergent
geometric expansion for one prime.

For a log wave \(v\), take \(h(x)=|\int v(y)e^{ixy}\,dy|^2\).
Its ordinary correlation is \(R(t)=g(-t)\), so the coefficient of
\(g(\log p)\) uses \(\chi(p)\). For example \(\chi(13)=-i\)
as in [Bed 17](../17-prime-completeness/packets.md#first-new-prime-and-compositeness-tests).
The real-place integral gives \(A(x)\) by the integral for the
digamma difference, after the substitution \(u=2s\). Consequently
the desired spectral identity for all these waves follows from
\[
 \int w h\,dx=\sum_{\xi\in\Lambda} m_\xi h(\xi)
                 +\sum_{p>P}(c_p-d_p)M_p(h)                         \tag{4}
\]
for every real test, with positive masses \(m_\xi\). Polarization
then includes all mixed and translated entries. We will obtain one
choice of all unknowns simultaneously.

## 3. What the prime phases control

For \(u\ge0\), set \(I(u)=(e^u,e^u+e^{3u/4}]\) and
\[
 B_h(u)=\int |h(x)|\min\{1,(1+|x|)e^{-u/4}\}\,dx .
\]
There is a constant depending on \(P\) such that
\[
 |g(u)|\ll_P B_h(u)+e^{-u/4}
              \sum_{p\in I(u),\ p>P}[M_p(h)]_+.                    \tag{5}
\]
In particular only one sign of the allowed prime correction is needed.

For large \(u\), each unit class modulo 5 contributes
\(\sum_{p\in I(u)}\log p\sim e^{3u/4}/4\) within that class.
This is the fixed-modulus short-interval prime theorem, for instance
[Thorner and Zaman, §1.2, p. 3](https://arxiv.org/pdf/2108.10878#page=3)
with upper endpoint \(e^u+e^{3u/4}\). The exponent \(3/4\) exceeds
\(7/12\). Alternatively the usual Dirichlet GRH error
\(O(\sqrt X\log^2 X)\) for modulus 5 suffices.

Choose a class with
\(\Re(\chi(p)g(u))\ge |g(u)|/\sqrt2\), using all four fourth
roots of unity. Within \(I(u)\) the change from \(u\) to
\(\log p\) costs \(O(B_h(u))\) by Fourier inversion and
\(|e^{iv}-1|\le\min(2,|v|)\). The terms \(r\ge2\) in (3),
after division by \(2(\log p)/\sqrt p\), cost at most
\(\|h\|_1/(2\pi(\sqrt p-1))\ll B_h(u)\). Thus
\[
 \frac{|g(u)|}{\sqrt2}\le
 \frac{[M_p(h)]_+\sqrt p}{2\log p}+O(B_h(u)).
\]
Multiply by \((\log p)/\sqrt p\) and sum over that class. Its
total weight is \(\gg e^{u/4}\), and eventually all its primes
exceed \(P\). This proves (5) there. On the remaining bounded
interval use \(|g|\le\|h\|_1/(2\pi)\) and enlarge the constant.
The choice of class in this estimate can depend on the test and on
\(u\). The coefficients in (4) will be independent of both.

## 4. Rounding the density to a grid

Take an integer \(L\ge1\). Split the two half-lines into blocks
\([2^n-1,2^{n+1}-1)\), \(n\ge0\), and their reflections, ignoring
endpoint conventions. Each block has length \(R_n=2^n\). Subdivide
each into \(N_n=L 2^{2n}(n+1)^6\) equal cells of length
\(a_n=R_n/N_n\). Let \(\xi\) denote the midpoint of a cell \(J_\xi\),
let \(\Lambda\) be the set of midpoints, and put
\(w_\xi=\int_{J_\xi} w(x)\,dx\).

We need an estimate uniform over arbitrary measurable real functions
\(|\beta|\le1\). Define
\[
 Q(u)=\sum_{\xi}\int_{J_\xi}\beta(x)w(x)
                    (e^{iux}-e^{iu\xi})\,dx.
\]
There are two useful bounds, uniform in \(L\) and \(\beta\),
\[
 |Q(u)|\ll_w |u|/L,\qquad
 \int_0^T |Q(u)|\,du\ll_w T/\sqrt L\quad(T>0).                     \tag{6}
\]
For the first, the supremum of \(w\) on either block at level
\(n\) is \(W_n\ll_w n+1\). Sum
\(|u| W_n R_n a_n\) over blocks. This also proves absolute
convergence locally uniformly in \(u\).

For the second, work on one block of length \(R\), spacing \(a\)
and bound \(W\). Its signed error measure is the difference
between \(\beta w\,dx\) there and its cell masses placed at
midpoints. Its cumulative integral vanishes at cell boundaries,
has absolute value at most \(Wa\) and has \(L^2\) norm at most
\(Wa\sqrt R\). If \(T\le1/a\), integration by parts, Cauchy–Schwarz
and Plancherel bound the mean absolute Fourier error on \([0,T]\)
by \(\sqrt{2\pi T}\,Wa\sqrt R\le\sqrt{2\pi}\,W\sqrt{Ra}\).
If \(T\ge1/a\), the continuous part has mean absolute value at
most \(W\sqrt{2\pi R/T}\). For the midpoint part the squared
modulus has period \(2\pi/a\) and mean equal to the sum of squared
cell masses, at most \(W^2Ra\). Covering the interval by whole
periods gives a bound \(W\sqrt{(1+2\pi)Ra}\) for the mean absolute
value. Finally
\(\sum_n W_n\sqrt{R_n a_n}\ll_w L^{-1/2}\sum_n(n+1)^{-2}\).
This proves (6).

Write \(H=\int w|h|\,dx\) and \(S=\sum_\xi w_\xi |h(\xi)|\).
We claim
\[
 \left|\sum_\xi\int_{J_\xi}\beta w\,(h(x)-h(\xi))\,dx\right|
       \le K\left(\frac H{\sqrt L}+\frac{D(h)}L\right)             \tag{7}
\]
for a constant \(K=K(w,P)\) independent of \(h,\beta,L\).
The left side is at most \(2\int_0^\infty |g(u) Q(u)|\,du\) by
inversion, compact support of \(g\) and the first bound of (6).
Insert (5). For \(B_h\), the second bound of (6) gives
\[
 \int_0^\infty |Q(u)|\min\{1,(1+|x|)e^{-u/4}\}\,du
 \ll_w \frac{4\log(1+|x|)+4}{\sqrt L}.
\]
Indeed integrate the decreasing weight by parts against the
cumulative integral of \(|Q|\). Integrating in \(x\) now costs
\(O_w(H/\sqrt L)\). For the prime part, if \(p\in I(u)\) then
\(0\le\log p-u\le e^{-u/4}\ll p^{-1/4}\), since \(p\le 2e^u\).
Consequently
\[
 \int_{u\ge0,\ p\in I(u)} e^{-u/4}|Q(u)|\,du
       \ll_w \frac{\log p}{L\sqrt p}.
\]
This uses the first bound of (6). Summing proves (7).

## 5. One simultaneous choice

Choose \(L\) large enough for \(K/\sqrt L\le1/4\) and
\(2K/L\le\eta\). Take \(\beta=\operatorname{sgn} h\) in (7).
It follows that \(H\le S+KH/\sqrt L+KD(h)/L\). Now take
\(\beta=1\), eliminate \(H\) and obtain
\[
 \int w h\,dx-\sum_\xi w_\xi h(\xi)
       \le \tfrac12 S+\eta D(h).                                   \tag{8}
\]
The right side is the maximum of
\[
     \sum_\xi e_\xi h(\xi)+\sum_{p>P} t_p M_p(h)
\]
over the box \(|e_\xi|\le w_\xi/2\),
\(0\le t_p\le\eta(\log p)/\sqrt p\).
This box is compact in the product topology. Each test defines
a continuous linear evaluation there by the absolute uniform tail
bound from \(S<\infty\) and the finite prime sum.

For any finite list of tests the image of the box in the corresponding
real coordinate space is compact and convex. If the vector of left
sides of (8) were outside, strict separation would contradict (8)
for a real linear combination of the tests. Thus all finite lists
admit a simultaneous solution. The closed solution sets have the
finite intersection property, so compactness gives a point solving
every equality. Set \(m_\xi=w_\xi+e_\xi\) and \(c_p=d_p+t_p\)
with \(t_p=0\) through \(P\). This proves (4) with
\[
               w_\xi/2\le m_\xi\le 3w_\xi/2.                        \tag{9}
\]
In particular one scalar per prime suffices despite the ties among
its powers. Equation (8) used only the positive part of the **whole**
functional \(M_p\).

## 6. The generator

Equation (4) embeds the quotient by the null space isometrically
in \(\ell^2(\Lambda,m)\) by wave transforms. Translation is
multiplication by \(e^{it\xi}\). To see the image is dense,
take a vector orthogonal to all transforms. For any one wave its
pairings against the translates form an absolutely convergent
exponential series by Cauchy–Schwarz. Averaging against
\(e^{-it\xi_0}\) isolates the coefficient at any prescribed
\(\xi_0\). A modulated bump has nonzero transform there, so
the vector vanishes. The group is strongly continuous by dominated
convergence. Its generator acts by \(\xi\) on the maximal domain,
and its resolvent is compact by truncating the locally finite grid.

Even before taking the quotient the form is strictly positive on
nonzero waves. A compact smooth wave has an entire transform of
exponential type. If nonzero, its number of zeros in a disk of
radius \(T\) is \(O_v(1+T)\), by Jensen's formula centered at a
point where the transform is nonzero and using a disk of twice
the radius. It cannot vanish on this grid.

The counts in §1 follow by summing \(N_n\) and using (9) with
\(w\asymp\log(2+|x|)\). In particular the masses tend to zero.
The resolvent lies in every Schatten class of exponent \(s>2\),
by summing \(N_n 2^{-ns}\) over large blocks. The corresponding
sum diverges at \(s=2\). This particular grid does not give the
Hilbert–Schmidt conclusion of Bed 09.
