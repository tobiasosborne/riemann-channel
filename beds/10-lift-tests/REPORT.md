# Seven tests for a Hamiltonian intrinsic to the theta lifts

**Goal.** Starting with the actual lifted columns, their integral structures and their symmetries, construct a Hilbert space in which rational rescaling extends to unitary squeezing. On the cyclic space of a packet the generator should have the Dirichlet zero ordinates as its distinct energies, with the correct spectral weights. A stronger physical goal is to realize the same matrix elements with finite-energy approximations to an adelic grid code.

**Status.** The seven tests now have scoped answers. The
[research guide](../RESEARCH.md) separates the choices in the
construction from the conclusions of the converse arguments.
The arithmetic reference is [Bed 07](../07-theta-overlap/proof.md)
with positivity as in [Bed 08](../08-positivity/REPORT.md), or
from Dirichlet GRH. [Bed 09](../09-dilation/dilation.md) supplies
the limiting dynamics.

| Test | What has been obtained |
|---|---|
| 1–3 | [Doubling](../11-doubling/REPORT.md), [complex phase](../12-three-scale/REPORT.md) and [prime-power response](../13-index-response/REPORT.md) on the specified metric variation and marked translation lattices. |
| 4a–4b | [Metric and motion](../14-dilation-metric/REPORT.md) on supported windows modulo 5. A joint residual span has a negative direction. |
| 4c–4d | [One extra finite operation](../22-zero-mode/REPORT.md) gives the zeta pole terms and predicts conductor 7. It preserves the old fixed nonprincipal limits. |
| 5a–5c | [Transfer](../15-record-transport/REPORT.md), [asymptotic path independence](../16-path-independence/REPORT.md) and [prime completeness](../17-prime-completeness/REPORT.md) on specified refinements. Counterexamples bound the scope of path independence. |
| 5d–6 | [The rational clock](../18-rational-clock/REPORT.md) gives continuous motion and a measured cyclic Hamiltonian. Spectral identification uses GRH in the selected sector. |
| 7 | [Finite-energy states](../26-grid-code/REPORT.md) with one squeezed oscillator and finite cyclic digits give a uniform approximation to the measured clock with high resource cost. A [fixed packet window](../27-local-grid/REPORT.md) permits a cheaper realization. |

[Bed 19](../19-unmarked/REPORT.md) removes frame choices from the
measurements using a trace. An invariant metric on the original
columns fails test 1. The local comparison rules and orientation
of the character remain inputs. A general action on full twisted
modules remains open. The checks in this bed evaluate the
reference and validate the scoring methods on small examples.

**Experimental rule.** Use one prescription for every scale and superposition. Specify its source vectors, symmetry projections, normalization, allowed deformation and cutoff maps before scoring it. The construction may use the character and the geometry of the record. Keep the reference Gram, prime coefficients and zero locations out of the construction. Factoring the reference Gram or attaching an unrelated oscillator reproduces the numbers without explaining them. A decisive test should identify where the proposed vectors or deformations are allowed by the actual highest weights and simultaneous integrality conditions.

Let \(R\) denote a lift record, \(N\) the packet resolution and \(r\) a scale. These are three different parameters. First vary R at fixed packets, then enlarge the packet family. At each step report the error across records and the largest discrepancy. For a sequence of positive errors \(e_j\), the observed rate \(\log_2(e_j/e_{j+1})\) per doubling helps distinguish convergence from a plateau. It is a diagnostic only.

## 1. Can the lift couple disjoint orders?

**Conjecture.** There is an allowed family of vectors \(V_R(f_r)\), or a geometrically specified variation of their metric, whose normalized doubling overlap tends to the arithmetic value. Start with the order-four character modulo 5 satisfying \(\chi(2)=i\) and
\[
 f_r(x)=\sqrt r\,x^{-1}\mathbf1_{[r,2r)}(x),\qquad
 G_{rs}=\mathcal E_\chi(f_r,f_s).
\]
Use the convention antilinear in the first slot. For a candidate Gram \(\widetilde G\), measure
\[
 c_2=\frac{|\widetilde G_{12}|}{\sqrt{\widetilde G_{11}\widetilde G_{22}}},
 \qquad |c_2-0.7516560475\ldots|.
\]
Independent normalization and phase choices cannot affect this test. Any metric diagonal in the order cells gives zero. In particular, equivariance under all the original degree rotations with invariant output metric fails. A surviving construction must explain which operation mixes orders. One candidate to test is the joint response to varying the size of a lattice and its Fourier dual **through** the lift, retaining the mixed terms before taking a determinant. A derivative of norms still requires a sign argument.

**A quantitative obstruction.** A bare single-mode grid of primitive cell area one, with a literal real squeeze and the ordinary inner product, has limiting doubling overlap at most \(1/\sqrt2\). It misses the target by more than 0.0445. [Proof and finite-error version](bounds.md#1-doubling-and-the-grid-obstruction). This leaves room for joint stabilizers with finite-place factors, other code lattices or a derived metric.

**Result for a derived metric.** [The finite level rotation](../11-doubling/geometry.md) mixes translates of a fixed-weight column. In the unchanged terminal pairing these particular packets remain orthogonal. The specified variation gives the predicted overlap without a GRH premise. Freeze the variation before scoring, since a common scalar function of the deformation parameter can alter the ratio. [A second test](../11-doubling/REPORT.md#41-what-survives-a-scalar-change-of-metric) cancels that freedom. The magnitude of the derivative of the normalized original pairing must tend to \(0.5641468618\ldots\) at the specified speed.

## 2. Can it recover a phase that cannot be chosen by hand?

**Conjecture.** The same prescription reproduces the three-scale loop
\[
 W=\frac{G_{12}G_{23}G_{31}}{G_{11}G_{22}G_{33}}
     =0.1705418683+0.0282811060\,i .
\]
Measure \(|\widetilde W-W|\). All three vectors can be independently multiplied by arbitrary nonzero complex scalars without changing W. Any Gram made real by such changes misses by at least 0.02828. Reversing the character preserves the Gram eigenvalues and misses by 0.05656. The target loop angle is \(+0.16433536\) radians. As controls, conjugating the character should reverse it, and multiplying all scales by 2 should leave it fixed. Keep these controls out of any calibration.

**Smallest experiment.** Only five reciprocal cells on \([1,6)\) are needed to express this triple. For an actual lift, compute the three diagonals and the squared norms of \(v_i+v_j\) and \(v_i+i v_j\) on each of the three edges. These nine real measurements determine the Gram by polarization. In particular \(\Im G_{ij}=(G_{ii}+G_{jj}-\|v_i+i v_j\|^2)/2\). A three-by-three matrix is the first place to look for orientation independent of rephasing.

**Result with the test 1 prescription frozen.** [Bed 12](../12-three-scale/REPORT.md#1-quantitative-statement) recovers the predicted loop and angle without GRH. Conjugation is exact and the common-doubling error is at most \(10E\) for the stated sampling bound E. A change to the scalar normalization of the metric family can reverse the sign. [The joint test](../12-three-scale/REPORT.md#31-can-a-scalar-reverse-the-loop-while-preserving-test-1) shows this would force the limiting doubling overlap above 0.916, violating test 1.

## 3. Does the geometry separate prime powers from composites?

**Conjecture.** Restriction to sublattices of integer index induces the multiplication law and logarithmic response in [the cell calculation](bounds.md#2-a-finite-cell-calculation). Denote the predicted unweighted restriction by \(T_n\) and the response by D. Test the actual restrictions on the packet subspace with \(\|\widetilde T_a\widetilde T_b-\widetilde T_{ab}\|\). In particular test \(2,2\), \(2,3\) and \(3,2\). The multiplication law alone does not determine the character.

Use cells \(j=6,\ldots,41\). For \(6n\le k<7n\) the entry
\(\sqrt{k(k+1)/42}\,D_{6k}\) has just one possible dilation source. The predicted values are

| n | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Scaled D entry | \(i\log2\) | \(-i\log3\) | \(-\log2\) | 0 | 0 |

Report the maximum complex error over all 20 cells. The square 4 keeps one factor of \(\log2\). At 5 the character vanishes. At 6 the two different prime factors cancel in the logarithmic derivative. If only a total Gram is available, the upper triangle of the continuous background minus that Gram gives an inferred D. Score that as an output test. Observing the actual index maps would be stronger.

**Result on the marked translation lattices.** [Bed 13](../13-index-response/output.md#strict-upper-triangle-and-maximum-error) bounds the maximum error by \(0.056825\) on every applicable record, with leading term \(3\log3/(2(k+1))\) tending to zero. [Restrictions within unit residue sectors](../13-index-response/restriction.md#1-which-sublattice) compose exactly on lifted translates. Their ordinary compressions converge to \(T_n\). The unweighted map at 5 survives, and the two factorizations of 6 [cancel before compression](../13-index-response/logarithm.md#1-character-and-index). The index is in the parameter lattice before reduction. Direct restriction without separating the unit sectors fails.

**A further test of the action.** Two choices of block origin agree in the limiting cell matrices but have orthogonal adjoint images of the same packet. [Averaging over the cosets](../13-index-response/origins.md) preserves multiplication and removes the limiting adjoint leakage on the whole cell span. Within fixed normalized mixtures of these representatives, that requirement uniquely selects equal weights at indices 2 through 6. This result uses the unvaried pairing. The forward maps can still leave the span.

## 4. Does one rule predict every superposition?

**Conjecture.** On each fixed finite family of cells the lifted pairing converges to the full Gram G, including the real-place term, conductor and zeta pole correction. Test conductors 5, 1 and 7, and retain at least one family for prediction after the rule has been fixed. Check the smallest eigenvalue of the candidate before applying any square root. In the prescribed basis measure
\[
 \eta=\|G^{-1/2}(\widetilde G-G)G^{-1/2}\|_{\rm op}
     =\sup_{z\ne0}\frac{|z^*(\widetilde G-G)z|}{z^*Gz}.
\]
This test assumes the scale phases and absolute normalization are now specified. Restrict to independent test vectors with positive reference Gram. For \(\eta<1\) every superposition has squared norm between \(1-\eta\) and \(1+\eta\) times its target. The worst generalized eigenvector gives a new packet to investigate. The [scorer](checks/targets.py) prints it.

For the three packets modulo 5, a matrix with the right diagonals and zero mixed entries gives \(\eta=3.817\). The conjugate Gram gives \(4.151\). A small error on the diagonals alone has little predictive value.

### 4a. Superpositions modulo 5

Freeze the encoding and variation of [Bed 11](../11-doubling/REPORT.md#1-prescription-before-comparison) with \(\chi(2)=i\). Start with all 36 cells of [Bed 13](../13-index-response/output.md#what-is-measured). Bound \(\eta\) and the minimum eigenvalue on this whole span, then test another fixed resolution without changing the rule. Record the order of the limits. Increasing the record size leaves its set of prime divisors fixed in this construction.

**Result.** [The packet theorem](../14-dilation-metric/theorem.md#1-data-and-theorem) gives \(\eta=O_F(k^{-1})\) for each fixed independent family on a window of endpoint ratio at most 13, using Dirichlet GRH for general strict positivity. [Finite certificates](../14-dilation-metric/signs.md#2-two-complete-cell-families-without-grh) prove positivity at every applicable record on the 36 cells and on 48 cells at resolution 8 without this input. The first integer thresholds for \(\eta<1\) are respectively \(k=128\) and \(k=207\). The estimates do not give uniform control as the mesh is refined.

### 4b. Does the geometric dilation preserve the arithmetic metric?

**Conjecture.** Use the [coset averages \(C_n\)](../13-index-response/origins.md#2-a-compatible-average-at-every-index) and put \(S_n=\sqrt n\,C_n^*\), with the adjoint taken in the original terminal pairing on the translate span. For a fixed input span \(F\) with room for dilation in the window, compare the two maps
\[
 X_n f=S_nJ_R f,\qquad Y_n f=J_R U_{\log n} f,\qquad
 (U_{\log n} f)(x)=n^{-1/2}f(x/n).
\]
Here \(J_R\) encodes a packet at record \(R\). Keep the full output of \(S_n\), including components outside the encoded cells. The conjecture is that the action error tends to zero and that the first variation \(B_R\) is asymptotically invariant on these inputs.

Normalize inputs by the positive reference Gram on \(F\). With \(L_n=X_n-Y_n\), take suprema over unit \(f,g\) and require all of the following to tend to zero.

* **Action error** \(\|L_nf\|_{\rm last}/\|\Theta_\xi v\|_{\rm last}\).
* **Isometry error** \(|B_R(X_nf,X_ng)-B_R(J_R f,J_R g)|\).
* **Residual and mixed errors** \(|B_R(L_nf,L_ng)|\) and \(|B_R(L_nf,Y_ng)|\).

Use the same seed normalization of \(B_R\) as in Bed 13. A small signed residual alone does not bound a length. Check positivity on the joint span before interpreting it as a squared norm. The terminal estimate (30) in Bed 13 controls the first error, while the logarithmic height grows with the record.

Test \(n=2,3,6\) and both orders of the product. On \([1,7)\) at resolution 6, the admissible source cells satisfy \(n(j+1)\le42\). For a common two-dimensional test at all three indices take resolution 12 and cells \(j=12,13\), supported on \([1,7/6)\). Compare their actual images with their independently encoded dilates, even when the two product paths agree exactly.

**Result.** [Bed 14, (4)–(6)](../14-dilation-metric/theorem.md#1-data-and-theorem) proves the four convergences on fitting fixed spans. The action error is \(O_F(k^{-1/2})\) and all three form errors are \(O_F(k^{-1})\). Both product paths equal \(S_6\) exactly. The leading relative isometry error is the fraction of divisor labels omitted by \(S_n\). The proof controls even the absolute value of the operator defining the variation on the residual.

**Limit of the claim.** [Joint positivity holds](../14-dilation-metric/signs.md#3-joint-positivity-on-the-benchmark-including-unprojected-images) on the benchmark and common two-cell tests. On \([1,12)\) the actual and intended doubled triples from Bed 12 together have [exactly one negative direction](../14-dilation-metric/defects.md#1-six-vectors-with-one-negative-direction). Pairing convergence for each fixed input is compatible with a negative Rayleigh quotient on a normalized difference. Any transport in test 5 must specify the space on which it preserves a positive metric.

### 4c and 4d. Conductor 7 and the zeta pole

**Test.** Use the same rule to predict the quadratic character
at conductor 7 and to recover both Poisson terms at conductor one
from the lifted data.

**Result.** [The translation average](../22-zero-mode/operator.md)
reads one boundary moment. Preceding it by the inverse angular
weight reads the other. The unit residues cancel both limits
in every nonprincipal sector. At conductor one
[bounded motion](../22-zero-mode/necessity.md) forces the two
crossed terms with coefficient one among stationary corrections
of minimum rank. The operation extends the finite Bed 11 derivative.
On the 36 and 48 cells of \([1,7)\), the [first integer thresholds](../22-zero-mode/certificates.md)
for \(\eta<1\) are 94 and 131 for conductor 7, 752 and 1123 for
zeta. Both uncorrected zeta comparisons have a negative direction.

**Reverse test.** [Measuring within layers](../25-common-response/layers.md)
keeps the same pole coefficient for arbitrarily correlated
denominator amplitudes. A positive pure point zeta limit then
forces ordinary prime motion and excludes the escaping scalar
with the stated common encoding.

## 5. Are these really the same states at different cutoffs?

**Conjecture.** There are intrinsic transport maps \(J_{R'R}\) on the generated spans and rational squeeze maps \(S_R(a)\), with a larger target record understood when needed. Along permitted refinements they preserve packet identities, integral structure up to a stated index allowance, and the metric. Write \(V_R\) for the packet map and \(U_{\log a}f_r=f_{ar}\).

Measure on a fixed test span, taking suprema over unit reference inputs, and comparing outputs in a common record.

* **Refinement error** \(\|(J_{R'R}V_R-V_{R'})f\|\).
* **Path error** \(\|(J_{R''R'}J_{R'R}-J_{R''R})V_R f\|\). First compare subdivision by 2 then 3, by 3 then 2, and directly by 6.
* **Scale error** \(\|S_R(a)V_Rf-V_{R'}U_{\log a}f\|\). Test \(a=2,3,3/2\), then ratios tending to 1. This includes any leakage from the intended span.
* **Integral cost** at each finite place, the log index needed to clear denominators beyond the declared allowance. Exact preservation gives zero. For approximate preservation specify the normalization and show the excess per normalized packet tends to zero.

Require the errors to tend to zero. A summable bound on successive refinement and composition errors, with bounded products of transport norms, is a useful sufficient target for a coherent limit. Repeat with independent choices of plane and auxiliary record. A persistent change in the limiting Gram under those choices obstructs intrinsicness. The reference cell maps already compose exactly. The maps between full records are the unresolved part.

### 5a. Transport between two records

Take two admissible records \(R,R'\) with distinct level primes and the same character modulo 5. Keep the angular height, scalar choice and unweighted doubling \(S_{2,R}=\sqrt2\,C_{2,R}^*\) of [Bed 14](../14-dilation-metric/theorem.md#1-data-and-theorem). Specify a linear map \(T\) on the marked lifted data before choosing a packet basis. Explain its action on individual translates, the choices of seeds and coordinates, the allowed pairs of records and the cost of clearing denominators. A rule that recovers the packet coefficients in a chosen test family and re-encodes them in the target would assume the identification under test.

On a fixed input family with room for doubling, measure both residual maps
\[
 L_{\rm state}=TV_R-V_{R'},\qquad
 L_{\rm scale}=T S_{2,R}V_R-S_{2,R'}T V_R .
\]
Require their operator norms from the reference input Gram \(G\) to the following target norm to tend to zero.
\[
 \|w\|_{+,R'}^2=\|w\|_{0,R'}^2+
                    \langle w,|D_{R'}|w\rangle_{0,R'} .
\]
Here \(D_{R'}\) is the derivative operator on all the target translates and the original terminal norm is divided by the seed length. The absolute value is used to measure errors. The arithmetic pairing still uses \(D_{R'}\) itself. Include the three scales \(1,2,3\) on \([1,12)\) to test the [negative direction](../14-dilation-metric/defects.md#1-six-vectors-with-one-negative-direction). Distinguish convergence on fixed input superpositions from stability on arbitrary sequences of normalized differences.

**A score without diagonalizing the full operator.** For either residual \(L\) write \(D=D_{R'}\), \(H=L^*L\), \(Q=L^*DL\), \(M=(DL)^*DL\), using the unvaried target pairing. Write \(\lambda(A)=\sup_{z^*Gz=1}z^*Az\). For the squared error \(s=\sup_{z^*Gz=1}\|Lz\|_{+,R'}^2\),
\[
 \max\{\lambda(H+Q),\lambda(H-Q),\lambda(H+M/\log P')\}
 \le s\le \lambda(H)+\sqrt{\lambda(H)\lambda(M)} .
\]
Indeed \(|D|\) dominates both signs of \(D\) and \(D^2/\log P'\) by the height bound. Cauchy–Schwarz gives the upper estimate. Apply \(D\) before any truncation. Taking the absolute value of a small compressed matrix can erase opposite signs. The [scorer](checks/transport.py) accepts residual columns, their full derivatives and the reference Gram. Its [synthetic test](checks/transport.out) compares with direct diagonalization at \(B=5,P'=401\). It checks the norm calculation only.

**Result for marked records.** [The block correspondence](../15-record-transport/geometry.md) uses a chosen seed vector on each side and acts on individual translates. For any pair of distinct level primes, let \(m=\min(k,k')\) grow with the input family fixed. [Theorem (8)–(10)](../15-record-transport/theorem.md) gives state error \(O_{F,A}(m^{-A})\) for each fixed \(A>0\), doubling error \(O_F(m^{-1/2})\) and measured pairing error \(O_F(m^{-1})\) on the supported windows. [The exact mass factor](../15-record-transport/integrality.md) costs \((\log P')/4\) per active coordinate at a new larger level prime on the marked integral modules. An algebraic unit approximation removes the finite-place cost there, with an explicit tradeoff in degree and conjugate size.

**Boundary of the result.** [Forward transport](../15-record-transport/stability.md) is uniformly bounded in the positive norms when both depth and level prime increase. [Reverse transport can be unstable](../15-record-transport/defects.md#reverse-direction). The [commutator norm on the entire marked space](../15-record-transport/all-pairs.md#failure-of-uniform-commutation-at-every-increase-of-depth) exceeds \(1/16\) whenever \(k'>k\). The six transported vectors retain the negative direction of test 4b for every pair.

### 5b. Does the route through the records matter?

Use the [same marked transport](../15-record-transport/geometry.md#incidence) on every leg. Fix a source \(R_1\), two possible intermediate records \(R_2,R_3\) and a common target \(R_6\). The subscripts label the resolutions in a subdivision test. They impose no ratios on the record depths or level primes. Write \(T_{ji}:R_i\to R_j\) on the marked data. Form three actual maps before specifying an input family,
\[
 P_6=T_{61},\qquad P_2=T_{62}T_{21},\qquad P_3=T_{63}T_{31}.
\]
The second leg acts on the entire output of the first, with the same intermediate marking. For each distinct pair of routes measure
\[
 e_{ab}=\sup_{f^*G f=1}\|(P_a-P_b)V_{R_1}f\|_{+,R_6}.
\]
Use the same reference input Gram and the same full target norm as in 5a. The exact mass factors telescope, so any disagreement comes from the label maps. Repeat with the three scale packets from 5a and distinguish fixed inputs from normalized differences depending on the record.

**Long paths.** Specify the admissible refinements and the limit in which \(e_{ab}\) should vanish. Distinguish an estimate for each fixed path length from one uniform over paths of growing length. A single bound \(C>1\) on each step alone permits amplification by \(C^l\) over \(l\) steps. Track the costs on the integral modules along the same paths.

**Finite control.** The [four-level check](checks/paths.py) compares subdivision by 2 then 3, by 3 then 2 and directly by 6. Those cell identities are exact. The [small synthetic example](checks/paths.out) uses level primes \(701,1201,1301,1601\) and the window \([1,12)/14\). It evaluates each discrepancy by diagonalizing the full target derivative and checks the enclosures of 5a. The records are outside the admissible size range. Nonzero discrepancies here test sensitivity to the route and do not determine the limit.

**Result on fixed packets.** Let \(m\) be the smallest depth visited. [Bed 16 (4)–(10)](../16-path-independence/packets.md) gives \(\max e_{ab}=O_{F,N}(m^{-N})\) for every fixed \(N>0\) as \(m\to\infty\), for all admissible diamonds with distinct primes on each edge. On the three benchmark scales the maximum is below \(10^{-12}m^{-4}\) without GRH. The bounds hold uniformly for any two strictly depth-increasing paths of arbitrary length. On a [separated chain](../16-path-independence/walks.md) with \(k'\ge k^2,\ P'\ge P^{16}\) even arbitrary returns have packet error \(O_F(P_{\min}^{-1/5})\), where \(P_{\min}\) is the smallest prime visited.

**What still depends on the route.** At finite records even the [first packet](../16-path-independence/defects.md#literal-failure-even-on-the-first-packet) can distinguish two routes. Repeated reduction of divisor exponents can send the same final layer to different source layers. [A phase test](../16-path-independence/phases.md) detects this on the full marked space. For a strictly depth-increasing triple with layer counts \(l,L,H\) at 2 or 3 and \(l\nmid L\), the squared positive operator discrepancy between the two-leg and direct maps is at least \(2(1-L/H)-o(1)\). On the separated chains [products are uniformly bounded](../16-path-independence/stability.md), and requiring both side lengths to divide their successors gives operator agreement up to \(O_W(P_{\rm start}^{-2})\). Other increasing chains admit unbounded products.

**Integral cost.** [Prefix indices](../16-path-independence/integrality.md) can be large even on an exact return. Rounding each arrow separately to a unit can destroy that return. [Choosing one unit at each record](../16-path-independence/integrality.md#units-chosen-once-per-record) preserves all return factors and removes the finite-place cost on raw marked modules, including for differences of routes. The external packet normalization still has its own cost. Both choices leave the layer obstruction in place.

### 5c. Can the records incorporate every prime?

**Conjecture.** Allow the arithmetic parameters of the record to vary while keeping the Bed 11 angular rule, scalar normalization and character fixed. Construct a directed family of actual marked lifts with increasing prime support. Every fixed compact packet family should eventually see the full arithmetic pairing, and every fixed integer dilation should eventually act with vanishing error when its supports fit. Prove convergence under specified growth conditions and distinguish a sequence with these properties from uniformity over all admissible records. The [fixed family misses 13](../14-dilation-metric/theorem.md#5-geometry-cost-and-support) at every depth.

**First extension.** Enlarge the support to include 13 while retaining the old primes. Preserve all limiting overlaps on the old windows. On a window containing \(f\) and \(U_{13}f\), require action error \(O_F(k^{-1/2})\) in the full positive norm and measure the new mixed entry. Compare dilations across records only once the index is supported at both ends. The old \(S_{13}\) is identically zero.

**Independent predictions.** Take \(f(y)=\sqrt{301}\,y^{-1}\mathbf1_{[1,301/300)}(y)\), an ordinary unit packet, and \(U_r f(y)=r^{-1/2}f(y/r)\). For \(r,s\) among \(1,13,17,169,221,289\), an integer \(n\) can join the two supports only when \(nr=s\). Indeed both \(s\) and any overlapping \(nr\) are less than 300, and their difference has magnitude less than one. Thus auxiliary primes cannot affect the following limiting **changes** to the old mixed entries. For \(G(f,U_n f)\) the new terms are
\[
 \begin{array}{c|ccccc}
 n & 13 & 17 & 169 & 221 & 289\\ \hline
 \Delta G & i\log(13)/\sqrt{13} & -i\log(17)/\sqrt{17} &
 \log(13)/13 & 0 & \log(17)/17 .
 \end{array}
\]
The real-place and conductor contributions cancel in the change. The dilation at 221 must compose in both orders despite its zero direct logarithmic response. On the four scales \(1,13,17,221\), the two increments act on separate factors of the square of scales. Their sum has operator norm \(\log(13)/\sqrt{13}+\log(17)/\sqrt{17}\) in ordinary coordinates. The [reference calculation](checks/prime_support.py) extracts the coefficients from the all-integer incidence solve, removing a prime by setting multiples of it to zero. It checks every matrix entry in both orders and [encloses the four nonzero magnitudes](checks/prime_support.out) using rational bounds.

**Transport test.** Compare adding 13 then 17, adding 17 then 13, and going directly to the same enlarged record. Account for all additional primes forced by the parameter choices. Measure both the path score of 5b and the state score of 5a against the independently encoded target, with no intermediate packet projection. Compare the signed forms to the old limits on supported windows and to the corrected limits on enlarged ones. Track finite-place costs.

For the [synthetic control](checks/support_paths.py) the squarefree moduli are \(5,65,85,1105\). On each leg of the nested support extension use the Bed 15 parent rule with mass ratio
\[
 (P/P')^{1/4}\sqrt{M\mu/(M'\mu')},\qquad \mu=\varphi(B)/B .
\]
Here \(M\) counts divisors. Dropping the density factor still gives telescoping products but multiplies the output of **every** route by \(\sqrt{192/221}\). The [saved checks](checks/support_paths.out) enumerate all marked target rows for the three scale packets on \([1,6)\), combining equal sign contributions. They give terminal norms and upper bounds in the positive norm using \(1+|D|\le(1+\log P)I\) at the endpoint. These small levels test the scoring procedure only.

**Result for marked refinements.** [The parameter construction](../17-prime-completeness/records.md#an-explicit-diamond) realizes both routes through 13 and 17 with the same final record, including the auxiliary primes on both branches. [Bed 17 (5)–(7)](../17-prime-completeness/packets.md#quantitative-estimates) recovers the predicted entries above. At the first extended base the 13 action error is \(O_F(k^{-1/2})\). [Both path and state errors](../17-prime-completeness/limits.md#the-diamond-old-indices-and-old-windows) on the six test packets are below \(10^{-12}k_{\rm start}^{-4}\) for every realization of this diamond, without GRH. On every fixed window the full signed pairing is recovered with error \(O_F((1+\log k)/k)\) once all required primes are present. Every fixed fitting integer dilation then has positive-norm error \(O_{F,n}(\sqrt{(1+\log k)/k})\) when supported. General strict reference positivity uses Dirichlet GRH.

**Long paths.** [The cofinal sequence](../17-prime-completeness/limits.md#sequences-long-paths-and-order-of-limits) reaches every prime. From a start of depth \(k\), comparison of paths with any fixed total supported index through the next \(\lfloor\sqrt{k}\rfloor\) stages costs \(O_{F,n}(k^{-1/4})\). The signed form converges on all increasing pure transport paths on complete windows as the starting depth grows. For the full positive norm the [endpoint cost](../17-prime-completeness/paths.md) is essential. [A counterexample](../17-prime-completeness/long-paths.md) has summable successive errors and unbounded errors on some long stretches, even with at most two new primes per step.

### 5d. Can integer actions give a continuous squeeze?

**Test.** Form \(3/2\) by passing through a common finer window. Compare with acting by 3 then the adjoint of 2 and in the opposite order, allowing room for all intermediate supports. For ratios approaching 1 require that repeated motion and its adjoint approximate translation through every fixed bounded interval of log times. Measure the error in the whole positive norm before any packet projection, including on returns and across changes of record.

**Result.** [Bed 18 (1)–(5)](../18-rational-clock/ratios.md) constructs \(E_b^*E_a\) with the original terminal adjoint. The range of the partial exponent sums at each prime counts the lost divisor layers exactly before real clipping. The signed isometry and mixed errors are \(O_{F,\pi,W}(b_R/k)\) on fixed supported fitting words, where \(b_R=1+\sum_{p\mid B}2\log p/(\sqrt p-1)\). [A step using powers of 2 and 3](../18-rational-clock/time.md) tends to zero while bounded-time packet errors vanish. On smooth inputs the lifted central difference converges to \(i\partial_y\) in log position. No zero-line premise enters these action estimates.

**Across records.** On separated paths with \(b_{\rm end}=o(\log k_{\rm start})\), moving the real-time action or the full Cayley action across transfers costs a [vanishing positive error](../18-rational-clock/time.md#motion-before-or-after-a-change-of-record) on fixed fitting packets. At finite size a [synthetic test](../18-rational-clock/checks/changes.out) distinguishes the two routes. These estimates leave the unrestricted paths and arbitrary marked inputs of 5b–5c outside their scope.

## 6. Does the lift generate the observed dynamics?

**Conjecture.** On the limiting cyclic span, squeezing has the Cayley transform and generator of Bed 09. Test the action independently of the metric whenever the geometric construction provides one. The compact test is \(v=(\partial_y+1/2)g\), \(Cv=v-g\). Measure \(\|\widetilde C V_Rv-V_R(v-g)\|/\|V_Rv\|\), plus the norm leaking outside the packet sector. Merely assembling the reference action from overlaps tests the predicted compression, without verifying that the geometric operator acts that way.

**Error budget.** For the same finite trial family, a relative metric error \(10^{-5}\) on the joint span of v and Cv translates to less than \(0.00456\) additional energy error in \([-15,15]\) under the separation and singular-value hypotheses in [the bound](bounds.md#3-from-gram-error-to-energy-error). The reference mesh error and any independently measured action error are separate. On increasing meshes require resolvent convergence, correct spectral projection ranks on bounded windows away from endpoints, and convergence of the packet masses divided by the unit-zero weight. One direction is expected per distinct ordinate. Extra modes coupling to the packets count as failures.

Compute matrices before comparing with external ordinates. [Bed 09's saved run](../09-dilation/checks/verify.out) is a baseline for the scalar model only. Fixed-size frequency agreement alone cannot establish the limit.

**Result for the marked cyclic space.** Use the rational step \(V\) of 5d with log time \(t\) and \(\alpha=e^{-t/2}\). [Bed 18 (11)–(12)](../18-rational-clock/time.md#a-geometric-cayley-map) proves that the finite map \((\alpha I-V)(I-\alpha V)^{-1}\) takes the encoded \(v\) to the encoded \(v-g\) with vanishing error in the full positive norm. All raw finite eigenvalues equal \(\alpha\) because \(V\) is nilpotent. For the spectral test form \(X=(Z-\alpha VZ)/t\), \(Y=(\alpha Z-VZ)/t\) from a moved launch \(Z\). This is an exact input and output pair. [Bed 18 (13)–(19)](../18-rational-clock/spectrum.md) uses the measured input and mixed Grams to construct finite Hermitian matrices. Assuming Dirichlet GRH for this sector, their zero-extended resolvents converge in Hilbert–Schmidt norm. The projection ranks and packet masses have the requested limits.

**Numerical scope.** The [small arrays](../18-rational-clock/checks/finite.out) test incidences, full derivative scores and measured three-time Grams. The [451-state comparison](../18-rational-clock/checks/spectrum.out) uses the arithmetic integral and the discrete launch differences. The six raw energy errors are below \(0.0002\) in that model. Neither experiment executes an admissible automorphic chain.

**Which hypotheses matter?** [Compactness](../20-prime-rigidity/REPORT.md)
alone with a free scalar fails to select the prime weights.
[Integer normalized masses](../21-integer-masses/REPORT.md)
classify degree-one responses. Keeping instead the exact
conductor in the tied mod-5 problem, [Bed 24](../24-fixed-conductor/REPORT.md)
obtains all weights from positivity. The [principal-sector test](../25-common-response/REPORT.md)
allows independent complex changes on every power within the
unit disk.

**Selecting the divisor line.** [Bed 28 (21)–(22)](../28-coherent-pole/launch.md)
maximizes a mixed reading of two disjoint short zeta waves
using the coherent Bed 22 variation. It selects a common launch
with error \(O(P^{-1/5})\) up to phase, sufficient for the
growing spectral schedule above. A [separate sign criterion](../28-coherent-pole/REPORT.md)
shows exactly where scalar calibration or a boundary condition
enters. Without either, [a hidden twist](../28-coherent-pole/twist.md)
can fool any specified finite list of discrete-sector tests.

## 7. Can a finite-energy grid code realize it?

**Stronger conjecture.** There are normalized approximants with joint real and finite-place displacement constraints and a physical evolution implementing the algebraic squeeze on encoded packets. At doubling the real cross-commutator in test 1 is \(-1\). A digit pair with \(XZ=-ZX\) contributes another \(-1\), making the joint operations commute. Demonstrating phase cancellation is easy. Producing the correct nonzero overlaps from the same constrained states is the challenge.

For a fixed finite packet family F and time horizon T, compare normalized encoded matrix elements with
\[
 \frac{\mathcal E_\chi(f,U_tg)}
 {\sqrt{\mathcal E_\chi(f,f)\mathcal E_\chi(g,g)}} .
\]
Report the largest complex error over \(f,g\in F,\ |t|\le T\), the largest joint stabilizer residual, leakage, mean excitation and digit dimension. Begin with \(T=\log3\) and the three packets, then increase T. If only a time mesh is tested, give its spacing and a continuity bound before claiming uniform control. A physical realization needs the errors to vanish for each fixed F and T with explicit resource growth. An abstract positive metric alone need not admit such a realization.

**Result for a joint rational grid.** [Bed 26 (9)](../26-grid-code/realization.md#time-error-and-leakage)
bounds state error and leakage on the full finite code, uniformly
in time. [Preparing the measured launch coordinates](../26-grid-code/clock.md)
gives the desired fixed-family limit. The digit generator is
independent of the clock. State preparation uses its measured
matrix. [Small registers](../26-grid-code/checks/physical.out)
have large leakage. [The leading cost](../26-grid-code/optimum.md)
at fixed clock is exponential in \(2\pi T/\epsilon\) for the
stronger state-norm requirement with joint stabilizers. This
does not determine the price of selected scalar overlaps or
of fault-tolerant error correction.

**Fixed observation horizon.** [Bed 27](../27-local-grid/REPORT.md)
uses a single measured lag row and a bounded log-length waveform.
For a fixed family and horizon, normalized overlaps, norm error
to the encoded translates, leakage and joint displacement residuals
on the packets can all be \(O(\epsilon)\) with polynomial physical
resources. The [split construction](../27-local-grid/bands.md)
bounds mean oscillator excitation on these packets by
\(O(\epsilon^{-2}\log^4(1/\epsilon))\). The [reduced code](../27-local-grid/reduced.md)
retains this bound using \(O(\epsilon^{-3}\log^2(1/\epsilon))\)
digit levels, allowing changes to the other cell correlations.
The log support constant and the size of the upstream record can
be enormous.

## Reproduce the reference tests

From the repository root with Python 3.10+, NumPy and SciPy, run

~~~sh
python3 -B beds/10-lift-tests/checks/grid_bound.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/10-lift-tests/checks/targets.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/10-lift-tests/checks/dilation.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/10-lift-tests/checks/transport.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/10-lift-tests/checks/paths.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/10-lift-tests/checks/prime_support.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/10-lift-tests/checks/support_paths.py
~~~

The [dilation checks](checks/dilation.out) verify the reference isometry on complete source cells and both orders of the product at resolutions 6 and 12. They use cell endpoints and the arithmetic reference alone. The tests on actual vectors must also control the components outside the encoded cells.

[Saved results](checks/targets.out) include the rational grid bound and floating-point comparisons at 5, 10, 20 and 40 cells. To score a candidate, append its NumPy matrix path and conductor to the second command. Use a complex Hermitian matrix of the three unnormalized packets in scale order 1, 2, 3 or the \(5N\) normalized cells on \([1,6)\) in increasing order. The supported conductors are 1, 5 and 7. For 5 use \(\chi(2)=i\).
