# A finite Hamiltonian from one launch and its measured motion

Use [the record step and Cayley action (6)–(12)](time.md). The
following construction uses the same marked lifts and variation
as [Bed 17](../17-prime-completeness/packets.md). It works in
the order-four sector \(\chi(2)=i\) modulo 5. We give both a
fixed-family estimate and **one rule at each record** for passing
to a dense family. The construction uses neither comparison Grams
nor ordinates. For the Hilbert space and spectral identification
use Dirichlet GRH in this sector as in [Bed 09 §2](../09-dilation/dilation.md#2-where-the-assumption-enters).
The action and entry estimates preceding identification are independent
of that premise.

## The space in the limit

Start with symbols for fixed compact piecewise smooth BV packets.
To pair two symbols take the limit of their measured signed entries
on any cofinal family of Bed 17, in a window containing both. The
limit is independent of the window, record and permissible markings
by [Bed 17 (5)](../17-prime-completeness/packets.md#quantitative-estimates).
Every prime needed for the fixed pair is eventually present. Its
value is the arithmetic form \(E\) of Bed 09 (1). Divide by the
null space and complete. This construction identifies sequences
encoding the same fixed input. It makes no quotient of the indefinite
forms on all the finite arrays.

For fixed fitting rational operations, [the word bound (4)](ratios.md)
and the two-mask estimate show that the measured form gives the
unitary rational action on this completion. For real time, take
the nearest step powers in (9). To justify convergence of their
signed entries even for sharp tests, first compare to the **rounded**
clipped translates. The word error in ordinary norm is
\(O_{F,W,T}(\sqrt{k^{-7/8}\log k}+(1+k^{1/8})\sqrt h)\)
and the graph norms are \(O_{F,W,T}(b_R)\) by (4) and Bed 17 (5).
Move \(D_R\) to the opposite argument when replacing either slot.
The resulting entry error vanishes. The rounded profiles have uniform
BV bounds. Their unmasked entries converge to those of the desired
translates by Bed 17 (5) and continuity of \(E\) under translation.
One may always use a larger fixed window to avoid clipping.

Indeed under the assumed zero line, Bed 09 (4) identifies \(E\)
with the weighted scalar product of Mellin evaluations on
\(1/2+i\gamma\), weight \(m_\gamma\) at each distinct ordinate.
Translation acts by \(e^{is\gamma}\), hence is strongly continuous.
The action on smooth compact tests is \(H=i\partial_y\) in the
convention \(U_s=e^{isH}\), as independently obtained on the arrays
in (10). The domain in these coordinates consists of the sequences
still square summable with these weights after multiplying by
\(\gamma\). The bounded operator
\(C=(H-i/2)(H+i/2)^{-1}\) has \(C-I\) Hilbert–Schmidt by the
zero count. Equations (9) and (12) compare actual vectors in the
full positive norm, in addition to the signed limits.

## Two successive outputs

Put \(L_2=\log 2,\ \omega=2\pi/L_2\). Use one real launch in log
coordinates, extended by zero off \([0,L_2]\),
\[
 g(y)=e^{-y/2}(1-\cos(\omega y))/\omega,\qquad
 v=(\partial_y+1/2)g=e^{-y/2}\sin(\omega y).
\]
Here \(g\) is continuously differentiable with Lipschitz derivative,
including at the endpoints. Write \(J_R g\) for the encoding of
\(x^{-1/2}g(\log x)\), and likewise for other log profiles.

Fix distinct real times \(s_j\), including zero. Leave a margin in
the log window around all the shifts, including the initial launch.
Round \(m_j\) to the nearest integer to \(s_j/t\), resolving ties
towards zero. Use the actual products, with negative powers denoting
adjoint steps as in (9). Form
\[
 Z_j=V^{[m_j]}J_R g,\quad
 X_j=(Z_j-\alpha V Z_j)/t,\quad
 Y_j=(\alpha Z_j-V Z_j)/t=\mathcal C_R X_j.                    \tag{13}
\]
The last equality is exact on the entire marked array by (11).
In particular for \(m_j<0\) actually apply \(V\) after the adjoint
steps. Replacing \(V V^*\) by identity would change the experiment.
The common factor \(1/t\) fixes the reported masses and cancels in
the whitened matrix below. Only the launch, integer arrows and
ordinary adjoints are used in (13). No sample of the intended output
enters it.

Let \(v_j=U_{s_j}v,\ w_j=U_{s_j}(v-g)\) and put
\[
 \varepsilon_R=t+
 \frac{\sqrt{k^{-7/8} A}+(1+k^{1/8})P^{-1/5}}{t},
 \qquad A=\log k .
\]
Then \(b_R\varepsilon_R\to0\) by (6)–(7). For either
\((Z,z)=(X_j,v_j),(Y_j,w_j)\), uniformly on this finite list,
\[
 \|Z-J_Rz\|_0\ll\varepsilon_R,\quad
 \mathcal N(Z)+\mathcal N(J_Rz)\ll b_R,\quad
 \|Z-J_Rz\|_+\ll\sqrt{b_R\varepsilon_R}.                      \tag{14}
\]
For the proof use (3)–(4) on each of the two words separately.
Their lengths are \(O(1+1/t)\), their omitted fractions are
\(O(k^{-7/8}A)\). Thus even after division by \(t\) the ordinary
word errors are \(O(\varepsilon_R)\) and the graph errors
\(O(b_R\varepsilon_R)\). For the ideal differences use
\[
 (I-\alpha U_t)g/t=v+O(t),\qquad
 (\alpha I-U_t)g/t=v-g+O(t)
\]
uniformly by Lipschitz continuity of \(g'\). Both differences
have uniformly bounded first derivatives, since
\(\|g'-U_tg'\|_\infty=O(t)\). Rounding changes the limiting
profiles by \(O(t)\) uniformly. Convert back to the fixed physical
window. Ordinary sampling of the errors costs \(O(t)\) by the
pointwise bound and bounded total sampling mass there. Apply Bed 17
(5) to the uniformly bounded profiles for the graph bound. Finally
use \(\|r\|_+^2\le\|r\|_0(\|r\|_0+\|D_R r\|_0)\).

The measured input and mixed matrices are
\[
 G_R=X^*D_R X,\qquad K_R=X^*D_R Y .
\]
Use the entire derivative in these products. In particular there
is no positive part operation on \(D_R\). For comparison only let
\(G_{ij}=E(v_i,v_j)\), \(K_{ij}=E(v_i,w_j)\). Once support is
complete on the window, each entry error in these matrices, and
in the analogous output Gram, is
\[
                  O(b_R(\varepsilon_R+1/k)).                  \tag{15}
\]
Replace one slot at a time using (14), moving the derivative to
the other slot. Use Bed 17 (5) on the intended vectors. This
proves (15) also without positivity of the variation on the joint
span. A negative direction on a normalized difference is compatible
with this estimate.

## Finite rule and quantitative comparison

For \(G_R>0\) compute
\[
 B_R=G_R^{-1/2}K_RG_R^{-1/2},\qquad
 Q_R^{\rm pol}=\operatorname{polar}(B_R),\qquad
 H_R=\frac i2(I+Q_R^{\rm pol})(I-Q_R^{\rm pol})^{-1}.            \tag{16}
\]
Use a unitary completion in the polar step if singular, and define
\(H_R\) on the orthogonal complement of the fixed vectors of
\(Q_R^{\rm pol}\). This is a Hermitian matrix with energies
\(-\tfrac12\cot(\theta/2)\) for phases \(e^{i\theta}\ne1\).
Keep the seed \(G_R^{1/2}e_0\) for measuring masses, where \(e_0\)
denotes the coordinate at time zero. This last finite orthogonalization
is a spectral readout. The arrays themselves have already moved by
(11) and (13).

To prove convergence, \(v\) has transform
\[
 \mathcal V(\gamma)=\frac{\omega(1-e^{-\mu L_2})}{\mu^2+\omega^2},
 \qquad \mu=1/2-i\gamma .
\]
It never vanishes on the real axis. Thus it is cyclic, and each
finite distinct family of translates is independent by
[Bed 09 §§2–3](../09-dilation/dilation.md#2-where-the-assumption-enters).
In particular \(G>0\). Also \(Cv=v-g\) by integration by parts.
Let \(F\) have columns \((v_j)_j G^{-1/2}\) in the limiting space,
so \(F^*F=I\) and \(B=G^{-1/2}KG^{-1/2}=F^*CF\).

Here are error monitors for a fixed mesh of size \(d\), in operator
norm. They do not enter (13) or (16). Put
\[
 A_0=G^{-1/2}G_R G^{-1/2},\quad
 \delta=\|A_0-I\|,\quad
 \xi=\|G^{-1/2}(K_R-K)G^{-1/2}\|,\qquad
 h_*=(\delta+\xi)/(1-\delta).
\]
If \(\delta<1\), the measured input is positive definite.
The unitary \(W_R=G_R^{1/2}G^{-1/2}A_0^{-1/2}\) gives
\[
 \|W_R^* B_R W_R-B\|
 =\|A_0^{-1/2}(B+G^{-1/2}(K_R-K)G^{-1/2})A_0^{-1/2}-B\|
 \le h_* .                                                     \tag{17}
\]
Expand the two whitening factors around identity as in
[Bed 10 §3](../10-lift-tests/bounds.md#3-from-gram-error-to-energy-error).
That bound also gives the additional polar phase error
\(2h_* /(2\sigma_{\min}(B)-h_*)\) in chord distance when
\(h_*<\sigma_{\min}(B)\). Multiply by \(T^2+1/4\) for matched
energies in \([-T,T]\). This compares two finite calculations on
the same mesh. The error of the reference mesh is separate.

## A schedule using only the marked record

The iterated limit, first records then meshes, already follows from
(15)–(17). For a single sequence one must also control conditioning.
Here is a deliberately slow rule which works along **any cofinal
increasing sequence** of Bed 17. It involves no transport of a
residual between records.

* Try \(1\le n\le\lfloor\sqrt{\log A}\rfloor\), using times
  \(j/n,\ |j|\le n^2\) and \(W_n=[e^{-n-2},e^{n+2})\).
  Require the step of (6), the fitting and padding conditions,
  and all primes below \(e^{2n+4}\) in the base.
* Keep the largest passing \(n\) for which the **measured**
  \(\lambda_{\min}(G_R)\ge A^{-1/4}\). Skip a record if there
  is none. For every fixed \(n\), (15) and \(G>0\) imply eventual
  passage. Thus the selected \(n\) tends to infinity.

We detail the uniformity needed for this rule. For these windows
the constants in (14) and (15) may be taken \(e^{O(n)}\), where
the exponent constant is absolute for the chosen launch. Indeed
the four physical profile bounds cost at most \(e^{O(n)}\)
by the log change of variable on \([-n-2,n+2]\). This applies
both to each translated launch and to the **ideal** difference
profiles by their uniform log Lipschitz bounds. For each word
the mesh argument in (4) uses only the single-step ratios bounded
by 3, these variation bounds and \(O((1+n)/t)\) steps. In (3)
the loss bound acquires a factor \(O(1+n)\). The pointwise sampling
bound costs at most the window length plus two mesh cells in
squared mass. Bed 17 (5) for the graph costs the position log
\(n+2\), the four bounds, \(b_R\) and the sampling error multiplied
by the profile bounds. In its unmasked entry estimate the prime
powers satisfy \(p^r<e^{2n+4}\), \(r=O(n+1)\), so even summing
their bounds over all integers costs \(e^{O(n)}\). These uses
only need estimates on individual bounded profiles, by the
rectangular summation and transform estimates there, without
dividing by a small Gram eigenvalue. The sampling conditions
including \(2C^2 h\le3\) for such bounds hold uniformly eventually
by Bed 17 (2).

Consequently the largest entry error is
\(e^{O(n)}O(A^{-1/2}\log(2A))=A^{-1/2+o(1)}\) by (6)–(7).
Multiplication by \(d=2n^2+1\) bounds operator error with the
same exponent. The measured cutoff gives
\(\lambda_{\min}(G)\ge A^{-1/4}/2\) eventually by perturbation.
Hence
\[
             \sqrt d\, h_*\le A^{-1/4+o(1)}\longrightarrow0.   \tag{18}
\]
Even the full positive errors in (14), on combinations with
measured unit input, are at most \(A^{-1/8+o(1)}\) by Cauchy–Schwarz
and \(\|G_R^{-1/2}\|\le A^{1/8}\). This bounds leakage before
the finite polar step. No positive-norm operator estimate on
arbitrary marked inputs or arbitrary record paths follows.

## Resolvents, modes and masses

Embed the finite coordinates by \(F W_R^*\) and extend \(B_R\)
and \(Q_R^{\rm pol}\) by identity on the complement, writing
\(\widetilde B_R,\widetilde Q_R\) for these extensions. With
\(P_n=F F^*\), (17) gives
\[
 \|\widetilde B_R-C\|_{\rm HS}
 \le \sqrt d\,h_*+\|P_n(C-I)P_n-(C-I)\|_{\rm HS}.
\]
The second term tends to zero by density of the meshes,
strong continuity, cyclicity and finite-rank approximation of
\(C-I\), as in [Bed 09 §4](../09-dilation/dilation.md#4-the-finite-matrices-and-their-limit).
For each right singular vector \(e\) of \(B_R\) of singular
value \(\sigma\), \(|1-\sigma|\le\|(\widetilde B_R-C)e\|\)
in the embedding. Thus
\(\|\widetilde Q_R-\widetilde B_R\|_{\rm HS}
\le\|\widetilde B_R-C\|_{\rm HS}\), even for singular values
above one. In particular the polar factor is unique eventually.

Let \(J_{\rm fin}\) denote the embedding restricted to the
finite-energy part of (16). We have proved
\[
 \boxed{\quad
 J_{\rm fin}(H_R+i/2)^{-1}J_{\rm fin}^*
       =(I-\widetilde Q_R)/i
       \ \longrightarrow\ (H+i/2)^{-1}
       \quad\text{in Hilbert–Schmidt norm.}\quad}                \tag{19}
\]
The zero extension on the left also accounts for exact fixed
phases. Bounded energy intervals with endpoints outside the
limiting spectrum correspond to arcs away from 1. Norm convergence
of the unitaries gives norm convergence of their spectral projections
on these arcs by contour integration. Their finite ranks eventually
agree. Thus there is one direction per **distinct** ordinate,
with no additional bounded modes in this readout. Restriction to
such windows followed by exhaustion gives strong convergence of
the extended evolutions uniformly on bounded time intervals as
in Bed 09 §4.

The embedded seed is \(F A_0^{1/2}G^{1/2}e_0\), differing from
\(v=F G^{1/2}e_0\) by at most
\(\|A_0^{1/2}-I\|\sqrt{E(v,v)}\to0\). In an isolating interval
around \(\gamma\), its squared projected mass therefore converges
to \(m_\gamma|\mathcal V(\gamma)|^2\). Dividing by the nonzero
unit weight recovers the order. The proof does not assign that
order as the dimension of an eigenspace.

The spectrum in (19) belongs to the measured cyclic construction.
The raw finite contraction has only the eigenvalue \(\alpha\).
The marked seed, height, clock and trial rule are choices. This
argument neither removes them nor identifies a Hamiltonian on the
entire automorphic module.
