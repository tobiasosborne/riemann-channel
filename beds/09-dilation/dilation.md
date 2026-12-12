# Finite Hamiltonians for the arithmetic dilation space

**Conditional theorem.** Fix a primitive Dirichlet character χ, including the conductor-one case. Assume the nontrivial zeros in this sector have real part 1/2. Using the local form of [Bed 07, equations (7)–(13)](../07-theta-overlap/proof.md#3-a-variation-in-the-theta-norm), one can construct finite Hermitian Hamiltonians from compact packets. The matrices require no zero ordinates. Their resolvents at −i/2, extended by zero to the limiting space, converge in Hilbert–Schmidt norm. On each bounded frequency interval whose endpoints are outside the spectrum, the spectral projections converge in norm. The limiting spectrum consists of the distinct ordinates. Multiplicities can be read from packet weights.

The geometric scope is that of Bed 07. We use its marked oscillator coordinate, order sampling rule, rational dilation averages, logarithmic variation and Poisson term. We also choose a family of test functions and a finite-dimensional approximation. The positivity input is precisely the assumption above. Nothing here identifies this metric with the original Petersson pairing on the entire lifted lattice.

## 1. What goes into a matrix element

Use the positive real position coordinate x, the log coordinate y = log x and the convention

\[
 u(y)=e^{y/2}f(e^y),\qquad U_t f(x)=e^{-t/2}f(e^{-t}x),\qquad
 \widehat f(z)=\int_0^\infty f(x)x^z\,dx/x.
\]

In log coordinates \(U_t u(y)=u(y-t)\). We use the same symbol for either representation. All forms are antilinear in the first entry. Start with compactly supported, piecewise smooth profiles of bounded variation in y. For two inputs define the **ordinary** correlation \(R(t)=\langle f,U_t g\rangle_{L^2(dx)}\). Set \(q=\operatorname{cond}(\chi)\), \(\delta=(1-\chi(-1))/2\), \(b=\mathbf1_{q=1}\), \(\alpha=(1+2\delta)/4\). Then the **arithmetic** correlation is

\[
\begin{aligned}
 E(f,U_tg)={}&P(f,U_tg)+(\log(q/\pi)+\Psi(\alpha))R(t)\\
 &+\int_0^\infty \frac{e^{-(\delta+1/2)s}}{1-e^{-2s}}
  [2R(t)-R(t+s)-R(t-s)]\,ds\\
 &-\sum_{n=p^k}\frac{\log p}{\sqrt n}
  [\chi(n)R(t-\log n)+\overline{\chi(n)}R(t+\log n)],\\
 P(f,g)={}&b[\overline{\widehat f(0)}\widehat g(1)+
                \overline{\widehat f(1)}\widehat g(0)] .
\end{aligned}\tag{1}
\]

Here \(\Psi=\Gamma'/\Gamma\), and k starts at one. This is Bed 07 (8), (10) with the shifts written out. In particular the forward prime term uses χ, which matters for the complex example. The bracket in the integral is \(O(s)\) at zero by bounded variation and compact support.

**Two finite boxes suffice for an exact entry.** Suppose all the actual inputs, including their shifts, fit in a common log interval of length T. Include in S the conductor primes and every prime below \(e^T\). Only powers \(p^k<e^T\) can contribute. For \(m\ge T/\log 2\), the finite oscillator averages in Bed 07 have coefficients \(1-k/m\) on all those powers. Consequently

\[
                E=2\mathcal E_{S,2m}-\mathcal E_{S,m}                 \tag{2}
\]

on the entire span. This identity concerns **polarised entries**. Both slots and the character are retained. The weights on each prime power reduce to \(2(1-k/(2m))-(1-k/m)=1\), and all other terms survive once. The calculation uses finite prime data, a real-place integral and, for ζ, the two Poisson terms. There is no claim of finite arithmetic precision for the real-place integral. The sign of (2) requires a separate argument.

**The earlier positive regularisation.** For support in \([N^{-1/2},N^{1/2}]\) in x and \(N\ge2\), take \(S_N\) as in Bed 07 and m = N. Cauchy–Schwarz for the ordinary translations gives

\[
  |(E-\mathcal E_{S_N,N})(f,f)|\le\epsilon_N\|f\|_2^2,\qquad
  \epsilon_N=\frac2N\sum_{p^k<N}\frac{k\log p}{p^{k/2}}
           \le\frac{4\log N}{\sqrt N}.                              \tag{3}
\]

The last bound uses \(k\log p=\log(p^k)\) and sums over all integers below N. Once E is positive, adding \(\epsilon_N\|f\|_2^2\) to the finite form gives a positive semidefinite form. For a finite list, (2) lets us work directly with the exact limiting entries. This avoids amplifying an absolute error through a possibly ill-conditioned Gram matrix.

## 2. Where the assumption enters

By [Bed 07, equation (12)](../07-theta-overlap/proof.md#43-the-corrected-kernel), the explicit formula pairs each evaluation at a zero with evaluation at its reflection. The assumed zero line gives

\[
 E(f,g)=\sum_{\gamma\ \mathrm{distinct}} m_\gamma
     \overline{\widehat f(1/2+i\gamma)}\widehat g(1/2+i\gamma).        \tag{4}
\]

Here \(m_\gamma\) is the order of the zero. In particular E is positive semidefinite. Quotient out the null vectors and complete for E, obtaining \(\mathscr H_\chi\). The arithmetic prescription of the metric is (1). Equation (4) proves its sign and identifies the space. The zero sum is absolutely convergent since the individual transforms are \(O((1+|\gamma|)^{-1})\) and the standard unit-interval zero count is logarithmic, as in [Bed 03, §2](../03-hecke-walk/derivation.md).

Translation is unitary by (1). Under (4) it acts by multiplication by \(e^{it\gamma}\), hence is strongly continuous. Its generator in the convention \(U_t=e^{itH}\) is

\[
 H=i\partial_y=i(x\partial_x+1/2)
\]

on smooth compact tests in the respective coordinates. The full domain consists of those coefficient sequences that remain square-summable with weights \(m_\gamma\) after multiplication by γ. Step functions need not be in that domain.

**Cyclicity.** Any profile w whose transform is nonzero at every ordinate has translates spanning the entire weighted sequence space. If a sequence is orthogonal to the translates, the scalar orthogonality identity is an absolutely summable exponential series by Cauchy–Schwarz. Multiply by \(e^{-it\gamma_0}\) and average over \([-R,R]\). As R tends to infinity only the coefficient at \(\gamma_0\) survives, by dominated convergence. Thus every coordinate vanishes. The reciprocal window \(f_1=x^{-1}\mathbf1_{[1,2)}\) is one such profile because its transform on the line is \((1-2^{-1/2+i\gamma})/(1/2-i\gamma)\). This proves surjectivity of the isometry (4) and the asserted domain description.

**No exact linear dependencies among finitely many distinct translates of a cyclic packet.** If \(\sum c_j U_{t_j}w=0\), the bounded operator \(\sum c_j U_{t_j}\) kills a dense set by commutation, hence vanishes. Test it on the log profile \(u_h=h^{-1/2}\mathbf1_{[0,h]}\) as h decreases to zero. Its ordinary autocorrelation is \((1-|t|/h)_+\). At zero the integral in (1) is \(\log(1/h)+O(1)\), by splitting at h and 1 and using \(e^{-(\delta+1/2)s}/(1-e^{-2s})=1/(2s)+O(1)\) near zero. All other terms there are bounded. At any fixed nonzero lag, the two integrand peaks stay away from zero and there are only finitely many bounded prime contributions, even at a prime-power lag. Thus the squared E norm of the sum is \(\log(1/h)\sum|c_j|^2+O(1)\). It can vanish for every h only if every coefficient vanishes. This will give strictly positive finite Gram matrices.

## 3. A compact way to apply the Cayley transform

The compression of an unbounded bilateral generator can give misleading low frequencies. Instead put

\[
 C=(H-i/2)(H+i/2)^{-1}=I-i(H+i/2)^{-1}.
\]

It is unitary, 1 is not an eigenvalue, and \(C-I\) is Hilbert–Schmidt by (4) and the zero count. Its symbol is \((\gamma-i/2)/(\gamma+i/2)\). The point 1 corresponds to infinity.

**The local calculation.** Take a compact, continuous log profile g with piecewise smooth derivative, vanishing at the ends of its support. Form the two compact profiles

\[
             v=(\partial_y+1/2)g,\qquad Cv=v-g.                        \tag{5}
\]

Indeed integration by parts gives \((H+i/2)g=i v\), and \((H-i/2)g=i(v-g)\). The first equality also checks the domain condition using (4). Thus the action of this resolvent on v is available using two compact waveforms. No numerical inversion of a differential operator on the real line is required.

**The original dyadic packets work.** Put \(L=\log 2\), \(a=2^{-1/2}\), and use log coordinates for the reciprocal packet f of §2. Take

\[
           g=\int_0^L e^{-s/2}U_s f\,ds,\qquad v=f-aU_L f .
\]

Then g is \(e^{-y/2}\) times the triangular function \((L-|y-L|)_+\). Direct differentiation gives (5). The transform of v is the transform of f times \(1-ae^{iL\gamma}\), so v is cyclic too. For rational scales, v is exactly a difference of two amplitude packets at a common aligned resolution in [Bed 07, equations (3)–(4)](../07-theta-overlap/proof.md#2-order-packets-and-connecting-maps).

**A smoother option used in the experiments.** Put \(\omega=2\pi/L\). On \([0,L]\), extended by zero outside, take

\[
  g(y)=e^{-y/2}(1-\cos(\omega y))/\omega,\qquad
  v(y)=e^{-y/2}\sin(\omega y).
\]

These satisfy (5). At \(\mu=1/2-i\gamma\) the transform of v is

\[
             V(\gamma)=\frac{\omega(1-e^{-\mu L})}{\mu^2+\omega^2}.    \tag{6}
\]

This never vanishes for real γ, as \(|e^{-\mu L}|<1\) and \(\Re\mu=1/2\). It decays quadratically. The sharp reciprocal packet decays only linearly. This change of test improves the suppression of high frequencies. The theorem below works for either choice.

## 4. The finite matrices and their limit

Take finite sets of distinct times \(T_n\) containing 0 with \(\operatorname{dist}(t,T_n)\to0\) for each real t. For example take logs of all distinct ratios of positive integers at most n, or a mesh with spacing tending to zero and both ends tending to infinity in absolute value. Let \(v_j=U_{t_j}v\), \(g_j=U_{t_j}g\) with times in this set. Compute

\[
 G_{ij}=E(v_i,v_j),\qquad M_{ij}=E(v_i,g_j),\qquad
 B_n=I-G^{-1/2}M G^{-1/2}.                                          \tag{7}
\]

The two matrices G and M are built by (1) or (2) before the choice of any frequency. In the orthonormal coordinates obtained by right multiplication of the column family by \(G^{-1/2}\), \(B_n\) is the compression of C by (5). The strict positivity proved in §2 justifies this step for every n.

Let \(Q_n\) be the unitary polar factor of \(B_n\), extending a partial isometry unitarily if needed. Let \(W_n\) be the orthogonal complement of \(\ker(I-Q_n)\) within these finite coordinates. The finite Hermitian Hamiltonian is

\[
 H_n=\frac i2(I+Q_n)(I-Q_n)^{-1}\big|_{W_n}.                         \tag{8}
\]

A phase \(e^{i\theta}\ne1\) gives the real energy \(-\tfrac12\cot(\theta/2)\). Exact eigenvalue 1 is omitted from the finite-energy model. The polar step here acts on a compression of a unitary **after** the arithmetic form is determined. It is not being applied to the integral lifts or to their volume comparison.

**Proof of convergence.** Write \(P_n\) for the orthogonal projection onto the span of the \(v_j\) in \(\mathscr H_\chi\). The mesh property, continuity of translation and cyclicity imply \(P_n\to I\) strongly. Indeed each fixed translate can be approximated by a nearest mesh translate, hence the same holds for finite linear combinations. Projections have norm at most one. For nested sets the inclusion of an old linear combination into the larger span is an exact isometry, since (2) gives the same E entry in any sufficiently large pair of boxes.

Extend the compression by identity on the complement, so that
\[
 \widetilde B_n=I+P_n(C-I)P_n,\qquad
 \|\widetilde B_n-C\|_{\rm HS}\longrightarrow0.                      \tag{9}
\]
To see this, approximate \(C-I\) in Hilbert–Schmidt norm by a finite sum of rank-one maps. Strong convergence suffices on the two vectors defining each term. Left and right multiplication by projections are contractions for this norm. In particular the compression is invertible for all sufficiently large n.

Extend its unitary polar factor by identity as well, writing \(\widetilde Q_n\). If the singular values of \(B_n\) are \(s_j\), then \(0\le s_j\le1\). For a right singular vector e, the reverse triangle inequality gives \(1-s_j\le\|(C-\widetilde B_n)e\|\). Summing squares proves
\[
 \|\widetilde Q_n-\widetilde B_n\|_{\rm HS}^2
  =\sum_j(1-s_j)^2\le\|C-\widetilde B_n\|_{\rm HS}^2 .
\]
Thus \(\widetilde Q_n\to C\) in Hilbert–Schmidt norm. With \(J_n\) the isometric embedding of the finite-energy coordinates \(W_n\) into \(\mathscr H_\chi\), the exact relation is
\[
 J_n(H_n+i/2)^{-1}J_n^*=(I-\widetilde Q_n)/i
              \longrightarrow (H+i/2)^{-1}                         \tag{10}
\]
in that norm. The left side acts as zero on discarded directions. This convention is important when an odd-dimensional real orthogonal matrix has a fixed vector.

A bounded frequency interval corresponds to an arc separated from 1. If its endpoints are outside the limiting spectrum, enclose the arc by a contour avoiding the rest of the spectrum. On this contour the inverses of \(z-C\) are uniformly bounded. A Neumann series and (9) with the polar estimate give uniform convergence of the inverses for \(\widetilde Q_n\). Integrating around the contour gives norm convergence of the corresponding projections. Their ranks eventually agree since projections less than one apart in norm are injective on each other's ranges. Taking arbitrarily small intervals around any isolated ordinate gives convergence of its finite energy. A closed bounded interval disjoint from the spectrum eventually contains no energies.

**Time evolution.** We also have \(J_n e^{itH_n}J_n^*\to U_t\) strongly, uniformly on bounded time intervals. On a bounded frequency window with endpoints in resolvent gaps there are finitely many distinct energies. The projection conclusion and convergence of each frequency give uniform convergence there for bounded t. The norm of the component of a fixed vector outside a large such window can be made arbitrarily small, and the same is true eventually for its finite window projection by norm convergence. Both evolutions are contractions after zero extension. This proves the claim without requiring convergence of the unbounded operators in norm.

## 5. What can be done at strictly finite jet resolution?

### 5.1 The original dyadic overlaps alone suffice

Take the sharp pair in §3 and require \(e^{t_j}\) rational, as allowed in §4. All entries of G are linear combinations of the dyadic overlaps \(D_\chi(\log(s/r))=E(f_r,f_s)\) in Bed 07. The same data approximate M to any specified precision. Use \(r_l=1+l/k\) for \(0\le l\le k\), \(h=1/k\), \(k\ge3\), and put
\[
 g^{(k)}=\sum_{l=0}^{k-1}2(r_l^{-1/2}-r_{l+1}^{-1/2})U_{\log r_l}f .
\]
The weights integrate \(e^{-s/2}\) exactly on each log interval of length at most h. These translates, the translates in v, and all their shifts by \(t_j\) are exact Bed 07 packets at a common order resolution divisible by the denominators of the scales. Formula (2) evaluates their overlaps at finite box sizes.

Here is an arithmetic bound for choosing k. Put
\[
 b_q(h)=h\left[|\log(q/\pi)+\Psi(\alpha)|+L+\sqrt2\log 2+
       \frac4{1-e^{-2}}\big(1+\log(1/h)+2e^{-1/2}\big)\right].
\]
For \(|t|\le h\), \(|D_\chi(t)-D_\chi(0)|\le b_q(h)\). Indeed the ordinary correlation \(A(t)=(e^{-|t|/2}-e^{|t|/2}/2)_+\) is 1-Lipschitz. The pole term \(bL\cosh(t/2)\) changes by at most Lh. Only the power 2 can meet the support since \(2e^h<3\). In the integral of (1) the change in the square bracket is bounded by \(4\min(h,s)\), by taking differences in t or s. The weight is at most \(1/((1-e^{-2})s)\) below 1 by concavity of \(1-e^{-2s}\), and at most \(e^{-s/2}/(1-e^{-2})\) above 1. Integration gives the displayed bound.

Thus \(\|U_t f-f\|_E^2\le2 b_q(h)\) on that interval. Integrating the translation error gives
\[
 \|g^{(k)}-g\|_E\le 2(1-a)\sqrt{2 b_q(h)},\qquad
 \|B_n^{(k)}-B_n\|_{\rm HS}
 \le \sqrt{\frac{|T_n|}{\lambda_{\min}(G)}}\,2(1-a)\sqrt{2 b_q(h)} .
\]
Here \(B_n^{(k)}\) uses \(g^{(k)}\) in (7). For the second estimate, write the matrix error as the column errors of the translated g's multiplied on the left by the adjoint of the orthonormalised v columns and on the right by \(G^{-1/2}\). The first multiplier has norm one. The integral defining g agrees with its Hilbert-space integral by (4) and evaluation coordinate by coordinate.

Choose k so that the last bound is below \(1/n\). Equation (9) then holds with the approximated compression. The polar proof applies even to singular values above one by using \(|1-s_j|\) in the reverse triangle inequality. This proves (10) using **only finitely many rational dyadic overlaps at each stage**. The rule can be expensive for small Gram eigenvalues. No uniform bound on that conditioning is assumed.

### 5.2 General profiles sampled in the order basis

Here is a second procedure, covering the smoother seed as well. It distinguishes the number of ordered samples N from the number of trial states and the prime-box side m.

For a fixed finite list replace each real-position function f by
\[
 f^{[N]}(x)=\frac{j f(j/N)}{N x},\quad j=\lfloor Nx\rfloor\ge1,
 \qquad f^{[N]}(x)=0\quad (0<x<1/N).
\]
This is exactly \(I_N w\) of [Bed 07, §2](../07-theta-overlap/proof.md#2-order-packets-and-connecting-maps) with \(w_j=f(j/N)/\sqrt N\). At jumps use right limits. On a fixed compact support away from zero the sampled log profiles have bounded suprema and total variations uniformly in N. Indeed the variation of the sampled values of \(x f(x)\) is bounded by the variation of that function, and the remaining exponential factor is smooth on the common log interval. The error tends to zero in ordinary \(L^2\). In the difference-square formula [Bed 07, (10)](../07-theta-overlap/proof.md#41-the-real-place-and-the-limit), the squared translation differences of the error are uniformly \(O(\min(s,1))\) by the sup norm and the bounded-variation translation estimate in \(L^1\). Dominated convergence at the real place and the finite prime support in (1) give convergence in E. In particular the closure of the sampled order spaces contains both cyclic families in §3. Subdivision \(R_k\) from Bed 07 embeds the old cells exactly. Resampling a smooth profile approximates it more finely and is generally different from subdividing its old cells.

Here is a precise order of limits for the finite Hamiltonians. It is useful when the meshes are ill-conditioned.

1. For fixed n sample all \(v_j,g_j\) at the same N. Use (2) over a common containing interval to form \(G^{[N]},M^{[N]}\). For large N the Gram is positive definite by convergence to G.
2. Let \(F_n\) denote the isometry of the orthonormalised exact columns into \(\mathscr H_\chi\), and \(F_n^{[N]}\) the sampled version. For fixed n, these converge in Hilbert–Schmidt norm because the columns converge in E and inversion of the positive square root is continuous away from 0. Likewise \(B_n^{[N]}\to B_n\). Identity (5) need not hold on the sampled pair itself.
3. Choose N large enough for both errors and the unshifted seed error to be below \(1/n\), increasing N by multiples if desired. The tests use only arithmetic entries. For example the squared isometry error is \(2|T_n|-2\Re\operatorname{tr}(F_n^* F_n^{[N]})\), using mixed exact/sampled overlaps from (1). In \(F_n^{[N]}(B_n^{[N]}-I)(F_n^{[N]})^*\) first replace the middle factor by \(B_n-I\) at cost at most \(1/n\) in Hilbert–Schmidt norm. Replacing the two outer factors then costs at most \(2/n\) each since \(\|B_n-I\|\le2\). Thus the extended compressions differ by at most \(5/n\).
4. The polar argument still works. For singular values possibly exceeding one use \(|1-s_j|\) in the reverse triangle inequality. This gives (10) with sampled matrices. The mesh selection test is an existence and approximation rule, with no claimed cost bound. The numerical experiment evaluates the compact profiles directly.

## 6. Multiplicity and checks on the approximation

The limiting scalar space has one eigendirection per distinct ordinate. It still measures multiplicity. Suppose the unshifted packet v is the column at index 0 and \(e_0\) is that coordinate vector. For an isolated ordinate γ take any sufficiently small interval about it containing no other ordinate. The unique eventual finite eigenvalue there is \(y_n\), with normalised eigenvector \(b_n\) in the orthonormal coordinates. Then

\[
   \frac{|\langle b_n,G^{1/2}e_0\rangle|^2}{|V(y_n)|^2}
                 \longrightarrow m_\gamma.                          \tag{11}
\]

Indeed \(G^{1/2}e_0\) represents v. The spectral projection convergence identifies the limiting numerator with \(m_\gamma |V(\gamma)|^2\) by (4). In (11) V is the transform of whichever seed was chosen, for example (6). Continuity and nonvanishing finish the proof. For sampled matrices use the sampled seed, which converges in E under sufficiently fine refinement.

There is also a global distinction between spectral mass and dimension. Put \(B_\chi=K_\chi(0)\) from [Bed 04](../04-right-space/right-space.md). Then
\[
 B_\chi-\|I-B_n\|_{\rm HS}^2\longrightarrow
     \sum_{\gamma\ \mathrm{distinct}}\frac{m_\gamma-1}{1/4+\gamma^2}.  \tag{12}
\]
This follows from (9), since \(B_\chi\) counts with multiplicity but the Hilbert–Schmidt trace counts each direction once. The limit vanishes exactly for simple zeros in the sector. It is not a finite certificate of simplicity.

Finally, if \(Q_n b=\lambda b\) with b normalised, its full-space residual in the Cayley variable is
\[
 \|(C-\lambda)F_n b\|^2=2-2\Re(\bar\lambda\, b^*B_n b).
\]
This uses only (7) and unitarity. In the diagonal representation (4) it bounds the squared distance to the nearest point of the spectrum of C, including the possible limiting point 1. Conversion to energy becomes poorly conditioned near 1. The [experiment](checks/verify.out) reports floating-point residuals. The proof does not give a certified rate for a finite mesh.

## 7. What remains geometric

The construction depends on the scalar local variation and its metric. Any other input with identical local pairings gives the same finite matrices. In particular it cannot determine which directions in the full twisted lattice explain the metric, or supply an embedding into an unmodified finite-energy GKP code. In the present argument the connecting maps refine jet amplitudes on a marked coordinate in one record. Maps between the original varying automorphic records remain a separate question.

The next geometric test is to produce the rational dyadic overlaps \(E(f_r,f_s)\) from transported lifted columns, with one rule that intertwines rational rescaling. By §5.1 this would determine both entries in (7) and the limiting dynamics. A single finite Gram matrix without the scale labels and their refinement rule does not specify that action.
