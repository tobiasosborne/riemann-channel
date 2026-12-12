# Two inputs for the curvature estimate

[Return to the proof](proof.md). The first input uses the full simultaneous lattice at each integer cutoff. The second uses a mean square of ordinary one-dimensional theta sums. Both have the **same auxiliary prime** \(d\), selected in Part II and then held fixed in Part I. None of the cutoff thresholds in Part I need be uniform in \(d\).

## I. From the twisted lattice to a nonnegative function

Fix \(Q\) a positive multiple of \(18480\), \(h=\varphi(Q)\), and a prime \(d\equiv Q/2-1\pmod Q\). This residue is prime to \(Q\) and is \(7\bmod 8\). Write \(\xi_d=(\cdot/d)\). For \(P=Q,1\) set
\[
 R_P(y)=\sum_{\substack{n\le y\\n\equiv1\bmod P}}
  \Lambda(n)(1-\xi_d(n))(1/n-1/y)
  -\frac{\log y}{\varphi(P)}-c_P,\qquad y\ge1.
\]
Use the constants \(c_P\) for which \(R_P\to0\). Their exact normalization is checked below.

**Claim I.** For each \(0<\alpha<1/2\) there is a finite \(C>0\) such that
\[
 \omega(v)= C e^{-\alpha v}-R_Q(e^v)\ge0\qquad (v\ge0).
 \tag{I.1}
\]
Every polynomial moment of \(\omega\) is finite. We will need the sign of **this** difference.

### I.1 Inputs and their provenance

Use the [source at revision `72fead102f663d5c7a407964a13dc0cf9d977207`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md). I take the following earlier results as mathematical inputs. This is a paper proof using their statements. I inspected the source and checked the project import graph, without building the Lean project.

* [Parameters](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L58-L85) are satisfied since \(Q\mid2(d+1)\), \(Q\nmid d+1\). Given \(0<\zeta<1/100\), [`eventually_exists_data`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L917) supplies a record at **each** sufficiently large integer \(x\), with \(m\ge\sqrt x\), \(x^{\zeta/6}-1\le\log x_1\) and \(x^\zeta\le L=\log b\le x^\zeta+1\). Use \(a=xb\). In this appendix \(b\) is the high weight. Write \(A_0,B_0\) for the numbers of long-order source places and high-weight places, \(f_0=hA_0\) for the total. The [data and sparsity construction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean) give \(0<A_0\le L B_0\). These are the specific two weights of [Bed 05 §A.2](../05-two-cutoff/two-cutoff.md).
* Let \(M\) be `mainAmount`, \(P_*\) be `totalRemainder`, \(U=f_0aL^3\), \(H=f_0aL^4\). Use [`totalRemainder_eq`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L175-L182) and [`mainAmount_nonneg`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L265-L295) to get
  \[
   P_*=a\{B_0(R_Q(x)-R_Q(x_1))+A_0 R_1(x_1)\},\qquad M\ge0.
   \tag{I.2}
  \]
  The long order first sees all low targets at ratio \(x_1\). Replacing exactly \(B_0\) partners by high targets when \(n\equiv1\bmod Q\) replaces their ratio by \(x\). This is why the difference in (I.2) is directed.
* [`enough_forms`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L443-L453) gives target dimension \(D>0\) and translates \(\mathcal T\) with \(|\mathcal T|d_s\le5D\log(1+2b^2)\), \(d_s\) the ramified source dimension. Their images jointly span at least \((1-4/b^2)D\) dimensions. This uses the spanning second moment. By [`span_short_integralRamified_eq_top`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L286) choose a basis \(y_1,\ldots,y_n\) of this span among normalized Poincaré translates of integral source forms, each of squared size at most \(\exp(M-mP_*+H)\) at every coefficient automorphism. The proof uses the seesaw for the composite lift, the archimedean size estimate and local divisibility. By [`indexLe_normalizedPoincare`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L370-L379), the index allowance is \(I=2|\mathcal T|d_s U\).
* Use [`integral_forms_long`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L248) for **these same columns**. With log squared covolume bound \(c\), it gives \(c+2I\ge D(M-3H)\). The [target lattice](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L56-L116) uses the untwisted terminal value metric at infinity. At each finite embedding the [single index matrix](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L144-L164) must work simultaneously for all lifts with twist modulus prime to that place. The lower bound uses [regular twists, single-lift heights and factorization of the full Gram determinant ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L136-L204), completes the family with auxiliary columns, then uses [`covolume_add_index_nonneg`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L477-L501). Those twists depend on the embedding. They are distinct from the fixed Dirichlet twist \(\xi_d\).
* The classical fixed-modulus prime number estimate needed here is [`eventually_abs_primeRemainder_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L212-L228), giving \(|R_P(y)|\le(\log y)^{-N}\) eventually for every natural \(N\). Its inputs are a Tauberian estimate and the ordinary region adjacent to \(\Re s=1\). It supplies all polynomial moments and pays for the remote cutoff \(x_1\). It gives no fixed negative power of \(y\).

The [source check](checks/imports.py) follows local Lean imports from these five input files. Its [output](checks/imports.out) places `MainInequality`, `OneSidedBound`, `Zeros.Criterion`, `Lib.Analytic.Landau`, `Lib.Analytic.QuadraticTwist` and `Main` all outside their combined closure. This checks module dependence at the pinned revision. It does not certify individual proofs or Mathlib. The [main inequality file](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L155) is a useful comparison for the next calculation.

### I.2 Retaining the overlaps

For \(\sigma\in\operatorname{Aut}\mathbb C\), put \(v_i=\sigma(\operatorname{valueCoord}(\Theta_1 y_i))\) coordinatewise. Let \(G_\sigma\) be their Gram matrix in the rational terminal value metric. Independence survives injection, coordinates and \(\sigma\), so \(G_\sigma>0\). Put \(c_*=\sup_\sigma\log\det G_\sigma\). Hadamard gives finiteness. This is a valid covolume bound in I.1. Define
\[
 S_+=n(M-mP_*+H)-c_*,\qquad S_-=c_*+2I-D(M-3H).
\]
Both are nonnegative by I.1. In fact \(S_+\) is the infimum over \(\sigma\) of
\[
 \sum_i\big(M-mP_*+H-\log\|v_i\|^2\big)
  +\sum_i-\log\left(1-\frac{\|\operatorname{proj}_{\langle v_j:j<i\rangle}v_i\|^2}
                                    {\|v_i\|^2}\right).
\]
This follows by Gram–Schmidt. The second sum is the actual loss from overlaps before the common term is removed. All its arguments are positive. Expanding gives the exact budget
\[
 n(f_0aL^5-mP_*)=S_++S_-+(D-n)M+
       \underbrace{n f_0aL^5-(n+3D)H-2I}_{\ge0}.
 \tag{I.3}
\]
Indeed \(D/2\le n\le D\) eventually, \(2I\le20D\log(1+2b^2)U\le60DH\) and \(L\ge128\) eventually. The overlap contribution and the lower-bound slack occur with the **same sign**.

With \(V(x)=f_0L^5/(mB_0)+R_Q(x_1)-(A_0/B_0)R_1(x_1)\), divide (I.3) by \(nmaB_0\) and use (I.2). The result is a nonnegative decomposition of \(V(x)-R_Q(x)\). Choose \(\zeta\) also satisfying \(6\zeta<1/2-\alpha\). For all sufficiently large integers \(x\), I.1 with \(N>24/\zeta\) bounds the two remote remainders by \(x^{-2}\), since \(\log x_1\ge x^{\zeta/12}\). Hence
\[
 V(x)\le 64 h x^{-1/2+6\zeta}+(1+2x^\zeta)x^{-2}.
\]
For \(x\le y<x+1\), one has \(R_Q(y)-R_Q(x)\le E_x=2\log(x)/x\). The list of summands is fixed, their total unweighted \(\Lambda(n)(1-\xi_d(n))\) is at most \(2x\log x\), and the subtracted log is increasing. Choose \(C\) so \(C y^{-\alpha}\ge V(x)+E_x\) there. Thus for \(y=e^v\) the function (I.1) is the sum
\[
 [V(x)-R_Q(x)]+[C y^{-\alpha}-V(x)-E_x]+[E_x-R_Q(y)+R_Q(x)]
\]
of three nonnegative terms. Enlarge \(C\) for the initial compact interval. This proves Claim I. The choices of records need no compatibility between cutoffs.

### I.3 Normalization at the pole

For a character \(\psi\bmod P\) let \(E_\psi(s)=(s-1)^{\mathbf1_{\psi\ {\rm principal}}}L(s,\psi)\). Use its own modulus for each \(L\). The twists \(\psi\xi_d\) have modulus \(Pd\) and are nonprincipal. Write \(A_P=\prod_{\psi\bmod P}E_\psi,\ B_P=\prod_{\psi\bmod P}E_{\psi\xi_d}\). Then
\[
 G_P(s)=\frac{B_P'(s)/B_P(s)-A_P'(s)/A_P(s)-1}{\varphi(P)},\qquad
 c_P=G_P(1).
\]
The value is real by conjugate pairing and exists by ordinary Dirichlet nonvanishing at \(1\) and pole removal. This is [`logDerivMean` and `primeRemainder`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L45-L68). For \(\Re s>1\), Euler expansion and orthogonality give
\[
 \sum_{n\equiv1\bmod P}\Lambda(n)(1-\xi_d(n))n^{-s}
       =G_P(s)+\frac{s}{\varphi(P)(s-1)} .
\]
Indeed differentiating the pole removal adds \(1/(s-1)\) to \(A_P'/A_P\), and the extra \(1\) in the definition of \(G_P\) completes \(s/(s-1)\). A single prime weight transforms to
\(\int_{\log n}^\infty(1/n-e^{-v})e^{(1-s)v}dv=n^{-s}/[s(s-1)]\).
Subtracting the linear and constant terms gives the identity used in the proof,
\[
 \int_0^\infty R_P(e^v)e^{(1-s)v}dv
    =\frac{G_P(s)/s-c_P}{s-1}.
 \tag{I.4}
\]
All exchanges here are absolutely convergent. In particular there is no assumption of continuation for the integral across \(\Re s=1\).

## II. A simultaneous estimate for theta mollifiers

Here is a proof using only ordinary character sums and theta duality. The estimates are inspired by the [theta tail method in `QuadraticTwist.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L14-L38). We use the approximation itself, without a theorem on the locations of twisted zeros.

For parity \(j=0,1\), a bounded sequence \(a\), and \(u>0\), use
\[
 w_j(x)=x^je^{-\pi x^2},\qquad
 \theta_j(a;u)=\sqrt u\sum_{n\ge1}a(n)w_j(nu),\qquad
 g_j(s)=\int_0^\infty w_j(x)x^s\frac{dx}{x}
       =\tfrac12\pi^{-(s+j)/2}\Gamma((s+j)/2).
\]
For a primitive nonprincipal \(\eta\) of parity \(j\) and \(T>1\) let \(\mu\) be the Möbius function and set
\[
 M_{\eta,T}(s)=\int_{1/T}^\infty \theta_j(\mu\eta;u)u^{s-1/2}\frac{du}{u},
 \qquad
 P_{\eta,T}(s)=g_j(s)L(s,\eta)M_{\eta,T}(s)-g_j(s)^2.
\]
The first integral defines an entire function.

**Claim II.** For every \(0<\lambda<1\) there are arbitrarily large \(T\) and primes \(d\equiv Q/2-1\pmod Q\) with \(Qd\le T^2\) for which, simultaneously for every \(\psi\bmod Q\) and \(\eta=\psi^*\xi_d\),
\[
 |P_{\eta,T}(s)|\ll T^{\,2\lambda-\frac23(\Re s-1/2)}
                  \quad(1/2\le\Re s\le2).
 \tag{II.1}
\]
Here \(\psi^*\) denotes the primitive inducer. In particular the implied constant can be taken independent of the height. The conductor of \(\eta\) is \(d\,\operatorname{cond}(\psi^*)\) by the Chinese remainder theorem and primitivity on both coprime factors. This includes \(\psi^*=\mathbf1\).

### II.1 A mean bound with no prime restriction

For \(v\ge1\) integral, set \(a_v(n)=a(n)(-v/n^\circ)\), where the symbol is Jacobi and \(n^\circ\) is the odd part. For \(|a(n)|\le1\) and every \(\varepsilon>0\),
\[
 \sum_{1\le v\le T^2}\int_{1/T}^\infty|\theta_j(a_v;u)|\,\frac{du}{u}
     \ll_\varepsilon T^{2+\varepsilon}.
 \tag{II.2}
\]
To see this, for \(1/T\le u\le1\) put \(N=1/u\). In the second moment over \(v\), the term for \(n,m\) contains \(\sum_{v\le T^2}(-v/(nm)^\circ)\). For an odd nonsquare denominator \(D\) this sum is \(O_\rho(D^{1/2+\rho})\) for any \(\rho>0\). In detail, write \(D=k\ell^2\) with \(k>1\) odd and squarefree. The primitive quadratic character modulo \(k\) has all nonzero Fourier sums bounded by \(\sqrt k\), by the prime Gauss sum and the Chinese remainder theorem. Its zero frequency vanishes. Fourier inversion and the geometric sum bound \(O(k/\min(a,k-a))\) at \(1\le a<k\) give \(O(\sqrt k\log(2k))\) for every initial interval. Inclusion–exclusion for \((v,\ell)=1\) costs at most \(\tau(\ell)\) such bounds, since a divisor sharing a prime with \(k\) contributes zero. Use \(\tau(\ell)\ll_\rho\ell^\rho\), obtained by bounding \(e+1\le p^{\rho e}\) for large primes and absorbing the finitely many other suprema for \((e+1)p^{-\rho e}\).

For square \((nm)^\circ\) bound the sum by \(T^2\). The number of these pairs with \(n,m\le X\) is \(O(X\log(2X))\). Both numbers have the form \(2^a k r^2\) with the same odd squarefree \(k\), and the count is bounded by
\[
  \sum_{k\le X}\left(\sum_{a\ge0}\sqrt{X/(2^a k)}\right)^2 .
\]
Thus
\[
 \sum_{v\le T^2}|\theta_j(a_v;u)|^2
   \ll_\rho u\big(T^2 N\log(2N)+N^{3+2\rho}\big).
\]
Indeed the bound for a box of side \(X\) uses \(\sum_{n,m\le X}(nm)^{1/2+\rho}\ll_\rho X^{3+2\rho}\) for nonsquares. Sum the box \(X=N\) and the annuli \(2^{i-1}N<\max(n,m)\le2^i N\) using rapid decay of the larger Gaussian argument. There is a factor \(u\) from squaring \(\sqrt u\). Cauchy–Schwarz costs at most \(T\) on taking the first moment. Since \(N\le T\), integration costs only another \(\log T\) on this range. Take \(0<\rho<\varepsilon\) and absorb logarithms. For \(u\ge1\) the Gaussian gives \(O(e^{-c u^2})\) uniformly. This proves (II.2).

### II.2 Selecting primes using the mean

For primes of the specified class, \((n/d)=(-d/n^\circ)\) for every \(n\ge1\). This follows from \((2/d)=1\) and quadratic reciprocity for \(d\equiv7\bmod8\), including the zero values. Apply (II.2) with the fixed sequences \(a=\psi^*,\mu\psi^*\), with \(j\) the parity of the twist. For dyadic \(X\) take \(T=\sqrt{2QX}\). Among primes \(X<d\le2X\) in the class, the number with
\[
 J_{\eta,T}=\int_{1/T}^\infty
      (|\theta_j(\eta;u)|+|\theta_j(\mu\eta;u)|)\frac{du}{u}>T^\lambda
\]
for at least one \(\psi\) is \(O_{Q,\lambda}(T^{2-\lambda/2})\), by taking \(\varepsilon=\lambda/2\) and summing over the fixed family. These exceptions have summable reciprocals over dyadic intervals. The class itself has divergent reciprocal sum. Indeed orthogonality in the Euler logarithms at real \(s\downarrow1\) gives \(\sum_{d\ {\rm prime\ in\ class}}d^{-s}= h^{-1}\log(1/(s-1))+O_Q(1)\), since higher powers sum absolutely and the other characters have continuous logarithms there by ordinary Dirichlet nonvanishing at \(1\). Hence for arbitrarily large \(T\) one prime works for **all** the characters. Only the sums \(J\) enter this selection.

### II.3 Interpolation

For a selected prime let \(c=\operatorname{cond}(\eta)\le T^2\). Poisson summation on the residue classes, as in [Bed 07 §4.2](../07-theta-overlap/proof.md), gives
\[
 \theta_j(\eta;u)=\epsilon_\eta\theta_j(\bar\eta;1/(cu)),
       \qquad |\epsilon_\eta|=1 .
\]
Indeed the argument of the theta function of Bed 07 is \(cu^2\) and its prefactor here is \(u^{j+1/2}\). There is no constant term for these nonprincipal twists. Consequently the integral with \(\theta_j(\eta;u)\) over \(0<u<\infty\) against \(u^{s-1/2}du/u\) is entire and equals \(g_j(s)L(s,\eta)\), by termwise integration for \(\Re s>1\). On \(\Re s=1/2\) its modulus is at most \(2J_{\eta,T}\) by folding at \(1/\sqrt c\ge1/T\). There \(|M_{\eta,T}|\le J_{\eta,T}\), so \(|P_{\eta,T}|\ll T^{2\lambda}\).

On \(\Re s=2\), the full integral with \(\mu\eta\) is \(g_j(s)/L(s,\eta)\) by the absolutely convergent Euler inverse. The omitted part has size \(O(T^{-1})\), since \(|\theta_j(\mu\eta;u)|\ll u^{-1/2}\) for \(0<u\le1\) by direct Gaussian summation. Also \(|g_j L|\ll1\) there. Thus \(|P_{\eta,T}|\ll T^{-1}\) on this edge. For each fixed \(T,d\) the three integrals defining \(g_j,\ g_jL,\ M_{\eta,T}\) are absolutely bounded throughout the closed strip, using Poisson at zero for \(g_jL\). The three-lines theorem at fraction \(\vartheta=\tfrac23(\Re s-1/2)\) gives \(O(T^{2\lambda(1-\vartheta)-\vartheta})\), proving (II.1). On compact subsets of the strip \(1/g_j\) is bounded by the [gamma function properties](https://dlmf.nist.gov/5.2). No uniform bound on that inverse at all heights is used.
