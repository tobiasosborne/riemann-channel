# A theta overlap before taking determinants

**Partial theorem.** On a rational symplectic plane of a definite theta kernel in the determinant argument, one can get **all the requested mixed entries** as a *first variation* of the squared Hermitian norm, with a Poisson constant term for conductor one. The construction uses a single admissible record, has explicit refinement maps and works for nonreal characters. **I can prove this variation is a metric only on restricted spaces.** These include arbitrary lists in the range (15) and, separately, the full two-dimensional packet span at scales \(r,3r\) for **every primitive character**. For this pair, boxes of side at least 6 suffice once the primes through 5 and the conductor primes are present. The bound 6 is sharp for this averaging rule. For the order-four character with \(\chi(2)=i\) modulo 5, every side length suffices and the limiting imaginary entry is \(+\sqrt3\,\log(9/2)/12\).

There is also a positive construction on *all* packets in §7. Its excess over the desired form is exactly a squared norm. One explicit **upper** bound on the norm of the single packet at scale 1 would force equality everywhere. I have no proof of that bound. Its strength is made precise below.

**Limits of these results.** The part of the twisted lattice used here is a saturated rational line. Its scale drops out by duality. In particular these results hold for other lattices with the same one-dimensional data. The construction uses the oscillator *in* the lift, before integration against automorphic forms. It adds a change of representation, a rule for reading jet orders, rational dilations and a variation of the metric. It does not identify a varied jet with an allowed replacement of the fixed highest weight in the chain, or exhibit the desired Gram as a Petersson Gram of the original output columns. The unvaried oscillator Gram fails the proposed test. For zeta, §5.1 rules out a fixed averaging length even with a growing set of primes, and gives necessary growth rates for variable lengths. Nothing below uses a zero-line hypothesis, the final determinant comparison, or a factorization of the target matrix.

## 1. Which geometry is used

Inner products are antilinear on the left. Write \(q\) for the primitive conductor of \(\chi\), \(\delta=(1-\chi(-1))/2\), \(b=\mathbf1_{q=1}\). The symbol \(N\) below is a resolution, independent of the prime level in an admissible record. Keep a single record fixed. For example take \(q_0=18480q\). The residue \(q_0/2-1\) is coprime to \(q_0\), so Dirichlet's theorem in progressions supplies a prime \(d\) for the [fixed parameters](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L58-L74). Use the preliminary [existence of data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906) at one sufficiently large integer. No compatibility of *different records* is assumed.

Here and below the source references are to [the reading guide](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md) and files under `grh/src` at revision `72fead102f663d5c7a407964a13dc0cf9d977207`. I inspected declarations and relevant definitions, without building Lean. The arguments in this note are given on paper.

### 1.1 A rational line with simultaneous integrality

Write \(I_\iota\) for the intersection defining `targetLattice.integralVectors` at a coefficient embedding \(\iota\) over \(p\). A vector \(y\) lies in it just when every \(\Theta_\xi y\) with \(p\nmid\operatorname{normQ}(\xi)\) is integral at \(\iota\). Write \(h(y)=\|\Theta_1 y\|^2\) in the terminal value metric. The trivial twist is always allowed.

**Lemma.** There is a nonzero normalized Poincaré column \(y\) such that
\[
       \mathcal L=\mathbb Q y\ \cap\ \bigcap_\iota I_\iota
                  =\mathbb Z\eta,\qquad h(\eta)>0.                    \tag{1}
\]
The two choices of primitive generator differ by sign.

**Proof.** By `enough_forms` the translates have positive-dimensional span, since the rank is positive and the large weight exceeds 2. By `span_short_integralRamified_eq_top` choose a nonzero image of one of the spanning integral source forms. For this \(y\), the conjugate coordinate vectors of \(\Theta_1 y\) are bounded in a fixed rational positive definite metric, uniformly over \(\operatorname{Aut}\mathbb C\). Thus every coordinate is algebraic. Indeed a transcendental coordinate could be included in a transcendence basis, sent to itself plus an arbitrary integer, and the automorphism extended to the algebraic closure. In particular \(h(y)\) is algebraic and is positive by injectivity.

Apply the proof of `indexLe_of_mem_image_normalizedPoincare` to the singleton. The local loss \(e_p=\dim(\mathrm{SourceForm})\,\mathrm{divisibilityError}(p)\) vanishes outside a finite set. For each \(\iota\mid p\) a scalar of valuation between 0 and \(e_p\) takes \(y\) into \(I_\iota\). So does \(p^{\lceil e_p\rceil}\), by the module property. The product over the exceptional primes gives a common nonzero integer multiple. Conversely if \(c\in\mathbb Q\) and \(cy\) is in every \(I_\iota\), the integral-pairing axiom applied at \(\bar\iota,\iota\) gives \(|c^2h(y)|_\iota\le1\) for every \(\iota\). The nonzero algebraic number \(h(y)\) is a unit away from finitely many primes and has bounded valuations at the others. Hence the denominators of the admissible \(c\)'s divide a single integer. The nonzero subgroup of this cyclic group is cyclic. This proves (1).

The ingredients are [ShortAndEnough, lines 46–50, 254–286, 338–368 and 443–453](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L338-L368), [IntegralTargetForms, lines 56–116](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L56-L116), and the [twisted lattice axioms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L105-L134). Only finiteness of the short bound is used.

Give the real line the norm \(c_\infty |x|\) on \(x\eta\), where \(c_\infty=\sqrt{h(\eta)}\). At \(p\) take the supremum of the gauges of the lifts of \(\eta\) over the allowed twists, embeddings above \(p\) and finite arguments, denoted by \(c_p\). Homogeneity gives \(c_p|x|_p\) on rational multiples and then on the completion. We have \(p^{-1}<c_p\le1\), since otherwise \(\eta/p\) would also be everywhere integral. The dual norm in the basis \(\eta^\vee(\eta)=1\) is \(c_v^{-1}|x|_v\). This uses the [gauge homogeneity and definition of integral forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L144-L150). No assertion about finite generation of the full intersections is needed.

### 1.2 A plane of the actual oscillator

Take the standard definite pair \(X_i,X_{i+1}\) of one upper-chain edge and its matrix space \(V=\operatorname{Hom}(X_i,X_{i+1})\). See [Columns, lines 812–860](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L812-L860). Two aspects of this model will be used.

* The order symbols are genuine jet directions. For a variable \(X\) at one matrix entry and one infinite place, the \(j\)-th jet of `jetSeries` at scale \(c\) is the theta functional on the integrated datum with real polynomial \(c^j X^j\). This is [ThetaJets, lines 85–111](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/ThetaJets.lean#L85-L111). For standard data of level one, the integral scaling \(d\,\mathrm{jetScale}\) is covered by [Vacuum/Divisibility, lines 48–61](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L48-L61), including split primes. The actual `liftKernel` specifies its own scale and diagram. At infinity \(X^j/\sqrt{j!}\) are orthonormal, \(X^*=\partial_X\), and \(X\partial_X\) has eigenvalue \(j\), by [PolynomialVectors, lines 154–198](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Fock/PolynomialVectors.lean#L154-L198). We use the amplitudes in this orthonormal basis. We do not apply the factorial normalization to a finite integral module.
* On the rational vector space underlying \(V\) the lattice \(P=\) `idealLattice` has the alternating pairing \(\omega=\operatorname{Im}(u^*v)/\pi\) in the scaled real coordinates. It has full rank and \(\{v:\exp(2\pi i\omega(v,P))=1\}=P\) among rational vectors. See [ThetaDictionary, lines 110–141, 173–230 and 398–408](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/ThetaDictionary.lean#L173-L230). In a lattice basis the matrix is therefore integral and unimodular. Indeed the dual with respect to the integral matrix is rational, so equality of the rational lattices suffices.

Mark a primitive \(e\in P\), a partner with pairing 1 and a symplectic completion. These exist by unimodularity, splitting off the plane and iterating on its integral orthogonal complement. Identify \(\mathcal L\oplus\mathcal L^\vee\) with this plane in the marked bases. **The marking is additional data.** In particular the complex structure of the original Fock model need not preserve this rational plane. Its finite cyclic Fourier pairings are actual commutators of theta translations. For example the pairing of \(je\) with \(k\) times the partner divided by \(B\) is \(\exp(2\pi i jk/B)\). Compare [FourierInversion, lines 257–295](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/FourierInversion.lean#L257-L295).

### 1.3 Metric comparison, including the mixed entries

Here is a justification for using a Schrödinger coordinate of this oscillator. It also specifies which completion is being used. Let \(d_0=\tfrac12\operatorname{rank}_{\mathbb Z}P\), \(A=\mathbb A_{\mathbb Q}^{d_0}\), \(R=\mathbb Q^{d_0}\). In the rational symplectic basis the adelic phase space is \(A\oplus A\), with rational subgroup \(R\oplus R\). Take the standard additive character \(\psi\) trivial on \(\mathbb Q\), with \(\psi_\infty(x)=e^{-2\pi i x}\). The cocycle is \(\beta((u,v),(u',v'))=\psi((u\cdot v'-u'\cdot v)/2)\). Indeed the real factor on rationals is \(\exp(-\pi i\omega)\), the finite factor is its inverse by `exp_ratRiemannForm` in the preceding source, and rational vectors are dense separately at infinity and in the finite adeles. The identification with a rational adelic space just expands \(E\) in a rational basis, with the point and idele scalings in `vecAtPoint`.

With self-dual Haar measures let
\[
 W(u,v)\varphi(x)=\psi(v\cdot(x+u/2))\varphi(x+u),\qquad
 Z\varphi(u,v)=\sum_{d\in R}(W(u,v)\varphi)(d).
\]
Start with Schwartz–Bruhat functions. These operators multiply with cocycle \(\beta\). The sum has the section law \(\beta(\gamma,z)Z\varphi(z+\gamma)=Z\varphi(z)\) for rational \(\gamma\). Moreover
\[
  \int_{(A/R)^2}\overline{Z\varphi(z)}Z\varphi'(z)\,dz
                  =\int_A\overline{\varphi(x)}\varphi'(x)\,dx.          \tag{2}
\]
Products of sections descend to the quotient. For fixed \(u\) strip off \(\psi(v\cdot u/2)\), then apply Parseval in \(v\) using \((A/R)^\wedge=R\), and unfold in \(u\). Conversely, the Fourier coefficients in \(v\) of any square-integrable section after this same phase removal give \(\varphi(d+u)\) for \(u\) in a fundamental domain. The section law gives the rest. Thus \(Z\) is onto the space of sections. For the standard adelic Fourier duality used here see [Ramakrishnan–Valenza, Ch. 7, p. 270](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/Fourier_Analysis_on_Number_Fields.pdf#page=290).

In the lift model the map \(F\mapsto(z\mapsto\theta(\varrho(z)F))\) has precisely this section law and precisely the norm on the left of (2), by [AdelicRepresentation, lines 1027–1046](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/AdelicRepresentation.lean#L1027-L1046). The closure of its image for this norm is nonzero and invariant under the same Heisenberg translations. In the \(Z\)-picture a nonzero \(\varphi\) is cyclic. If \(g\) is perpendicular to every \(W(u,v)\varphi\), Fourier uniqueness gives \(\bar g(x)\varphi(x+u)=0\) almost everywhere for each \(u\). Integrating the squared absolute value in \(x,u\) gives \(\|g\|^2\|\varphi\|^2=0\). This proves the claimed isometry of the Hermitian completion.

**The smooth tests really belong to the lift model.** Denote the intertwiner just obtained, from the original space of data to \(L^2(A)\), by \(U\). The original space is complete for its own norm, its Heisenberg translations are continuous isometries, and the Hermitian pairing is bounded for that norm. See [HeisenbergModel, lines 385–423, 455–458 and 529 ff.](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/HeisenbergModel.lean#L529). In particular \(U\) is bounded for the original norm. Choose a nonzero datum \(G\) and a Schwartz–Bruhat function \(l\) with \(\langle l,UG\rangle\ne0\). For any Schwartz–Bruhat \(\varphi\) determine a Schwartz–Bruhat function \(a(u,v)\) by partial Fourier inversion,
\[
   \int_A a(u,v)\psi(v\cdot x)\,dv
             =\varphi(x-u/2)\overline{l(x+u/2)} .
\]
Then \(\int a(u,v)W(u,v)\,du\,dv\) is exactly the map \(g\mapsto\varphi\langle l,g\rangle\), by substituting \(x+u/2\) for \(x\) on the right and integrating in \(u\). This holds first on smooth tests and then by boundedness on \(L^2\). The corresponding integral of \(a(u,v)\varrho(u,v)G\) converges in the original norm since \(a\in L^1\). Applying \(U\) gives \(\varphi\langle l,UG\rangle\), so \(\varphi\) lies in the actual image. Both resulting sections are continuous and agree almost everywhere, hence everywhere. In particular \(\theta(U^{-1}\varphi)=\sum_{d\in R}\varphi(d)\) on these tests. The discontinuous interval inputs below use the Hermitian completion only for norms, with no point evaluation on \(L^2\).

Use just the marked position coordinate, holding the others in a fixed unit vector. Any comparison of mixed norms on this coordinate is now a comparison in (2). The behavior under changes of markings is explicit. Changing a symplectic basis changes the section coordinates by a measure-preserving intertwiner. Changing the sign of a generator acts by parity, and a change of the size constants \(c_v\) cancels against the dual constants in §3. These are forms of independence we can prove. No equivariance with the entire unitary tower is claimed.

## 2. Order packets and connecting maps

Here is an explicit input map including the normalization of the finite datum. Take the integrated data \(J_j\) with real part \(X^j/\sqrt{j!}\) and the finite vacuum, equivalently the [integral vacuum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L320-L323) with its nonzero common scale removed. The insertion into the full vacuum is the tensor product with the finite vacuum by [AdelicRepresentation, lines 960–963](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/AdelicRepresentation.lean#L960-L963) and the real [integrated vacuum identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/HeisenbergModel.lean#L633-L649). Thus the \(J_j\) are orthonormal by the [tensor inner product](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/WeilOperators.lean#L601-L622). For \(F=\sum_j w_j J_j\), its coefficients are actual polarized theta means
\[
  w_j=\int\overline{\theta(\varrho(z)J_j)}\,\theta(\varrho(z)F)\,dz
\]
on the phase quotient of (2). In particular this retains the phases of the individual displaced data even if an undisplaced jet happens to vanish.

Read this finite jet amplitude \(w=(w_j)_{j\ge1}\) as a function on the positive half of the position line, in units of \(\eta\), by
\[
   I_N w(x)=\sum_{j\ge1}\frac{j w_j}{\sqrt N\,x}
                \mathbf1_{[j/N,(j+1)/N)}(x).                           \tag{3}
\]
This is an additional sampling rule. It holds \(x f(x)\) constant on a cell, so the recorded value at its left end is \(\sqrt N w_j\). Equivalently, apply the degree operator to the coefficients before extending by the reciprocal coordinate. It has \(\|I_N w\|^2_{L^2(dx)}=\sum j|w_j|^2/(j+1)\). It is asymptotically isometric on orders tending to infinity. In particular for the specified \(w_{N,r}\),
\[
 I_N w_{N,r}=\frac{\sqrt r}{x}
       \mathbf1_{[\lceil Nr\rceil/N,\lceil2Nr\rceil/N)}(x)
       \longrightarrow f_r(x)=\frac{\sqrt r}{x}\mathbf1_{[r,2r)}(x).
\]
Subdivision of a cell gives the exact maps
\[
 (R_k w)_{kj+l}=\frac{\sqrt k\,j}{kj+l}w_j\quad(0\le l<k),\qquad
 I_{kN}R_k=I_N,\qquad R_{k'}R_k=R_{k'k}.                              \tag{4}
\]
Set unused indices to zero. On resolutions divisible by the denominators of the rational scales, \(R_k w_{N,r}=w_{kN,r}\).

For a finite set \(S\) of primes containing those dividing \(q\), set \(c(p)=v_p(q)\), and let \(\chi_p\) be the factor of \(\chi\) on \(\mathbb Z_p^\times\) by the Chinese remainder theorem, trivial if \(c(p)=0\). Use
\[
 f^\delta(x)=2^{-1/2}\operatorname{sgn}(x)^\delta f(|x|),\qquad
 e_p(x)=(1-p^{-1})^{-1/2}\mathbf1_{\mathbb Z_p^\times}(x)\chi_p(x).
\]
These are the parity and unit-character projections on a line. The convention is \(\prod_{p\mid q}\chi_p(n)=\chi(n)\) for \(n\) prime to \(q\). In terms of the places of the record this is the character through the projection \((\mathbb Z/q_1)^\times\to(\mathbb Z/q)^\times\). At primes dividing \(q_1\) but not \(q\) use the action on the **conductor** quotient. Such a prime need not act invertibly on the larger group. This avoids making the character imprimitive. The auxiliary automorphic twists \(\xi\) in (1) play a separate role.

Let \(\Phi_S(f)\) be the tensor of \(f^\delta\), these \(e_p\) for \(p\in S\), and \(\mathbf1_{\mathbb Z_p}\) elsewhere, with \(\mathbb Z_p\) of measure one. Put \(D_\lambda\Phi(x)=\Phi(\lambda x)\) simultaneously at all places. For positive rational \(\lambda\) this is unitary by the product formula. For an integer \(m\ge1\) take the box average
\[
 Y_{S,m} f =
 m^{-|S|/2}\sum_{\mathbf i\in\{0,\ldots,m-1\}^S}
 D_{\prod_{p\in S}p^{i_p}}\,\Phi_S(f).                                \tag{5}
\]
Its terms have mutually disjoint finite valuation shells. Consequently
\(\langle Y_{S,m} f,Y_{S,m}g\rangle=\langle f,g\rangle\) exactly. For \(p\in S\), translating the box gives
\(\|(D_p-1)Y_{S,m}f\|^2=2\|f\|^2/m\). These are approximately invariant vectors. There is no nonzero invariant vector asserted in the ordinary Hilbert space.

One uniform choice is \(S_N=\{p:p\le N\text{ or }p\mid q\}\), \(m=N\). The vectors are \(Y_{S_N,N} I_N w\). On their image, send \(Y_{S_N,N} I_N w\) to \(Y_{S_{kN},kN} I_{kN}R_k w\). These maps compose and are isometries for the unvaried metric. They can also be implemented by inserting the new unit-shell states, then copying the old exponent box by rational dilations into disjoint translates tiling the new box, with square-root normalization. For a newly inserted prime the old dilations acted by units, which fix its unramified shell. This describes the maps without an inverse on the whole oscillator. For the varied forms below compatibility means that their pullbacks converge on each fixed packet span, uniformly over further refinements. We prove an \(O(1/N)\) bound for rational aligned packets.

**A counterexample to the unvaried prescription.** Even before averaging, distinct orthonormal monomial orders do not interact. More generally, any common linear map on their span intertwining the circle of degree rotations with a unitary action makes different orders orthogonal, by invariance against \(e^{i(j-j')t}\). This includes invariant-subspace restrictions and equivariant Hilbert quotients, and is stable under adding any number of such spaces. It gives zero between the two disjoint packets \(1,3\) at every resolution. So do (3) and (5) with their ordinary metric. Section 6 shows the required entry is nonzero. This obstruction disappears once one allows a form which mixes degrees.

## 3. A variation in the theta norm

On a position coordinate at \(v\), put \(A_v=\log(c_v|x|_v)\), and on the dual coordinate put \(A_v^\vee=\log(c_v^{-1}|y|_v)\). For \(S^+=S\cup\{\infty\}\) use the additive Fourier transform \(\mathcal F\) on those coordinates with self-dual measures and write \(A=\sum_{v\in S^+}A_v\), \(A^\vee=\sum_{v\in S^+}A_v^\vee\). Take the derivative of the ordinary theta pairing (2) of
\[
              U_z F=e^{z A^\vee/2}\mathcal F e^{z A/2}F
                   \quad (z\text{ real near }0).
\]
At zero the derivative of the pairing is the form
\[
  \langle F,H_S G\rangle,\qquad
  H_S=A+\mathcal F^* A^\vee\mathcal F
     =\sum_{v\in S^+}(\log|x|_v+
                  \mathcal F_v^*\log|y|_v\mathcal F_v).                \tag{6}
\]
All \(c_v\)'s disappear place by place. The derivative exists on our tensors. At infinity the inputs are piecewise smooth, compactly supported away from zero, and their Fourier transforms, also after multiplying the inputs by a small power or log, are \(O((1+|y|)^{-1})\) by integration by parts on each piece. At a finite prime the inputs are locally constant on finitely many shells and their transforms are bounded with compact support. The needed powers and logarithms are integrable near zero. These estimates also justify polarization. The expression is invariant under every \(D_\lambda\), since the dual translation of log size is opposite to the original one.

This step uses an additional operator. It is the local **conductor operator** of [J.-F. Burnol, §F, pp. 14–15](https://arxiv.org/pdf/math/9902080#page=14). I checked the ramified scalar and the unramified matrix there. The computation below gives them directly and explains how the box average and the finite packets enter. Taking a derivative of a positive norm does **not** by itself give a positive form.

For \(H_f(z)=\int_0^\infty f(x)x^{z-1}dx\), include the zero-mode contribution
\[
  P(f,g)= b\big(\overline{H_f(0)}H_g(1)+
                    \overline{H_f(1)}H_g(0)\big).
\]
Its origin is the pair of Poisson constant terms in §4. It is an additional summand for the trivial character. It has no sign on the whole test space. The form to test is
\[
  \mathcal E_{S,m}(f,g)=
       \langle Y_{S,m} f,H_S Y_{S,m} g\rangle + P(f,g).               \tag{7}
\]

### 3.1 The finite places in (7)

Write \(t=p^{-1}\), \(d_p=1-t\), and \(e_{p,k}(x)=p^{-k/2}e_p(p^k x)\), an orthonormal sequence indexed by \(k\in\mathbb Z\). At \(c(p)>0\) the Fourier transform of \(e_p\) is supported on \(v_p(y)=-c(p)\). For \(v_p(y)<-c(p)\) average the additive phase on each coset modulo \(p^{c(p)}\). For \(v_p(y)>-c(p)\) multiply by a unit trivial on the additive phase but nontrivial under \(\chi_p\), using minimality of the conductor. Thus the local operator in (6) on \(e_p\) is \(c(p)\log p\), and the same holds on its dilates.

For \(c(p)=0\),
\[
   \widehat e_p(y)=d_p^{-1/2}
             (\mathbf1_{\mathbb Z_p}(y)-t\,\mathbf1_{p^{-1}\mathbb Z_p}(y)).
\]
The diagonal expectation of \(v_p(y)\) is zero. Indeed the mass at valuation \(-1\) is \(t\), and the first moment on nonnegative valuations is \(d_p^2\sum_{l\ge0} l t^l=t\). The position log is zero on the initial shell. For \(k>0\), \(\widehat e_{p,k}(y)=p^{k/2}\widehat e_p(p^{-k}y)\). Its support lies in \(\mathbb Z_p\), where \(\widehat e_p=\sqrt{d_p}\). In the cross moment of \(v_p(y)\), change variables \(y=p^k z\). The constant \(k\) drops out since \(\int\widehat e_p=e_p(0)=0\). What remains is
\[
 p^{-k/2}\sqrt{d_p}\int v_p(z)\widehat e_p(z)\,dz=p^{-k/2},
\]
since \(\int_{\mathbb Z_p} v_p(z)\,dz=t/d_p\) and \(\int_{p^{-1}\mathbb Z_p}v_p(z)\,dz=p(t/d_p-1)\). The position cross term is zero. Hence the local off-diagonal matrix coefficient is \(-p^{-k/2}\log p\). Dilation invariance and adjunction give the other entries.

In (5) different exponent lists can interact through \(H_p\) only if they differ at \(p\) alone. For a positive increment \(k\) at an unramified \(p\), the real factor contributes
\(p^{k/2}\int_0^\infty\bar f(x)g(p^k x)\,dx\). The other finite places contribute \(\prod_{\ell\mid q}\chi_\ell(p)^k=\chi(p^k)\). The two powers of \(p^{k/2}\) cancel. There are exactly \((m-k)_+m^{|S|-1}\) choices of the two box indices for this directed increment. With \(B_n(f,g)=\int_0^\infty\bar f(x)g(nx)\,dx\), this proves
\[
\begin{aligned}
 \mathcal E_{S,m}(f,g)
  ={}&P(f,g)+\mathcal A_\delta(f,g)+\log q\,\langle f,g\rangle\\
 &-\sum_{\substack{p\in S\\k\ge1}}(1-k/m)_+\log p
   \left[\chi(p^k)B_{p^k}(f,g)
             +\overline{\chi(p^k)B_{p^k}(g,f)}\right],\\
 \mathcal A_\delta(f,g)={}&
    \langle f^\delta,H_{\{\infty\}}g^\delta\rangle .
\end{aligned}\tag{8}
\]
Here \(H_{\{\infty\}}\) denotes just the real summand, with the subscript listing the place explicitly. Ramified primes give \(\log q\) on the diagonal and no off-diagonal terms. In particular no restriction to inert primes has been imposed, and the complex character has not been averaged against its conjugate on the same directed edge.

### 3.2 A second check in the finite order space

One can see the same prime-power operator without inserting any prime weights. On orders \(1,\ldots,J\) set \(T_n w(j)=w(nj)\) with zero extension, \(A_0 w(j)=\log(j)w(j)\), and \(M=\sum_{n\le J}\chi(n)T_n\). The maps are restrictions along multiplication by \(n\) on (1). The coefficient \(\chi(n)\) is also induced by pullback \(a\mapsto na\) on the unit-character function on \(\mathcal L/q\mathcal L\) extended by zero. The operator \(A_0\) is the logarithm of the positive degree operator, or the log index \(\log[\mathcal L:j\mathcal L]\). Then
\[
                 [M,A_0]M^{-1}=\sum_{n\le J}\chi(n)\Lambda(n)T_n.      \tag{9}
\]
Indeed \(M\) is unipotent, \(T_nT_l=T_{nl}\), and multiplying the proposed right side by \(M\) gives \(\chi(n)\sum_{d\mid n}\Lambda(d)=\chi(n)\log n\) at \(T_n\). For each fixed \(n\), \(\sum_j\overline{w_{N,r}(j)}w_{N,s}(nj)\) tends to \(B_n(f_r,f_s)\) by Riemann summation. The nonzero \(n\)'s are uniformly bounded on a fixed list. This checks the sign and orientation in (8) by a different calculation. Formula (9) is a new operation on orders. It makes no claim about the divisibility of individual derivatives.

## 4. Identification of the mixed entries

### 4.1 The real place and the limit

For compactly supported, piecewise smooth \(f,g\) away from zero put
\(u(v)=e^{v/2}f(e^v)\), \(v_g(v)=e^{v/2}g(e^v)\),
\(\alpha=(1+2\delta)/4\), \(w_\delta(t)=e^{-(\delta+1/2)t}/(1-e^{-2t})\) for \(t>0\). Write \(\tau_t u(x)=u(x+t)\) and \(\Psi=\Gamma'/\Gamma\). Then
\[
\begin{aligned}
 \mathcal A_\delta(f,g)
 &=\int_{\mathbb R}
  \overline{H_f(1/2+i y)}H_g(1/2+i y)
  \left[-\log\pi+\Re\Psi(\alpha+i y/2)\right]\frac{dy}{2\pi}\\
 &=(\Psi(\alpha)-\log\pi)\langle f,g\rangle
   +\int_0^\infty w_\delta(t)
        \langle(\tau_t-1)u,(\tau_t-1)v_g\rangle\,dt .
\end{aligned}\tag{10}
\]

To see the first identity, take the parity Fourier transform on the positive half-line, in the coordinates \(f\mapsto f^\delta\) of §2. Its Mellin transform is
\[
   \gamma_\delta(z) H_f(1-z),\qquad
   \gamma_\delta(z)=(-i)^\delta\pi^{1/2-z}
           \frac{\Gamma((z+\delta)/2)}{\Gamma((1-z+\delta)/2)}.
\]
Indeed the kernels on the half-line are \(2\cos(2\pi xy)\) and \(-2i\sin(2\pi xy)\). Insert \(e^{-\epsilon y}\), integrate \(y^{z-1}e^{-(\epsilon\pm 2\pi ix)y}\), let \(\epsilon\downarrow0\) in the open strip and use gamma reflection and duplication. The support away from zero and the Fourier bound in §3 justify the limit. The multiplier has modulus one on the middle line. Multiplication by log size differentiates the Mellin transform. In (6) the \(H_g'\) terms therefore cancel, and \(\gamma_\delta'/\gamma_\delta\) supplies the indicated real multiplier by Mellin Plancherel. For the second identity subtract the integral for \(\Psi(\alpha)\) from that for \(\Re\Psi(\alpha+i y/2)\), substitute \(2t\) for the integral variable and use \(2-2\cos(yt)=|e^{iyt}-1|^2\). Apply Tonelli on the diagonal and polarize. See [DLMF §5.5](https://dlmf.nist.gov/5.5) and [5.9.16](https://dlmf.nist.gov/5.9.E16).

For a common support \([a_0,a_1]\subset(0,\infty)\), only \(p^k<a_1/a_0\) can contribute in (8). Thus the limit \(\mathcal E(f,g)\) is (8) with all primes and box factors 1. Once \(N\ge a_1/a_0\), the difference from \(S_N,N\) is bounded by
\[
    \frac{2\|f\|_2\|g\|_2}{N}
                 \sum_{p^k<a_1/a_0}\frac{k\log p}{p^{k/2}}.            \tag{11}
\]
This follows from \(\|g(n\cdot)\|_2=n^{-1/2}\|g\|_2\). It proves the asserted uniform compatibility, including for any two refinements of a common aligned resolution. For moving endpoints in a compact subinterval of \((0,\infty)\), the log-coordinate functions of (3) have uniformly bounded suprema and total variations. Their squared translation differences are \(O(\min(t,1))\), by the \(L^1\) translation bound for bounded variation times the sup bound. Since \(w_\delta(t)=O(1/t)\) near zero and decays at infinity, dominated convergence in (10), and ordinary \(L^2\) convergence in (8), give the same conclusion in the limit for all real \(r,s\), with continuous entries. The pole integrals also converge by the common compact support.

### 4.2 The zero mode on this plane

For later use evaluate the theta sum of §1.3 on the marked coordinate with Gaussian \(x^\delta e^{-\pi t x^2/q}\) at infinity, \(\mathbf1_{\mathbb Z_p}\) at \(p\nmid q\), and \(\chi_p\mathbf1_{\mathbb Z_p^\times}\) at \(p\mid q\). At the other position coordinates take \(\mathbf1_{\mathbb Z_p}\) at every finite prime and a real smooth bump supported in \((-1,1)\) with value 1 at 0. Only their zero coordinates contribute. We get
\[
       b+2\vartheta_\chi(t),\qquad
       \vartheta_\chi(t)=\sum_{n\ge1}\chi(n)n^\delta e^{-\pi t n^2/q}.
\]
The Gaussian is the size Gaussian on the primitive lattice line in units of its own generator. The power \(x^\delta\) selects the lowest degree of the required parity. Unlike (5), this calculation uses the full integral balls outside the conductor. This is a new choice of test data in the same oscillator.

Poisson summation on the residue classes modulo \(q\) gives
\[
 \vartheta_\chi(t)=\epsilon_\chi t^{-\delta-1/2}\vartheta_{\bar\chi}(1/t)
                         +\tfrac b2(t^{-1/2}-1),\qquad
 \epsilon_\chi=(-i)^\delta q^{-1/2}\sum_{a\bmod q}\chi(a)e^{2\pi i a/q}.
\]
Indeed the Fourier transform of the Gaussian is \(\sqrt{q/t}\exp(-\pi q y^2/t)\), and a factor \(x\) adds \(-i qy/t\). The character sum at frequency \(l\) is the original Gauss sum times \(\bar\chi(l)\), by changing variables on units and, for nonunits, by the same primitivity argument as in §3.1. Finite Parseval gives modulus \(\sqrt q\) for the Gauss sum. For \(q=1\) the Gauss sum is 1. The Mellin integral of \(\vartheta_\chi(t)t^{(z+\delta)/2}\,dt/t\) from 0 to infinity, initially on \(\Re z>1\), is
\[
         \mathcal L_\chi(z)=(q/\pi)^{(z+\delta)/2}
                        \Gamma((z+\delta)/2)L(z,\chi).
\]
Here \(\mathcal L_\chi\) denotes a function, while \(\mathcal L\) in (1) is a lattice. Splitting at one and using Poisson on the lower half gives two entire rapidly convergent integrals over \([1,\infty)\), plus \(b((z-1)^{-1}-z^{-1})\). This gives the functional equation
\(\mathcal L_\chi(z)=\epsilon_\chi\mathcal L_{\bar\chi}(1-z)\) and the two simple poles in the trivial sector. Pairing their contributions against
\(h_{f,g}(z)=\overline{H_f(1-\bar z)}H_g(z)\) gives precisely \(P(f,g)\). This explains why (7) includes a separate term and fixes its normalization.

### 4.3 The corrected kernel

For completeness the contour argument here identifies the variation. It is not used to deduce its sign. The only analytic zero facts needed are the ordinary open strip, unit-interval count and avoiding heights recorded in [Bed 03, §2.1](../03-hecke-walk/derivation.md). For primitive characters see also [DLMF §25.15](https://dlmf.nist.gov/25.15).

Integrate \(h_{f,g}(z)\mathcal L_\chi'(z)/\mathcal L_\chi(z)\) up the line \(\Re z=2\) with measure \(dz/(2\pi i)\) and move to \(-1\). On this closed strip \(h_{f,g}=O((1+|\Im z|)^{-2})\) by bounded variation in log coordinates. The horizontal sides vanish on the avoiding heights. The residues are the nontrivial zeros with multiplicity, less \(P\). By reflection the subtracted left integral becomes the right integral with \(\bar\chi\) and \(h_{f,g}(1-z)\), with a plus sign. On the right each logarithmic derivative is
\[
  \tfrac12\log(q/\pi)+\tfrac12\Psi((z+\delta)/2)
                         -\sum_{n\ge2}\chi(n)\Lambda(n)n^{-z}
\]
with its own character. For the first two terms move to the middle line and use (10). For each Dirichlet term Mellin inversion gives \(B_n(f,g)\) from \(h_{f,g}(z)n^{-z}\), and \(\overline{B_n(g,f)}\) from \(h_{f,g}(1-z)n^{-z}\). For example the first is the Plancherel pairing of \(f\) with \(x\mapsto g(nx)\) after moving this individual integral to the middle line. Absolute convergence on the initial line justifies the termwise argument. Thus (8) yields
\[
                  \mathcal E(f,g)=\sum_\rho h_{f,g}(\rho).             \tag{12}
\]
No zero has been projected onto a line. Each series here is absolutely convergent.

For \(f_r\) in (3),
\[
 H_{f_r}(z)=r^{z-1/2}H(z),\qquad H(z)=\frac{1-2^{z-1}}{1-z}.
\]
Hence with \(L=\log 2\), \(a=2^{-1/2}\), \(t=\log(s/r)\),
\[
\begin{aligned}
  \mathcal E(f_r,f_s)
   &=\sum_\rho e^{(\rho-1/2)t}
       \frac{(1-2^{\rho-1})(1-2^{-\rho})}{\rho(1-\rho)}\\
   &=(1+a^2)K_\chi(t)-aK_\chi(t+L)-aK_\chi(t-L)=D_\chi(t).
\end{aligned}\tag{13}
\]
The last equality uses the unconditional identity in [Bed 04, B.3 and B.8](../04-right-space/right-space.md), including the continuous diagonal. In particular for positive \(t\), \(K_\chi(t)=e^{t/2}(S_\chi(e^t)-bt-A_\chi-e_\chi(e^t))\), with **both** the finite parts and the trivial-zero terms in that reference. This comparison checks the correction without choosing any of the weights of (5) or (6) from the kernel.

## 5. Where this is a positive construction

Suppose \(u\) is supported on a log interval of length \(T>0\). Set
\[
  \lambda_T(t)=\cos\frac{\pi}{\lceil T/t\rceil+1},\qquad
  a_t(u;\zeta)=2\lambda_T(t)\|u\|^2
                         -2\Re\langle u,\zeta\tau_t u\rangle
             \quad (t>0,\ |\zeta|=1).
\]
**Finite-chain lemma.** \(a_t\) is a sum of squares with a rule independent of \(u\). Write the interval as \([v_0,v_0+T)\), decompose by \(v=v_0+s+jt\), \(0\le s<t\), and use just indices in the interval. Each nonempty chain has length \(l\le\lceil T/t\rceil\). Replace the \(j\)-th amplitude by \(\zeta^j u(v_0+s+jt)\), \(0\le j<l\), then take its orthonormal sine transform with entries
\(\sqrt{2/(l+1)}\sin(\pi k(j+1)/(l+1))\), \(1\le k\le l\).
The matrix of the sum of the forward and backward truncated shifts is path adjacency. The addition formula for sine gives its eigenvalues \(2\cos(\pi k/(l+1))\). Weight the squared sine coefficients by
\[
                 2\big(\lambda_T(t)-\cos(\pi k/(l+1))\big)\ge0.        \tag{14}
\]
Integrating in \(s\) gives \(a_t\). In particular \(\lambda_T(t)=0\) for \(t\ge T\).

For a **nonprincipal** primitive character define
\[
\begin{aligned}
 C(q,\delta,T)={}&\log(q/\pi)+\Psi(\alpha)
   +2\int_0^\infty w_\delta(t)(1-\lambda_T(t))\,dt\\
   &-2\sum_{\substack{p^k<e^T\\p\nmid q}}
         \frac{\log p}{p^{k/2}}\lambda_T(k\log p).
\end{aligned}
\]
A sufficient range for the promised metric is
\[
 \boxed{\quad T=\log(2r_{\max}/r_{\min}),\qquad C(q,\delta,T)\ge0 .\quad}        \tag{15}
\]
This test involves no zeros or unknown kernel entries. For every fixed \(T\) it holds for all sufficiently large conductors. The integral is finite since \(1-\lambda_T(t)=O_T(t^2)\) at zero. The expression is nonincreasing in \(T\). The integral varies continuously by dominated convergence. The finite sum can jump immediately to the right of a multiple of \(k\log p\), including at the first entry of a prime power. For this reason use exactly aligned rational packets at an endpoint of the range. For example, on a band of ratio 6, any odd primitive character of conductor at least \(10^3\) passes even upon omitting the nonnegative integral and bounding each \(\lambda_T\) by 1. Indeed \(\log(10^3/\pi)+\Psi(3/4)>4.65\), whereas \(2\sum_{n=2}^5\Lambda(n)/\sqrt n<4.4\).

**Proof of positivity and construction of components.** In (8) use \(B_n(f,f)=n^{-1/2}\langle u,\tau_{\log n}u\rangle\). Replace the summands \(\log p/p^{k/2}\) in \(C\) by
\(d_{p,k}=\mathbf1_{p\in S}(1-k/m)_+\log p/p^{k/2}\), obtaining \(C_{S,m}\ge C\). Then exactly
\[
 \mathcal E_{S,m}(f,f)= C_{S,m}\|u\|^2
       +\int_0^\infty w_\delta(t) a_t(u;1)\,dt
       +\sum_{\substack{p^k<e^T\\p\nmid q}}
               d_{p,k}\,a_{k\log p}(u;\chi(p^k)).                    \tag{16}
\]
Thus the vector can either be read in the image (5) with metric (7), or by taking \(\sqrt{C_{S,m}}u\), the sine components (14) with square-root weights and measure \(w_\delta(t)dt\,ds\), and the corresponding finite-place components with additional factors \(\sqrt{d_{p,k}}\). These components result from the **local** operators in (6). The Gram of the input list never enters their construction. Polarization gives the mixed identity. The integral term is strictly positive on any nonzero \(u\). For \(T/2<t<T\) one has \(\lambda_T(t)=1/2\) and \(\langle u,\tau_t u\rangle\to0\) as \(t\uparrow T\). This proves strict positivity, even if \(C=0\). The same proof holds in the limit. In the trivial sector the argument applies on subspaces where \(P\) vanishes, with the corresponding value of \(C\).

Together (3)–(8), (11), (13) and (16) give common spaces and compatible maps for *arbitrary complex amplitudes* under (15). Take resolutions divisible by the finitely many denominators. For real scales one can take limits inside the same support interval by approximating the extreme scales from inside and using §4.1. The identities also give positivity on the entire indicated band of piecewise smooth tests. Different choices of containing band give the same scalar products on their common domain by (7).

**Why the unrestricted sign is not automatic.** Even on the marked plane and a fixed character sector, (6) can be negative. Take \(q=5,\delta=1\), \(m=1\), any finite \(S\) containing 5, and \(u=T^{-1/2}\mathbf1_{[0,T]}\). Then (8)–(10) give
\[
        \log(5/\pi)+\Psi(3/4)+
                   2\int_0^\infty w_1(t)\min(t/T,1)\,dt .
\]
This tends to \(\log(5/\pi)+\Psi(3/4)<0\) as \(T\to\infty\). One may take \(T\) an integer multiple of \(\log 2\) and approximate \(f\) by the reciprocal cells (3) at fixed \(T\), by the same uniform variation argument. This is a counterexample to positivity of the finite unaveraged variation on arbitrary jet arrays. In the requested limit the support is fixed *before* \(m\to\infty\). The example gives no negative limit in that order.

### 5.1 A stronger obstruction on the very packets in the question

In the zeta sector put \(d_1=\mathcal E(f_1,f_1)\), the common diagonal of (7) for **every** \(S,m\). By (10) or the evaluation in §6 it is \(0.0937984\ldots>0\). For any fixed \(m\), (7) has a negative eigenvalue on the pair \(f_1,f_R\) for **all sufficiently large \(R\)**, uniformly over \(S\). This persists for arbitrary complex coefficients of norm one in (5) if their support has bounded length in each prime direction.

Here is a precise bound. Allow any finitely supported unit array \(\alpha_{\mathbf i}\) on \(\mathbb Z^S\) in (5), using those amplitudes in place of the box weights. In (8) the new positive-increment coefficient is
\(\sum_{\mathbf i}\overline{\alpha_{\mathbf i}}\alpha_{\mathbf i+k\mathbf e_p}\), where \(\mathbf e_p\) is the coordinate direction, and the negative-increment coefficient is its conjugate. For \(p\notin S\) take the coefficient zero. Suppose every prime coordinate of the support lies in some interval of \(\ell\) consecutive integers. The real parts of all the coefficients are at most \(1-\sigma\), where
\[
  \sigma=1-\cos(\pi/(\ell+1)).
\]
Indeed each graph of step \(k\mathbf e_p\) on this support is a union of paths of at most \(\ell\) vertices. Apply the sine calculation (14). For a uniform box of side \(m\) we have the stronger \(\sigma=1/m\) directly.

Write \(D(t)=D_{\mathbf1}(t)\) for the primitive zeta packet kernel and
\[
     U(R)=\sum_{n\ge2}\Lambda(n) B_n(f_1,f_R)\ \ge0 .
\]
For \(R>2\) there is no reverse overlap. Thus the real part of the mixed variation is **at least** \(D(\log R)+\sigma U(R)\). By (13) and dominated convergence,
\(D(\log R)=o(\sqrt R)\). Indeed after dividing by \(\sqrt R\) each exponent tends to zero by \(\Re\rho<1\), with a summable majorant. The real-place off-diagonal is \(O(R^{-1/2})\) by (10), since the overlap requires \(|t-\log R|\le L\). The pole term is \((L/2)(\sqrt R+1/\sqrt R)\). Hence
\[
                  U(R)=(L/2+o(1))\sqrt R .
\]
The real part therefore exceeds the fixed diagonal for all sufficiently large \(R\) at any fixed positive lower bound on \(\sigma\). This proves the claimed obstruction. It uses no zero-line assertion.

There is even a quantitative requirement if positive semidefiniteness is sought for every sufficiently large rational ratio \(R\), allowing a different array for each ratio. Necessarily
\[
 \limsup_{R\to\infty}\frac{m(R)}{\sqrt R}\ge\frac{L}{2d_1}
 \quad\text{for uniform boxes},\qquad
 \limsup_{R\to\infty}\frac{\ell(R)}{R^{1/4}}\ge
                      \pi\sqrt{\frac{L}{4d_1}}
 \quad\text{in general}.
\]
In fact along a sequence of rational \(R\to\infty\), \(D(\log R)\ge-o(1)\). To prove this, if \(D(t)\le-\epsilon\) eventually, the Laplace transform of \(-D(t)\) on that tail has abscissa of convergence \(s_0\in[0,1/2]\). But (13) continues the transform meromorphically as the sum of fractions with poles at \(\rho-1/2\), less an entire initial integral. The series converges locally uniformly away from these poles by the same summable coefficients. There is no real pole, since zeta is strictly negative on \((0,1)\) by the alternating series for \((1-2^{1-z})\zeta(z)\). This contradicts the elementary sign argument for Laplace transforms. At a real \(s>s_0\) sufficiently close to \(s_0\) the Taylor disk extends to some real \(s'<s_0\). The expansion in \(s-s'\) has nonnegative integral terms, so monotone convergence gives convergence of the defining integral at \(s'\). This proves the sequence assertion by continuity and density. Along the sequence positivity requires \(\sigma U(R)\le d_1+o(1)\), which gives both bounds.

This rules out uniform finite averaging across arbitrarily large lags. It leaves the proposed order of limits intact, since in (11) the packet list is held fixed.

## 6. The ratio 3 for all primitive characters

### 6.1 The mod-5 test, including an independent sign check

Take \(\chi(2)=i\), so \(\delta=1\), \(\chi(3)=-i\), \(\chi(4)=-1\), \(\chi(5)=0\). By common dilation it suffices to take \(r=1,s=3\). Use \(S\) containing \(2,3,5\) and \(m\ge1\). This includes \(S_N,N\) at all sufficiently large resolutions. The log profile of \(f_1\) is \(u(v)=e^{-v/2}\mathbf1_{[0,L)}(v)\). Its correlation is
\[
       A(t)=\langle u,\tau_t u\rangle
               =\big(e^{-|t|/2}-\tfrac12e^{|t|/2}\big)_+ .
\]
Thus the two diagonals, with no overlapping prime shifts, are
\[
   d=\tfrac12(\log(5/\pi)+\Psi(3/4))+
                 \int_0^\infty w_1(t)(1-2A(t))\,dt .                  \tag{17}
\]
Write \(h=\log 3\), \(b_k=(1-k/m)_+\). The real-place off-diagonal in (10) is
\(-J=-\int_{h-L}^{h+L}w_1(t)A(h-t)\,dt\). For the prime part, \(B_n(f_1,f_3)=A(\log(3/n))/\sqrt n\) and \(B_n(f_3,f_1)=0\) for \(n\ge2\). The possible prime powers are 2, 3, 4 and 5, with the last killed by ramification. The three nonzero real factors \(B_n\) are \(\sqrt3/12,\sqrt3/6,\sqrt3/12\) in order. Consequently the **actual mixed variation** in (7) is
\[
          -J+b_2\,\frac{\sqrt3}{12}\log 2
             +i b_1\,\frac{\sqrt3}{12}\log(9/2).                      \tag{18}
\]
In particular its limiting imaginary part is \(+0.217094872477703\ldots\). Interchanging the slots changes the sign. Both 2 and 3 are squares modulo 23 (\(5^2\equiv2,7^2\equiv3\)). The quadratic twist therefore leaves this imaginary part unchanged. The parity change affects the real-place term, which stays real. The toy twist detects no difference in this imaginary entry. In the admissible fields of [Bed 05, A.1–A.3](../05-two-cutoff/two-cutoff.md) the primes 2 and 3 split already. In (18) the missing information came from unit characters and **additive Fourier duality at split primes**. No local gain has been promoted to an equality.

Here is an elementary sign proof on the whole two-dimensional space, independent of (12) and of the certificate below. The simple bounds used below follow from \(\Psi(3/4)=-\gamma+\pi/2-3\log 2\) by gamma reflection and duplication. For example \(\gamma<0.58\) follows by bounding \(H_{200}-\log 200\), which decreases to \(\gamma\). The first term of (17) exceeds \(-0.32\). On \([0,L]\), convexity of \(A\) gives \(1-2A(t)\ge t/L\). Also
\[
 w_1(t)=\frac{e^{-t/2}}{2\sinh t},\qquad
 \frac{t}{\sinh t}\ge1-t^2/6\quad(0<t\le L).
\]
For the latter inequality compare the power series of \(\sinh t/t\) with \((1-t^2/6)^{-1}\). Using \(e^{-t/2}\ge1-t/2\) there and \(w_1(t)\ge e^{-3t/2}\) on the tail gives
\[
 d> -0.32+\tfrac12(1-L/4-L^2/18)+\tfrac23\,2^{-3/2}>0.31.
\]
Since \(w_1\) decreases, splitting the integral for \(J\) at \(h\) gives
\[
  0<J\le \tfrac12(2-\sqrt2)^2\,[w_1(\log(3/2))+w_1(\log 3)]<0.207 .
\]
Here \(\int A=(\int u)^2=(2-\sqrt2)^2\). The absolute real part of (18) is at most \(\max(0.207,\sqrt3\log 2/12)=0.207\), and its imaginary part is below 0.218. Hence its modulus is less than \(0.301<d\), uniformly in \(m\). By \(2|zw|\le |z|^2+|w|^2\) the variation on every linear combination of the two states is positive definite. This gives a metric even though the sufficient test (15) is too weak here.

### 6.2 A uniform two-packet theorem

For any primitive \(\chi\), any common scale \(r\), and \(S\) containing \(2,3,5\) and the conductor primes, (7) is positive definite on \(f_r,f_{3r}\) for **every \(m\ge6\)** and in the limit. The universal threshold cannot be lowered, since zeta fails for \(1\le m\le5\). The proof compares two scales at a time. A chain of successive ratios 3 would require additional mixed entries.

**Evaluation.** Put
\[
  c_0=27/16,\quad c_1=64/27,\qquad
  j_0=\log(2^{22}/7^7),\quad j_1=\log(5^{10}7^7/2^{42}).
\]
The two equal diagonal entries and the directed mixed entry are respectively
\[
\begin{aligned}
 d_\chi &=\tfrac12\big(\log(qc_\delta/\pi)-\gamma\big)+b\log 2,\\
 z_{\chi,m}&=\frac{\sqrt3}{12}
 \left[8b\log 2-j_\delta-b_2\chi(4)\log 2\right.\\
 &\hspace{35mm}\left.{}-b_1\big(\chi(2)\log 2+2\chi(3)\log 3+
                            \tfrac25\chi(5)\log 5\big)\right].
\end{aligned}\tag{18a}
\]
In particular the entry in (18) tends to
\[
  \frac{\sqrt3}{12}\left(\log\frac{2^{43}}{5^{10}7^7}
                                   +i\log\frac92\right).
\]
To verify the diagonal, use \(x=e^{-t}\) in (17), replacing \(w_1\) by \(w_\delta\). The integral becomes
\[
 \lim_{u\uparrow1}
 \left[\int_0^u\frac{x^{\delta-1/2}}{1-x^2}\,dx
       -\int_{1/2}^u\frac{2x^\delta-x^{\delta-1}}{1-x^2}\,dx\right].
\]
The first primitive vanishing at zero is
\(\operatorname{arctanh}\sqrt x+(-1)^\delta\arctan\sqrt x\).
The second integrand is \(1/(2(1-x))-3/(2(1+x))\) for \(\delta=1\) and \(-1/x+1/(2(1-x))+3/(2(1+x))\) for \(\delta=0\). Taking the limit gives \(3\log 2-\tfrac32\log(3/2)-\pi/4\) for odd parity and \(\log 2+\tfrac32\log(3/2)+\pi/4\) for even parity. Combine with \(\Psi(\alpha)=-\gamma-3\log 2-(-1)^\delta\pi/2\) and the pole term. For the mixed archimedean integral the same substitution yields
\[
 \frac{12}{\sqrt3}\int_{h-L}^{h+L}w_\delta(t)A(h-t)\,dt
   = \int_{1/6}^{1/3}\frac{(12x-2)x^{\delta-1}}{1-x^2}\,dx
           +\int_{1/3}^{2/3}\frac{(4-6x)x^{\delta-1}}{1-x^2}\,dx
   =j_\delta
\]
by partial fractions. Also \(B_5(f_1,f_3)=\sqrt3/30\), and \(P(f_1,f_3)=2b\log 2/\sqrt3\). This proves (18a).

**Sign proof.** For \(q\ge19\) one has \(d_\chi>0.87\), and the triangle bound
\[
  |z_{\chi,m}|\le\frac{\sqrt3}{12}
    \left(\max_\delta |j_\delta|+2\log2+2\log3+\tfrac25\log5\right)<0.85
\]
works for all \(m\). For \(q\le18\), the map \(1/m\mapsto z_{\chi,m}\) is affine on \([0,1/6]\). It suffices to check 0 and \(1/6\) by convexity of absolute value. The [rational certificate](checks/ratio3.py) proves a lower bound of \(18/1000\) on \(d_\chi-|z_{\chi,m}|\) for these endpoints, and verifies \(|z_{\mathbf1,m}|>d_{\mathbf1}\) for \(m=1,\ldots,5\). See the [complete output](checks/ratio3.out).

For reproducibility, the certificate enumerates homomorphisms from the units to the additive group of order \(\varphi(q)\). On adjoining a generator \(g\) with coset order \(l\) over the current subgroup, the possible exponents \(k\) are exactly those with \(lk\) equal to the assigned exponent of \(g^l\). Every element then has a unique representation by the old subgroup times one of the powers \(g^j\), \(0\le j<l\). A character is discarded if it is trivial on the kernel of reduction to any proper divisor. Reduction of units is surjective by the Chinese remainder theorem. The code uses only rational operations. It brackets \(\pi\) by Machin's formula and the alternating arctangent series, and uses \(0.574<\gamma<0.58\) from the sum and integral test at 200. It bounds logs by the series for \(2\operatorname{arctanh}((x-1)/(x+1))\) after removing powers of 2. A degree-32 Taylor polynomial at an angle of absolute value at most \(\pi\) has error at most \(\pi^{33}/33!\). The angle approximation adds at most \(10^{-12}\). These errors are less than \(10^{-6}\) even after all linear combinations in the real and imaginary parts of the bracket in (18a), whose absolute coefficients sum to less than 200 before the bounded logs and phases. The code expands both components by this margin before squaring and comparing, using \((\sqrt3/12)^2=1/48\). No numerical estimate of a zero or an \(L\)-value is involved.

## 7. A positive construction and its exact defect

This second use of the plane clarifies what would suffice for the unrestricted problem. It also distinguishes a positive metric from a reflected pairing in that metric. The input is the Gaussian theta sum of §4.2.

### 7.1 An ordinary Hilbert norm from a varying line

Use the entire function \(F(z)=[z(z-1)]^b\mathcal L_\chi(z)\) given by the two convergent theta integrals and the explicit zero modes of §4.2. In two orthogonal copies of the output line spanned by the unit vector \(\Theta_1\eta/\sqrt{h(\eta)}\), take the line through \(s_\epsilon(z)=(F(z),\epsilon)\), \(\epsilon>0\). Project its derivative orthogonally to the line and divide by the length of \(s_\epsilon\). The squared length is
\[
           \frac{\epsilon^2|F'(z)|^2}{(|F(z)|^2+\epsilon^2)^2}.
\]
This follows by subtracting the squared component along \(s_\epsilon\). On the strip \(\mathcal S=\{0<\Re z<1\}\) put
\[
  d\nu_\epsilon(z)=
  \frac{\epsilon^2|F'(z)|^2}{\pi (|F(z)|^2+\epsilon^2)^2}\,d^2z
     =\frac1{4\pi}\Delta\log(|F(z)|^2+\epsilon^2)\,d^2z.              \tag{19}
\]
Thus \(H_f(z)\) times the projected derivative divided by \(\sqrt\pi\,\|s_\epsilon(z)\|\) is an ordinary square-integrable vector. This is the pullback of the projective line metric with the indicated normalization. The varying line is additional structure. Its curvature has no established identification with the curvature of an automorphic determinant line.

For each \(\epsilon\), the reflection \(\iota z=1-\bar z\) preserves the measure by the functional equation. In \(L^2(\mathcal S,\nu_\epsilon)\), let \(Jg=g\circ\iota\), a linear self-adjoint involution. Define
\[
   \mathcal B(f,g)=\lim_{\epsilon\downarrow0}
                 \int_{\mathcal S}\overline{H_f(z)}H_g(z)\,d\nu_\epsilon(z).
\]
For every pair of our test functions we have
\[
 \begin{aligned}
 \mathcal E(f,g)&=\lim_{\epsilon\downarrow0}
        \int_{\mathcal S}\overline{H_f(\iota z)}H_g(z)\,d\nu_\epsilon(z),\\
 (\mathcal B-\mathcal E)(f,g)&=\tfrac12\lim_{\epsilon\downarrow0}
        \int_{\mathcal S}\overline{(1-J)H_f}\,(1-J)H_g\,d\nu_\epsilon .
\end{aligned}\tag{20}
\]
In particular the excess is positive semidefinite.

**Justification of the limits.** On compact sets \(\log(|F|^2+\epsilon^2)\to\log|F|^2\) in \(L^1\). Factor out the finite orders of vanishing locally and use integrability of \(\log|z|\) near the origin. By (19) and \(\Delta\log|z|=2\pi\delta_0\) (integrate the normal derivative around a circle), the measures converge locally against smooth tests to the zero counting measure of \(F\) with multiplicity. Positivity gives the same on compactly supported continuous tests by approximation. The completion and the two pole removals ensure there are no boundary zeros, by the usual nonvanishing on \(\Re z=1\) and reflection.

The infinite strip requires a uniform tail bound. For \(z_0=2+iT'\), \(|T'|\ge10\), the supremum of \(|F|\) on the disk of radius 4 about \(z_0\) divided by \(|F(z_0)|\) is at most \(O_q((2+|T'|)^{C_q})\). Indeed Stirling gives the same exponential factor \(e^{-\pi|T'|/4}\) up to constants throughout the disk, with polynomial factors. On the right half of the strip of interest, \(\Re z\ge1/2\), summation by parts with bounded character partial sums gives polynomial growth, using \(\lfloor x\rfloor-x\) and the pole term for zeta. Use reflection for the rest and the absolutely convergent Euler product for a lower bound at \(z_0\). See [DLMF §5.11](https://dlmf.nist.gov/5.11) for Stirling's estimates. The same polynomial ratio bounds the ratio of \(\sqrt{|F|^2+\epsilon^2}\) to its value at the center. For \(u_\epsilon=\tfrac12\log(|F|^2+\epsilon^2)\) integrate the circle-mean derivative \(\nu_\epsilon(D_r(z_0))/r\) from 3 to 4, using (19) also outside the strip. This bounds
\[
 \nu_\epsilon(D_3(z_0))\log(4/3)\le
             \sup_{D_4(z_0)} u_\epsilon-u_\epsilon(z_0)
                    =O_q(\log(2+|T'|)).
\]
The disk covers a unit-height strip segment. Bounded heights follow by the same estimate with a center on \(\Re z=2\). Since \(H_f(z)=O_f((1+|\Im z|)^{-1})\) on the closed strip, the product tails are uniformly summable. This proves all the limits, also for the piecewise reciprocal cells. Formula (12) proves the first line of (20). The second follows by expanding the square and using the reflection invariance.

Equivalently take the single space \(L^2(\mathcal S,\nu)\), with \(\nu=(4\pi)^{-1}\Delta\log |F|^2\) defined from the theta integrals, and send a finite amplitude to \(H_{I_Nw}\). The connecting maps (4) are exact in this space. This definition or its regularization (19) uses no supplied locations. **The calculation shows that the resulting measure is precisely zero counting measure.** It would be circular to call the reflected pairing an ordinary inner product on this basis alone. Formula (20) quantifies the distinction.

### 7.2 A single sufficient estimate, and how hard it is

For the specific window write \(H(z)=(1-2^{z-1})/(1-z)\) as above. The exact missing upper estimate for this construction is
\[
 \boxed{\quad
   \limsup_{\epsilon\downarrow0}
   \int_{\mathcal S}|H(z)|^2
       \frac{\epsilon^2 |F'(z)|^2}{\pi(|F(z)|^2+\epsilon^2)^2}\,d^2z
                  \ \le\ d_\chi .\quad}                               \tag{21}
\]
The right side only needs the conductor, parity and elementary window correlation, through
\[
 d_\chi=\tfrac12(\log(q/\pi)+\Psi(\alpha))
       +\int_0^\infty w_\delta(t)(1-2A(t))\,dt+b\log 2 .
\]
This follows by (8), (10) at scale 1, since all prime translates have zero overlap and \(H(0)=1/2,\ H(1)=\log 2\). Equation (20) proves the opposite inequality, with the integral greater than or equal to \(d_\chi\) in the limit.

**Why this one scalar would suffice.** At \(z=1/2+c+iy\) the difference \(H(z)-H(\iota z)\) is
\[
           2\int_0^L e^{-t/2}\sinh(ct)e^{iyt}\,dt .
\]
If \(c>0\), \(g(t)=2e^{-t/2}\sinh(ct)\) vanishes at 0 and is strictly increasing on \([0,L]\). Indeed \(\tanh(ct)\le ct\) and \(L<2\). For \(y\ne0\), integration by parts gives
\[
 iy\int_0^L g(t)e^{iyt}dt
       =g(L)e^{iyL}-\int_0^L g'(t)e^{iyt}dt .
\]
The last integral has modulus strictly below \(g(L)\), since \(g'>0\) and the phase is nonconstant. At \(y=0\) the integral of \(g\) is positive. For \(c<0\) change signs. Hence \(H-JH\) vanishes **exactly** on the middle line. By (20), (21) forces \(\nu\) to be supported there. Then \(J=1\) almost everywhere and **every** mixed entry in (20) is the positive pairing. Conversely, any zero away from the middle line gives a strictly positive excess already at scale 1. Thus (21) is as strong as the zero-line assertion for this sector. The point of the reduction is that its left side is a specific positive norm of theta data. The upper estimate remains open.

## 8. Tiling, and the remaining issue

At the level of test functions, for any positive integer \(M\),
\[
     \sum_{j=0}^{M-1}a^j f_{2^jr}(x)
              =\frac{\sqrt r}{x}\mathbf1_{[r,2^M r)}(x).
\]
The corresponding Mellin transform is \(r^{z-1/2}(1-2^{M(z-1)})/(1-z)\). In (12), pairing two such sums and sending their lengths independently to infinity gives \(K_\chi(\log(s/r))\) by the summable bound \(4e^{|\log(s/r)|/2}/|\rho(1-\rho)|\). Thus the signed pairing tiles even without a positivity theorem. In a genuine limiting Gram realization the series of vectors would converge in norm since each has norm \(\sqrt{d_\chi}\) and \(a<1\). This proves the claimed reconstruction in that case, without assuming boundedness of \(K\) in order to invert the difference operator. In particular unrestricted Gram positivity would imply the full mixed criterion of [Bed 04, B.8](../04-right-space/right-space.md).

For the first construction the unresolved issue is the nonnegativity of the **averaged** logarithmic variation (7), with the Poisson term, in the fixed-support limit on all packet spans. For the second it is (21). The equality of mixed entries in (13) and the positive upper comparison (20) do not settle either sign. Equation (1) uses the common integral structure but subsequently only its line and dual survive. A proof exploiting the full overlaps of the lifted columns, or a stronger estimate from those simultaneous integral constraints, would go beyond the results here.
