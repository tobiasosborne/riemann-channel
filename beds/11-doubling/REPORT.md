# Doubling by a rotation at the principal level

**Result for [test 1](../10-lift-tests/REPORT.md#1-can-the-lift-couple-disjoint-orders).** There is a metric variation on the image of the actual chain with the required limiting overlap. It uses integral translates of a fixed-weight Poincaré column. The operation coupling the disjoint packets is a single right translation on the last automorphic forms. It exchanges two noncommuting unipotent subgroups of the finite level group. We vary the size of the character components before and after this translation. On the two packets the derivative is positive definite, with a uniform lower bound. No zero-line assumption is needed.

This is a **derived Archimedean metric**. In the unchanged terminal norm the two columns constructed below are orthogonal. The heights, the rule for encoding a packet by unipotent characters, and the selection of four rows are specified choices. The chain does not come with a uniqueness assertion for them. The result uses the actual chain's level symmetry, central projection, nonvanishing and simultaneous integrality. It does not evaluate the individual Rallis eigenvalues. The paper proof uses the pinned declarations described in [the geometric argument](geometry.md).

## 1. Prescription, before comparison

Use \(q_0=18480\), \(d_0=9239\) (prime by trial division through 96). These satisfy the [parameter conditions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L58-L74). Take any admissible record with \(x\ge e\). There are such records at every sufficiently large integer \(x\) by [`eventually_exists_data`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906). Put
\[
 s=\texttt{towerExp},\quad k=s+6,\quad B=q_2=(q_0 d_0)^k,
 \qquad P=\texttt{levelPrime 0},\qquad B^2\mid P-1 .
\]
These are [the modulus of the record](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L173-L182) and [its level prime](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L139-L148). The same proof works with `levelPrime 1`. The rank and size inequalities used below are verified in §4.

**The columns.** Use the seed and four rows in [geometry §§1–3](geometry.md). Thus \(v\ne0\) is the integral sum (G3) of translates, \(X(t)v\) has \(Z(1)\)-eigenvalue \(e^{2\pi i t/P}\), and \(W\) interchanges \(X\) and \(Z\) up to sign. Write \(M=\#\{a:a\mid B,\ a>0\}\), \(\mu=|(\mathbb Z/B)^\times|/B\). For a function on the positive half-line put \(f^-(u)=\operatorname{sgn}(u)f(|u|)/\sqrt2\). Our encoding in the domain of the chain is
\[
 Y(f)=\frac{P^{-1/4}}{\sqrt{M\mu}}
   \sum_{a\mid B}\ \,\sum_{\substack{0<|n|<P/2\\(n,B)=1}}
       \chi(n) f^-(n/\sqrt P) X(n/a)v .
 \tag{1}
\]
Here and below divisors are positive, and the quotient in \(X\) is in \(\mathbb F_P\). Take \(\Theta_\xi Y(f)\) with \(\xi=1\), or any one twist throughout. Formula (1) is linear, with the same map for both packets and all their superpositions. The record's own dilation \(D(a)^{-1}X(n)D(a)\) gives \(X(n/a)\). We average equally over all intermediate lattices between \(\mathbb Z\) and \(B^{-1}\mathbb Z\) in the parameter of \(X\), using the numerators prime to \(B\).

The order is read in the unipotent group through the integer parameter of its matrix entries. For an external resolution \(N\) the input can equally be reciprocal cells \(f(u)=\sum_j c_j u^{-1}\mathbf1_{[j/N,(j+1)/N)}(u)\). For \(f_r\) take \(c_j=\sqrt r\) on \(Nr\le j<2Nr\), zero elsewhere. Every integer \(N\ge1\) gives exactly the same columns for \(r=1,2\). This distinguishes the order resolution from the record and does not change highest weights.

**Character selection.** Use the given \(\chi(2)=i\) on the quotient modulo 5 of the record's [place group](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L275-L293). Pull it back along \((\mathbb Z/B)^\times\to(\mathbb Z/q_1)^\times\to(\mathbb Z/5)^\times\). It specifies the function on unit residues taking value 1 at 1 and transforming by \(\chi\) under multiplication. The odd extension uses its value at \(-1\). This sector is independent of the automorphic twist \(\xi\).

Here is an implementation on the columns. For the centered label \(n\) the eigenvalue of \(Z((1-P)/B)\) is
\[
             e^{-2\pi i n/B} e^{2\pi i n/(BP)} .
\]
The nearest \(B\)-th root reads off \(n\bmod B\) exactly. Keep the unit residues. For an explicit character projection, partition each of the positive and negative centered integers into consecutive blocks of length \(B\), possible since \(2B\mid P-1\). Multiplication by a unit \(u\) on the residues permutes each block. It is implemented there by \(X(n'-n)\) on the \(n\)-eigenspace, where \(n'\equiv un\pmod B\) in the block. On the span of the \(X(n)v\) these are integral basis permutations \(R_u\), also expressible using the spectral projections of \(Z\). Acting on the sum of the vectors with residue 1 by \(\sum_u\chi(u) R_u\) selects the \(\bar\chi\)-eigenspace for this pushforward action and gives coefficients \(\chi(n)\). Now apply the real envelope and the dilations in (1). The resulting rule is independent of how the complete residue blocks were grouped. It does not require a homomorphism from \(\mathbb F_P^\times\) given by reducing its representatives modulo 5.

**Integral representatives.** Let \(C_P=\operatorname{lcm}(1,\ldots,(P-1)/2)\). For the two packets use the actual columns
\[
 y_r=\sum_{a\mid B}\sum_{\substack{r\sqrt P\le|n|<2r\sqrt P\\ (n,B)=1}}
           \chi(n)\sqrt r\,(C_P/n) X(n/a)v .
 \tag{2}
\]
All coefficients are algebraic integers. Thus \(y_r\in I\) in the notation of [geometry §1](geometry.md#1-the-module-on-which-to-operate), including at the level prime and at every twist allowed at each embedding. The common real multiplier taking \(y_r\) to \(Y(f_r)\) is \(P^{1/4}/(C_P\sqrt{2M\mu})\). Equivalently keep (2) fixed and multiply the pairing by the square of this multiplier. Complex combinations are taken in the complex span of these integral columns. There is no small-height claim for the clearing integer.

**The metric.** On the \(Z\)-character with label \(j/B\), \(|j|<P/2\), use the log size
\[
 A(j/B)=\log\frac{|j|}{B\sqrt P}
    +\lim_{m\to\infty}
     \operatorname{mean}_{c\bmod B^m,\ c\equiv j\bmod B^2}
                      \log\frac{B}{\gcd(c,B^m)}                         \tag{3}
\]
for \(j\ne0\), and leave the zero character unchanged, \(A(0)=0\). The first term is the length of the shortest lift of the label in the parameter lattice \(B^{-1}\mathbb Z\) modulo \(P B^{-1}\mathbb Z\), in units \(\sqrt P\), in logarithms. For the second, \(\gcd(c,B^m)\) is the index of the subgroup generated by \(c\) in the cyclic quotient. Average the log size over all finer representatives of the residue seen by the dual pairing. The limit has a finite evaluation in [sampling §1](sampling.md#1-two-sizes-from-the-same-label). The modulus \(B^2\) and the equal length units on the two sides are explained by the exact commutator phase [(S4)](sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient). This prescription uses integer indices and the record, with no arithmetic response coefficients as parameters.

Transport \(A_Z=\sum A(t) E_t\) and the rotation \(W\) to the lifted image by (G1). In the original terminal pairing measure
\[
 \widetilde G_{rs}=\frac{1}{\|\Theta_\xi v\|^2}
 \left.\frac{d}{dz}\right|_{z=0}
 \left\langle U_z\Theta_\xi Y(f_r),U_z\Theta_\xi Y(f_s)\right\rangle,
 \qquad U_z=e^{zA_Z/2} W e^{zA_Z/2}.                                 \tag{4}
\]
The subscript \(s\) here is a packet scale. The vectors and integral modules stay fixed. Only the complex metric changes. At \(z=0\) it is the actual terminal metric. Equation (G5) gives an exact way to compute (4) independent of the seed, rows, successful choice of place over \(P\) and twist. This use of symmetry matters. With \(W\) omitted there is no mixed entry, and without the primitive label argument even the nonzero central character used to encode (1) would require proof.

## 2. Passing from the measured pairing to an integral

Write \(S=\{p:p\mid B\}\), \(m_p=v_p B\), \(\ell_p=m_p+1\), and let \(\chi_p\) be the given unit character at 5 and trivial at the other primes. On \(\mathbb Q_p\) with \(\mathbb Z_p\) of measure one set
\[
 e_p(x)=(1-p^{-1})^{-1/2}\mathbf1_{\mathbb Z_p^\times}(x)\chi_p(x).
\]
For the proof only, on \(\mathbb R\times\prod_{p\in S}\mathbb Q_p\) form
\[
 g_f(t,x)=M^{-1/2}\sum_{a\mid B} f^-(at)\prod_{p\in S}e_p(a x_p).
 \tag{5}
\]
This is supported on \(B^{-1}\prod\mathbb Z_p\) at the finite places and constant on the cosets modulo \(B\prod\mathbb Z_p\), since 5 divides \(B\). The valuations select at most one divisor on each coset. Each resulting real function has supremum at most 1, variation at most 4 and integral of the absolute value at most 4 for our packets. Indeed \(M\mu=\prod_{p\mid B}\ell_p(1-1/p)\ge1\), and the two monotone pieces have lengths at most 2 each. Their supports lie in \(1/B\le|t|\le4\).

Evaluate on \(x_p=j/B\) at every finite place and \(t=j/(B\sqrt P)\). The condition is precisely \(j=(B/a)n\) with \((n,B)=1\), and the coefficient after multiplying by \(P^{-1/4}\) is the one in (1). The support has \(|j|<4B\sqrt P<P/2\), so there are no collisions. This also proves orthogonality of the two unvaried columns and vanishing of the position part of their mixed derivative.

By [the sampling lemma (S3)](sampling.md) and (G5), every entry of (4) differs by at most
\[
                 E=10^4 B^4 (1+\log P)^2/\sqrt P                       \tag{6}
\]
from the pairing of (5) with log size at all the indicated places, plus that of its additive Fourier transform with the dual log size. In this comparison only, the finite residue pairing has become the local Fourier transforms. It arose from \(W\) acting on the image of the entire chain.

## 3. Evaluation of the integral

We give details to separate the evaluation from the prescription. This calculation uses the mechanism of [Bed 07 §§3–4](../07-theta-overlap/proof.md#31-the-finite-places-in-7) with unequal box sides. The real integral can be done without Mellin inversion.

### Finite places

For a fixed \(p\) let \(e_i(x)=p^{-i/2}e_p(p^i x)\). These are orthonormal by their valuation supports. Each summand of (5), apart from \(M^{-1/2}\), is the tensor of \(a^{1/2} f^-(at)\) and the \(e_{v_p a}\), times \(\chi_5(a/5^{v_5 a})\). Common dilations preserve each local sum of log size in position and in frequency, as the two log shifts cancel.

At 5 the Fourier transform of \(e_0\) is supported on valuation \(-1\). At lower valuations integrate on cosets modulo 5 and at higher ones sum a nontrivial unit character. Thus the Fourier supports for \(e_i\) have valuation \(i-1\). The local answer is \(\log 5\) times the identity, by Fourier isometry and the position valuation \(-i\).

For any other \(p\), write \(u=1/p\), \(d_p=1-u\). The transform of the unit shell is
\[
 \widehat e_0(y)=d_p^{-1/2}(\mathbf1_{\mathbb Z_p}(y)-u\mathbf1_{p^{-1}\mathbb Z_p}(y)).
\]
Its squared mass at valuation \(-1\) is \(u\) and its nonnegative valuation moment is \(d_p^2\sum_{j\ge0}ju^j=u\). The diagonal log sum is zero. For \(i>0\), \(\widehat e_i(y)=p^{i/2}\widehat e_0(p^{-i}y)\) is supported in \(\mathbb Z_p\), where \(\widehat e_0=\sqrt{d_p}\). Since \(\int\widehat e_0=0\) and \(\int v_p(y)\widehat e_0(y)\,dy=1/\sqrt{d_p}\) by the displayed formula, the Fourier valuation cross moment is \(p^{-i/2}\). The position cross moment vanishes.

In the tensor sum, a log operator at one place can only change that coordinate. For a forward increment \(i\) the real overlap contributes \(p^{i/2}\int\bar f(x)g(p^i x)\,dx\), cancelling the previous power. The phase quotient is \(\chi(p^i)\), and the fraction of starting divisors is \((1-i/\ell_p)_+\). There is no diagonal packet overlap after such a shift. In the directed mixed entry only 2 and 3 contribute, with integrals \(1/(2\sqrt2)\) and \(1/(6\sqrt2)\), and there is no backward overlap. The finite answer on both diagonals is \((\log 5)/2\) and in slot \((1,2)\) it is
\[
     -i\left[\left(1-\ell_2^{-1}\right)\alpha
                  -\left(1-\ell_3^{-1}\right)\beta\right],\qquad
 \alpha=\frac{\log2}{2\sqrt2},\quad \beta=\frac{\log3}{6\sqrt2}.       \tag{7}
\]

### Real place

The other factors enforce the same divisor in both slots. Common real dilation cancels out of the log sum. For the odd extensions, the position contribution is \(\int_0^\infty\bar f g\log x\,dx\). The frequency contribution is
\[
 -(\gamma_{\rm E}+\log(2\pi))\langle f,g\rangle
 +\lim_{a\downarrow0}\left[
 -\log a\,\langle f,g\rangle
 -\frac12\iint_{|x-y|>a}\frac{\bar f(x)g(y)}{|x-y|}\,dx\,dy
 +\frac12\iint\frac{\bar f(x)g(y)}{x+y}\,dx\,dy\right]                \tag{8}
\]
on the positive quadrant. To see the normalization, use
\(\log|t|=\int_0^\infty(e^{-u}-e^{-u|t|})\,du/u\) on the Fourier side. Cutting the integral below \(2\pi a\) is justified by domination by \(|\log|t||\) times the product of transforms, bounded near zero apart from the log and \(O(\log|t|/t^2)\) at infinity. Plancherel gives the scalar \(\int_{2\pi a}^\infty e^{-u}du/u=-\gamma_{\rm E}-\log(2\pi a)+o(1)\) by integration by parts and \(\Gamma'(1)=-\gamma_{\rm E}\). The transform of \(e^{-u|t|}\) is \(2u/(u^2+4\pi^2 x^2)\), giving the convolution kernel \(\arctan(|x|/a)/(\pi |x|)\). Its difference from \(\mathbf1_{|x|>a}/(2|x|)\) is an integrable rescaling of a function of integral zero by \(\arctan t+\arctan(1/t)=\pi/2\). Thus the difference paired against the bounded continuous correlation tends to zero. Splitting the signs gives (8).

For \(f_1\), half the same-sign double integral is
\(\int_1^{2-a}x^{-2}\log((2-x)(x+a)/(2a))\,dx\) by integrating \(y>x+a\). Combining with the position term and the opposite signs leaves, in addition to the scalar in (8),
\[
 \int_1^2\frac{1}{x^2}\left[\log\frac2{2-x}
                   +\frac12\log\frac{2(x+1)}{x+2}\right]dx
       =\tfrac72\log 2-\tfrac32\log3 .
\]
Use \(u=1/x\) to integrate logarithms of linear factors. The diagonal for \(f_2\) is identical by dilation. In the mixed entry only the two integral kernels survive. The corner at \(x=y=2\) is integrable. Integrating \(x\) first and putting \(u=1/y\) gives
\[
 -\sqrt2\int_1^2\int_2^4\frac{dy\,dx}{y(y^2-x^2)}
 =-\frac1{\sqrt2}\int_{1/4}^{1/2}
      \log\frac{(1+2u)(1-u)}{(1-2u)(1+u)}\,du
 =-\frac{\log(5^5/3^6)}{4\sqrt2}.                                    \tag{9}
\]

## 4. Error, sign and doubling

Define the following numbers **from the evaluation**,
\[
 d=\tfrac12\left(\log\frac{320}{27\pi}-\gamma_{\rm E}\right),\qquad
 z=-\frac{\log(5^5/3^6)}{4\sqrt2}-i(\alpha-\beta),\qquad
 D_k=\frac{\beta}{k+1}-\frac{\alpha}{4k+1}.
\]
Since \(\ell_2=4k+1\), \(\ell_3=k+1\), (6)–(9) give the entrywise theorem
\[
 |\widetilde G_{rr}-d|\le E,\quad r=1,2,
 \qquad |\widetilde G_{12}-(z-iD_k)|\le E.                            \tag{10}
\]
All estimates are uniform over admissible choices. In fact the [record inequalities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L99-L148) give row rank at least \(x^5\), \(k\ge28\), \(2^s\ge x^{11}\), \(s\le32\log x\), \(\log b\ge10^{12}\log x\) and \(P\ge b^{10}\). In particular \(B\le x^{760}\) since \(\log(q_0d_0)<20\). Thus \(h<1/16\) as used above and \(E\le x^{-10^{12}}\), using \((1+\log P)^2\le P^{1/4}\) in this range.

We have \(0<D_k<\beta/(k+1)<0.005\), \(d>0.375\), \(|z|<0.283\) by elementary log bounds (see also [the rational comparison](../10-lift-tests/bounds.md#1-doubling-and-the-grid-obstruction)). Therefore the smaller eigenvalue is at least \(d-|z|-D_k-2E>0.08\). This proves the sign of (4) on the full two-dimensional span, independently of GRH. For \(c_R=|\widetilde G_{12}|/\sqrt{\widetilde G_{11}\widetilde G_{22}}\) the denominator lies between \(d-E\) and \(d+E\). Consequently
\[
 \left|c_R-\frac{|z-iD_k|}{d}\right|\le 6E,\qquad
 \boxed{\displaystyle
 \left|c_R-\frac{|z|}{d}\right|\le
     6x^{-10^{12}}+\frac{\beta}{d(11\log_2 x+7)} .}
\]
In particular the limit is \(0.75165604747898\ldots\), precisely the required absolute overlap. The leading signed error is
\((\alpha-\beta)(\beta-\alpha/4)/(d|z| k)+O(k^{-2})\) by expanding the modulus. The unipotent character order, the residue size rule and the first variation are extra choices on the available lifted data. This proves existence for the variation option in test 1 only.
