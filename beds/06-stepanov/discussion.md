# From Hecke walks to Stepanov, graph covers and GKP states

*Edited record of the exploratory discussion of 26–30 November 2026 (UTC).* [Short report and replay guide](REPORT.md) · [Interactive explainer](explainer/size-and-divisibility.html) · [Open questions](#questions)

“The author” and “the assistant” refer to the participants in the November conversation. The three longer derivations they commissioned are [Bed 03](../03-hecke-walk/REPORT.md), [Bed 04](../04-right-space/REPORT.md) and [Bed 05](../05-two-cutoff/REPORT.md). Dates use UTC.

The discussion assumes familiarity with linear algebra, probability and quantum information. Section 1 introduces the number theory notation. The [Dirichlet GRH premise](#premise) applies only to the parts that use it.

---

## Contents

0. [How to read this record](#status)
1. [Vocabulary on one page](#vocabulary)
2. [The two original interests, and the premise](#premise)
3. [What a true GRH changes, and the Lindblad-type generator](#lindblad)
4. [The relation to Beds 03, 04 and 05](#earlier-beds)
5. [Cutoff maps (connecting maps)](#connecting-maps)
6. [Stepanov’s method on the Paley graph at 17](#paley)
7. [An operator built from Stepanov's ingredients](#transfer)
8. [The inner product as an overlap count](#overlaps)
9. [Neighbourhoods of radius m on Ramanujan graphs](#spheres)
10. [Powering, amplification and reduction](#polynomial-powers)
11. [The symplectic picture of a regular graph](#symplectic)
12. [Dictionary between the symplectic picture and Stepanov's method](#dictionary)
13. [What all this does to GKP states](#gkp)
14. [Back to quadratic fields and adeles](#adeles)
15. [Chronology of corrections](#corrections)
16. [Open questions](#questions)
17. [Results, interpretations and provenance](#ledger)

---

<a id="status"></a>

## 0. How to read this record

These labels distinguish kinds of evidence. A reported result describes the November exchange. Edits made during recovery are identified where they change the argument.

| Label | Meaning |
|---|---|
| **Premise** | Assumed for the whole discussion. The one premise is the Dirichlet GRH premise (section 2). |
| **Standard** | Background used in the dialogue. Attributions recalled from memory have not been independently checked against the literature. |
| **Derived** | Worked out in the discussion or in a delegated derivation, with the argument available (in a bed note, or sketched here). |
| **Tested** | A finite numerical or exact computation on specific examples. These are examples, not proofs. Floating-point results are marked as such. |
| **Observation** | A pattern seen in the examples, not shown in general. |
| **Reading** | An interpretation or dictionary entry proposed by the assistant or the author. It is a way of looking, not a result. |
| **Conjecture / open** | Stated as a question or hoped-for statement. |
| **Caveat** | A limitation, correction or known weak point. |

**Scope**

- It does not contain a proof of GRH, nor of any statement about zeros that was not already a consequence of the premise.
- It does not claim a Hilbert–Pólya operator was found. The discussion's firm negative and partial results on that question are listed in [section 17](#ledger).
- Several literature statements (Dinur, Deligne, Dwork, Hanson–Petridis, Marcus–Spielman–Srivastava, Bombieri, Weil, Connes) were recalled by the assistant from memory. They are marked wherever they enter. No web research was done for this record.
- The [replay guide](REPORT.md) links the reconstructed programs and their captured results. The wording “recomputed” records independent checks made while editing the dialogue. The subsequent replay also covers the other experiments in sections 6–14. The exploratory readings and the numerical tests have different scopes.

---

<a id="vocabulary"></a>

## 1. Vocabulary on one page

**Modular arithmetic.** Arithmetic modulo a prime p gives the field 𝔽ₚ. A field with pⁿ elements is denoted by 𝔽_{pⁿ}.

**Square, character.** For odd p, half the nonzero residues are squares. The Legendre character χ(a) is +1 on those squares, −1 on the other nonzero residues and 0 at zero. It satisfies χ(ab) = χ(a)χ(b). A Dirichlet character modulo q is a homomorphism from the invertible residue classes to complex numbers of modulus one, extended by zero on the other classes.

**Euler's criterion.** For a ≢ 0 mod p, a^((p−1)/2) ≡ χ(a). So a high power "collapses" to a sign. This one fact is the heart of Stepanov's method.

**von Mangoldt function.** Λ(n) = log ℓ if n is a power ℓᵏ (k ≥ 1) of a prime ℓ, and 0 otherwise. A sum Σ Λ(n) f(n) is "a sum over prime powers, weighted by log of the prime".

**L-functions and zeros.** In Re s > 1, the Dirichlet series L(s, χ) = Σ χ(n)n^(−s) has logarithmic derivative −L′/L(s, χ) = Σ Λ(n)χ(n)n^(−s), with the indicated minus sign. The trivial character of modulus 1 gives ζ(s). The nontrivial zeros of the continuation lie in 0 < Re s < 1. The Dirichlet GRH premise puts them on the line ρ = ½ + iγ.

**Explicit formula** (Standard). Prime sums are exactly expressible through zeros. A smoothed prime sum equals a pole term, minus a sum over zeros of (smoothing transform at ρ), plus local terms. This is the bridge between "counting primes" and "oscillation at frequencies γ".

**Graph words.** A graph is *(q+1)-regular* if every vertex has q+1 neighbours. A is its adjacency matrix (symmetric, entries 0/1). Its largest eigenvalue is q+1 (the "trivial" one). A *non-backtracking* walk never immediately reverses an edge. A graph is **Ramanujan** if every other eigenvalue λ satisfies |λ| ≤ 2√q. (For bipartite graphs the eigenvalue −(q+1) is also regarded as trivial.) The threshold 2√q is the edge of the spectrum of the infinite (q+1)-regular tree, so Ramanujan means "no eigenvalue lies in the gap beyond the tree's band".

**Ihara zeta function** (Standard). For a (q+1)-regular graph with V vertices and E edges,
`1/ζ(u) = (1 − u²)^(E−V) · det(1 − uA + qu²)`.
The discussion often calls the roots z of z² − λz + q = 0 the “zeros”. More precisely, they are reciprocal roots of the determinant in 1/ζ, with λ running over the adjacency eigenvalues. On the nontrivial modes the Ramanujan condition is equivalent to |z| = √q. Their power sums count closed non-backtracking walks after the correction in section 11.5.

**Theta function, adeles, Weil representation.** An adele of ℚ consists of a real number and one ℓ-adic number for every prime ℓ, integral at all but finitely many primes. The coordinates can vary independently subject to this restriction. Recording the same rational number in every coordinate embeds ℚ diagonally as a discrete self-dual lattice for the standard character pairing. The Heisenberg group and the Weil representation describe displacements and symplectic transformations in this setting. The theta functional invariant under rational displacements is a distribution, unique up to scale in this model.

**GKP code, syndrome torus.** A GKP state is an idealised lattice state represented by a comb of delta functions on a lattice in phase space, stabilised by displacements by the lattice vectors. Displacing it by z yields *syndrome* z, defined modulo the lattice, so syndromes live on the compact *syndrome torus* (phase space)/(lattice).

---

<a id="premise"></a>

## 2. The two original interests, and the premise

*26 Nov.*

### 2.1 The interests

The author returned to two ideas from the earlier research notebook (archived under [`deprecated-2026-11-12/`](../../deprecated-2026-11-12/README.md), particularly [adelic-gkp](../../deprecated-2026-11-12/notes/adelic-gkp/adelic-gkp.md), [graph-ihara](../../deprecated-2026-11-12/notes/adelic-gkp/graph-ihara.md), [graph-super](../../deprecated-2026-11-12/notes/adelic-gkp/graph-super.md) and [weil-lps-channels](../../deprecated-2026-11-12/notes/weil-lps-channels.md)) that motivate this discussion.

1. **The Lindblad interpretation.** The slogan `tr(e^{tL}) = von Mangoldt` expressed the hope that the trace of the evolution of a quantum Markov generator L over the modes would reproduce the prime measure Σ Λ(n) n^(−1/2) δ(t − 2 log n), with the generator of the dilation flow written as T = −½ + iH and H Hermitian with the zeros as spectrum. In the notebook this was a hope, supported by negative results on what cannot work (for instance, commuting prime-by-prime jumps are blind to zeros at fixed cutoff).
2. **GKP codes on adeles.** The rationals inside the adeles form a self-dual lattice, so the "adelic GKP qunaught" is the unique state invariant under rational shifts and phases. The Weil representation supplies its Clifford group. Theta functions are overlaps of this state with displaced vacua. Rational squeezes fix the code, by the product formula (a non-zero rational has total absolute value 1 over all places).

### 2.2 The premise

**Premise (Dirichlet GRH).** The author asked to take Alpöge’s argument for ζ and Dirichlet L-functions as accepted and revisit the notebook on that basis. The discussion used the Lean formalisation identified in [Bed 04](../04-right-space/right-space.md). Here “the proof” refers to the argument as understood in November.

**Scope.** The November readers inspected declarations, comments and guide material without building the Lean project or checking the proof body. The discussion distinguished machine checking from human review. This record makes no independent assessment of either. The premise does not extend to general Hecke characters or the modular forms in Bed 03.

### 2.3 The shape of the proof, as understood on 26 Nov

This was assembled by five sub-readers of the formalisation plus the assistant's reading of the proof's author's four-page note, and is **a map from headers, theorem statements and comments, not a verification**.

- **Endgame.** Fix a modulus q₀ and a prime d, and let χ_K be the quadratic character of ℚ(√−d). The quantity
  `R(x) = Σ_{n ≤ x, n ≡ 1 mod q₀} Λ(n)(1 − χ_K(n))(1/n − 1/x) − (expected value)`
  has to satisfy a one-sided bound R(x) ≤ x^(−1/2+ε). A Landau-type lemma (a positive-coefficient Dirichlet series has its first singularity on the real axis) then excludes zeros to the right of ½.
- **Middle.** The argument uses the fact that a non-zero algebraic number cannot be small at every place (product formula). The number is a Gram determinant of "theta lifts" of automorphic forms on definite unitary groups, chained m ≈ √x times. Upper and lower bounds on this determinant are compared and a large "main amount" cancels.
- **Ancestry.** The author of the proof calls it a descendant of Stepanov's method for curves (build a function with high-order vanishing, where "multiplicity" over the integers is a derivative at a complex-multiplication point) and of the Gelfond–Schnirelman "size against divisibility" idea.
- **Where primes enter.** The divisibility of jets at complex-multiplication points leads to the weight Λ(n)(1 − χ_K(n)). For unramified primes, split prime powers give zero. Inert prime powers give weight 2 at odd exponents and zero at even exponents, before multiplying by Λ. Ramified primes have χ_K(ℓ) = 0 and need separate accounting.

---

<a id="lindblad"></a>

## 3. What a true GRH changes, and the Lindblad-type generator

*26 Nov.*

### 3.1 Consequences for the notebook's statements

**Consequences discussed under the premise.** For an established equivalence with RH in a covered sector one can now take the corresponding conclusion as given. The examples raised were a single decay rate for the compressed scattering semigroup, Weil positivity and a spectral representation of the squeeze correlation. The quadratic example ℚ(√2) uses the factorisation ζ_K = ζ · L(χ₈). The equivalences in the old notebook still need their own checks.

### 3.2 Is the proof a GKP construction?

The author asked whether the argument used GKP states. The answer changed twice during the exchange.

- **Observation (checked in the formalisation's definitions by the assistant).** The proof does build an *adelic Heisenberg group* over the field E = ℚ(√−d, ζ) with the Weyl relation ρ(x)ρ(y) = β(x,y)ρ(x+y), a "vacuum" (Gaussian at the infinite places, a lattice indicator at finite places), a theta functional invariant under rational displacements, and theta lifts built by integrating against displaced vacua. That is the same mathematical object as the notebook's adelic GKP state.
- **Caveat.** The theta construction was identified in the dialogue with the classical Weil representation. This is a higher-rank setting over a number field. The discussion found no use of logical states, syndromes or error correction in the argument.
- **Priority.** The author set aside the priority question. The point of the comparison was to understand which parts of the existing theta construction have a useful GKP interpretation.
- **What surprised the participants.** Several objects familiar from the notebook recur in the argument, including a theta state, a product vacuum and complex-multiplication lattices. The comparison of size and divisibility through a chain of about √x lifts was new to the discussion.

### 3.3 Five observations for E = ℚ(√−d, ζ)

Here ζ denotes a root of unity. The discussion combined standard factorisation formulas with a proposed quantum interpretation.

1. E is an abelian extension of ℚ, so its zeta function is a product of Dirichlet L-functions, and RH holds for it. Hecke characters of E, the ones whose values the proof uses, are not covered.
2. **Each prime is a mode permutation.** The Galois group G permutes the modes and fixes code and vacuum. An unramified prime ℓ acts through its Frobenius element. If that permutation has g cycles of length f, the local factor is (1 − ℓ^(−fs))^(−g), and closed orbits above ℓ are g rings of length f·log ℓ.
3. **A Frobenius-jump Lindbladian.** Use the Frobenius permutations for unramified prime powers n ≤ x, with nonnegative rates r_n = Λ(n)(1/n − 1/x). The jump acts by χ(n) in a character sector. Write E_χ for the negative generator eigenvalue. Its real part is the decay rate. To include every prime in the *arithmetic* expression below, put S_χ(x) = Σ r_n χ(n), extending characters by zero. A permutation walk that omits ramified primes must omit them in both sums, or add back the local corrections.
   ```
   E_χ (arithmetic expression) = S_1(x) − S_χ(x)   (1 denotes the zeta character)
   S_χ(x) = A_χ(x) + C_χ(x) + e_χ(x)
   C_χ(x) = Σ_ρ x^(ρ−1) / (ρ(1−ρ))
   ```
   **Editorial correction.** The early sketch kept only the χ oscillation. The difference contains C_1 − C_χ and two backgrounds. For a primitive nonprincipal χ, A_χ = −L′/L(1, χ), while A_1 = log x − γ − 1. The terms e include the remaining residues and any missing Euler factors. See [Bed 04, §B](../04-right-space/right-space.md) for the full formula.
   Under the premise, |C_χ(x)| ≤ B_χ/√x with B_χ = Σ_ρ 1/(¼ + (Im ρ)²), counting multiplicity. For the quadratic character modulo 7 the [Bed 03 calculation](../03-hecke-walk/checks/seed_walk.out) gives B_χ ≈ 0.255. The largest sampled √x·|S_χ(x) + L′/L(1, χ)| was 0.181 for 50 ≤ x ≤ 3·10⁶. The sampled quantity includes e_χ as well as C_χ.
4. **A supertrace interpretation (Reading).** Orthogonality of characters gives the following identity for the arithmetic E terms.
   ```
   Σ_{n ≤ x, n ≡ 1 (q₀)} Λ(n)(1 − χ_K(n))(1/n − 1/x) = (1/φ(q₀)) Σ_ψ [E_{ψχ_K}(x) − E_ψ(x)]
   ```
   Here ψ runs over characters modulo q₀. The conversation read the difference as a grading by the quadratic involution. Up to local factors and when the quadratic extension is nontrivial over F = ℚ(ζ_{q₀}), the corresponding ratio of zeta functions is ζ_F²/ζ_{F(√−d)}. The weights come from its negative logarithmic derivative. The grading is an interpretation added by the discussion.
5. **Supersingular primes.** At good unramified primes of the complex-multiplication curve the weight picks out odd powers of inert primes, which have supersingular reduction. Section 2.3 gives the local factors.

### 3.4 Is this "a Lindbladian"? The assistant's own assessment

The author remarked that the construction sounded like a Lindbladian. The answer depends on which feature of the generator one wants to explain.

- **It is a quantum Markov generator.** A nonnegative rate multiplies each unitary conjugation minus the identity. Its eigenvalues on the character sectors are finite prime sums.
- **It is effectively classical.** The jumps commute, so it is a continuous-time random walk on the Galois group in Lindblad clothing.
- **Where zeros enter.** They control the oscillations of the centred eigenvalues as x changes. The cutoff parameter x is independent of the time variable of the Markov process.
- **Interpretation.** The discussion treated this as a reformulation of the classical explicit formula. It made no priority claim.
- **It does not overturn the notebook's negative results** and the proof does not use it.
- **Possible extensions.** Add a dilation to each jump and vary the frequency along Re s = 1. Increase the rates from Λ(n)/n towards Λ(n)/√n to keep the oscillations visible. Bed 03 pursued the second idea.

---

<a id="earlier-beds"></a>

## 4. The relation to Beds 03, 04 and 05

*26–27 Nov.*

The delegated derivations are the quantitative core of the first two days. This section summarises what each found, how the discussion reacted, and which assumptions each rests on. The bed notes themselves are the authoritative statements.

### 4.1 Hecke walks and the Lubotzky–Phillips–Sarnak construction

The author suggested constructing a Lindbladian from Lubotzky–Phillips–Sarnak (LPS) Ramanujan graphs via quantum expanders. See the [brief](../03-hecke-walk/BRIEF.md), [derivation](../03-hecke-walk/derivation.md) and [report](../03-hecke-walk/REPORT.md), followed by the [part C brief](../03-hecke-walk/BRIEF-C.md), [Weil–LPS analysis](../03-hecke-walk/weil-lps.md) and [part C report](../03-hecke-walk/REPORT-C.md).

**Observation from the proof’s setting.** The comparison with LPS passes through definite unitary groups over E. Functions on finite class sets play the role of functions on a finite graph. Hecke operators at split places give adjacency operators on the building of GL_n. Their role in the argument as read was arithmetic.

**Derived in Bed 03, parts A and B**

- *Commutative baseline.* For the smoothed Λ(n)/√n walk, a zero of multiplicity m on the sampling line contributes a peak of height m·log x + O(1) above the decay background. The first profile zeros occur at offsets ±π/log x. Heavier damping makes the signal saturate. For ζ the pole can mask the raw peaks. After subtracting the principal-pole background, subpower growth at a fixed critical-line frequency for all cutoffs is equivalent to GRH for that character.
- *Cost.* In rank two a Ramanujan sector needs rates log ℓ with no 1/ℓ, so the total jump rate is about x/2 for a signal of size log x.
- *Corrections to the brief.* A length-t block in rank n samples its leading phase at σ + (n−t)/2. The full rank-n L-function is sampled at σ + (n−1)/2. A prime-square operator with negative entries on the covering tree becomes stochastic on the particular two-class quotient at discriminant 11.
- *Level-11 example.* The quaternion algebra ramified at 11 and ∞ has two ideal classes. A two-state positive-rate walk realises the smoothed logarithmic derivative of the weight-two level-11 modular form's L-function over good primes exactly (Derived). The statement that all its zeros show as peaks on one line needs RH for that L-function, which is **open and not covered by the premise**.
- **Numerical check.** At x = 10⁶ and the first zero, the residue formulas agree with direct sums within 2.9·10⁻⁵ (ζ) and 7.6·10⁻⁵ (modulus 7). Level-11 excess decay at the first zero 11.156 versus −0.125 and −0.189 at the two offsets. The assistant independently recomputed the headline numbers (e.g. peak 7.5637 at x = 10⁴ mod 7).

**The author’s challenge.** Putting one basis state at each vertex gives a classical walk in Lindblad form. The author had intended Harrow’s construction, in which the graph generators act as unitaries in an irreducible representation. That distinction prompted part C.

**Derived (Bed 03, part C).**

- *Compression theorem.* Start a classical walker at the identity of PSL₂(𝔽_N). At time t average unitary conjugation by its endpoint. This recovers the quantum channel even on inputs entangled with a reference. Its arithmetic spectrum is contained in the classical spectrum.
- *Commutation.* Channels for different primes commute even though their individual Kraus operators need not. At N = 13 the reported commutator norm was 1.985 for a pair of unitaries, while the channels commuted to 10⁻¹⁶.
- *Prime squares are not always physical.* The normalised prime-square operation fails complete positivity on both blocks at N = 19, ℓ = 5 (Choi witnesses −20/13 for the even block and −49/39 for the odd block, recomputed by the assistant as −1.538462 and −1.256410). Every admitted power ℓᵏ ≥ 4d²(d²−1) is completely positive in dimension d.
- *Which arithmetic.* The restricted primes (1 mod 4 and squares mod N) make the decay rate sample four twisted L-functions at once. The sectors are weight-two modular forms of level 2ᵃNᵇ. **Tested.** At N = 5, the elliptic curves 20.a, 40.a and 200.b2 account for every non-constant direction of both parities at all 19 admissible primes below 501 (finite numerical matches). At higher moduli the identification is by local type, and the general identification rests on cited literature that was not opened.
- *A possible alternative.* Non-unitary jumps such as amplitude damping fall outside this compression argument. The discussion found no preferred arithmetic choice.
- *Interpretation.* Noncommutativity of the individual jumps alone has not supplied a new coupling between primes. Their averages here lie in a commuting family.

### 4.2 The Stepanov / Hilbert–Pólya exchange (26 Nov, 16:09–16:17 UTC)

The author asked whether Stepanov's method, "most elementary manifestation", is related to the Hilbert–Pólya programme (an operator whose spectrum is the zeros).

1. **First answer (Reading).** The assistant called the methods “close to the opposite”. Stepanov bounds a count N by building an auxiliary function vanishing to order m at the counted points. The resulting N·m ≤ degree does not display a spectral operator for the zeros.
2. **The author’s objection.** Vanishing and linear algebra already suggest operators on spaces of functions with conditions imposed on them.
3. **Correction.** In the curve example Frobenius acts on functions by pullback. Take a vector in the kernel of multiplication of two factors, then multiply after applying Frobenius to one factor. The resulting function vanishes wherever Frobenius acts as the identity. A Riemann–Roch dimension count supplies the kernel vector. The discussion then asked how that index calculation might connect to a spectral trace.
4. **Interpolation determinants (Reading).** The chain of theta lifts Θ gives a Gram volume involving det(Θ*Θ). Singular values control its real size, while elementary divisors measure divisibility. The product formula ties them together. Both the space and the operator depend on the cutoff x.
5. **The author’s slogan.** “One just needs to find the right vector space.” The missing ingredient is an inner product constructed without using the answer. The conversation invoked Connes’s adelic construction from memory. Bed 04 distinguishes the weighted construction from the ordinary L² quotient, which vanishes.
6. **Renormalisation-group reading.** In time t = log x, a term x^(ρ−1) becomes exp((ρ−1)t). Changing the smoothing changes the amplitude and can suppress a term. Under the premise all these exponents have real part −½. The author and assistant compared them to corrections to scaling. The outstanding question is to construct a map whose linearisation has these exponents.

### 4.3 The fixed space of Bed 04

See the [BRIEF](../04-right-space/BRIEF.md), [right-space](../04-right-space/right-space.md) and [REPORT](../04-right-space/REPORT.md).

**Derived (under the premise).**

- *The prime weight is a Weil square.* The proof's weight 1/n − 1/x is exactly the convolution square of u⁻¹ on [1, x] under Weil's involution. (The assistant's brief had guessed a different factorisation, which the derivation showed is not a square.)
- *A fixed space.* For one character χ, set K_χ(t) = √x·C_χ(x) for x = exp(t), t ≥ 0, and extend by Hermitian symmetry. Here C_χ is the corrected single-sector sum in section 3.3. Under the premise, K_χ(t) = Σ_γ exp(iγt)/(¼ + γ²), with multiplicities. Vectors indexed by t with inner products K_χ(t − s) give a Hilbert space after quotienting null vectors and completing. Translations act unitarily. The signed difference in the determinant argument combines several such sectors.
- *The proof's slack is a squared norm.* For large cutoff the exact quantity in the main inequality equals ‖v‖² for a vector built from differences of cutoff states plus one background coordinate.
- **Caveat.** This construction uses Weil positivity under the premise. The open question is how to obtain the inner product from the theta lifts and their integral lattices before using the zeros.
- *Obstructions.* The literal rational-dilation quotient of ordinary adelic L² is zero. Polar normalisation loses volume information and can spoil integrality. The dialogue also observed that ordinary oscillator dilation correlations decay at large lag, unlike this nonzero pure-point correlation. This motivates investigating distributional states without selecting a unique comb.
- **Reported numerical experiment.** The conversation sampled prime-side kernels and finite Gram matrices. These particular sample grids are outside the recovered scripts. See [Bed 04’s independent checks](../04-right-space/checks/weil.out) for the available reconstruction and tail budgets.

  | Sector | K(0) | Largest reported abs K(t) away from zero | Smallest Gram eigenvalue (40 to 60 cutoffs) |
  |---|---|---|---|
  | ζ | 0.0462 | 0.0302 | +0.0042 |
  | character mod 7 | 0.2552 | 0.2295 | +0.0024 |

- *Curve calibration (Part A).* An operator-language account of Stepanov and Weil on curves, with a genus-2 example over the field with nine elements (Stepanov-type upper bound 19, genus-only Weil bound 22, actual count 9). Not rechecked line by line.
- *Open question.* Can the theta data produce positive Gram matrices [K(tⱼ − tᵢ)] for arbitrary lists of log cutoffs, each mixed entry equal to the explicitly corrected prime correlation at the difference of the log cutoffs?

### 4.4 The author's question about singular vacua, and the Dixmier remark (17:07–17:13 UTC)

The author asked whether the space is built from a "vacuum functional" of a singular GKP state through cutoffs. The assistant separated two layers.

- **Layer 1 uses displacements without a cutoff.** Applying the theta functional to displaced test vectors gives amplitudes on a compact syndrome torus. Integrating their squared magnitudes defines the norm in this picture, analogous to the Zak transform. The formalisation's theta functional is normalised by requiring that the mean of |θ(displaced vacuum)|² over the quotient equals 1 (checked by the assistant). This layer is what the proof uses.
- **Layer 2, squeezes.** Pairing a singular comb with its squeezed image requires a regularisation. The proposed analogy was with a trace asymptotic of the form Trace(Q_Λ U(h)) = 2h(1) log Λ + finite part + o(1). The dialogue asked whether the finite part yields the Weil functional up to pole terms.
- **Status.** The conversation recalled a function-field comparison from memory. It left both the precise statement over ℚ and the identification with a renormalised GKP matrix element open.
- **Dixmier trace.** The author said “I can smell a Dixmier trace”. The analogy concerns the coefficient 2h(1) of the logarithm. In the proposed comparison the arithmetic enters the finite part. The conversation exhibited no operator in a Dixmier ideal producing this cutoff family. In the Bed 04 expansion one can distinguish the zeta pole term log x, a constant and the oscillating K(log x)/√x.

### 4.5 The two-cutoff pairing of Bed 05

See the [BRIEF](../05-two-cutoff/BRIEF.md), [two-cutoff](../05-two-cutoff/two-cutoff.md) and [REPORT](../05-two-cutoff/REPORT.md).

Reading the divisibility count changed the earlier suggestion that the cutoff is the order of one derivative. The sum over pairs of places uses terms of the form
`primeSum(y, σ) = Σ_ν Λ(ν)(1 − χ_K(ν))·(y/ν − κ(−ν·σ))₊`,
so the effective cutoff compares two orders through their ratio. As [Bed 05](../05-two-cutoff/REPORT.md) clarifies, the weight has two values and the long derivative order enters separately. The question was whether general weights would expose a difference of quadratic forms in the Bed 04 kernels at the differences of log-weights.

**Derived (Bed 05).**

- *Confirmed and corrected.* The pairing is in the formula, with a parity sign ψ(−1), a prefactor 1/(2f) and a subtraction for pairs of equal weight. The twisted and untwisted sectors use the same vector.
- *Source reading.* The many-scale count sits in the "main amount" that appears in both the upper and lower bound and cancels. What survives is a cross term between one long derivative order and two target scales. No entry pairs the two target scales with each other.
- *Obstruction.* Each comparison in the signed count compares a character sector with its quadratic twist on the same vector. Adding the same Hermitian function vanishing at zero to every kernel preserves all those comparisons and all diagonals but can make a 2×2 Gram matrix indefinite. So no family of weight functions forces positivity of a single sector by these comparisons.
- *Interpretation.* The assistant viewed the signed difference as a supertrace. It cancels contributions shared by the two sectors. The final zero-exclusion argument also uses the freedom to choose a twist and a Landau-type lemma.
- *Converse under the premise.* Each count lies in an explicit interval. In the worked example [63.69, 141.38] contains 106.58.
- **Tested.** Twelve profiles modulo 5, 11 and 13 agree with direct prime sums within 8·10⁻¹³. For four weights mod 8, primes give 106.582743 and a truncated zero sum 106.583321 (omitted-mass budget 2.981). The assistant recomputed 106.582742516 from primes.
- **A test that failed (Part E).** The brief's prediction for the divisibility of Taylor coefficients of the sigma function of the Gaussian-integer lattice at primes ℓ ≡ 3 mod 4 (a/ℓ + a/ℓ³ + …) fails. At order 401, the valuation at 3 is 48, versus predictions 150.375 and 200.5. The assistant's own table suggests a scale a/(ℓ²−1) at inert primes and zero at the sampled split primes.

  | prime | observed at order 401 | a/(ℓ²−1) |
  |---|---|---|
  | 3 | 48 | 50.1 |
  | 7 | 8 | 8.4 |
  | 11 | 3 | 3.3 |
  | 19 | 1 | 1.1 |

  (**Observation**, not a derivation.) The delegate also found the proof's theta function is not σ but a translate normalised to 1 at the origin, so the numerical grounding on one curve remains incomplete.
- *Open question.* Can the integral theta construction test a single character sector at several scales with independently chosen complex amplitudes, before the common term cancels?

---

<a id="connecting-maps"></a>

## 5. Cutoff maps (connecting maps)

*26 Nov, 17:07–17:15 UTC.*

The author’s response to the Dixmier analogy was “then we really need to get the connecting maps. Subtractions are too coarse.”

**Why subtraction is too coarse (Reading).** A subtraction keeps one number per cutoff and discards how the spaces at two cutoffs sit inside each other, which is exactly the data a Hilbert space needs.

**Where exact connecting maps exist (Reading, from the notebook and from memory).**

- *At primes.* The notebook's level-N code spaces are nested along divisibility (level N inside level N′ when N | N′). Squeezing by ℓ moves level N to level ℓN and the GKP state restricted to each level is a Bell pair (that notebook page is unreviewed).
- *On curves over finite fields.* Function spaces with pole order at most m are nested by inclusion and Frobenius shifts the filtration by a factor q.

**Real-place obstacle.** A nonzero function and its Fourier transform cannot both have compact support. That rules out a particular exact simultaneous cutoff. It leaves room for approximate concentration or a different filtration.

**A proposal beyond isometries.** Normalising to an isometry at the real place can destroy integrality at a prime. Bed 04’s example needed a factor 1/√2. Could the connecting map instead retain a controlled distortion at the real place compensated at the primes through the product formula?

**Two different cutoffs (Reading).** The *lag* t = log x parametrises translations on the fixed space in section 4.3. Those translates alone supply no nested spaces. The *resolution* may instead depend on the level N, ranks or set of primes. Here one can ask for connecting maps at increasing resolutions, with dilation acting compatibly on the limit. The suggestion was to calibrate on curves where the maps are exact. In the later graph analogy, powering changes lag and passing to a cover changes resolution.

---

<a id="paley"></a>

## 6. Stepanov’s method on the Paley graph at 17

*27 Nov, morning.*

### 6.1 The author's new idea

“I am still far from understanding the Stepanov method.” The author proposed looking for its conceptual content in elementary examples drawn from Ramanujan graphs and (super) Ihara zeta functions.

### 6.2 The example

**Setting (Standard definitions, recomputed).** Work mod p = 17. The non-zero squares are {1, 2, 4, 8, 9, 13, 15, 16}. Let S be the 17×17 table with S(x,y) = χ(x−y) (so +1 if x−y is a square, −1 if not, 0 on the diagonal). The *Paley graph* has an edge between x and y when x−y is a square (this relation is symmetric because −1 is a square mod 17).

**Question.** How large can a *clique* K be, i.e. a set of points any two of which differ by a square? For example {0, 1, 2}.

**Argument 1 uses eigenvalues.** Counting gives
`S·S = 17·I − J`   (J the all-ones table, recomputed),
so S has eigenvalue 0 on the all-ones vector and ±√17 ≈ ±4.12 elsewhere. For the indicator vector v of a clique of size m, vᵀSv = m(m−1). Removing the constant part of v and using the eigenvalue bound gives m ≤ √17, so **m ≤ 4**. In general this gives m ≤ √p.

**Argument 2 uses Stepanov’s method.** Take three unknown numbers c₀, c₁, c₂ and
`F(x) = c₀·x¹⁰ + c₁·(x−1)¹⁰ + c₂·(x−2)¹⁰ − 1   (mod 17).`
(The exponent is 10 = (p−1)/2 + 2 = 8 + 2.)

1. **Collapse.** If a is in a clique K containing 0, 1, 2, each a−b (b ∈ {0,1,2}) is a square or zero, so (a−b)¹⁰ = (a−b)⁸·(a−b)² = (a−b)². On K, F therefore agrees with G(x) − 1 where G(x) = c₀x² + c₁(x−1)² + c₂(x−2)². (For a nonzero square, Euler’s criterion gives (a−b)⁸ = 1. For a−b = 0 both sides vanish.)
2. **Kill the small polynomial.** Choose the c's so that G is the constant 1. This gives three linear equations in three unknowns, with solution (c₀, c₁, c₂) = (9, 16, 9) mod 17 (recomputed). Then F vanishes on every point of K.
3. **Multiplicity for free.** F′(x) = 10·Σ cᵢ(x−bᵢ)⁹, which on K collapses to 10·Σ cᵢ(a−bᵢ) = 5·G′(a) = 0, because the same three equations make G constant. So each zero of F on K is at least a double zero.
4. **Degree.** The same equations make the coefficients of x¹⁰ and x⁹ in F vanish, so F has degree 8, with leading coefficient 11 mod 17 (recomputed).
5. **Count.** A set of 3 points gives 3 × 2 = 6 zeros, which fits in degree 8, so there is no contradiction (and {0,1,2} is a genuine clique). Now suppose a clique of **four** points existed. Run the same recipe with four shifts and exponent 11. This gives a non-zero polynomial of degree at most 8 vanishing to order 3 at each of 4 points, i.e. 12 zeros in degree 8, impossible. So **m ≤ 3**.

In general, with m shifts (the elements of the clique), exponent (p−1)/2 + m − 1, one obtains multiplicity m−1 at each of the m points and degree at most (p−1)/2, hence
`m(m−1) ≤ (p−1)/2.`
**How we know F is nonzero.** The early exchange checked particular cliques. The [November explainer, section 3](explainer/size-and-divisibility.html#fig4) supplies the general step. For a prime p ≡ 1 mod 4, write n = (p−1)/2 and d = n + m − 1. By the size bound m ≤ √p, so d < p. Setting G = 1 gives the Vandermonde system Σ_b c_b(−b)ʲ = 0 for 0 ≤ j < m−1 and 1 for j = m−1. The shifts are distinct, so the system is invertible. Thus the leading coefficient left in F is binomial(d, m−1) at degree n, nonzero modulo p. For derivatives of orders 1 through m−2, the residual exponent at b = a is still positive, so collapse remains valid and each derivative is proportional on K to the corresponding derivative of G. The page includes the subtraction of 1 in its definition of G, so it sets G = 0.

The conversation attributed the method to Hanson and Petridis from memory. [The replay](checks/paley.out) enumerates the maximum cliques. [The page checks](explainer/check.cjs) test the construction on a maximum clique for each of thirteen primes.

| p | True largest clique (recomputed) | Eigenvalue bound ⌊√p⌋ | Stepanov bound |
|---|---|---|---|
| 17 | 3 | 4 | 3 |
| 37 | 4 | 6 | 4 |
| 61 | 5 | 7 | 6 |
| 101 | 5 | 10 | 7 |
| 113 | 7 | 10 | 8 |

So the Stepanov bound improves on the eigenvalue bound by roughly a factor √2 for large p, and is not sharp.

### 6.3 What the example was taken to show (Reading, from the discussion)

- **The set you count is where a huge power collapses.** For the clique it is (a−b)⁸ = 1. For curves it is x^q = x on the points with coordinates in the field of q elements.
- **One identity enforces many conditions.** Making the small polynomial constant once gives simultaneous vanishings on the entire clique.
- **Two maps out of the unknowns.** One sends them to the big polynomial F (injective, loses nothing). The other sends them to the small polynomial G, and in general has more unknowns than equations (in this smallest case the counts are equal, three and three). The two agree on K.
- **No inner product enters.** The linear algebra is in a space of polynomials. The resource is degree, not length.
- **Both arguments read the same table S.** Over the reals S has rank 16 and nonzero eigenvalues ±√17. Modulo 17 it is the table of (x−y)⁸ and has rank 9. This was the discussion’s simplest example of size and divisibility.
- **Where it stops.** The clique construction bounds the size of a set. The pairwise identity for S alone leaves a harder question about the three-fold sums
  `T(u,v,w) = Σₓ S(x,u)·S(x,v)·S(x,w),`
  for distinct u, v, w. The discussion proposed trying Stepanov here. **Tested.** The maximum |T| is 6 against 2√17 ≈ 8.25 and 10 against 2√29 ≈ 10.77. In curve language, counting one point at infinity and 1 + χ((x−u)(x−v)(x−w)) points above each x makes T the negative Frobenius trace of the corresponding elliptic curve. The proposed bound is the Hasse bound.
- **Signed walks.** Put the Paley signs on the edges of the complete graph on 13 vertices. For length 10 the [directed-edge count](checks/paley.out) gives 25,937,202,720 closed, cyclically non-backtracking walks. Weighting each walk by its edge-sign product gives −3,644,160. This is a finite illustration of cancellation. The comparison column p·q^(m/2) is a scale, not a bound.

---

<a id="transfer"></a>

## 7. An operator built from Stepanov's ingredients

*27 Nov, morning.*

### 7.1 The author's request

The author asked for an operator “motivated by Stepanov alone” whose eigenvalues correspond to the zeros. Could ideals and linear algebra on the function space supply it?

### 7.2 Taking the ideal idea literally

Take the polynomial ring modulo the ideal of polynomials vanishing on K. Multiplication by x has the points of K as eigenvalues. For K = {0, 1, 2} they are 0, 1, 2. To study how point counts change as the field grows from p to p², p³ and beyond, we want an operator whose powers encode that change.

### 7.3 A coefficient operator at 17

The assistant recalled the following idea from Dwork’s work. Start with substitution x ↦ xᵖ and the polynomial H = f^((p−1)/2). Substitution multiplies degrees by p. Use its one-sided inverse to define U in two steps.

1. Multiply by H.
2. Keep the terms of degree pk and replace each x^(pk) by xᵏ, preserving the coefficient.

For the odd-degree examples here f has degree 2g+1 and f(0) = 0. Take the span of x through xᵍ over 𝔽ₚ. The coefficient rule maps this space into itself, with entry (i,j) given by the coefficient of degree pi−j in H. Iterating m times amounts to multiplying by f^((pᵐ−1)/2) and keeping every pᵐ-th coefficient. The trace selects exponents (pᵐ−1)j, 1 ≤ j ≤ g. Over the nonzero field elements the sum of any such monomial is −1 modulo p and all other powers in the polynomial sum to zero. The point 0 contributes zero. Thus
```
trace(Uᵐ) ≡ −(Σ over the field with pᵐ elements of the sign χ(f))   (mod p).
```
This is the coefficient block associated with the Hasse–Witt matrix of y² = f(x), up to transpose conventions. The trace computation above does not need the identification.

**Tested.** For f = x(x−1)(x−3), U is the 1×1 matrix [c] with c = 11, the coefficient of x¹⁶ in f⁸.

| Field size | Sum of ±1 over the field | Sum mod 17 | −cᵐ mod 17 |
|---|---|---|---|
| 17 | 6 | 6 | 6 |
| 289 | −2 | 15 | 15 |
| 4913 | −90 | 12 | 12 |

The values of −11, −11² and −11³ modulo 17 are 6, 15 and 12. For all 120 cubics x(x−a)(x−b) the three-fold sum equals −c read as a number between −8 and 8.

For f = x(x−1)(x−3)(x−7)(x−12), the [replay](checks/transfer.out) gives rows (12, 8) and (3, 1), trace 13 and determinant 5 mod 17. The sums 4, 28, 4 reduce to 4, 11, 4 as predicted. Using the genus-two functional equation to complete the polynomial, all four numerical reciprocal-root moduli round to 4.1231.

### 7.4 What it sees and misses

- **Reduction modulo p.** In this quintic example the reconstructed polynomial reduces to z²(z² − 13z + 5) modulo 17. The matrix records the quadratic factor. The two remaining reciprocal roots reduce to zero.
- **The size question stays open.** U determines residues. To conclude that reciprocal roots have modulus √p one still needs an independent estimate.
- **A possible lift.** The discussion recalled Dwork’s p-adic theory of operators on larger spaces from memory. It did not work out this lift.
- The operator extracts divisibility information while the polynomial argument uses degree to bound size.
- **Graph comparison.** The integral step on a graph gives the reciprocal roots of the quadratic determinant factors before reduction. Recovering the closed-walk count also needs the correction in section 11.5.
- **What is missing.** Can we construct an inner product that makes the full operator √p times a rotation without knowing the answer? The assistant compared this to counting intersections on curves.

---

<a id="overlaps"></a>

## 8. The inner product as an overlap count

*27 Nov, morning.*

**Question from the author.** is there a natural inner product for the Paley graph via something counting intersections?

**Derived/Tested (p = 17, 29, 37).** Yes, and it is the ordinary dot product.

- Give each vertex u its **neighbourhood** N(u) = {x : x−u is a square} (8 points at p = 17).
- For two distinct vertices the dot product of their neighbourhood indicators counts shared neighbours. At p = 17 this gives 3 for joined vertices and 4 for unjoined ones.
- In ±1 form the overlap of two sign patterns is agreements minus disagreements and the table of all overlaps is S·S = pI − J.
- Consequently S/√p preserves lengths on the subspace of vectors whose entries sum to zero. The overlap identity gives the normalisation.

**Three-fold sums in this language.** T(u,v,w) is the overlap of the *product* of two sign patterns with a third. At u = 0, v = 1 the product vector has squared length p−2 and sum −1. Applying SᵀS = pI − J gives Σ_w T² = p(p−2) − 1. [This table](checks/inner.out) includes w = 0, 1. Omitting the two repeated-point terms gives p(p−2) − 3, the convention in [the moment experiment](checks/moments.py).

| p | Σ_w T² | p(p−2) − 1 | rms | √p | max abs T | 2√p |
|---|---|---|---|---|---|---|
| 17 | 254 | 254 | 3.87 | 4.12 | 6 | 8.25 |
| 29 | 782 | 782 | 5.19 | 5.39 | 10 | 10.77 |
| 37 | 1294 | 1294 | 5.91 | 6.08 | 10 | 12.17 |

The mean square follows from the overlaps. To control the maximum one needs more. With D the diagonal matrix of one sign pattern, the entries of S·D·S/p are T/p. The desired bound 2/√p on their absolute values concerns individual entries in this basis. An operator norm bound of 1 would be too weak.

**Curve analogy (from memory).** An overlap count of two finite relations is a trace of a 0/1 table times the transpose of the other. In the curve analogy a fixed-point count is an alternating trace with the middle cohomology entering negatively. The discussion asked whether Stepanov could supply the needed control one pair at a time.

**Correction.** The next exchange explains why the automatic positivity of a Gram matrix of neighbourhoods is insufficient for the graph bound.

---

<a id="spheres"></a>

## 9. Neighbourhoods of radius m on Ramanujan graphs

*27 Nov, morning.*

The author asked how to generalise neighbourhood overlaps to a Ramanujan graph, possibly carrying signs.

### 9.1 Definitions (needed for everything that follows)

Let G be a connected (q+1)-regular graph with symmetric adjacency matrix A, q > 1. Drop both trivial eigenspaces when the graph is bipartite.

- **Sphere** S_m(v, ·) counts non-backtracking walks of length m from v to each vertex. For m ≥ 1 the row sum is (q+1)q^(m−1). We have S₀ = I, S₁ = A, S₂ = A² − (q+1)I and S_{m+1} = A·S_m − q·S_{m−1} for m ≥ 2.
- **Ball** B_m = S_m + S_{m−2} + S_{m−4} + … (walks of length m, m−2, … ), with B₀ = I (introduced on 27 Nov afternoon, section 12).

### 9.2 Overlaps and growth

- **Overlap rule.** How much the m-step neighbourhoods of u and v overlap depends only on the number of non-backtracking walks from u to v of lengths 2, 4, …, 2m. The rule is the same for every (q+1)-regular graph because it holds in the covering tree. Tested for m up to 12 on two graphs.
- **Ramanujan = evenly spreading at every radius.** After removing the trivial modes, the operator norm of the remainder is at most (m+1)·q^(m/2) (Ramanujan) and grows faster than q^(m/2) by a fixed factor per step otherwise.

  | m | size | Petersen (largest non-trivial eigenvalue 2.00) remainder ÷ q^(m/2) | 20-gon prism (2.90) remainder ÷ q^(m/2) |
  |---|---|---|---|
  | 1 | 3 | 1.41 | 2.05 |
  | 4 | 24 | 1.50 | 4.50 |
  | 8 | 384 | 1.50 | 11.49 |
  | 12 | 6144 | 1.50 | 28.69 |

  [Replayed values](checks/spheres.out) for q = 2. The threshold is 2√2 ≈ 2.828 and the prism has a nontrivial eigenvalue 2cos(2π/20) + 1 ≈ 2.902.
- **The wave picture.** On Petersen, following the λ = 1 mode of S_m and dividing by q^(m/2) gives 1.0, 0.71, −1.0, −1.41, 0.0, 1.41, 1.0, … On the prism’s λ ≈ 2.902 mode it gives 1.0, 2.05, 2.71, 3.51, 4.49, 5.71, … The distinction is between oscillation inside the band, possible linear growth at the edge, and exponential growth outside.
- **Invariant form.** In the phase coordinates of section 11, a mode has step M = [[0, −1], [q, λ]] and form H = [[q, λ/2], [λ/2, 1]]. Direct multiplication gives MᵀHM = qH. The determinant q − λ²/4 is positive inside the band, zero at its edge and negative outside. At equality the normalised step has a Jordan block. A positive-definite rotation metric therefore needs the strict inequality.
- **Correction.** The discussion withdrew “positivity is free on a graph”. Dot products of ordinary neighbourhoods always form a positive semidefinite Gram matrix. The condition H ≥ 0 on all nontrivial modes is equivalent to Ramanujan. Section 12 relates the two-point recurrence to overlap counts and separates the parts that require a bound.
- **Super version.** With a sign on each edge, the signed m-step neighbourhood adds the product of signs along each walk. The overlap rule and the step matrix are unchanged. For the square/non-square signs on 13 points (q = 11), a point has 233,846,052 = 12·11⁷ walks of 8 steps, and the signed table's largest eigenvalue is 15,972, which is 1.09·q⁴, so signs cancel down to the square root at every radius checked (1 to 8).

---

<a id="polynomial-powers"></a>

## 10. Powering, amplification and reduction

*27 Nov, morning, with the powering table refined in the afternoon.*

### 10.1 The comparison with Dinur’s graph powering

The author remarked that the m-step neighbourhoods "sound a lot like graph powering à la Dinur". The assistant agreed it is the same move (make a new graph whose edges are m-step walks) and pointed out what differs and what Dinur adds, recalling her proof **from memory (not checked)**.

- **Shared idea.** In the comparison drawn from memory, each vertex holds an opinion about its neighbourhood, and constraints compare opinions on the overlap.
- **Difference.** For the arithmetic question the target is the specific square-root bound. A generic gap estimate leaves that unresolved.
- **Petersen example.** [The powered walk tables](checks/powering.out) compare the largest nontrivial absolute eigenvalue to the tree benchmark 2√(d−1) for the corresponding row sum d. The tables count walks with multiplicity and may have diagonal entries.

  | m | ordinary power, second eigenvalue | tree benchmark | never-turn-back power, second eigenvalue | tree benchmark |
  |---|---|---|---|---|
  | 4 | 16 | 17.9 | 6 | 9.6 |
  | 6 | 64 | 54.0 (fails) | 8 | 19.5 |
  | 12 | 4096 | 1458 (fails) | 96 | 156.8 |

  So Ramanujan can be read as "optimal, and still near-optimal after never-turn-back powering at every m", staying within a factor of order (m+1)/2 of optimal. The assistant read this as the fixed-point statement the author's RG remark pointed to.
- **Reduction after powering.** The discussion also recalled graph products in which each old vertex is replaced by a small graph. Pullback embeds the old functions as functions constant on these small graphs. The orthogonal complement carries the extra information. The author’s question in section 5 asks for an analogous way to compare resolutions.
- **Dictionary (a proposal, not checked).**

  | Dinur | Our setting |
  |---|---|
  | powering by m | walk length m, i.e. the lag log x |
  | reduction step with clouds | passing to a covering graph, e.g. by choosing signs on edges |
  | cloud-constant functions | functions pulled back from the smaller graph |
  | the rest | the new, signed sector |

  In this analogy powering changes lag. Covering changes resolution and adds a signed sector.
- **Caution.** This comparison alone gives no control over the new sector. The prism example in section 10.6 shows what can go wrong.

### 10.2 The author's strategy

> (1) identify the *correct* version of powering by m, informed by arithmetic; (2) find the reduction step. If this strategy has a hope, it must be exact on simple examples.

### 10.3 Amplification by taking powers

If |z|ᵐ ≤ C·q^(m/2) for arbitrarily large m with a fixed C, taking m-th roots gives |z| ≤ √q. Any larger modulus eventually beats every fixed constant. When only traces are bounded, one must also rule out cancellations. For the real graph mode outside the band, the two real reciprocal roots have the same sign and unequal moduli, so the larger term dominates.

### 10.4 An exact toy for amplify / reduce / preserve (**Tested**, p = 5, 7, every sector)

- *Numbers* are monic polynomials g(T) over 𝔽ₚ. The size of g is p^(deg g).
- *Vertices* are triples (g(0), g(1), g(3)) of non-zero values.
- *Powering by g* multiplies a vertex by g's triple.
- *Sectors* are characters of the triple. The product of three quadratic characters gives the example in section 6 at p = 17. A sector is new at this level when all three component characters are nontrivial.

| Statement | Result |
|---|---|
| The sum over all monics of degree n vanishes on nontrivial sectors for n ≥ 3 | By interpolation. Uniform counts replayed at degrees 3 and 4 |
| New sectors have reciprocal roots of moduli √p, √p or 1, √p according to parity | Numerical, to six decimal places |
| The degree-weighted prime-power sum equals −trace(stepⁿ), n = 1…6 | Replay over all 63 + 215 nontrivial characters, largest discrepancy below 10⁻¹² |
| Sectors inherited from smaller levels | The degree-two coefficient can have modulus less than p |

**Why the step has dimension two.** For n ≥ 3, each triple occurs p^(n−3) times among the monic polynomials of degree n. Fixing the higher coefficients leaves three coefficients determined uniquely by interpolation. Summing a nontrivial character over the triples gives zero. The generating polynomial is therefore L(u) = 1 + c₁u + c₂u² = det(I − uM), where M has trace −c₁ and determinant c₂. Taking uL′/L on the Euler product counts powers of irreducibles weighted by their degree. Taking it on the determinant gives −Σ_{n≥1} tr(Mⁿ)uⁿ. This explains the minus sign. [Degree and character checks at 5](checks/exact5.out) · [at 7](checks/exact.out)

At 17 the quadratic sector gives monic sums 6, 17, 0 for degrees 1, 2, 3. With M = [[0, −1], [17, −6]], the negative traces are 6, −2, −90, agreeing with the direct extension-field counts in section 7. The positive form [[17, −3], [−3, 1]] has determinant 8 and scales by 17 under M. [Matrix check](checks/paleylink.out)

This is the precise sense in which powering stays in a fixed sector. The polynomial identity gives the recurrence. Proving a bound on the reciprocal roots still requires size information. For general characters the coefficients may be complex, so the real rotation picture needs additional hypotheses.

### 10.5 The induction on level, and the exact limitation (**Derived/Tested**)

The proposed induction starts with a bound one level down and adds a third point w. The following table compares even moments of T(0,1,w) over w distinct from 0 and 1 with the first Catalan numbers.

| power 2k | sum ÷ p^(k+1) at p = 10007 | Catalan number |
|---|---|---|
| 2 | 1.000 | 1 |
| 4 | 2.013 | 2 |
| 6 | 5.090 | 5 |
| 8 | 14.41 | 14 |

- **Second order is exact linear algebra** (the overlap identity of section 8).
- **Higher moments (proposed strategy).** The 2k-th root of the k-th Catalan number tends to 2. A bound Σ_w |T(w)|^(2k) ≤ C_k·Q^(k+1) over a field of size Q would imply |T(w)| ≤ C_k^(1/(2k))·Q^(1/2+1/(2k)). Passing to extensions and controlling power sums could remove the constant for fixed k. The loss Q^(1/(2k)) reflects the family size. The [numerical examples](checks/moments.out) suggest the constants but do not prove a uniform estimate.
- **The obstacle.** Expanding the 2k-th moment introduces sums with 2k points. For k ≥ 2 the naive induction therefore calls on information from a higher level.
- From memory, the discussion compared this to Deligne’s use of symmetry in families and to the role of choosing signs in the Marcus–Spielman–Srivastava construction. The distinction here is between the existence of a suitable signing and a bound for one prescribed signing.
- **For the integers**, the exact collapse at n ≥ 3 has no counterpart. A cutoff replaces it.
- **Next target.** The fourth-moment bound over the new point, derived from the lower level alone (not worked).

### 10.6 The three candidate "m-th powers" (27 Nov afternoon, **Tested on Petersen and the prism for m up to 10**)

| Table | Entries | Bound under Ramanujan |
|---|---|---|
| Ordinary power Aᵐ | nonnegative | exceeds the tree benchmark at m = 6 on Petersen |
| Sphere S_m | nonnegative walk counts | at most (m+1)·q^(m/2) |
| **Trace table** T_m = B_m − q·B_{m−2} for m ≥ 2, T₁ = A | signs allowed | at most 2·q^(m/2) |

- The trace table has eigenvalue zᵐ + (q/z)ᵐ where z + q/z = λ. On phase space, stepᵐ plus qᵐ times its inverse is block diagonal with T_m twice. Its own step matrix with multiplier qᵐ has the same eigenvalues as stepᵐ, so the Ramanujan statement reproduces itself exactly at every scale. On Petersen the ratio to 2q^(m/2) never exceeds 1.0000 and reaches it at m = 4 and 8. On the prism it runs 1.03, 1.11, 1.24, … up to 4.93 at m = 10.
- **The price is sign.** T_m subtracts q−1 times the count at each shorter length of the same parity. It can have negative entries.
- **Proposed arithmetic interpretation.** For curves the comparison is with counting points over the field of size qᵐ. A factor s per step becomes sᵐ after m steps. Since the roots pair as z and q/z, an upper bound √q on both forces both moduli to equal √q.

**Reduction (Tested on Petersen).** Assign signs to the 15 edges and build a two-sheeted cover on 20 vertices. Adding and subtracting the two sheet values, with normalisation 1/√2, splits the 40 phase-space dimensions into the old 20 and a new 20. Both the step and the symplectic form split. The new block replaces A by the signed adjacency matrix and keeps the multiplier q. The traces of all powers add. Of the 64 classes up to switching, 62 give new eigenvalues strictly inside the band. The two remaining cases are disjoint copies and the bipartite double cover, each contributing an extra trivial eigenvalue.

**Counterexample from the November explainer.** For the prism with two rings of length 8, cross the two sheets on the corresponding edge of each ring. This doubles the circumference to 16. The ring has eigenvalues 2cos(2πj/16), and the rung adds ±1. The old modes have even j. At j = 1 a new mode has eigenvalue 1 + 2cos(π/8) ≈ 2.8478, above 2√2 ≈ 2.8284. The base prism satisfies the bound. Thus an exact old/new splitting does not guarantee that the prescribed cover retains it. [Figure 9](explainer/size-and-divisibility.html#fig9) · [Numerical test](explainer/check.cjs) · [Petersen census](checks/link.out)

---

<a id="symplectic"></a>

## 11. The symplectic picture of a regular graph

*27 Nov, midday.*

The author asked to stay with the graph case and examine its symplectic structure and the possible roles of fermions and bosons.

### 11.1 The step as a map of phase space (**Derived, recomputed on Petersen and the 20-gon prism**)

Give each vertex v a position xᵥ and a momentum pᵥ. With A the adjacency table and q+1 the degree, one step of the walker is
```
(x, p)  →  (−p,  q·x + A·p).
```
- Symmetry of A gives ω(Ma, Mb) = q·ω(a,b), where ω(a,b) = x_a·p_b − p_a·x_b. The normalised matrix M/√q is symplectic and has a Gaussian unitary implementation up to phase.
- Factor the integer matrix as scaling x by q, Fourier rotation (x,p) ↦ (−p,x), then the shear p ↦ p − A·x. For the physical circuit use the normalised first gate (x,p) ↦ (√q·x,p/√q). The shear then acts by controlled phases along the edges.
- Each mode's step has eigenvalues z with z² − λz + q = 0, λ an eigenvalue of A.

### 11.2 Ramanujan is stability

| | Petersen (eigenvalues 3, 1 (×5), −2 (×4)) | 20-gon prism |
|---|---|---|
| Trivial modes | λ = 3 | λ = 3 and −3 |
| Nontrivial modes | all conjugate to rotations | four have normalised spectral radius 1.256 (1.98 dB) |
| Invariant positive Gaussian metric on the nontrivial subspace | exists | does not exist |

- Strictly inside the band the normalised mode is conjugate to a rotation with cos θ = λ/(2√q). This is the phase of a reciprocal root. When u = q^(−s) the corresponding imaginary coordinate of s is ±θ/log q modulo 2π/log q. Petersen gives θ = 1.2094 for λ = 1 and θ = 2.3562 for λ = −2.
- Outside the band the normalised eigenvalues have reciprocal absolute values. For each trivial mode these are √q and 1/√q. At the band edge the two eigenvalues coincide and the matrix need not preserve a positive-definite metric.
- **Reading.** The suggested oscillator generator Σ θ·(number operator) encodes the rotation phases on the one-particle space. The full Fock space also contains sums of these phases.
- For an interior mode normalise the form H of section 9 by √det H. Multiplication by the inverse symplectic form then gives a complex structure commuting with the step. The invariant covariance is proportional to the inverse metric in these coordinates. [Petersen and prism results](checks/symp.out)
- **Prism correction.** The bipartite eigenvalue −3 contributes a second trivial pair. The corrected computation excludes both trivial modes before counting the four growing modes at λ ≈ ±2.902, each twice.

### 11.3 The lattice and the syndrome torus

The step has integer entries, so it maps the integer lattice into itself. Phase space modulo that lattice is the syndrome torus of the GKP state with that stabiliser lattice. Shear and Fourier preserve the lattice exactly. Only the scaling by q moves it.

- On the full torus a fixed point is (x, −x) with Laplacian·x integral. Constant x gives a circle. For Petersen the group of connected components is ℤ₂ × ℤ₁₀³, of order 2000, equal to the spanning-tree count.
- On the **zero-sum subtorus** the numbers fixed by the m-th power are 20,000, 20,480,000 and 336,140,000 for m = 1, 2, 3. These include points of smaller period dividing m. Each of the 2000 circles intersects the zero-sum subtorus in ten points because adding a constant c changes the sum by 10c modulo one. [Fixed-point calculation](checks/symp.out)

### 11.4 Bosons and fermions (standard identities, only the fixed-syndrome count was checked numerically)

| Trace over | Of | Gives |
|---|---|---|
| phase space | stepᵐ | closed never-turn-back walks of length m (with the correction below) |
| symmetric powers | induced maps of u·M | 1/det(I − uM), the determinant part of Ihara zeta |
| exterior powers with alternating signs | induced maps of Mᵐ | det(I − Mᵐ), a signed fixed-point index |

The exterior algebra describes the cohomology of the torus. When I − Mᵐ is nonsingular its absolute determinant counts fixed points. With the uniform mode present there is a fixed circle and the full determinant vanishes. The finite counts above use the restricted torus.

- **Reading.** The real symplectic transformation has a bosonic Gaussian implementation whether or not a mode grows. An orthogonal action on the same real modes requires an invariant positive-definite form. This holds for the interior blocks. The exterior-algebra trace identity itself needs no such assumption.
- At the same argument u·M the symmetric and alternating exterior generating functions multiply to 1 as formal series.
- **Proposed curve analogy.** On a curve the zeros sit in the numerator of the zeta function (fermionic statistics) while the space carrying them has a symplectic form (bosonic structure), and the pole sits in the denominator (the squeezer). In that language the Riemann hypothesis says the fermionic sector cannot be squeezed.

### 11.5 Correction made on 27 Nov afternoon

**Correction.** The trace of the directed-edge non-backtracking matrix to power m exceeds tr(Mᵐ) by (E−V)(1+(−1)ᵐ). At even m the difference is 10 on Petersen and 40 on the prism. The extra determinant factor is (1−u²)^(E−V), as in section 1. [Direct walk counts](checks/link.out)

---

<a id="dictionary"></a>

## 12. Dictionary between the symplectic picture and Stepanov's method

*27 Nov, afternoon.*

[The integer checks](checks/link.py) test the identities on Petersen and the 20-gon prism through m = 10. The interpretation of the identities as a route to positivity remains a proposal.

### 12.1 Neighbourhoods are orbits of the step

Start with momentum 1 at v and all other coordinates zero. After m steps the momentum is B_m(v) and the position is −B_{m−1}(v). The sphere is S_m = B_m − B_{m−2} for m ≥ 2.

### 12.2 The symplectic identity is the overlap rule

Applying ω(Ma, Mb) = q·ω(a,b) to a kick at v run m steps and a kick at w run m+1 steps gives
```
⟨B_m(v), B_m(w)⟩ − ⟨B_{m−1}(v), B_{m+1}(w)⟩  =  qᵐ·δ_{vw}.
```
- The identity counts a difference of two overlaps. It follows from the alternating form ω. The symmetric form H needs a separate sign check. Indeed, for one mode with step M, H = Ω(M − λI/2) where Ω = [[0, 1], [−1, 0]]. Multiplying out gives the form of section 9, with determinant q − λ²/4.
- **Composition.** The product B_m·B_k equals Σⱼ qʲ·B_{m+k−2j} with 0 ≤ j ≤ min(m,k).
- Both identities hold on every regular graph in this setup. Positive semidefiniteness of H on the nontrivial modes is the extra Ramanujan condition.

### 12.3 The two readings of the integer table

| Reading | What the step is | What it sees |
|---|---|---|
| real numbers | scaled rotation inside the band, Jordan block at its edge, stretching outside | growth rates |
| modulo q | (x, p) ↦ (−p, A·p) | characteristic polynomial tⁿ det(tI − A) for n vertices |

The recurrence gives B_m ≡ Aᵐ modulo q for the **parity ball**. For the sphere, S_m ≡ Aᵐ − A^(m−2) for m ≥ 2. The characteristic polynomial congruence works even for composite q. Over a residue field the extra factor tⁿ represents zero roots, with possible additional zeros from A. The dialogue compared A modulo q to the coefficient block in section 7.

### 12.4 What the dictionary does not supply (**Caveat**)

The 20-gon prism has the same symplectic identity, the same collapse modulo q and the same composition rules as Petersen. It still has growing nontrivial modes. At 17 the high power (x−y)⁸ collapses to a sign. Where could a comparably strong restriction come from on a graph? The assistant speculated that symplectic invariants and the Catalan numbers appearing in the moment experiment could be relevant. That suggestion gives no bound on the fourth moment.

---

<a id="gkp"></a>

## 13. What all this does to GKP states

*27 Nov, afternoon.*

**Question from the author.** how do all of these operations act on GKP states?

**Setup.** Put one oscillator per vertex and use units where two displacements commute if their symplectic pairing is integral. Write M for the integer step and U for a Gaussian unitary implementing M/√q. [The calculations](checks/gkp.out) follow displacement labels, their commutators and their lattices. The state descriptions below interpret those labels with consistent choices of stabiliser phases. The code does not test phases or finite-energy states.

| Operation on the graph | Action on GKP states |
|---|---|
| one step | displacement lattice of a dimension-q GKP graph state |
| kick at v, run m steps | evolve the displacement with initial momentum label 1 at v |
| ball of radius m around v | momentum label before the overall normalisation |
| overlap rule | the evolved stabilisers still commute |
| reading modulo q | a map of lattice labels with a kernel |
| strictly inside the band | invariant positive envelope metric on the corresponding modes |
| trace table | sum the forward and backward labels for the normalised step, then multiply by q^(m/2) |
| two-sheeted cover | balanced beamsplitter between the two copies of each vertex |

### 13.1 What the label calculation establishes

- **One step.** The image of the integer lattice under M consists of (a, b) with b ≡ −A·a modulo q. Dividing by √q gives the displacement lattice. Modulo the code lattice √q·ℤ^(2n), the labels are generated by a shift on a vertex and inverse phase labels on its neighbours in this sign convention.
- **After m steps** the generating labels are (−B_{m−1}(v), B_m(v))/q^(m/2) and q·(−B_{m−2}(v), B_{m−1}(v))/q^(m/2), with B_{−1} = 0. For Petersen at m = 2 the Smith factors of M² are 1 six times, 2 eight times and 4 six times. The label quotient ℤ²⁰/M²ℤ²⁰ is therefore ℤ₄⁶ × ℤ₂⁸.
- **Reduction modulo q.** M kills pure position labels and maps momentum labels to the graph subgroup. Within that subgroup it induces the walk b ↦ A·b. A map with this kernel cannot be a logical Clifford automorphism. At q = 2 it also forgets the difference between edge signs.
- **Envelope interpretation.** Strictly interior modes admit an invariant positive Gaussian metric. The four hyperbolic modes of the prism have a growing eigenvalue of magnitude 1.255796, corresponding to 1.98 dB per iteration. The trivial modes have factor √2, or 3.01 dB. These numbers measure exponential growth along eigendirections.
- **Syndromes.** In the rescaled coordinates the torus map is z ↦ Mz modulo the lattice. It is qⁿ-to-one by the determinant. The Petersen fixed set is described in section 11.3.
- **Covers and beamsplitters.** In sum and difference modes the symplectic gate splits into old and new blocks. The transformed lattice couples them. In each quadrature the labels (s,d)/√2 satisfy s ≡ d modulo 2, giving the dimension-2 code lattice plus joint X⊗X and Z⊗Z labels. The proposed interpretation is one encoded Bell pair per vertex between the sectors, up to phase choices. [Label check](checks/gkp.py)
- **Adelic sketch (Reading).** The step is not invertible on the lattice because it divides by q going backward. Allowing denominators that are powers of q makes it invertible, and the enlarged lattice is discrete only if one keeps a second set of coordinates recording base-q digits. On that doubled space the real coordinates carry squeezing and the digit coordinates carry the logical level. This would be the smallest instance of the author's GKP-on-adeles picture.

---

<a id="adeles"></a>

## 14. Back to quadratic fields and adeles

*27 Nov, late afternoon.*

The author asked how the graph calculations change for adeles and quadratic fields. The example ℚ(√17) brings back the Paley signs. The splitting test below compares the number of roots of x²−x−4 modulo each unramified prime ℓ with 1 + χ(ℓ) for χ the quadratic character modulo 17.

### 14.1 The dictionary

| Graph | Integers and ℚ(√17) | Status |
|---|---|---|
| lattice of integer points in phase space | the rationals inside the adeles | Standard (from memory) |
| reading over the reals / modulo q | real coordinate / base-ℓ digits | analogy |
| one step, multiplier q | one step per prime ℓ, multiplier ℓ | exact on one mode |
| powering by m | the prime power ℓᵐ | exact |
| trace table | sum over prime powers weighted by log ℓ | Tested to 12 digits |
| rotation angle θ of a mode | height γ of a zero, with the step at ℓ rotating by γ·log ℓ | Reading |
| signs and two-sheeted covers | splitting of primes in ℚ(√17) | checked at primes below 400 except ramified 17 |
| ball of radius m | sublattices of index ℓᵐ of a plane lattice | Tested for ℓ = 2, 3, 5 |
| finite phase space with integer step | not known | **missing** |

### 14.2 Size and divisibility as two coordinates (**Standard** plus **Reading**)

For a nonzero integer n, the product formula gives |n| × ∏_ℓ ℓ^(−v_ℓ(n)) = 1, where v_ℓ(n) counts factors of ℓ in n. The assistant compared this balance to the degree count in Stepanov’s method. The identification of the real coordinate with squeezing and the digit coordinates with logical labels is a proposed interpretation.

### 14.3 Steps, powering and the trace table

**Reading.** Treat a pair of ordinates ±γ as one oscillator whose step at ℓ scales by √ℓ and rotates by γ·log ℓ. The numerical test below uses a Gaussian weight for the quadratic character modulo 17. A sign-change scan below height 18 found eight positive ordinates (3.728, 5.636, 7.283, …). It does not certify completeness.

| Quantity | Value |
|---|---|
| sum over zeros | 0.392350993533 |
| smooth term minus twice the signed prime-power sum | 0.392350993533 |
| same with the signs dropped | 0.197 |

The smooth term is approximately 0.606. [The replay](checks/adele.out) agrees to the digits displayed. This truncated explicit formula tests the signs and normalisation. It supplies neither an integer phase-space step nor a proof about the zeros.

### 14.4 The quadratic field as a two-sheeted cover

- **Sign of a prime.** Away from 17 there are two primes of norm ℓ above a split prime or one of norm ℓ² above an inert prime. The sign of ℓ modulo 17 distinguishes them. The primes 2 and 13 split. The primes 3, 5, 7 and 11 are inert. The prime 17 ramifies.
- **Sum rule.** Counts in ℚ(√17) are old sector plus signed sector, as for the Petersen covers.
- **Index-two comparison.** The integers a + b√17 allow a and b to be half-integers together. This index-two extension of ℤ[√17] resembles the parity constraint on beamsplitter labels.
- **Two different pairings.** The trace form on 1, (1+√17)/2 has determinant 17, giving a trace-dual quotient of order 17. The normalised alternating form has determinant 1 on that same basis. The suggested identification of the 17 classes with a logical qudit needs additional structure. [Both forms](checks/adele.out)

### 14.5 One mode is a quadratic field

For integral λ and nonsquare discriminant, the companion step can be read as multiplication by a root of x² − λx + q in a quadratic order. More general modes may require a larger coefficient field.

| Mode | Field | Behaviour |
|---|---|---|
| Petersen, λ = 1 | ℚ(√−7) | rotation, angle 1.2094 |
| Petersen, λ = −2 | ℚ(√−1) | rotation, angle 2.3562 |
| multiplication by (5+√17)/2, multiplier 2 | ℚ(√17) | squeeze, 10.17 dB |
| unit 4+√17 | ℚ(√17) | orientation-reversing lattice automorphism, stretch 18.19 dB |

The sign of λ² − 4q distinguishes the interior, edge and hyperbolic cases. The unit 4+√17 has norm −1 and reverses the alternating form. Its 18.19 dB is 20·log₁₀(4+√17), the magnitude of the larger eigenvalue in decibels. Its square has norm +1 and preserves the form.

### 14.6 Neighbourhoods on the space of grid states

Over the local field at ℓ the vertices of the tree are homothety classes of plane lattices. The ℓ+1 index-ℓ sublattices represent the neighbours of a vertex. For ℓ = 2 the counts of index 2ᵐ sublattices are 3, 7, 15, 31 at m = 1…4. The primitive ones number 3, 6, 12, 24. These are the parity-ball and sphere sizes. The qudit comparison comes from the ℓ+1 lines in the plane over 𝔽_ℓ. [Enumeration for ℓ = 2, 3, 5](checks/adele.out)

### 14.7 What does not transfer (**Caveat**)

- The local diagonal model with factors 1 and ℓ provides dilation. How a global quotient could produce the proposed rotation frequencies remains an interpretation.
- The discussion supplied no integer step whose eigenphases recover the arithmetic zeros.
- There is no exact collapse at the real place. A cutoff replaces it.

---

<a id="corrections"></a>

## 15. Chronology of corrections

(All times UTC.) Many of the corrections were made by the assistant to itself after the author or a derivation exposed them.

| When | Initial statement | Correction |
|---|---|---|
| 26 Nov | The argument “makes use of GKP states” | There is a common theta functional. The discussion found no use of error correction. |
| 26 Nov | The Frobenius generator “has GRH as its convergence rate” | The zeros govern variation with cutoff. A fixed generator has character sums as eigenvalues. |
| 26 Nov | The first quantum version settled the question | The Harrow construction needed a separate analysis. Bed 03 part C proves compression for it. |
| 26 Nov | The leading phase of a length-t block was weighted by ℓ^(−(n−t)) | The weight is ℓ^(−(n−t)/2). The full L-function is sampled at σ + (n−1)/2. |
| 26 Nov | Stepanov is “close to the opposite of Hilbert–Pólya” | The objection distinguished the existence of an operator from a spectral interpretation of its zeros. |
| 26 Nov | Bed 04 brief guessed a factorisation of the prime weight | It is the convolution square of u⁻¹ on [1, x], not the guessed factorisation. |
| 26 Nov | The cutoff of the divisibility count is "the order of a derivative" | It is a ratio of derivative orders (sum over pairs of places). |
| 26 Nov–27 Nov | The two-cutoff formula sketch | Needs a parity sign ψ(−1), a 1/(2f) prefactor, a subtraction for equal weights. Twist and untwisted sectors share the vector. |
| 27 Nov | The valuation prediction a/ℓ + a/ℓ³ + … | The order-401 test failed. The alternative a/(ℓ²−1) is a rough empirical scale. |
| 27 Nov | “Positivity is free on a graph” | Ordinary overlaps give a Gram matrix. Positive semidefiniteness of H on the nontrivial modes is a separate condition. |
| 27 Nov | trace(stepᵐ) counts all closed non-backtracking walks | At even m the directed-edge count is larger by 2(E−V). The Ihara factor is (1−u²)^(E−V). |
| 27 Nov | Using the three-shift polynomial to argue for 12 zeros at four points | A hypothetical four-point clique requires four shifts and exponent 11. |
| 27 Nov / replay | A single trivial mode in the prism calculation | Remove both +3 and −3 before counting hyperbolic modes. |
| 30 Nov | General nonvanishing of the auxiliary polynomial left implicit on 27 Nov | The explainer gives the leading binomial coefficient. See section 6.2. |
| Replay | The discriminant 17 alone specifies a logical qudit | Trace-dual and symplectic-dual quotients differ. See section 14.4. |

---

<a id="questions"></a>

## 16. Open questions

Ordered roughly from the sharpest to the most speculative. Items marked ◆ were named explicitly in the discussion as the next step.

1. ◆ Can the theta data (the proof's lifts and their integral lattices) produce positive Gram matrices [K(tⱼ − tᵢ)] for arbitrary lists of log cutoffs, before using the zeros? (Bed 04.)
2. ◆ Can the integral theta construction test a *single* character sector at several scales with independently chosen complex amplitudes, before the common term cancels? (Bed 05.)
3. What are the connecting maps *between resolutions* (levels, ranks, primes included) such that the real-place distortion is compensated at the primes, with total zero by the product formula? (Section 5.)
4. ◆ The fourth-moment bound over the new point derived from the lower level alone (the smallest case where the "wrong-way induction" bites). (Section 10.5.)
5. Can one obtain a first graph bound in the absence of a collapsing power? Does symplectic symmetry help with the obstacle to induction on the level? (Section 12.4.)
6. What finite arithmetic models might approximate the zero frequencies through eigenphases of integer steps? How would one pass to a limit? (Section 14.7.)
7. Is Connes's trace formula over ℚ implied by GRH (is the missing direction in the literature)? Is the Weil functional the renormalised limit of ⟨GKP|squeeze|GKP⟩ over ℚ? (Section 4.4.)
8. Does adjoining base-q digit coordinates yield a useful invariant lattice, and what would play the role of the invariant Gaussian envelope? (Section 13.)
9. ◆ For the signed complete graph on 13 vertices, can one realise the signed walk counts by assigning the signed sector to fermions and the unsigned sector to bosons? The directed-edge computation in section 6 does not perform that test.
10. How does the largest prime power that fails complete positivity grow with system dimension? (Bed 03 part C.)
11. What is the least total jump rate that preserves the logarithmic zero profile without using zero locations to choose the rates? (Bed 03.)
12. Which arguments survive for general Hecke characters or the level-11 L-function without assuming additional zero-location statements?
13. Where does the prime sum come from on one explicit curve? The Gaussian-lattice sigma test failed to fit the prediction (section 4.5).
14. A Stepanov proof of the three-fold bound at p = 17 written at the level of this record, and then a graph whose eigenvalues are those sums. (Proposed at the end of section 6.)

---

<a id="ledger"></a>

## 17. Ledger

### 17.1 Established or checked, within the premise and with the stated limits

- **Premise-dependent consequences.** For the covered Dirichlet sectors, the corrected kernel is positive definite. Bed 04 realises the prime-side slack as a squared norm for fixed modulus and twist prime at sufficiently large cutoff.
- **Independent of the premise.** The Paley clique calculation, the residue trace identity, the graph recurrence and its symplectic scaling, and the formal determinant and prime-power identities. The numerical experiments, with their ranges and precision, are indexed in the [report](REPORT.md). Bed 03 also records the compression theorem and the prime-square Choi witness.

### 17.2 Readings, not results

- The proof's prime sum as a supertrace of a Frobenius-jump generator (section 3.3).
- Zeros as correction-to-scaling exponents. The RG map as the open item (4.2).
- Stepanov's degree count as the product formula, "size against divisibility" as real versus mod-q readings, the step as the full operator and A mod q as the "keep every p-th term" operator (sections 6, 12, 14).
- The Dinur dictionary (powering = lag, covering = resolution) (10.1).
- The comparison between fermionic statistics and the middle factor of the curve zeta function (11.4).
- The doubled-space adelic sketch (13).
- The comparison with GKP states leaves the role of error correction open.

### 17.3 Not established

- A Hilbert–Pólya operator derived from the theta construction remains missing. Bed 04 uses Weil positivity for the inner product. Bed 05 identifies an obstruction to deriving individual sector positivity from the surviving comparisons alone.
- The fourth-moment question remains open in the proposed strategy. The integer example also lacks the interpolation identity that made the generating series terminate.
- The tests at 17 cover finitely many primes and a truncated zero scan. No generalisation to all real quadratic fields is asserted.
- Several literature claims are from memory only (section 0).

### 17.4 Provenance

- This note follows the author and assistant’s working conversation of 26–30 November 2026 (UTC), with cross-references to the three derivations commissioned during it. The report and replay annotations were added during recovery on 12 December.
- On 26 November the conversation covered the premise, Hecke walks, GKP states, the three earlier derivations, singular vacua and connecting maps.
- On 27 November it moved to Paley signs, the transfer operator, graph powers and covers, symplectic dynamics, GKP actions and ℚ(√17).
- On 30 November the session recorded a [published explainer](https://claude.ai/artifact/ATrj9E3HBsXkLSyeUsVJPu). The [local edition](explainer/size-and-divisibility.html) restores its ten figures from source. Sections 11–14 of this discussion cover the quantum and adelic ideas that the page leaves out.
- The [reconstructed programs and captures](REPORT.md) come from source preserved in the same working session. They include corrections and additional tests. The original conversation log is omitted.
