# One zero-mode operation for all character sectors

Use the good forms, integral transports and isometries of
[Bed 11 (G1)–(G5)](../11-doubling/geometry.md), the records of
[Bed 17](../17-prime-completeness/records.md) and either their
original translated columns or the [frame-independent column
ideal](../19-unmarked/geometry.md#the-full-multiplicity-space-supplies-matrix-units).
The latter gives the same answer component by component. Use the
unshifted minimum of [Bed 19 (7)](../19-unmarked/height.md).
The following rule does not branch on the conductor. The additional
operation changes the **finite** derivative even in an old sector.
Its effect disappears on the old fixed nonprincipal packets.

## Finite rule

Let \(S=\{p:p\mid B\}\), \(\ell_p=1+v_p B\),
\(M=\prod\ell_p\), \(\mu=\varphi(B)/B\), \(h=B/\sqrt P\).
Fix a primitive character \(\chi\) of conductor \(q\), including
\(q=1\), and use records with \(q\mid B\). The place quotient
can also be required to contain \(q\) by including \(q\) in
the parameter \(q_0\) before choosing the record. In particular
1, 5 and 7 work on the original base. The parity \(\delta\)
is defined by \(\chi(-1)=(-1)^\delta\). Use
\[
 J_\chi f=\frac{P^{-1/4}}{\sqrt{2M\mu}}
       \sum_{d\mid B,\ m>0,\ (m,B)=1,\ \epsilon=\pm1}
       \epsilon^\delta\chi(\epsilon m) f(m/\sqrt P)e_{\epsilon m/d}.
                                                               \tag{1}
\]
As usual the physical support fits in \(2Bv<\sqrt P\).
In particular both signs have the same coefficient for a fixed
positive \(m\). Use \(A(j/B)=\log(|j|/(\sqrt P\gcd(j,B^2)))\)
for nonzero centered \(j\), zero at zero. On the labels of (1)
this is exactly \(\log(m/\sqrt P)\).

The projection onto the **trivial translation character** is
\[
         N_X=P^{-1}\sum_{s\in\mathbb F_P} X(s)=F^*P_0 F ,
\]
where \(P_0\) is the zero modulation projection. This is a genuine
group sum through the lifts. On the whole translate array it
projects onto the constant unit vector. On the full central
block it has the same description tensored with identity.

Fix a regulator before any tests. One choice is
\[
 H_R=\exp(3+\sqrt{\log(2+|S|)}),\qquad
 I_R=[1/H_R,H_R).
\]
Write \(\Pi\) for the diagonal projection onto all labels in
(1) with \(m/\sqrt P\in I_R\), irrespective of the function.
Use sufficiently large records with \(2H_Rh<1\). This holds
throughout the original admissible benchmark range by Bed 17 (2).
Put \(\lambda_R=\sqrt P/(2M\mu)\) and
\[
 B_0=\lambda_R\Pi N_X\Pi e^{-A},\qquad
 D_{\rm new}=A+F^*AF+B_0+B_0^*.                                \tag{2}
\]
The inverse weight in \(B_0\) is taken in position before averaging.
All maps reduce the full central block, and \(B_0\) acts without a
choice of seed in (3)–(5) of Bed 19. The scalar is the reciprocal
squared zero-mode response to a unit real integral at the sampling
density, as the direct calculation below shows. Its coefficient
will also be forced by bounded motion.

Explicitly measure the output norm after applying
\[
           e^{zA_Z/2} W e^{zA_Z/2} e^{zB_0}.
\]
It is positive definite at every real \(z\), since all factors
are invertible. Differentiating the polarized pairing at zero
gives (2), even though \(B_0\) need not be Hermitian. This is
a variation of the Archimedean metric only. The original columns,
their pre-reduction lattices, the finite-place gauges and the
highest weights stay fixed. In particular no exponential must
preserve an integral lattice. The new group sum itself is cleared
by \(P\), and the height, window and external real normalization
are used inside the meter. No spectrum or reference Gram is used
in (1)–(2).

## Exact finite calculation

For \(a=0,1\) set
\[
 L_a(f)=\frac{1}{\mu\sqrt P}\sum_{m>0,\ (m,B)=1}
       \chi(m){\bf1}_{I_R}(x_m)x_m^{a-1}f(x_m),
                   \qquad x_m=m/\sqrt P .
\]
Then the extra derivative is exactly
\[
 \langle J_\chi f,(B_0+B_0^*)J_\chi g\rangle_0
        =\overline{L_1(f)}L_0(g)+\overline{L_0(f)}L_1(g).        \tag{3}
\]
Indeed the projection onto the constant unit vector reads
\(\sqrt{2M\mu}\,P^{-1/4}L_1(f)\) after the window, and the same
factor times \(L_0(f)\) after the inverse height. The factor
occurs twice and cancels \(\lambda_R\). This calculation sums
over all translated forms with their original normalization.
The need for the cross term, including its sign, is addressed
in [the minimal-rank theorem](necessity.md).

For fixed profiles supported in \(I_R\), let
\(H_f(a)=\int_0^\infty x^{a-1}f(x)\,dx\). Then
\[
  |L_a(f)-{\bf1}_{q=1}H_f(a)|
       \le h\,{\rm Var}(x^{a-1}f).                              \tag{4}
\]
Partition the sum into the \(\varphi(B)\) unit classes modulo
\(B\), each with spacing \(h\) and equal mass in the average.
Rectangular summation gives the displayed error in each class.
The sum of character values is zero unless \(q=1\), by the
surjection of the unit groups. Thus (3) tends to the two
Poisson terms exactly in the principal sector. On each fixed
nonprincipal family the entire extra entry is \(O_F(h^2)\).
The density and factor of two in (2) are necessary in this
calculation. A single sign or an unnormalized prime-unit density
would change the result.

## The rest of the metric

Write \(A_\infty^\delta\) for the real-place term at conductor
one in [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element),
excluding its pole and prime terms. Use
\[
 \begin{split}
 B_n(f,g)&=\int_0^\infty\overline{f(x)}g(nx)\,dx,\qquad
 E_{p,r}=(\log p)(\chi(p^r)B_{p^r}+\overline{\chi(p^r)}B_{p^r}^*),\\
 d_p&=\frac{(1-p^{-\ell_p})\log p}{(p-1)\ell_p},\qquad
 \tau_{p,r}=1-\frac{r+(1-p^{r-\ell_p})/(p-1)}{\ell_p}
                \quad (r<\ell_p)
 \end{split}
\]
and \(\tau_{p,r}=0\) for \(r\ge\ell_p\).
For a fixed fitting window \(W=[u,v)\subset I_R\), the measured
form is
\[
 \begin{split}
 G_R={}& A_\infty^\delta+
      \left(\log q+\sum_{p\in S,\ p\nmid q} d_p\right)
                                      \langle\, ,\,\rangle_2\\
   &-\sum_{p\in S,\ p^r<v/u,\ r\ge1}\tau_{p,r}E_{p,r}
      +L_1^*L_0+L_0^*L_1+O_F(E_{\rm samp}),\\
 & E_{\rm samp}=10^4B^4(1+\log P)^2/\sqrt P .                   \tag{5}
 \end{split}
\]
To verify the change of character in
[Bed 17 (5)–(6)](../17-prime-completeness/packets.md#quantitative-estimates),
split \(\chi\) into its unit characters. In a layer of denominator
\(d\), at the \(p\)-axis the normalized shell is the dilation
by \(p^{i}\), \(i=v_p d\), of the unit shell times that local
character. At \(p^c\Vert q,\ c>0\), its Fourier support is exactly
on valuation \(i-c\). For the basic shell this follows by
translation by \(p^c\) for the excluded lower valuations and
multiplication by a unit fixing the additive phase but changing
the character for higher valuations. This uses primitivity.
Dilation gives the general shell. The valuation \(i-c\) is in
the sampled range since \(c\le v_p B\). There is no truncation
error at that prime. Position and frequency contribute
\(i\log p-(i-c)\log p=c\log p\), diagonally by disjoint shells.
Summing gives \(\log q\). At every other prime the unchanged
unit-shell calculation of Bed 11 gives \(d_p,\tau_{p,r}\).
The other axes contribute the character of \(p^r\) on a forward
step. At the real place use the even or odd extension of (1)
and the [Mellin calculation of Bed 07](../07-theta-overlap/proof.md#41-the-real-place-and-the-limit).
This proves the integral formula for all these sectors.

The residue cosets and their four profile bounds in the sampling
estimate are unchanged since the new character has modulus one
on units and factors through \(B\). The two real signs are on
disjoint half-lines. Thus [Bed 14 §§2–4](../14-dilation-metric/theorem.md#2-restricting-the-divisor-sum-in-the-proof)
gives the same sampling cost as in Bed 17, including the
old weight zero at frequency zero. The new term (3) is evaluated
separately without that approximation. On a fixed ordinary unit
ball of \(F\) with the four bounds \(\le C\) of Bed 17 the
first-moment sampling cost in (5) is at most \(C^2 E_{\rm samp}\).

Once \(S\) contains all primes below \(v/u\), (4)–(5) give
operator error in ordinary coordinates
\(O_{F,q}((1+\log k)/k)\), or \(O_{F,q}(1/k)\) at a fixed
base supporting the window. Indeed \(1-\tau_{p,r}\le
(r+1/(p-1))/(k+1)\), and \(\sum d_p\le\log(\prod_{p\mid B}p)/(k+1)\).
For a reference minimum \(\lambda>0\) divide by \(\lambda\)
for the relative error \(\eta\). The limit is the complete
Bed 09 form, including the pole. These comparisons use no
zero-line hypothesis. For general strict positivity on fixed
independent spans use the corresponding GRH as in
[Bed 14 §1](../14-dilation-metric/signs.md#1-strict-positivity-of-the-target-on-fixed-spans).
The modulation proof there also applies to even waves and the
pole contributes a bounded term on any fixed support.

## Controlling unprojected motion

The regulator in (2) is needed for an operator estimate. Write
\(u_*\) for the constant unit vector of length \(P\). Then
\[
 \lambda_R\|\Pi u_*\|_0^2\le H_R+2h,\qquad
 \lambda_R\|\Pi e^{-A}u_*\|_0^2\le H_R+2h H_R^2.
\]
Use the same unit-class average as in (4), now with the indicator
of \(I_R\) and with \(x^{-2}{\bf1}_{I_R}\). Their integrals are
\(H_R-H_R^{-1}\) and variations are \(2,2H_R^2\), respectively.
The rank-one factorization therefore gives
\[
             \|B_0+B_0^*\|\le 4H_R                             \tag{6}
\]
eventually. This bound holds on all translates. The correction
is built into the meter **before** absolute values or residuals
are measured. No desired packet span is projected onto in the
motion test.

Here is the effect on [Bed 18](../18-rational-clock/REPORT.md).
At fixed \(q\) replace the graph bound \(b_R\) there by
\(b_R+\log q+4H_R\). The extra conductor cost follows from the
disjoint shells just computed, and (6) charges the remaining term
in ordinary norm. Since \(|S|=O(\log k)\) this bound is still
\(O_q(\sqrt{\log k}\log(2\log k))\). Word and time estimates
(4), (8)–(12) of Bed 18 follow by the same graph interpolation
on the full blocks. For the spectral schedule also require
\(e^{n+2}\le H_R\), which holds eventually at each fixed \(n\)
on increasing cofinal sequences. On those windows (4) costs
\(e^{O(n)}h\), and (5) retains the uniform constants of Bed 18
since the pole evaluations grow at most \(e^{O(n)}\).
Thus the paired trials (13), whitening, conditioning test and
extended resolvent theorem (19) hold in each fixed sector under
its GRH. Different-record estimates require the enlarged endpoint
bound when using this new positive norm. The separated construction
can again prescribe the bases before the depths. For the moving
scalar procedure of Bed 19 with this meter restrict its probe
length additionally to \(L+1\le\log H_R\). Each fixed length is
eventually available. Here the inverse weight in (2) always uses
the canonical height, independent of the scalar being removed.
