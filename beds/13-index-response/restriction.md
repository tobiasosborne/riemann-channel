# Index maps before taking any cell matrix

Use the lifts, pairing, \(B,P,h,M,J,e_t\) of [the measurement](output.md#what-is-measured).
Here is an additional operation on the level data. Its input is a vector
on the translate span. It does not need its decomposition into packets,
the resolution, any Gram entries or prime weights.

## 1. Which sublattice?

In the four rows of [Bed 11, (G2)](../11-doubling/geometry.md#3-rotation-and-mixed-entries)
the parameter of \(X(t)=1+t(E_{24}-E_{13}/2)\) is additive. Use the
same pre-reduction rational parameter as in (1). For \(a\mid B\)
there are two lattices
\[
        A_a=a^{-1}\mathbb Z,\qquad L_a=BA_a .
\]
The first is the lattice used to encode a divisor. The second translates
one complete residue block to the next. Its step \(B/a\) is an integer
in the \(24\) entry. The half in the \(13\) entry is harmless at odd
\(P\). Even over \(\mathbb Q\) integer parameters preserve the row-space
lattice with basis \((e_1^{\rm std}/2,e_2^{\rm std},e_3^{\rm std},e_4^{\rm std})\).
The only group action we need on forms is after reduction at \(P\).
For \(an\mid B\) the inclusions
\[
       A_a\subset A_{an},\qquad L_a\subset L_{an}
 \tag{9}
\]
both have index \(n\), and in positive generator coordinates both
send \(l\) to \(nl\). The rescalings are present in (G2) by conjugation
with \(D(a)\). At a rational prime \(p\) the local index is \(p^{v_p(n)}\).

**Why keep the residue blocks?** Directly pulling back the unit-supported
coefficient function of \(A_{an}\) along \(A_a\) samples numerators \(nu\).
For \((n,B)>1\) every such value in that layer is zero. In fact all five
indices in this test fail this way. Also \(X(\mathbb F_P)\) has prime
order. Multiplication by these indices is a bijection there, and
\(X(L_a)\) and \(X(L_{an})\) have the same reduction. An index-\(n\)
subgroup of the reduced root group cannot explain the test.

Instead, take restrictions of the *translation* lattices in (9) separately
in the unit sectors of (1). Explicitly, for either sign \(\epsilon=\pm1\),
write the numerator as \(\epsilon u\) with
\[
 u=B l-c,\quad l=\lceil u/B\rceil,\quad 0<c<B,\quad(c,B)=1,\qquad
 t_{a,c,l,\epsilon}=\epsilon(B l-c)/a .
\]
These are Bed 11's consecutive blocks on each half-line, numbered from 1.
We choose the end of the block to measure its residue offset. Use only
\(\sqrt P\le u<7\sqrt P\), with zero extension, the common support window
of the problem. Within that window reduction of these rational parameters
is one-to-one by the centered numerator argument after (2). Let \(V_0\)
be the span of all the resulting \(e_t\), keeping signs, divisors and
residues independent. Write \(w_{a,c,l,\epsilon}\) for the corresponding
coefficients. In particular these are restrictions of genuine matrix
coefficients. For fixed \(a,c,\epsilon\) sample
\[
 L_a\ni y\longmapsto
 \frac{\langle \Theta_\xi X(\epsilon(y-c/a))v,\Theta_\xi w\rangle_{\rm last}}
      {\|\Theta_\xi v\|^2}
\]
at \(y=l B/a\) in the indicated window. The uncut matrix coefficient
is periodic in \(l\) modulo \(P\). The window and zero extension matter
for selecting a lift of the labels and for preventing wraparound.

From the coset \(-\epsilon c/(an)+L_{an}\), translate its origin to
zero, restrict to \(L_a\), then translate to \(-\epsilon c/a+L_a\).
Orient both lattices by the same sign. The pullback is
\[
 \boxed{\quad
 (\mathcal R_n w)_{a,c,l,\epsilon}
   =\mathbf1_{an\mid B}\, w_{an,c,nl,\epsilon}.
 \quad}                                                        \tag{10}
\]
Equivalently the coefficient we keep has numerator
\(u'=Bnl-c=nu+(n-1)c\). Since \(u'\ge nu\), indices \(n\ge7\)
give zero, and leaving the window cannot be followed by a return.
The offset convention is an extra choice. The pullback is a literal
restriction to a sublattice on each translated block lattice. The
translation of origins is essential. We do not assert literal restriction
of the full unit-supported function on \(A_{an}\).

There is a characterization independent of packets. In generator
coordinates let \(S\) shift a function by \((Sf)(l)=f(l-1)\).
On a pair of recentered lattices, before windowing, the unique pullback
\(R\) preserving evaluation at 0 and satisfying \(RS^{ns}=S^sR\)
for all integers \(s\) is \(Rf(l)=f(nl)\). Evaluate the identity at
0 with \(s=-l\). These shifts are translations by the same element
of \(L_a\) in the two coordinates. In the actual window the identity
applies wherever both shifts stay inside. This explains the choice
of incidence in (10) without using a choice of cell basis.

## 2. Action on the actual lifted vectors

Let \(t'=t_{an,c,nl,\epsilon}\), \(t=t_{a,c,l,\epsilon}\) over the
allowed pairs in (10), reduced in \(\mathbb F_P\). On the lifted data
use the following sum of operators from (G1)–(G4),
\[
 \sum_{(t,t')} X(t-t') E_{t'},\qquad
 E_{t'}=P^{-1}\sum_{s\in\mathbb F_P}\zeta^{-st'} Z(s),
 \qquad t-t'=-\epsilon(n-1)c/(an).                              \tag{11}
\]
In particular the right translation for a fixed pair of residue cosets
is constant along the entire sublattice. On \(e_y\), \(E_{t'}\) selects
exactly \(y=t'\), then \(X(t-t')e_{t'}=e_t\). Thus (11) gives (10)
on \(V_0\) through the chain, including the terminal image. There is
no assertion that \(D(n)v=v\), or that (11) is a single group element.
The geometry of (9) specifies the incidence and the translations before
using any spectral projectors.

For each fixed \(n\) the incidence is a partial injection in both
directions. Hence \(\|\mathcal R_n\|\le1\) in the original terminal norm
and it preserves the algebraic integer span of the displayed translates
inside \(I\) with **no** denominator. This includes applying a word or
sum with integral coefficients to the cleared inputs (1). For the
extension (11) to arbitrary vectors we have the allowance
\(P\mathcal R_n I\subset I\) by (G1). For a product of \(r\) such
extensions \(P^r\) suffices. Division by \(an\) in a label
uses the finite field and costs no coefficient denominator. The single
scalar clearing of (11) has local valuation 1 above \(P\), zero elsewhere
in rational normalization. On a free rational lattice of rank \(d\)
the corresponding scalar index would be \(P^d\). We make no such
freeness or saturation assumption on the full intersection \(I\).
Products on \(V_0\) may always be implemented by the direct restriction
below. Outside \(V_0\) no semigroup assertion about (11) is needed.
The measurement projection and complex log derivatives need not be
lattice endomorphisms.

Directly in (10), for all positive integers \(a,b\),
\[
 \mathcal R_1=1_{V_0},\qquad
 \mathcal R_a\mathcal R_b=\mathcal R_{ab}=\mathcal R_b\mathcal R_a .
 \tag{12}
\]
Indeed a final denominator dividing \(B\) forces both intermediate
denominators to divide \(B\), and intermediate numerators lie between
the initial and final ones. This includes \(2,2\) and both orders of
\(2,3\), before any compression. The rule has finite prime support
at a record because \(an\mid B\) is required in (10).

## 3. Ordinary compression and its error

The orthogonal projection onto the cells in the **unvaried** terminal
pairing is \(JH^{-1}J^*\) with \(H=J^*J\). Use cell coordinates
\[
   Q_n=J^*\mathcal R_nJ,\qquad \widetilde T_n=H^{-1}Q_n,\qquad
   \alpha_n=M^{-1}\#\{a:an\mid B\}
           =\prod_{p\mid n}(1-v_p(n)/\ell_p)_+ ,
 \tag{13}
\]
where \(\ell_p=v_p B+1\) also outside \(S\). In particular \(\alpha_1=1\).
The inverse below exists by the estimate on \(H\).
The two signs contribute equally, and \(u'\equiv u\bmod B\), so the
character cancels. Put \(\theta_c=c/\sqrt P\), \(x_l=hl-\theta_c\).
Equation (1) gives **exactly**
\[
 Q_n=\alpha_n F_n,\qquad
 (F_n)_{jr}=\frac1{\varphi(B)}\sum_{c\in(\mathbb Z/B)^\times}
       h\sum_{l\in\mathbb Z} b_j(x_l)b_r(nx_l+(n-1)\theta_c).
 \tag{14}
\]
Use the representatives \(0<c<B\). In particular \(H=F_1\) is
diagonal. Its entries differ from 1 by at most \(14h\), since each
\(b_j^2\) has variation at most 14. For (14) the product has variation
at most 28 since the suprema are at most \(\sqrt7\) and variations
at most \(2\sqrt7\). The rectangular rule costs \(28h\). Replacing the
shifted second input in the integral by \(b_r(nx)\) costs at most
\(14(n-1)\theta_c/n\) by the \(L^1\) translation bound for bounded
variation (integrate the variation measure between the two arguments).
Thus, comparing only now with the integral \(T_n\) in (7),
\[
 \begin{split}
 |(F_n-T_n)_{jr}|&\le42h,\\
 \|\widetilde T_n-\alpha_nT_n\|_2&\le\alpha_n\delta,\qquad
 \delta=\frac{1526h}{1-14h},\\
 \|\widetilde T_n-T_n\|_2&\le\alpha_n\delta+
                          (1-\alpha_n)\|T_n\|_2 .                \tag{15}
 \end{split}
\]
Here and below \(\|\cdot\|_2\) is the Euclidean operator norm on
the specified 36 coordinates. We used \(36\cdot42+14=1526\) and
\(\|T_n\|_2\le n^{-1/2}\) by ordinary dilation and projection.
For \(1\le n\le6\) equality holds since row 6 is complete, with squared
length \(\sum_{r=6n}^{7n-1}42/(r(r+1))=1/n\).
Every stated norm upper bound converts to the induced terminal norm
by multiplying by at most \(\sqrt{(1+14h)/(1-14h)}\), with the
reciprocal for lower bounds. No positivity assumption on the derivative
is being used. In particular
\(\|\widetilde T_5\|_2\ge(1-1/(k+1))(1/\sqrt5-\delta)>0\).
All the \(\widetilde T_n\) tend to \(T_n\) on this window as
\(x\to\infty\), uniformly even in \(n\), since both vanish for \(n\ge7\).

**Optional clearing of the projection.** Although the compression is
only used for measurement, its action on \(V_0\) can be cleared.
Replace each column by its proportional vector \(z_j\) with entries
\(\chi(\epsilon u) C_P/(\epsilon u)\) on that support. Its squared
length is the positive integer
\[
 d_j=2M\!\!\sum_{\substack{j\sqrt P/6\le u<(j+1)\sqrt P/6\\ (u,B)=1}}
                        (C_P/u)^2 .
\]
The orthogonal projection is \(\sum_j z_j z_j^*/d_j\) on \(V_0\).
Thus \(\operatorname{lcm}_j d_j\) clears it on the translate module.
For an extension to \(I\) replace each matrix unit \(e_t e_{t'}^*\)
on \(V_0\) by \(X(t-t')E_{t'}\) as in (11). The extra scalar \(P\)
suffices. This extension agrees with the projection on \(V_0\) only.
These costs may be large.

For the target matrices, nested floors and telescoping factors give
\(T_aT_b=T_{ab}\), including paths that fall below 6 and cannot return.
Writing \(\mathcal E_{ab}=\widetilde T_a\widetilde T_b-\widetilde T_{ab}\)
and expanding (15) therefore gives
\[
 \|\mathcal E_{ab}-(\alpha_a\alpha_b-\alpha_{ab})T_{ab}\|_2
 \le 3\delta+\delta^2 .                                       \tag{16}
\]
In particular
\[
 \left|\|\mathcal E_{22}\|_2-\frac1{2(4k+1)^2}\right|
      \le3\delta+\delta^2,\qquad
 \max(\|\mathcal E_{23}\|_2,\|\mathcal E_{32}\|_2)
      \le3\delta+\delta^2 .
\]
Indeed \(\alpha_2^2-\alpha_4=1/\ell_2^2\), whereas
\(\alpha_2\alpha_3=\alpha_6\). These errors are for **repeated**
compression. Compressing a product once instead gives exactly
\(\widetilde T_{ab}\) by (12).

**Leakage persists.** For column \(J_{13}\), the squared length of
\(\mathcal R_2 J_{13}\) differs from \(\alpha_2/2\) by at most
\(14h\). Indeed in (14) use \(b_{13}(2x_l+\theta_c)^2\) in place of
the product, with the window constraint \(1\le x_l<7\) automatic
since \(\theta_c<h<1/6\). The variation is at most 14. The squared
length after projection tends to \(42/(13\cdot14)=3/13\) by (15)
and \(H\to I_{36}\). Thus the discarded squared norm tends to \(7/26\).
In particular (10) acts outside the packet coordinates in a measurable
way even in the limit.
