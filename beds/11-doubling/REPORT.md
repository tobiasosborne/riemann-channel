# Doubling by a rotation at the principal level

**Result for [test 1](../10-lift-tests/REPORT.md#1-can-the-lift-couple-disjoint-orders).** There is a metric variation on the image of the actual chain with the required limiting overlap. It uses integral translates of a fixed-weight Poincaré column. The operation coupling the disjoint packets is a single right translation on the last automorphic forms. It exchanges two noncommuting unipotent subgroups of the finite level group. We vary the size of their character components using only angular distances and finite orders. The resulting normalized overlap tends to \(0.75165604747898\ldots\). On the two packets the derivative is positive definite, with a uniform lower bound. No zero-line assumption is needed.

This is a **derived Archimedean metric**. In the unchanged terminal norm the two columns constructed below are orthogonal. The heights, the rule for encoding a packet by unipotent characters, and the selection of four rows are specified choices. The chain does not come with a uniqueness assertion for them. The result uses the actual chain's level symmetry, central projection, nonvanishing and simultaneous integrality. It does not evaluate the individual Rallis eigenvalues. The paper proof uses the pinned declarations described in [the geometric argument](geometry.md).

**What the overlap tests.** The limiting ratio depends on the scalar normalization of the *family* of metrics. The mixed derivative relative to the original column lengths gives a second prediction that survives this freedom. See [the normalization check](#41-what-survives-a-scalar-change-of-metric).

## 1. Prescription, before comparison

Use \(q_0=18480\), \(d_0=9239\) (prime by trial division through 96). These satisfy the [parameter conditions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L58-L74). Take any admissible record with \(x\ge e\). There are such records at every sufficiently large integer \(x\) by [`eventually_exists_data`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906). Put
\[
 s_0=\texttt{towerExp},\quad k=s_0+6,\quad B=q_2=(q_0 d_0)^k,
 \qquad P=\texttt{levelPrime 0},\qquad B^2\mid P-1 .
\]
These are [the modulus of the record](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L173-L182) and [its level prime](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L139-L148). The same proof works with `levelPrime 1`. The rank and size inequalities used below are verified in §4.

**The columns.** Use the seed and four rows in [geometry §§1–3](geometry.md). Thus \(v\ne0\) is the integral sum (G3) of translates, \(X(t)v\) has \(Z(1)\)-eigenvalue \(e^{2\pi i t/P}\), and \(W\) interchanges \(X\) and \(Z\) up to sign. Write \(M=\#\{a:a\mid B,\ a>0\}\), \(\mu=|(\mathbb Z/B)^\times|/B\). For a function on the positive half-line put \(f^-(u)=\operatorname{sgn}(u)f(|u|)/\sqrt2\). Our encoding in the domain of the chain is
\[
 Y(f)=\frac{P^{-1/4}}{\sqrt{M\mu}}
   \sum_{a\mid B}\,\sum_{\substack{0<|n|<P/2\\(n,B)=1}}
       \chi(n) f^-(n/\sqrt P) X(n/a)v .
 \tag{1}
\]
Here and below divisors are positive, and the quotient in \(X\) is in \(\mathbb F_P\). Take \(\Theta_\xi Y(f)\) with \(\xi=1\), or any one twist throughout. Formula (1) is linear, with the same map for both packets and all their superpositions. The record's own dilation \(D(a)^{-1}X(n)D(a)\) gives \(X(n/a)\). We average equally over all intermediate lattices between \(\mathbb Z\) and \(B^{-1}\mathbb Z\) in the parameter of \(X\), using the numerators prime to \(B\).

The order is read in the unipotent group through the integer parameter of its matrix entries. For an external resolution \(N\) the input can equally be reciprocal cells \(f(u)=\sum_j c_j u^{-1}\mathbf1_{[j/N,(j+1)/N)}(u)\). For \(f_r(u)=\sqrt r\,u^{-1}\mathbf1_{[r,2r)}(u)\) take \(c_j=\sqrt r\) on \(Nr\le j<2Nr\), zero elsewhere. Every integer \(N\ge1\) gives exactly the same columns for \(r=1,2\). This distinguishes the order resolution from the record and does not change highest weights.

**Character selection.** Use the given \(\chi(2)=i\) on the quotient modulo 5 of the record's [place group](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L275-L293). Pull it back along \((\mathbb Z/B)^\times\to(\mathbb Z/q_1)^\times\to(\mathbb Z/5)^\times\). It specifies the function on unit residues taking value 1 at 1 and transforming by \(\chi\) under multiplication. The odd extension uses its value at \(-1\). This sector is independent of the automorphic twist \(\xi\).

Here is an implementation on the columns. For the centered label \(n\) the eigenvalue of \(Z((1-P)/B)\) is
\[
             e^{-2\pi i n/B} e^{2\pi i n/(BP)} .
\]
The nearest \(B\)-th root reads off \(n\bmod B\) exactly. Keep the unit residues. For an explicit character projection, partition each of the positive and negative centered integers into consecutive blocks of length \(B\), possible since \(2B\mid P-1\). Multiplication by a unit \(u\) on the residues permutes each block. It is implemented there by \(X(n'-n)\) on the \(n\)-eigenspace, where \(n'\equiv un\pmod B\) in the block. On the span of the \(X(n)v\) these are integral basis permutations \(R_u\), also expressible using the spectral projections of \(Z\). Acting on the sum of the vectors with residue 1 by \(\sum_u\chi(u) R_u\) selects the \(\bar\chi\)-eigenspace for this pushforward action and gives coefficients \(\chi(n)\). Now apply the real envelope and the dilations in (1). The resulting rule is independent of how the complete residue blocks were grouped. It does not require a homomorphism from \(\mathbb F_P^\times\) given by reducing its representatives modulo 5.

Here the permutations preserve the integer span of the displayed translates. We make no claim that the normalized character projectors preserve the full simultaneous lattice. Integrality of the packet representatives follows directly from the next formula.

**Integral representatives.** Let \(C_P=\operatorname{lcm}(1,\ldots,(P-1)/2)\). For the two packets use the actual columns
\[
 y_r=\sum_{a\mid B}\sum_{\substack{r\sqrt P\le|n|<2r\sqrt P\\ (n,B)=1}}
           \chi(n)\sqrt r\,(C_P/n) X(n/a)v .
 \tag{2}
\]
All coefficients are algebraic integers. Thus \(y_r\in I\) in the notation of [geometry §1](geometry.md#1-the-module-on-which-to-operate), including at the level prime and at every twist allowed at each embedding. The common real multiplier taking \(y_r\) to \(Y(f_r)\) is \(P^{1/4}/(C_P\sqrt{2M\mu})\). Equivalently keep (2) fixed and multiply the pairing by the square of this multiplier. Complex combinations are taken in the complex span of these integral columns. There is no small-height claim for the clearing integer.

**The metric.** For each eigenvalue \(\lambda\) of \(Z(1/B)\) take the nearest \(B^2\)-th root of unity \(\eta\), its order \(o\), and the shorter circular distance \(d_{\rm cyc}(\lambda,\eta)\) in cycles (one turn has length 1). Use the weight
\[
 A=\log\big(\sqrt P\,o\,d_{\rm cyc}(\lambda,\eta)\big)                  \tag{3}
\]
on this eigenspace and weight zero for \(\lambda=1\). Equivalently, measure the distance of \(\lambda^o\) from 1 in the equal units of the two order-\(P\) directions. Divide this distance by \(P^{-1/2}\) and take the logarithm. This square-root scale is the self-dual spacing for a pairing \(\exp(2\pi i nt/P)\) with the same units on both axes.

Indeed, write the \(Z(1)\)-label as \(j/B\) with \(|j|<P/2\). Since \(B^{-2}\equiv(1-P)/B^2\pmod P\),
\[
 \lambda=\exp(-2\pi i j/B^2)\exp(2\pi i j/(B^2P)).
\]
The first factor is uniquely nearest, and \(o=B^2/\gcd(j,B^2)\). This is also the order of the actual dilation \(D(\omega)^j\) for any \(\omega\in\mathbb F_P^\times\) of order \(B^2\). The action of this torus on the orbit span \(U\) in [geometry §1](geometry.md#1-the-module-on-which-to-operate) is faithful, since conjugation takes \(X(1)\) to \(X(a)\) and the translates of \(v\) are orthogonal. Thus the finite rule for \(j\ne0\) is
\[
 A(j/B)=\log\frac{|j|}{B\sqrt P}+\log\frac{B}{\gcd(j,B^2)} .
 \tag{3a}
\]
Here \(\gcd(j,B^2)\) is the index of the subgroup generated by the nearest root in the group of \(B^2\)-th roots. The prescription needs no limiting heights, local response coefficients or reference matrix.

Transport \(A_Z=\sum A(t) E_t\) and the rotation \(W\) to the lifted image by (G1). In the original terminal pairing measure
\[
 \widetilde G_{rs}=\frac{1}{\|\Theta_\xi v\|^2}
 \left.\frac{d}{dz}\right|_{z=0}
 \left\langle U_z\Theta_\xi Y(f_r),U_z\Theta_\xi Y(f_s)\right\rangle,
 \qquad U_z=e^{zA_Z/2} W e^{zA_Z/2}.                                 \tag{4}
\]
The vectors and integral modules stay fixed. Only the complex metric changes. At \(z=0\) it is the actual terminal metric. Equation (G5) gives an exact way to compute (4) independent of the seed, rows, successful choice of place over \(P\) and twist. This use of symmetry matters. With \(W\) omitted there is no mixed entry, and without the primitive label argument even the nonzero central character used to encode (1) would require proof.

## 2. Passing from the measured pairing to an integral

Write \(S=\{p:p\mid B\}\), \(m_p=v_p B\), \(\ell_p=m_p+1\), and let \(\chi_p\) be the given unit character at 5 and trivial at the other primes. On \(\mathbb Q_p\) with \(\mathbb Z_p\) of measure one set
\[
 \varphi_p(x)=(1-p^{-1})^{-1/2}\mathbf1_{\mathbb Z_p^\times}(x)\chi_p(x).
\]
For the proof only, on \(\mathbb R\times\prod_{p\in S}\mathbb Q_p\) form
\[
 g_f(t,x)=M^{-1/2}\sum_{a\mid B} f^-(at)\prod_{p\in S}\varphi_p(a x_p).
 \tag{5}
\]
This is supported on \(B^{-1}\prod\mathbb Z_p\) at the finite places and constant on the cosets modulo \(B\prod\mathbb Z_p\), since 5 divides \(B\). The valuations select at most one divisor on each coset. Each resulting real function has supremum at most 1, variation at most 4 and integral of the absolute value at most 4 for our packets. Indeed \(M\mu=\prod_{p\mid B}\ell_p(1-1/p)\ge1\), and the two monotone pieces have lengths at most 2 each. Their supports lie in \(1/B\le|t|\le4\).

Evaluate on \(x_p=j/B\) at every finite place and \(t=j/(B\sqrt P)\). The condition is precisely \(j=(B/a)n\) with \((n,B)=1\), and the coefficient after multiplying by \(P^{-1/4}\) is the one in (1). The support has \(|j|<4B\sqrt P<P/2\), so there are no collisions. This also proves orthogonality of the two unvaried columns and vanishing of the position part of their mixed derivative.

Write \(\beta^\circ_\lambda=\log(B/\gcd(\lambda,B^2))\) for the residue term in (3a). By [the sampling lemma (S3)](sampling.md) and (G5), every entry of (4) differs by at most
\[
                 E=10^4 B^4 (1+\log P)^2/\sqrt P                       \tag{6}
\]
from (S2) with the finite residue weights \(\beta^\circ\). For the evaluation first use the conditional means \(\beta_\lambda\) of (S1). With those weights (S2) is the pairing of (5) with log size at all the indicated places, plus that of its additive Fourier transform with the dual log size. In this comparison only, the finite residue pairing has become the local Fourier transforms. It arose from \(W\) acting on the image of the entire chain. We will retain the entire difference between the two residue weights.

## 3. Evaluation of the integral

We give details to separate the evaluation from the prescription. This calculation uses the mechanism of [Bed 07 §§3–4](../07-theta-overlap/proof.md#31-the-finite-places-in-7) with unequal box sides. The real integral can be done without Mellin inversion.

### Finite places

For a fixed \(p\) abbreviate the normalized dilates by \(e_i(x)=p^{-i/2}\varphi_p(p^i x)\). These are orthonormal by their valuation supports. Each summand of (5), apart from \(M^{-1/2}\), is the tensor of \(a^{1/2} f^-(at)\) and the \(e_{v_p a}\), times \(\chi_5(a/5^{v_5 a})\). Common dilations preserve each local sum of log size in position and in frequency, as the two log shifts cancel.

At 5 the Fourier transform of \(e_0\) is supported on valuation \(-1\). At lower valuations integrate on cosets modulo 5 and at higher ones sum a nontrivial unit character. Thus the Fourier supports for \(e_i\) have valuation \(i-1\). The local answer is \(\log 5\) times the identity, by Fourier isometry and the position valuation \(-i\).

For any other \(p\), write \(u=1/p\), \(d_p=1-u\). The transform of the unit shell is
\[
 \widehat e_0(y)=d_p^{-1/2}(\mathbf1_{\mathbb Z_p}(y)-u\mathbf1_{p^{-1}\mathbb Z_p}(y)).
\]
Its squared mass at valuation \(-1\) is \(u\) and its nonnegative valuation moment is \(d_p^2\sum_{j\ge0}ju^j=u\). The diagonal log sum is zero. For \(i>0\), \(\widehat e_i(y)=p^{i/2}\widehat e_0(p^{-i}y)\) is supported in \(\mathbb Z_p\), where \(\widehat e_0=\sqrt{d_p}\). Since \(\int\widehat e_0=0\) and \(\int v_p(y)\widehat e_0(y)\,dy=1/\sqrt{d_p}\) by the displayed formula, the Fourier valuation cross moment is \(p^{-i/2}\). The position cross moment vanishes. The log-size coefficient is therefore \(-p^{-i/2}\log p\), since \(\log|y|_p=-v_p(y)\log p\).

In the tensor sum, a log operator at one place can only change that coordinate. For a forward increment \(i\) the real overlap contributes \(p^{i/2}\int\bar f(x)g(p^i x)\,dx\), cancelling the previous power. The phase quotient is \(\chi(p^i)\), and the fraction of starting divisors is \((1-i/\ell_p)_+\). There is no diagonal packet overlap after such a shift. In the directed mixed entry only 2 and 3 contribute, with integrals \(1/(2\sqrt2)\) and \(1/(6\sqrt2)\), and there is no backward overlap. The finite answer on both diagonals is \((\log 5)/2\) and in slot \((1,2)\) it is
\[
     -i\left[\left(1-\ell_2^{-1}\right)\alpha
                  -\left(1-\ell_3^{-1}\right)\beta\right],\qquad
 \alpha=\frac{\log2}{2\sqrt2},\quad \beta=\frac{\log3}{6\sqrt2}.       \tag{7}
\]

**Correction for finite subgroup orders.** By (S1), \(\beta^\circ_\lambda-\beta_\lambda\) on a finite coset is
\[
               \sum_{p\mid B}\frac{\log p}{p-1}
                           \mathbf1_{p^{m_p}\mathbb Z_p}(x_p).
\]
It vanishes on the position support. In frequency the summand at 5 vanishes as well. At each other \(p\) the transform of \(e_i\) on this ball is the constant \(p^{i/2}\sqrt{d_p}\) for \(0\le i\le m_p\). Consequently the additional local matrix element in slots \(i,j\) is
\[
               (\log p)\,p^{-\ell_p+(i+j)/2}.
\]
This is a positive correction. Define
\[
 b_p=\frac{1-p^{-m_p}}{(p-1)\ell_p},\qquad
 C_k=\frac12\sum_{p\mid B,\,p\ne5}
                \frac{(1-p^{-\ell_p})\log p}{(p-1)\ell_p}.
\]
Summing the diagonal \(i=j\), with ordinary real norm squared \(1/2\), adds \(C_k\) to both diagonals. In the mixed slot only \(j=i+1\) at 2 or 3 remains, as in (7). Multiplying by the real factor \(\sqrt p\) gives the sum \(\ell_p^{-1}\sum_{i=0}^{m_p-1}p^{i+1-\ell_p}=b_p\) in place of the old edge fraction, with **positive** log sign. The addition to (7) is \(i(\alpha b_2-\beta b_3)\).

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
 D_k=\beta\left(\frac1{k+1}+b_3\right)
      -\alpha\left(\frac1{4k+1}+b_2\right).
\]
Since \(\ell_2=4k+1\), \(\ell_3=k+1\), (6)–(9) including the finite order correction give the entrywise theorem
\[
 |\widetilde G_{rr}-(d+C_k)|\le E,\quad r=1,2,
 \qquad |\widetilde G_{12}-(z-iD_k)|\le E.                            \tag{10}
\]
All estimates are uniform over admissible choices. In fact the [record inequalities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L99-L148) give row rank at least \(x^5\), \(k\ge28\), \(2^{s_0}\ge x^{11}\), \(s_0\le32\log x\), \(\log b\ge10^{12}\log x\) and \(P\ge b^{10}\). In particular \(B\le x^{760}\) since \(\log(q_0d_0)<20\). Thus \(h<1/16\) as used above and \(E\le x^{-10^{12}}\), using \((1+\log P)^2\le P^{1/4}\) in this range.

For clarity, \(0\le C_k<1/(k+1)\) since \(\sum_{p=2,3,7,11,9239}(\log p)/(p-1)<2\), and
\[
 |D_k|\le\frac{3\beta}{2(k+1)}+\frac{2\alpha}{4k+1}<\frac{0.4}{k+1}.
\]
Also \(d>0.375\), \(|z|<0.283\) by elementary log bounds (see also [the rational comparison](../10-lift-tests/bounds.md#1-doubling-and-the-grid-obstruction)). Before the positive finite order correction the mixed integral differs from \(z\) by at most \(\beta/(k+1)<0.005\), since \(0<\alpha/(4k+1)<\beta/(k+1)\). Thus the smaller eigenvalue after the correction and sampling is at least \(d-|z|-0.005-2E>0.08\). This proves the sign of (4) on the full two-dimensional span independently of GRH.

For \(c_R=|\widetilde G_{12}|/\sqrt{\widetilde G_{11}\widetilde G_{22}}\) the denominator lies between \(d+C_k-E\) and \(d+C_k+E\). Consequently
\[
 \left|c_R-\frac{|z-iD_k|}{d+C_k}\right|\le6E,\qquad
 \boxed{\displaystyle
 \left|c_R-\frac{|z|}{d}\right|\le
     6x^{-10^{12}}+\frac{4}{11\log_2 x+7} .}
\]
For the second bound use \((|D_k|+C_k)/d<4/(k+1)\). In particular the limit is \(0.75165604747898\ldots\), precisely the required absolute overlap. The leading signed error is
\[
 \frac1k\left[
    \frac{(\alpha-\beta)(3\beta/2-\alpha/2)}{d|z|}
    -\frac{|z|}{2d^2}\sum_{p\mid B,\,p\ne5}\frac{\log p}{(p-1)v_p(q_0d_0)}
           \right]+O(k^{-2})
\]
by expanding the modulus and denominator. All record dependence in the main term is through \(k\). The unipotent character order, the finite size rule and the first variation are extra choices on the available lifted data. This proves existence for the variation option in test 1 only.

### 4.1 What survives a scalar change of metric?

Write \(H_R(t)\) for the two-by-two matrix inside the derivative in (4), including division by \(\|\Theta_\xi v\|^2\), with t the real deformation parameter. Put \(H=H_R(0)\), so \(H_R'(0)=\widetilde G\). For (1) the unvaried metric satisfies
\[
 H_{12}=0,\qquad |H_{rr}-1/2|\le 8Bh,\qquad h=B/\sqrt P .
\]
Disjoint labels give the first statement. For the second, the ordinary squared norm of (5) is \(1/2\) by disjoint valuation shells and cancellation of the real and finite dilation factors. In each residue class the variation of \(|g_\lambda|^2\) is at most 8. The rectangular rule of [the sampling lemma](sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient) costs at most \(8h\) per class, with \(B^2\) classes of mass \(1/B\) each.

For any real a, replacing \(H_R(t)\) by \(e^{2at}H_R(t)\) leaves the unvaried form unchanged and sends its derivative to \(\widetilde G+2aH\). Thus the limiting diagonal becomes \(d+a\), while the mixed entry remains z. For \(a>|z|-d\) the limiting derivative is positive definite, and its normalized absolute overlap is \(|z|/(d+a)\). This ranges through \((0,1)\). Such a change would be a different prescription from the equal-unit rule (3). In particular, calibrating a on the desired overlap would empty that test of content.

A more discriminating quantity, at the fixed logarithmic speed in (3)–(4), is the derivative of the **normalized original** pairing. Since \(H_{12}=0\),
\[
 \left.\frac{d}{dt}\right|_{0}
 \frac{H_R(t)_{12}}{\sqrt{H_R(t)_{11}H_R(t)_{22}}}
 =\frac{\widetilde G_{12}}{\sqrt{H_{11}H_{22}}}
 \ \longrightarrow\ 2z .
\]
The normalized pairing cancels any positive common scalar function of t. The magnitude of this derivative also survives independent rephasing of the two states. Its prediction is \(2|z|=0.5641468618\ldots\). By (10) the complex error in the prescribed phases is at most
\[
 \frac{E+|D_k|+16|z|Bh}{1/2-8Bh}
\]
whenever \(8Bh<1/2\). This checks that the rotation produces a genuine mixed response even though the diagonal scale of the derivative is a choice. It does not establish uniqueness of the angular weights, the deformation speed or the packet encoding.

## 5. An integral version with smaller coefficients

There is also a way to avoid the large common multiple in (2). In the same sum replace \(C_P/n\) by
\[
              \operatorname{sgn}(n)\left\lfloor P/|n|\right\rfloor
\]
and replace \(C_P\) by \(P\) in the external multiplier. Equivalently, on the sampled reciprocal cells replace \(1/n\) by the indicated signed integer divided by \(P\), before combining the cells. This is a linear rule on the packet span. The integer counts positive multiples of \(|n|\) up to the order of the subgroup. Each coefficient of an \(X(n/a)v\) is now an algebraic integer with all conjugates of absolute value at most \(\sqrt P\), since \(|n|\ge r\sqrt P\). This bound is relative to the integral seed (G3).

After external normalization the change of either coefficient array in (G5) has norm at most \(\sqrt{8/\mu}/\sqrt P\). There are at most \(8M\sqrt P\) slots and the change per slot is at most \(P^{-3/4}/\sqrt{M\mu}\). Both old and new norms are bounded by \(\sqrt{8/\mu}\), since each coefficient has size at most \(P^{-1/4}/\sqrt{M\mu}\). By (3a), \(1\le |j|/\gcd(j,B^2)<P\) for \(j\ne0\), so \(\|A_Z\|\le(\log P)/2\). The operator in (G5) has norm at most \(\log P\). As \(\mu>1/5\), the extra error per entry is at most \(80\log(P)/\sqrt P\). With this added to (6), the coarse bound \(x^{-10^{12}}\), the sign and the overlap limit in §4 still hold.

## 6. Checks and scope

Run from the repository root with Python 3, NumPy and SciPy. The last command reads the public pinned archive in memory. It also accepts a local copy of that tar.gz as its sole argument.

~~~sh
python3 -B beds/11-doubling/checks/certificate.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/11-doubling/checks/rotation.py
python3 -B beds/11-doubling/checks/sources.py
~~~

[Saved output](checks/verify.out) records the following checks.

* [The rational certificate](checks/certificate.py) bounds the limit between \(0.751656047478980\) and \(0.751656047478981\), using the elementary log and arctangent intervals of [Bed 10](../10-lift-tests/checks/grid_bound.py). For the Euler constant let \(g_n=H_n-\log n-1/(2n)+1/(12n^2)-1/(120n^4)\), \(h_n=g_n+1/(252n^6)\). Then \(g_n<\gamma_{\rm E}<h_n\). In fact both sequences tend to that constant. Write the forward differences using \(H_{n+1}-H_n=1/(n+1)\), then replace \(n\) by a positive real \(x\). Their derivatives are respectively
\[
 -\frac{5x^2+5x+1}{30x^5(x+1)^5},\qquad
 \frac{63x^4+126x^3+98x^2+35x+5}{210x^7(x+1)^7}.
\]
  The differences tend to zero and so have positive and negative signs respectively.
* [The rotation check](checks/rotation.py) tests (G2)–(G5) with actual four-row matrices and their permutations in a regular representation where the rotated seed leaves the initial span. It integrates (S2) independently using all \(B^2\) residues, the cyclic Fourier transform and real quadrature. This agrees with (10), using the corresponding exponents, within \(10^{-11}\) for \(B=30,60,90,150\).
* The same script computes (1), (3), (G5) for three small congruent prime examples before scoring them. It checks the extra error bound of §5 separately. The largest observed entry discrepancy from the integral is about \(0.257\) at \(B=60,P=921601\). These examples have coarse sampling, far outside the record size bounds. A separate table evaluates the analytic main term (10) with the exponent pattern of the records. Neither table represents numerical evaluation of a full automorphic chain. The uniform error for actual records is proved in §4.
* For \(B=30,P=236701\), the rotation check also differences the finite metric at \(t=\pm10^{-5}\), with scalar offsets 0 and \(1/2\). Both the unnormalized derivative and the normalized complex response in §4.1 agree with their respective finite formulas to within \(10^{-7}\). The rational certificate bounds the limiting response magnitude separately.
* [The source check](checks/sources.py) verifies the revision, line ranges and named markers in the upstream files. It checks references only. The geometric inputs, including the existence of the short integral source and the primitive label vanishing, are used as stated in those sources.
