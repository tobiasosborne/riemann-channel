# Which two cutoffs does the divisibility count pair?

## One page for a physicist

**1. PROVED.** Give each place a positive weight. A *place* here is one of finitely many labels on which invertible residues act by multiplication. A prime power connects a source place to a target place. It contributes only when it is smaller than the source weight divided by the target weight. Moving to logarithms makes every such cutoff a difference of two scales. Fourier analysis on the finite group turns the sum over all places into a signed sum of quadratic forms. The vector in each form adds the square roots of the weights at each scale, with phases supplied by a character. A *character* is a multiplicative assignment of phases to the labels. The prime count compares the form for one character with the form for its quadratic twist, obtained by multiplying by a second character. **Both forms take the same vector.** There is also a parity sign and an equal-scale subtraction. Part B proves the identity, including the arithmetic background that must first be removed.

**2. READ IN THE LEAN.** The proof makes two different counts. In the first, each source uses its own weight. In the second, a selected set of sources all use a separate, long derivative order. The recorded weight takes exactly two values. The first count occurs in the common term of the upper and lower bounds. The determinant comparison cancels that term. The surviving count uses the long order and samples two ratios. Its two ratios share a source scale. The final inequality contains no entry pairing the two target scales with each other. See A.3–A.4 and C.1.

**3. PROVED.** Even an upper bound for the first count for **every** positive weight would only test differences between character sectors. The same perturbation of every kernel cancels identically, even if all their values at zero are fixed. Such a perturbation can make a two-by-two Gram matrix have a negative eigenvalue. Conversely, the Dirichlet theorem stipulated here gives positive kernels. It bounds the count for every weight by the extrema of explicit functions of one frequency, one per distinct primitive sector. These bounds are optimal given just the positive spectral masses. Parts C.2–C.4 give the scope of both assertions.

**4. CHECKED.** With four weights modulo eight the prime count is 106.582743. Independent truncated zero sums give 106.583321. On the square lattice the exact sigma derivative of order 401, after removing its period, contains 48 factors of three. Summing 401 divided by successive odd powers of three predicts 150.375. Summing over all positive powers predicts 200.5. Neither describes this derivative. The odd-power sum in the proof measures a particular local gain subject to partner and diagram conditions. Parts B.4 and E explain the tests.

## A. What is quantified in Lean?

**A.1 READ IN THE LEAN.** An example of the indices comes first. In the toy group of units modulo nine the labels are \(1,2,4,5,7,8\). Take the long-order sources \(A=\{1,4,7\}\), the high-weight places \(B=\{2,8\}\), weight 27 on \(B\) and 2 elsewhere. Use long order 108. From label 1, the integer 7 lands at \(-7=2\bmod9\). The short source of weight 2 cannot contribute. Even the long source gives zero here since \(108/7<27\). From label 4 the same integer lands at 8. From 7 it lands at 5 and contributes \((108/7-2)\log7\) for the quadratic character modulo seven. These numbers illustrate the definitions. The actual modulus is much larger.

The Lean sources below were read at revision `72fead102f663d5c7a407964a13dc0cf9d977207`, starting from `GUIDE.md`. File paths below abbreviate `grh/src/New/` unless they begin with `Lib/`, which starts under `grh/src/`. The declarations are statements or definitions unless explicitly identified as commentary. The inspection did not build the project. [Reading guide](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md)

In `Reduction/Data/FieldsAndPlaces.lean`, `Parameters` fixes a positive modulus \(q_0\) divisible by 18480 and a prime \(d\equiv q_0/2-1\bmod q_0\). In particular \(d\equiv7\bmod8\). The quadratic field is \(K=\mathbb Q(\sqrt{-d})\). Its character \(\xi(n)=(n/d)\) is \(+1\) on nonzero squares modulo \(d\), \(-1\) on nonsquares and zero on multiples of \(d\). A prime is called split, inert or ramified according as these values are \(+1,-1,0\). Adjoin a primitive \(q_1\)-th root of unity to \(K\) to get the field \(E\). A complex place identifies two conjugate embeddings of \(E\) in the complex numbers. Exactly one extends the chosen embedding of \(K\). Thus `algHom_eq_of_mk_eq`, `galOfPlace` and `placeMulEquiv` give the **full** unit group \(G=(\mathbb Z/q_1)^\times\). Residues \(u\) and \(-u\) are distinct. The element \(-1\) in this group inverts the root of unity while fixing \(K\).

Write \([n]\) for `placeOfInt`. It gives the unit residue of \(n\) if it exists, and the identity otherwise. The partner at exponent \(e\) and prime \(p\) is \([-p^e]\sigma\), the negative of the power *before* taking the place. This includes \([-1]\sigma\) at \(e=0\). Every prime dividing \(q_1\) splits by `chiK_eq_one_of_dvd`. Hence its powers have arithmetic weight zero. [Fields and places](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean) · [Partner definition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean)

**A.2 READ IN THE LEAN.** Here is the weight and place specification in `Reduction/Data/AdmissibleData.lean`, `Data`, `IsSparse` and the subsequent definitions. All logarithms are natural. The three scales \(x,x_1,b\) are positive integers with stored real logarithms. Write \(L=\log b\), \(a=xb\). Let \(m\) be the chain length, \(r\) the target rank, \(s\) the field exponent, \(k=r+1-m\) the source rank and \(t=5r\). Define
\[
 \ell_0=3^{\lfloor\log_3 s\rfloor+4},\qquad T=3\ell_0\,2^s,\qquad q_1=q_0T,\qquad f=|G|=T\varphi(q_0).
\]
Here \(\varphi(q)\) counts the units modulo \(q\). In this record \(s>0\). The type requires all of the following.

- \(\log L\ge10^{12}c_P,\ L^{100}\le x,\ x^{10^6}\le x_1,\ x_1^{10^6}\le b,\ (\log x_1)^6\le L\). The fixed constant \(c_P\) is `Parameters.constantBound` in the same file.
- \(m=2^{h+1}\in[\sqrt{x},2\sqrt{x}]\), \(s=22(h+1)\le32\log x\). The rank \(r\) is a positive power of three in \([x^5,3x^5]\). The integer \(q_1x_1\) divides \(b\).
- `aPlaces` is the entire class \(1\bmod q_0\), of size \(T\). `bPlaces` is a chosen subset of the class \(-1\bmod q_0\), of size between \(T/L\) and \(T\). Denote them by \(A,B\). They are disjoint. `weight_eq` specifies the function
  \[
  \kappa(\sigma)=b\quad(\sigma\in B),\qquad \kappa(\sigma)=a/x_1\quad(\sigma\notin B).
  \]
  Both are positive integer multiples of \(q_1\). At every \(A\)-place the weight is \(a/x_1\). `liftWeight` at step \(j\) is \(\kappa(\sigma)+(2j+1)r^8\).
- For each prime \(\ell\le kt\), remove the full power of \(\ell\) dividing \(q_1\) to get a modulus \(q'\). For \(0<i<j<\ell_0\), no three elements \(\sigma,\tau,\rho\in B\), repetitions allowed, obey \(\tau/\sigma=\pm\ell^i,\ \rho/\sigma=\pm\ell^j\bmod q'\). The signs are independent. This is the field `sparse`. The Behrend-style construction picks exponents from a large set with forbidden three-term relations, then maps them to residues. `Reduction/Data/Existence.lean`, `exists_three_term_free`, `exists_large_isSparse` and `eventually_exists_data` construct choices. Membership in that particular construction is not a field of `Data`.
- The weights also set the prime level. Put \(q_2=(q_0d)^{s+6}\). Two distinct primes \(p_0,p_1\in[b^{10},b^{11}]\) and the level prime \(N\) are \(1\bmod q_2^2\). Write \(M=p_0p_1\), \(\bar\kappa=\exp(f^{-1}\sum_\sigma\log\kappa(\sigma))\), and \(r_E=|\operatorname{disc}E|^{1/[E:\mathbb Q]}\) for the root discriminant. The allowed interval for \(\log N\) starts at \(m\log\bar\kappa+(m-1)\log(Mr_E/(2\pi))-\tfrac{15}{2}L\) and has width \(\sqrt L\). The record supplies algebraic integers with products with their conjugates equal to \(M\) in \(K\) and \(N\) in \(E\). Part D traces uses of these constraints. [Admissible data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean)

**A.3 READ IN THE LEAN.** Write \(u_+=\max(u,0)\). The von Mangoldt weight \(\Lambda(n)\) equals \(\log p\) if \(n=p^e,\ e\ge1\), and zero otherwise. Define \(\lambda(n)=\Lambda(n)(1-\xi(n))\). In `AdmissibleData.lean`, `primeSum` is
\[
 J(y,\sigma)=\sum_{1\le n\le a}\lambda(n)\,[y/n-\kappa([-n]\sigma)]_+ .
\]
In `UpperBound/Size/ShortColumns.lean`, `localPrimeSum`, `localPrimeSumTotal` and `gain` are respectively
\[
 J_p(y,\sigma)=v_p\sum_{e\in I_p}[y/p^e-\kappa([-p^e]\sigma)]_+,\quad
 F_p=\sum_\sigma J_p(\kappa(\sigma),\sigma),\quad
 g_p=m\left[\sum_{\sigma\in A}J_p(a,\sigma)+kF_p\right].
\]
Here \(v_p=1/2\) at \(p=d\), otherwise \(1\). The set \(I_p\) of positive exponents is empty at a split prime, odd at an inert prime and all positive integers at \(p=d\). Thus \(J=2\sum_p J_p\log p\) for \(y\le a\). One may restrict to primes below any integer \(U\ge\lceil x_1\rceil\), as in `UpperBound/Size/Estimates.lean`, `primeSum_eq_sum_localPrimeSum`. The factor 2 accounts for \(1-\xi(p^e)\), including at \(d\). [Local gain](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean)

Let \(\Omega=\exp(\mathrm{chowlaSelbergConst}(d))\,2\pi/r_E\), the positive period scale `bigOmega`. The named constant is \(\gamma_{\rm E}-\Re(L'(1,\xi)/L(1,\xi))\), where \(\gamma_{\rm E}\) is Euler's constant and \(L\) is the character's Dirichlet function defined in B.2. Put \(P=\sum_\sigma J(\kappa(\sigma),\sigma)\), \(J_A=\sum_{\sigma\in A}J(a,\sigma)\). Then `jetSize` is \(j_\infty(u)=\log(u!)+u\log(M/\Omega)\) for integer derivative order \(u\). `directionAmount` is \(\sum_\sigma j_\infty(\kappa(\sigma))-P\). `mainAmount` is \(mk\) times `directionAmount`. This records precisely where the all-places self-pairing enters.

**A.4 READ IN THE LEAN.** For \(Q=1,q_0\) put \(c_Q=\Re\,\mathrm{logDerivMean}(d,Q,1)\) and
\[
 R_Q(y)=\sum_{n\le y,\ n\equiv1\bmod Q}\lambda(n)(1/n-1/y)
                      -\log(y)/\varphi(Q)-c_Q .
\]
This is `Reduction/Zeros/PrimeError.lean`, `primeRemainder`. `logDerivMean` averages, over characters modulo \(Q\), the logarithmic derivative of `entireL` for the twist less that for the original character, subtracting 1 from the **sum** before division by \(\varphi(Q)\). The entire version removes the principal pole. Equivalently \(c_Q\) is the sector average of the constant differences in B.2. Define \(A_n=|A|,\ B_n=|B|\) and
\[
 R_* = a[B_n(R_{q_0}(x)-R_{q_0}(x_1))+A_n R_1(x_1)].
\]
In `Reduction/PrimeSums.lean` the definitions and identities are
\[
 \begin{aligned}
 \mathrm{mainPrimeSum}&=a(\log a-\log\bar\kappa+c_1),\\
 \mathrm{totalRemainder}&=J_A-A_n\,\mathrm{mainPrimeSum},\\
 J_A&=R_*+a[A_n(\log x_1+c_1)
                +B_n(\log x-\log x_1)/\varphi(q_0)],\\
 \mathrm{totalRemainder}&=R_* .
 \end{aligned}
\]
The third and fourth lines are `sum_aPlaces_primeSum` and `totalRemainder_eq`. For a contributing \(n\), the map \(\sigma\mapsto[-n]\sigma\) carries the class \(1\) onto \(-n\bmod q_0\). Exactly \(B_n\) partners have the high weight if \(n\equiv1\bmod q_0\), and none otherwise. Start with the low weight at all targets, then correct those \(B_n\) terms. This explains all three coefficients. Finally `Reduction/MainInequality.lean`, `star_inequality` states \(mR_*\le faL^5\) for every admissible record. The all-places count \(P\) has disappeared. [Prime sum identities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean) · [Final comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean)

**A.5 READ IN THE LEAN.** A *jet* evaluates a differential operator on a power series at the origin. The local theorem allows much more than the two-valued record. At each place choose any array of nonnegative integer column counts by height. For heights below the number \(N'\) of matrix rows, let \(h_\sigma\) count height-one columns, \(c_\sigma\) the other columns and \(l_\sigma\) their boxes. The definition counts a height-zero column in \(c_\sigma\) if supplied. For \(r_e(\sigma)=[-p^e]\sigma\), abbreviate \(r=r_e(\sigma)\) inside the sum. The exact exponent `predictedDivisibility` is
\[
 V=v_p\sum_{e\in I_p}\sum_\sigma
 \left[(h_\sigma/p^e-h_r-c_r)_+ +(l_\sigma/p^e-l_r)_+ -c_\sigma/p^e\right]
 -\frac{\mathbf1_{p=d}}2\sum_\sigma
 \left[\min(h_\sigma,h_{r_0(\sigma)}+c_{r_0(\sigma)})+c_\sigma+
                \min(l_\sigma,l_{r_0(\sigma)})\right].
\]
Even the definition accepts an abstract partner map. In the theorem the map belongs to the field. For height-one columns alone and an inert prime the positive part reduces exactly to that of the all-places count, with these column counts as weights.

Specifically `Derivatives/Divisibility/Count.lean`, `norm_jet_minorProd_le_of_hasNormalForm`, takes a nonsplit prime, a fixed \(p\)-adic embedding, a series of the specified integral-times-exponential normal form and the required scaling element. A filling chooses row indices for the columns. Its selected minors in integral direction matrices define the differential operator. With \(B_0\) the number of boxes at heights below \(N'\), the jet has valuation at least
\[
 V-f(N')^3(1+\log_p\max(B_0,1)).
\]
The valuation is normalized by \(v(p)=1\), so this bounds its \(p\)-adic norm by \(p\) to the negative of that lower bound. `Derivatives/Vacuum/Divisibility.lean`, `norm_jet_minorProd_jetSeries_le` supplies this conclusion for standard level-one theta data on the stated finite matrix spaces, with argument scaled by a \(p\)-integral scalar times `jetScale`. The quantifiers use `Parameters` and \(s\), arbitrary diagrams, a `WeylIndex` filling and integral directions. There is no `Data.weight_eq` or sparsity hypothesis here.

The stronger `norm_jet_minorProd_le_of_charges` allows a marked set and nonnegative charges on place, height and row. In each relevant partner pair involving an erased height-one column one of the two specified row charges must be positive. Delete the marked height-one columns. The valuation **plus** the total filling charge is at least the prediction for the reduced diagram, plus `gammaPrime` times the number of removed boxes, less the same error. `norm_schurJet_jetSeries_le_of_charges` states the corresponding bound for matrix entries of the diagram representation, with its rank-fit, filling and charge hypotheses. General integral diagrams in these statements are quite different data from unrestricted real weights in a determinant inequality. [Abstract count and charge condition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean) · [Theta jet theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean)

## B. The all-places formula at arbitrary weights

**B.1 PROVED.** For a worked term take \(G=(\mathbb Z/8)^\times\), \(\xi=(\cdot/7)\), and weights \(64,4,1,16\) at residues \(1,3,5,7\), respectively. The integer \(n=3\) sends 1 to 5. This source contributes \(2\log3\,(64/3-1)\). Its cutoff is 64. Reversing the two places would give cutoff \(1/64\) and zero contribution. For this example the complete count, including other sources and prime powers, is 106.582742516.

Now let \(G=(\mathbb Z/q)^\times\), \(f=|G|\), with any positive real weights \(w_s=\kappa(s)\). Set \(t_s=\log w_s\). Use Lean's total map \([n]\) of A.1 and a quadratic Dirichlet character \(\xi\). Every contributing integer is below \(\max w_s/\min w_s\). For a character \(\eta\), extended by zero on nonunits of its own modulus, write
\[
 S_\eta(x)=\sum_{n\le x}\Lambda(n)\eta(n)(1/n-1/x),\qquad
 \Delta_\psi S=S_\psi-S_{\psi\xi}.
\]
Here \(\psi\) runs through all characters of \(G\). Its twist \(\psi\xi\) is on the least common multiple of the two moduli. The untwisted \(\psi\) retains modulus \(q\), including its values at primes ramifying only in the twist. Put \(\epsilon_\psi=\psi(-1)\in\{1,-1\}\). Then
\[
 \boxed{P(\kappa)=\frac1f\sum_\psi\epsilon_\psi
 \sum_{w_s>w_r}w_s\,\psi(s)\overline{\psi(r)}
             \Delta_\psi S(w_s/w_r).} \tag{1}
\]
*Proof.* A nonunit \(n\) fixes the source under the fallback convention, and \([w_s/n-w_s]_+=0\). This works even when a prime dividing a toy modulus fails to split. For a unit \(n\), use the identity
\[
 {\bf1}_{r=[-n]s}=f^{-1}\sum_\psi
           \epsilon_\psi\psi(n)\psi(s)\overline{\psi(r)}.
\]
Indeed the characters of a finite abelian group separate points, since on each cyclic factor one may choose a root of unity of its order. The product of the geometric sums on cyclic factors is \(f\) at the identity and zero elsewhere. For fixed \(s,r\) the summand vanishes unless \(x=w_s/w_r>1\). For \(n\le x\) its weight is \(w_s(1/n-1/x)\). The endpoint has zero coefficient. Multiplying by \(1-\xi(n)\) gives exactly the indicated two prime sums. This proves (1), including all prime powers. Conjugate sectors pair, so the result is real. With the truncated Lean sum the same proof applies when the largest ratio is at most \(a\), as it is in A.2.

**B.2 PROVED.** The following background specifies what is removed before one speaks of fluctuations. It also fixes imprimitive and zero-lag conventions. Let \(\eta^*\) be the character at the smallest modulus inducing \(\eta\), its *conductor*. Let \(L(z,\eta^*)\) be the analytic continuation of its Dirichlet series \(\sum_{n\ge1}\eta^*(n)n^{-z}\). In the conductor-one case it is the Riemann zeta function. Put \(F=-L'/L\), \(b_\eta=1\) in that case, zero otherwise. Let \(a_\eta=-1-\gamma_{\rm E}\) in the zeta case, and \(F(1)\) otherwise. Here \(\gamma_{\rm E}\) is Euler's constant. Write \(\delta=(1-\eta^*(-1))/2\). The trivial zeros are \(-\delta-2j\), \(j=0,1,\ldots\), omitting zero for zeta. Let \(T'\) be the strictly negative ones. For primes dividing the modulus but not the conductor set \(u_p=\eta^*(p)\), and put
\[
 D_\eta(x)=-\sum_p\log p\sum_{p^j\le x,\ j\ge1}u_p^j(p^{-j}-1/x),\qquad
 D_\eta(\infty)=-\sum_p(\log p)u_p/(p-u_p).
\]
Define \(v_0(x)=-F(0)\) unless zero is a trivial zero. In the latter case it is \(1+\log x-\operatorname{FP}_{0}F\), where FP is the constant Laurent coefficient. Then
\[
 \begin{aligned}
 A_\eta&=a_\eta+D_\eta(\infty),\\
 e_\eta(x)&=v_0(x)/x-\sum_{v\in T'}\frac{x^{v-1}}{(v-1)v}
                      +D_\eta(x)-D_\eta(\infty),\\
 H_\eta(x)&=b_\eta\log x+A_\eta+e_\eta(x),\\
 C_{\eta^*}(x)&=\sum_\rho\frac{x^{\rho-1}}{\rho(1-\rho)},\\
 S_\eta(x)&=H_\eta(x)+C_{\eta^*}(x)\qquad(x>1).
 \end{aligned} \tag{2}
\]
Here \(\rho\) runs over zeros in \(0<\Re\rho<1\) with multiplicity. Set \(K_{\eta^*}(t)=e^{t/2}C_{\eta^*}(e^t)\) at \(t\ge0\), with the value at zero given by the absolutely convergent series. Set \(K(-t)=\overline{K(t)}\). Write \(B_{\eta^*}=K_{\eta^*}(0)\). These definitions use no zero-line hypothesis.

*Proof.* Apply the proved contour identity of the first companion note at sampling parameter 1. Its integration kernel is \(x^z/[z(z+1)]\). The residue at a nontrivial zero gives the positive sign in \(C\). The kernel poles give \(F(1)\) and \(-F(0)/x\) at regular arguments. When one hits the principal pole, the joint residue is \(\log x-1-\gamma_{\rm E}\). When the other hits the even character's zero at zero, expansion at \(z=-1\) gives \(v_0(x)/x\). The other trivial residues have the displayed minus sign. The contour bounds and absolute convergence proof are in §§2–3 of that note. Removing the prime powers absent from \(\eta\) adds \(D_\eta(x)\). Its limiting geometric sum is as given. Reflection \(\rho\mapsto1-\bar\rho\) makes \(B\) real and gives the same exponential series at negative \(t\). This derives (2) from that input. [Contour identity and collisions](/home/tobias/Projects/riemann-channel/beds/03-hecke-walk/derivation.md) · [Earlier background and positivity criterion, B.3 and B.8](/home/tobias/Projects/riemann-channel/beds/04-right-space/right-space.md)

Define \(P_H\) by (1) with \(S\) replaced by \(H\). In particular the logarithmic part uses \((b_\psi-b_{\psi\xi})\log(w_s/w_r)\), the constant part uses \(A_\psi-A_{\psi\xi}\), and the entire correction is \(e_\psi-e_{\psi\xi}\) at that ratio. For the coprime, nontrivial external twist of Lean only \(\psi=1\) contributes a pole term, giving \(f^{-1}\sum_{w_s>w_r}w_s\log(w_s/w_r)\). Formula (1) with the two pole indicators remains valid if the twist is internal. No infinite-modulus convention is implicit in these terms.

**B.3 PROVED.** Group equal logarithms into the finite set \(T_w=\{t_s:s\in G\}\). For \(u\in T_w\) set
\[
 Z_\psi(u)=\sum_{t_s=u}\sqrt{w_s}\,\psi(s),\qquad
 D_\psi=\sum_{u\in T_w}|Z_\psi(u)|^2,\qquad
 Q_\eta(Z)=\sum_{u,v\in T_w}\overline{Z(u)}Z(v)K_{\eta^*}(v-u).
\]
The orientation in this last formula matters for a complex character. Write
\(Q_\eta^\circ(Z)=Q_\eta(Z)-B_{\eta^*}\sum_u|Z(u)|^2\). Then
\[
 \boxed{P(\kappa)-P_H(\kappa)
 =\frac1{2f}\sum_\psi\epsilon_\psi
       \big[Q_\psi^\circ(Z_\psi)-Q_{\psi\xi}^\circ(Z_\psi)\big].} \tag{3}
\]
*Proof.* In the zero part of (1),
\(w_s C_{\eta^*}(w_s/w_r)=\sqrt{w_sw_r}\,K_{\eta^*}(t_s-t_r)\).
Summing by equal times gives the upper triangle \(v>u\) of the form. Its real part is half the full Hermitian form less half its diagonal. Taking real parts is legitimate **after summing sectors**, by conjugate pairing. This proves (3). In particular the diagonal includes distinct places of identical weight. For a constant weight all off-diagonal terms vanish after grouping. The kernel labels change under the twist, while the place phase is always \(\psi(s)\). In Lean \(\xi\) normally does not even define a function on \(G\). The parity outside the difference is that of the base character. On a quotient killing \(-1\) only even sectors appear, but that quotient is not Lean's group.

**B.4 CHECKED.** Twelve seeded profiles on the full unit groups modulo 5, 11 and 13 used the external character modulo 7. They include noninteger weights, repeated weights, nonreal characters, prime powers and primes dividing the modulus. Direct iteration of the partner map and separate one-variable prime sums agreed within \(2\times10^{-12}\). Complex trial spectra separately checked the upper-triangle orientation and tie subtraction. For the four-level example in B.1 we computed zeros independently on the critical line, in the eight real sectors with primitive discriminants \(1,-7,-4,28,8,-56,-8,56\). A finite Euler–Maclaurin sum on each residue class supplies the function values, followed by sign brackets below height 90. Full backgrounds include missing factors and the finite part at zero for the even characters. The prime count 106.582742516 and the reconstructed count 106.583320852 differ by 0.00057834. The conservative remaining-mass budget is 2.98042494. It multiplies unused mass by the absolute off-diagonal coefficient sum in each sector. Total real-sector masses come from the completed logarithmic derivative in the first companion §3.3. Under the stipulated theorem, missed roots consume that same budget. Roots and masses here are floating-point evaluations, without interval certification. [Prime checks](/home/tobias/Projects/riemann-channel/beds/05-two-cutoff/checks/pairs.out) · [Zero checks](/home/tobias/Projects/riemann-channel/beds/05-two-cutoff/checks/spectra.out)


## C. What can the determinant inequality detect?

**C.1 PROVED.** Return to the small example in A.1. The all-places count is 18.961059259. The sum using 108 at the three long-order sources is 612.350617327. For the latter, first use cutoff \(108/2=54\) everywhere. At the two high-weight targets replace 54 by \(108/27=4\) in the residue class \(1\bmod3\). This is the source of the difference \(R_{q_0}(x)-R_{q_0}(x_1)\). In the self-pairing the only positive lag is instead \(\log(27/2)=\log(54/4)\).

Here is the exact form of the distinction. Let \({\cal H}\) denote the part of the long-source sum \(J_A\) obtained from \(H\) in (2) by the directed character projection of (1), using \(a\) as source weight and \(w_r\) as target weight. Concretely it is \(f^{-1}\sum_{\psi,s\in A,r}\epsilon_\psi\,a\psi(s)\overline{\psi(r)}\,\Delta_\psi H(a/w_r)\). This formula applies to Lean since the nonunit prime powers have zero arithmetic weight. All its ratios exceed one. Let \(X_\psi\) be supported at time \(\log a\) with value \(\sqrt a\sum_{s\in A}\psi(s)\), and let \(Z_\psi\) be B.3's target vector on the enlarged time set. Then
\[
 J_A={\cal H}+\frac{1}{4f}\sum_\psi\epsilon_\psi\,
 \Delta_\psi\big[Q(Z_\psi+X_\psi)-Q(Z_\psi-X_\psi)\big].               \tag{4}
\]
Here and below \(\Delta_\psi\) changes only the kernel subscript. To prove (4), expand both squares. Their difference is four times the real part of the cross term, with the high time in \(X\). Since all pairs point from \(\log a\) to a lower time, this is the whole directed zero contribution. Conjugate sectors again make the sum real. In particular star bounds the signed sum in (4) by \(4f[faL^5/m+A_n\,\mathrm{mainPrimeSum}-{\cal H}]\) when the sum is written without its prefactor. An inequality on (3) with just the actual \(Z_\psi\) would be a different assertion.

Equivalently, the surviving projection has three triples \((c,Q,y)\):
\[
 (ma B_n,q_0,x),\qquad(-ma B_n,q_0,x_1),\qquad(ma A_n,1,x_1).
\]
For each triple and character \(\psi\bmod Q\) take the two slots \((\eta,h)=(\psi,+1),(\psi\xi,-1)\). Set \(l=ch/\varphi(Q)\) and \(w=l/\sqrt y\) in that slot. Then the precise inequality is
\[
 \sum_{\rm slots}\{w\,\Re K_{\eta^*}(\log y)+l\,\Re e_\eta(y)\}
       =mR_*\ \le faL^5.                                               \tag{5}
\]
Indeed the projection onto \(n\equiv1\bmod Q\) has unit character phase. Subtracting the logarithm and constant in A.4 leaves \(C+e\) from (2) in each slot. This proves (5) directly from star. The \(-1\) in the original partner is already accounted for by the opposite residue classes of \(A,B\).

For completeness the squared-norm representation of the earlier D.5a follows from (5) **using sector positivity**. Take a separate copy of the cutoff states for each slot. Their inner product is \(K(v-u)\), so each state has squared norm \(B_{\eta^*}\). Set
\[
 b_D=faL^5-\sum l\,\Re e_\eta(y)-\sum |w|B_{\eta^*}.
\]
Whenever \(b_D\ge0\), the exact slack \(faL^5-mR_*\) is the squared norm of
\[
 \sqrt{b_D}\ \oplus\!
 \bigoplus_{\rm slots}\sqrt{|w|/2}\,
 (\,|0,\eta^*\rangle-\operatorname{sgn}(w)|\log y,\eta^*\rangle\,).
\]
The square in each slot contributes \(|w|B_{\eta^*}-w\Re K_{\eta^*}(\log y)\). This proves the identity. At fixed \(q_0,d\), it works uniformly for sufficiently large \(x\) because the number of slots is fixed, \(A_n,B_n\le f,\ m\le2\sqrt x,\ y\ge x\). Hence the mass cost is \(O(fa)\), meaning at most a constant times \(fa\). Equation (2) gives \(e_\eta(y)=O((1+\log y)/y)\) by the tails of geometric series and the number of missing powers. Thus its cost is \(O(fa(1+\log x)/\sqrt x)\), and \(L\) tends to infinity because \(b\ge x\). This pays for the extra coordinate. In the modulus-eight long-source check, direct primes give slack 24870.010266 and the truncated squared norm gives 24863.673364, within a missing-mass allowance of 12.754470. These are toy scales. This is the two-state norm identity for the **long-source** specialization. Identifying the squared norm with the self-pairing in (3) would miss the cancellation of `mainAmount`. [Two-state identity and original numerical test](/home/tobias/Projects/riemann-channel/beds/04-right-space/right-space.md)

**C.2 CONDITIONAL.** Suppose a family \(\mathcal F\) of profiles has independently specified size allowances \(U(\kappa)\) and errors \(E(\kappa)\), with \(P(\kappa)\le U(\kappa)+E(\kappa)\). Then its self-pairing inequalities are exactly
\[
 \sum_\psi\epsilon_\psi
 \left[Q_\psi(Z_\psi)-Q_{\psi\xi}(Z_\psi)
          -(B_{\psi^*}-B_{(\psi\xi)^*})D_\psi\right]
 \ \le\ 2f[U(\kappa)+E(\kappa)-P_H(\kappa)]\qquad(\kappa\in\mathcal F). \tag{6}
\]
In particular one can put \(U=\sum_s j_\infty(w_s)\) if that is the proposed size bound at integer orders. This follows by substitution in (3) in both directions. If a proposed determinant comparison has the self count on both sides as in Lean, equal coefficients cancel. If it also has an independently weighted long-source term, one must keep that term as in (4). Without a proposed error or coefficients there is no more specific numerical right side.

**C.3 PROVED.** No family of tests (6), even all profiles, implies positive-definiteness of individual sectors by formal inequalities on the kernels. This remains true if the masses, backgrounds and conjugation relations are supplied, if both sides of each observation are known, or if all the long-source observations (5) are included.

*Proof.* Start with the stipulated Dirichlet kernels, hence with a realization satisfying the actual comparisons or any hypothesized valid comparisons. In **every primitive sector** add the same continuous real even function \(h(t)=M(1-\cos t)\), with \(M>0\). Its zero value at the origin preserves every mass. Each difference in (3), (4), (5) or (6) cancels it on the very same test vector or lag. This works simultaneously across moduli and external twists. Yet in a chosen sector at times \(0,\pi\) the new off-diagonal is \(K(\pi)+2M\). Take \(2M>B+|K(\pi)|\). The smaller eigenvalue is \(B-|K(\pi)+2M|<0\). For example, starting from \(K(t)=\cos(t/2)\), of mass 1, and \(M=37\), it is \(-73\). This also gives a separating perturbation of spectral functionals: \(h\) is the Fourier transform of \(M\delta_0-\tfrac M2(\delta_{1}+\delta_{-1})\), with \(\delta_y\) a unit point mass at \(y\). No restriction on phases or signs of \(Z\) is needed for the obstruction. There is no smallest sufficient family of these comparisons.

This separation concerns the information in the inequalities. The perturbed objects need not be logarithmic derivatives of Dirichlet functions. Requiring every individual prime-side formula with its given arithmetic coefficients already fixes each individual kernel. The separation does not exclude an argument using extra arithmetic information. The actual proof in `Reduction/Zeros/Criterion.lean`, `LFunction_ne_zero_of_primeRemainder_le`, uses a zero-free twist and Landau's result on the first real singularity for a one-sided Laplace transform. The separation explains the need for some extra input if one starts from the signed comparisons alone. [Criterion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean)

**C.4 PROVED.** There is a sharp converse for arbitrary profiles if the available spectral information is **positivity and the total mass of each sector**. Under the stipulated theorem the zeros have the form \(1/2+i\gamma\), with real ordinate \(\gamma\). Put mass \(m_\gamma/(1/4+\gamma^2)\) at each distinct \(\gamma\), where \(m_\gamma\) counts multiplicity. Denote this positive measure for a primitive character \(\alpha\) by \(\mu_\alpha\). Its total mass is \(B_\alpha\). Define the finite Fourier sum \(F_\psi(u)=\sum_{v\in T_w} Z_\psi(v)e^{iuv}\) and, grouping any repeated primitive inducer, the real function
\[
 g_\alpha(u)=\frac1{2f}\sum_\psi\epsilon_\psi
       ({\bf1}_{\psi^*=\alpha}-{\bf1}_{(\psi\xi)^*=\alpha})
        (|F_\psi(u)|^2-D_\psi).
\]
Then
\[
 \begin{split}
 P(\kappa)&=P_H(\kappa)+\sum_\alpha\int g_\alpha(u)\,d\mu_\alpha(u),\\
 \boxed{\quad P_H+\sum_\alpha B_\alpha\inf_{u\in\mathbb R}g_\alpha(u)
 &\ \le P(\kappa)\le\
 P_H+\sum_\alpha B_\alpha\sup_{u\in\mathbb R}g_\alpha(u).\quad}          \tag{7}
 \end{split}
\]
An elementary additional lower bound is zero, directly from the prime count. With known zero ordinates one can insert their contributions exactly and apply (7) only to the remaining mass. With all ordinates the first line is exact.

*Proof and optimality.* On the line the kernel series is the Fourier transform \(\int e^{iut}\,d\mu_\alpha(u)\). Thus \(Q_\eta(Z)=\int|\sum_v Z(v)e^{iuv}|^2d\mu_{\eta^*}(u)\). Equation (3) gives the equality, and integration of the pointwise infimum and supremum gives the interval. For arbitrary positive spectral measures of the given masses put a single atom of mass \(B_\alpha\) at a frequency approaching the extremum. Such a measure has a positive-definite kernel since its Gram form is an absolute square. Conjugation introduces no smaller interval: \(g_{\bar\alpha}(u)=g_\alpha(-u)\), as the base characters also occur in conjugate pairs. For conjugate sectors reflect their chosen atoms. For a real sector \(g_\alpha\) is even and one can use equal atoms at opposite frequencies. These choices approach either endpoint simultaneously. This proves optimality for that information, without claiming extremizers among actual Dirichlet spectra. For B.1 the interval is \([63.691084,141.380096]\), with \(P_H=99.520830\). There all times are integer multiples of \(\log4\). The extrema reduce to cubic polynomials in \(\cos(u\log4)\) on \([-1,1]\). [Numerical extrema and spectral checks](/home/tobias/Projects/riemann-channel/beds/05-two-cutoff/checks/spectra.out)

**C.5 PROVED.** In log-scale the weight distribution is the discrete vector \(Z_\psi\). Its two-point correlation with the zero kernel is \(Q_\eta(Z_\psi)\). In \(L^2(\mu_\alpha)\), take the state \(|t\rangle(u)=e^{iut}\). Multiplication by \(e^{ihu}\) shifts it to \(|t+h\rangle\), preserves the inner product and has inverse given by \(-h\). Dominated convergence on each squared integrable vector gives strong continuity. The self-adjoint generator is multiplication by \(u\) on vectors for which \(u\) times the vector is square integrable. To see that the translates of 1 are cyclic, observe that a vector orthogonal to all of them gives a finite measure with zero Fourier transform, hence zero (equivalently, average against \(e^{-i\gamma t}\) on \([-T,T]\) to isolate each atom by dominated convergence). Thus the ordinates are the frequencies, with multiplicities recorded in the masses. The Gram matrices are positive by the integral of an absolute square. Before using the theorem, the earlier B.8 identifies this positivity with Weil positivity, the condition that the explicit-formula functional be nonnegative on convolution squares.

In this precise sense \(K(t)\) is a matrix coefficient of a unitary log-scale flow. The full propagator is the multiplication operator, and \(K\) is its amplitude in the state 1. Equation (3) uses signed combinations of these amplitudes plus an explicit background. No inter-scale dynamics for theta lifts, no identification of their determinant line with these states, and no evolution equation for a changing weight distribution follows from the identity. [Earlier construction, B.8 and D.5](/home/tobias/Projects/riemann-channel/beds/04-right-space/right-space.md)


## D. Where the special weights enter

**D.1 PROVED.** To see why cardinality alone cannot replace spacing, take multiplication by 3 modulo 13. Mark \(1,3,9\). Starting at 1, the marks at steps 1 and 2 have ratios \(3,3^2\), both with positive sign. This violates the abstract sparsity condition as soon as these exponents and this prime are tested. The example illustrates a forbidden configuration, without claiming an admissible field for this small modulus.

**D.2 READ IN THE LEAN.** The following map distinguishes the local lower bound on a *valuation* from the global lower bound on a *determinant*. Both use derivatives. “Uses” below identifies a declaration or an inspected step. It does not assert that every transitive dependency has been classified.

| Stage | Declaration and specific use |
|---|---|
| Field, scales, level | `Reduction/Data/Magnitudes.lean`, `cast_weight` and `q₁_dvd_weight`, derive the exact low weight and divisibility of every weight. `Derivatives/Field/ChosenPlaces.lean`, `prod_phi_zeta_pow_pow_liftWeight_zero_eq_one`, uses the common congruence of the shifted weights to make the character trivial on roots of unity in `exists_char_hasWeight`. `Reduction/Data/LevelAndTwists.lean`, `weight_mem_Icc`, `shiftedWeight_mem_Icc` and `targetParameter`, bound and separate the representation weights. `Existence.lean`, `exists_prime_log_mem_Icc_mul_star_eq`, already takes an arbitrary integer profile in a specified interval, under its other prime-window and scale hypotheses. |
| Divisibility of one jet | `Count.lean` and `Vacuum/Divisibility.lean` in A.5 permit arbitrary diagrams with the stated filling data. In the global application `UpperBound/Objects/Weights.lean`, `columnCount` assigns \(a\) height-one columns exactly on \(A\), and assigns \(\mathrm{liftWeight}(1,\sigma)-\lfloor(k+t+1)/2\rfloor\) at height \(k\). Higher contributing heights have counts fixed by the gap. This is the origin of the distinct long and self counts. |
| Upper bound, prime by prime | `UpperBound/Divisibility/JetExponent.lean`, `mul_posPart_weight_le` bounds the weight term by the box term plus an explicit error. `min_longRow_add_lowColumns_add_min_lowBoxes_le` uses that \(\tau,-\tau\) cannot both lie in \(A\) or both in \(B\), and the small off-weight, to pay the ramified deduction. `sub_le_predictedDivisibility` uses that estimate. `MarkedPrimes.lean`, `IsMarked.notMem_bPlaces` and `IsMarked.cast_weight_eq`, exclude large weights at the selected exceptional prime orbits, using opposite residue classes and an odd-order orbit. |
| Upper bound, ordinary absolute value and spanning | `UpperBound/Size/Estimates.lean`, `rowMainLength` and `rowSlack`, and `ArchimedeanSize.lean`, `sum_range_jetSize_add_eq` and `sum_rowSizeSum_le`, separately count the long first row, \(k-1\) weight rows and the allowed excesses. `ShortAndEnough.lean` in `Reduction/`, `span_short_integralRamified_eq_top`, gives exponent \(\mathrm{mainAmount}-mR_*+faL^4\). The declaration `indexLe_normalizedPoincare` bounds the integral index. Its `enough_forms` gives spanning dimension fraction \(1-4/b^2\). `Spanning/SecondMoment/SpanningTheorem.lean`, `re_coeff_one_sub_goodIdempotentAbove_le`, for example, uses numerical level and rank sizes to bound the discarded fraction. |
| Sharpness of a jet, hence the lower-bound side | `Derivatives/Sharpness/NearPairs.lean`, `notMem_bPlaces_of_two_partners`, `IsNearPair.exponent_unique` and `IsNearPair.end_ne_start`, use sparsity even before the congruence argument. For a nonsplit prime \(p\le k\), two large nearby partners cannot share the indicated ends. `BoundAttained.lean`, `exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`, takes degrees between \(\kappa(\tau)\) and \(\kappa(\tau)+x^{42}\) on a `Data` record. It produces some coefficient, after a controlled normalization, with norm **at least** \(p^{-F_p}\). `OneLift/HeckeValues/TwistedValueHeights.lean`, `exists_isTestForm_le_norm_inner_trivialLift` invokes this result. Thus proving divisibility for arbitrary diagrams does not also prove the required attainment. |
| One lift and determinant | `OneLift/ComparisonOperator/LineCoordinates.lean`, `card_detIndex_le` bounds a number of determinants by \(b+a/x_1+(m+1)2r^8\), via a pointwise weight bound. `Determinant/Twist/LongForms.lean`, `integral_forms_long`, combines the chain and twist estimates. For enough independent forms it bounds the log covolume plus twice the index allowance below by the target dimension times \(\mathrm{mainAmount}-3faL^4\). Here covolume measures the volume of their lattice and index measures lost integral directions. |
| Galois congruences | `Congruences/LocalLoss/Basic.lean`, `notMem_bPlaces_of_short_arc` invokes `D.sparse` for \(\ell\le kt\), even after removing the \(\ell\)-part of the modulus. `cmSign_eq_of_mem_bPlaces` uses the class restriction at conductor primes. `CrystallineDefect.lean`, `notMem_bPlaces_of_coefficientEmbedding_eq_pow`, transfers the short-arc exclusion to residue embeddings. `eventually_exists_lettersReadThick` uses that spacing to control local losses in integral Galois representations. `Congruences/FitTwistsExist.lean`, `exists_isRegularFamily` collects the denominator and size controls for a family of auxiliary twists. |
| Reduction | `PrimeSums.lean`, `sum_aPlaces_primeSum` and `card_aPlaces_mul_mainPrimeSum`, use the two target levels and the full opposite class of sources. `directionAmount_mem_Icc` also uses \(T\le B_nL\) to get a lower bound. `MainInequality.lean`, `star_inequality`, compares the upper and lower bounds. `OneSidedBound.lean`, `Data.primeRemainder_le`, divides by \(B_n\) and uses \(A_n/B_n\le L\). The declaration `eventually_abs_primeRemainder_exp_le` controls the remote cutoff \(x_1\). |

[Sharpness and near pairs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/NearPairs.lean) · [Galois orbit spacing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/LocalLoss/Basic.lean) · [Determinant lower bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean)

**D.3 CONDITIONAL.** For an extension using the same chain of estimates, three kinds of obligations differ. Interval bounds, the geometric mean in the level, and common weight congruences have natural numerical replacements. The cited general level lemma already exhibits this flexibility. A proposed replacement would still have to establish each hypothesis at its new scales. In contrast, upper-bound exceptional orbits, near-pair sharpness and short Galois arcs use explicit exclusions of configurations. The counterconfiguration in D.1 explains why a general weight function cannot satisfy the same exclusions by size alone. Finally, isolating a single residue progression with a controllable error uses the opposite classes, the density of \(B\) and the auxiliary large cutoff. For arbitrary weights (1) gives a replacement *identity*, with no associated single-progression bound. These are dependencies of this proof strategy. Mathematical necessity of the same hypotheses for every possible determinant proof is open.

## E. Exact sigma derivatives on the Gaussian lattice

**E.1 PROVED.** The Gaussian lattice \(\Lambda=\mathbb Z+i\mathbb Z\) is invariant under a quarter turn. Its Weierstrass sigma function \(\sigma_\Lambda\) is the entire function given by the canonical lattice product, normalized by \(\sigma'_\Lambda(0)=1\). A complex number containing a transcendental period has no specified rational prime valuation. We remove an explicit period before dividing coefficients. Use the curve \(y^2=x^3-x\). Its Weierstrass invariants (the constants in \(\wp'^2=4\wp^3-g_2\wp-g_3\)) are \(g_2=4,\ g_3=0\). Its lattice is \(\omega\Lambda\), with positive real period
\[
 \omega=(g_2(\Lambda)/4)^{1/4}
       =\int_1^\infty\frac{du}{\sqrt{u^3-u}}
       \simeq2.622057554292 .
\]
Scaling a lattice by \(c>0\) scales \(g_2,g_3\) by \(c^{-4},c^{-6}\) from their lattice sums. Rotation by \(i\) kills \(g_3\). The period integral follows by inverting the above differential equation on the positive real branch down to its turning point 1 and doubling the half-period. The canonical product gives \(\sigma_{c\Lambda}(cz)=c\,\sigma_\Lambda(z)\), and the same product under rotation gives \(\sigma_\Lambda(iz)=i\sigma_\Lambda(z)\). Thus only orders \(a=4m+1\) survive. If \(d_a=\sigma_{\omega\Lambda}^{(a)}(0)\), the Taylor coefficient on the *unit* Gaussian lattice is
\[
 [z^a]\sigma_\Lambda(z)=d_a\,\omega^{a-1}/a!.
\]
All valuations below are of \(d_a\), the normalized **derivative**. For the Taylor coefficient after removing the period one must subtract \(v_p(a!)\). For example \(d_5=-2,\ d_9=-36\). At order 9 the derivative has valuation 2 at three. Its Taylor coefficient has valuation \(2-4=-2\). The odd-power prediction is \(27/8\) and the all-power prediction is \(9/2\). [Lattice product and normalization](https://dlmf.nist.gov/23.2) · [Square lattices](https://dlmf.nist.gov/23.5#iii) · [Period integral, Eq. 23.6.34](https://dlmf.nist.gov/23.6#E34)

**E.2 PROVED.** Two recurrences give an independent exact check up to order 401. Here is a derivation of the first. Put
\[
 \wp(z)=z^{-2}+\sum_{m\ge1}c_m z^{4m-2},\qquad
 \sigma_{\omega\Lambda}(z)=z\sum_{m\ge0}f_m z^{4m}.
\]
In \(\wp''=6\wp^2-2\) the constant coefficient gives \(c_1=1/5\). At degree \(4m-4\), \(m\ge2\), the terms with the leading pole give \(12c_m\). Hence
\[
 c_m=\frac{6\sum_{j=1}^{m-1}c_jc_{m-j}}{(4m-2)(4m-3)-12}.
\]
Since \(-(\log\sigma)''=\wp\), integration gives the log derivative of \(\sigma/z\) as \(-\sum_{j\ge1}c_j z^{4j-1}/(4j-1)\). The integration constant vanishes by rotation. Multiplication by the series for \(\sigma/z\) now yields
\[
 f_0=1,\qquad f_m=-\frac1{4m}\sum_{j=1}^m\frac{c_j f_{m-j}}{4j-1},
 \qquad d_{4m+1}=(4m+1)!\, f_m .
\]
These steps are identities of formal series, so truncation at a specified order is exact. The independent route evaluates the bivariate Weierstrass recurrence, DLMF 23.9.7–8, at \(g_2=4,g_3=0\). In the DLMF notation this gives \(2^m a_{m,0}\). Its computation retains intermediate \(a_{m,n}\) with \(n>0\) in the recurrence. [Differential equation](https://dlmf.nist.gov/23.3) · [Independent coefficient recurrence](https://dlmf.nist.gov/23.9#E8)

**E.3 CHECKED.** The two rational computations agree exactly at all 101 surviving orders from 1 through 401. All other orders through 401 vanish and have infinite valuation. A separate evaluation of the unit square lattice sigma using the Jacobi theta function at \(z=0.21+0.12i\) agrees with the period-restored series within \(3\times10^{-67}\) at 65 decimal digits. The following are exact ranges over the 101 finite valuations. In each error column the sign is **measured minus predicted**. The odd-power geometric sum is \(ap/(p^2-1)\), and the all-power sum is \(a/(p-1)\). The last two columns are the integer alternatives obtained by flooring each summand individually.

| Inert prime \(p\) | \(v_p(d_{401})\) | Error, odd powers | Error, all powers | Error, floored odd | Error, floored all |
|---:|---:|---:|---:|---:|---:|
| 3 | 48 | \([-819/8,-3/8]\) | \([-305/2,-1/2]\) | \([-100,0]\) | \([-148,0]\) |
| 7 | 8 | \([-2423/48,-7/48]\) | \([-353/6,-1/6]\) | \([-50,0]\) | \([-58,0]\) |
| 11 | 3 | \([-4051/120,-11/120]\) | \([-371/10,-1/10]\) | \([-33,0]\) | \([-36,0]\) |
| 19 | 1 | \([-7259/360,-19/360]\) | \([-383/18,-1/18]\) | \([-20,0]\) | \([-21,0]\) |
| 23 | 1 | \([-8947/528,229/528]\) | \([-389/22,9/22]\) | \([-16,1]\) | \([-16,1]\) |
| 31 | 0 | \([-12431/960,-31/960]\) | \([-401/30,-1/30]\) | \([-12,0]\) | \([-12,0]\) |
| 43 | 0 | \([-17243/1848,-43/1848]\) | \([-401/42,-1/42]\) | \([-9,0]\) | \([-9,0]\) |
| 47 | 0 | \([-18847/2208,-47/2208]\) | \([-401/46,-1/46]\) | \([-8,0]\) | \([-8,0]\) |

Thus neither series gives these derivatives, even allowing ordinary rounding. At order 401 the two errors at three are \(-102.375\) and \(-152.5\). A finite table does not determine the asymptotic slope or rule out an estimate with an unspecified constant. The captured output lists every normalized numerator, which together with E.1 gives every exact Taylor coefficient, and the eight valuations in prime order. [Exact coefficient and valuation table](/home/tobias/Projects/riemann-channel/beds/05-two-cutoff/checks/sigma.out) · [Theta evaluation formula](https://dlmf.nist.gov/23.6)

**E.4 READ IN THE LEAN.** The local source of the odd powers is `Lib/CM/FormalGroup/PrimeNotation.lean`, `partnerExponents`, `positivePartnerExponents` and `gammaPrime_of_inert`. The local scale has valuation \(1/(p^2-1)\) at an inert prime. The declaration `gammaPrime` subtracts this from \(1/(p-1)\). The difference is \(\sum_{e\ {\rm odd},\,e>0}p^{-e}\). Thus the gain **per removed box** in A.5 is \(p/(p^2-1)\) at an inert prime. Multiplying by an order \(a\) gives the brief's prediction only for this isolated gain before charges, partner deductions and errors. For example, on a single label paired with itself, an unmarked diagram with just \(a\) height-one columns has \((a/p^e-a)_+=0\) for every positive \(e\). The formula for that diagram offers no positive linear prediction at an inert prime. The table rules out the proposed identification with bare sigma derivatives. The local theorem concerns the diagrams and hypotheses of A.5.

There are also explicit normalization differences. `Lib/CM/Sigma/Basic.lean`, `PeriodPair.σ`, chooses an odd theta section of derivative 1 with a prescribed translation law. Its file head describes the possible quadratic exponential factor relative to classical sigma. The elliptic building block `CMLattice.θ` is the twisted translate by a chosen point \(t\) of order two, divided by its value at zero. For lattice area \(A_0\) it is \(e^{-\pi\bar t z/A_0}\sigma(z+t)/\sigma(t)\) using that section's sigma. This follows by cancelling the constant factors in `twistedTranslate` and `RealComplexForm.thetaShift`. Its value at zero is 1, whereas classical sigma vanishes there. The actual vacuum theorem also uses a matrix theta jet, integral data and the scale `periodFactor` times \(\sqrt{2\pi/\sqrt d}\) divided by `cmPeriod` in `Derivatives/Vacuum/TightFrames.lean`. The Gaussian field, of discriminant \(-4\), is outside `Parameters`. Neither a universal scalar converting all these jets into derivatives at zero nor divisibility for general CM fields was assumed. [Sigma and translated theta](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/Sigma/Basic.lean) · [Prime notation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/FormalGroup/PrimeNotation.lean)

## What is established, what is not, and the sharpest open question

**F.1 PROVED.** Equations (3) and (4) locate the many-scale self-pairing and the surviving long-source pairing in different parts of the proof. C.3 gives a common perturbation invisible to both. Equation (7) gives the optimal sector-mass interval once Dirichlet positivity is available. These results concern Dirichlet kernels. They neither transfer a theta determinant to that spectral space nor establish a many-weight determinant comparison.

**F.2 CONDITIONAL.** To derive the fixed Hilbert space from the determinant itself one still needs an observable sensitive to the common perturbation. The sharpest open question is whether the integral theta construction, **before the common term cancels**, can test
\(\sum_{i,j}\bar z_i z_j K_\alpha(t_j-t_i)\ge0\) in one prescribed character sector for arbitrary complex amplitudes \(z_i\) and real scales \(t_i\). A positive answer would give the earlier Weil criterion directly. Varying the weights in the signed count alone cannot do it.

