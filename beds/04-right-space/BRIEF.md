# Bed 04: is the proof's determinant inequality a positivity statement on a fixed space?

This is the brief for the derivation in `beds/04-right-space/`. Read all of it first.
If something here is wrong, say so in your report and correct it; do not work around it silently.

## 0. The question, and what would count as an answer

The generalised Riemann hypothesis for Dirichlet L-functions (GRH) has been proved in Lean 4 and
accepted. Treat it as a theorem. Treat the Riemann hypothesis for every other L-function as open.

The proof does not go through an operator whose spectrum is the zeros. It bounds one number from
two sides: the determinant of a positive Hermitian operator Θ\*Θ, where Θ is a chain of "theta
lifts" between finite-dimensional spaces of automorphic forms. Its size at the real places is
played against its divisibility at the primes, and the product formula ties the two. Out falls a
one-sided bound on a sum over primes, and from that the zeros. There is one such operator for each
value of a cutoff x, on a space that changes with x.

The author, a quantum-information physicist, holds that this is an operator argument in disguise
and that "one just needs to find the right vector space": a **fixed** space, with an inner product
built in advance, on which the proof's inequality is the statement that some Hermitian form is
non-negative. That would be a Hilbert–Pólya-type object read out of the proof. He adds that
building compatible spaces across a varying cutoff is the business of direct limits, continuum
limits and the renormalisation group (RG), and expects that structure here.

**The target question.** Can the proof's determinant inequality be rewritten as non-negativity of a
Hermitian form on a fixed space, and if so which space and which form?

This may be open. You are not asked to solve it by force. You are asked for the strongest thing
that is actually true, in one of three shapes, stated honestly:

1. a derivation (a space, a form, and a proof that the inequality is its non-negativity), or
2. an obstruction (a precise reason it cannot be done in a stated class of spaces and forms), or
3. a reduction (the question shown equivalent to, or implied by, one sharply stated sub-question,
   with everything around it proved).

A precise obstruction or reduction is a full success. Parts A and B below are well-posed and must
be finished properly whatever happens in C and D.

## 1. The reader and the standard of writing

The reader knows quantum mechanics, operator theory, tensor networks, RG and complex analysis. They
know little number theory and no algebraic geometry.

- Define every term and every symbol in plain words where it first appears. Unexplained jargon
  stops this reader dead. Short sentences. Length is cheap; skipping definitions is not allowed.
- Every statement carries one label: **PROVED** (full proof on the page), **STANDARD** (textbook
  fact with a precise reference: author, title, year, theorem or section), **CHECKED** (numerical
  evidence only; say what was computed and how accurately), **CONJECTURE**, **CONDITIONAL** (name
  the unproved hypothesis), or **READ IN THE LEAN** (give file and declaration name, and say
  whether you read the statement or only a comment).
- Do not cite a source you have not opened without saying "cited from memory, not checked".
- Put one small worked example early in each part, so the reader sees every object as a small
  matrix or an explicit function.

## 2. Material you may read

- **The proof.** A shallow clone is at
  `/tmp/claude-1000/-home-tobias-Projects-riemann-channel/263dffb5-c3e9-434b-bcac-fcb5ce1539f7/scratchpad/grh-lean-src/repo/grh`
  (if it has been cleared, clone https://github.com/lsernau/grh-lean into a scratch directory
  **outside** this repository). Start with `GUIDE.md` (reading order, glossary, sizes) and
  `INDEX.md`. It is about 300,000 lines; read file heads and the statements of named results, not
  proof bodies. Do not build it. Files that matter here: `src/New/Reduction/MainInequality.lean`,
  `OneSidedBound.lean`, `PrimeSums.lean`, `ShortAndEnough.lean`, `Lattices/Heights.lean`,
  `Lattices/TwistedLattice.lean`, `Zeros/PrimeError.lean`, `Zeros/Criterion.lean`;
  `src/New/Determinant/Chain/NormOfChain.lean`, `ChainNorms.lean`;
  `src/New/Determinant/Twist/LongForms.lean`;
  `src/Lib/Weil/Construction/HeisenbergModel.lean`, `WeilData.lean`, `AdelicRepresentation.lean`.
- **The author of the proof's own four-page note**: https://alpo.ge/remark.pdf (a local copy is at
  `/home/tobias/.claude/projects/-home-tobias-Projects-riemann-channel/263dffb5-c3e9-434b-bcac-fcb5ce1539f7/tool-results/webfetch-1795703260117-2g5014.pdf`).
  Its timeline mentions "Stepanov determinant", "W(1_S) ≥ 0 via a determinant", "Bost slope
  inequality". Treat it as a hint about how the proof was found, not as a source of theorems.
- **Connes, "Trace formula in noncommutative geometry and the zeros of the Riemann zeta function"
  (1998)**, TeX source at `deprecated-2026-11-12/refs/src/math/9811068/main.tex`. Theorem 5 there
  (function fields) says a trace formula for a cut-off dilation operator is equivalent to the
  Riemann hypothesis for the relevant L-functions.
- **The author's dictionary**, `deprecated-2026-11-12/notes/adelic-gkp/adelic-gkp.md` §§1–12:
  the rationals as a self-dual lattice in the adeles, the Heisenberg (Weyl) operators on functions
  on the adeles, the functional Θ = sum of point masses on the rationals (a
  Gottesman–Kitaev–Preskill, GKP, stabiliser state), the "vacuum" (a Gaussian at the real place
  times the indicator of the integers at each prime), and Weil's positivity criterion as "a
  functional on the algebra of squeezes is a state". Unreviewed material, not truth.
- `beds/03-hecke-walk/derivation.md`: a finished derivation in this repository. Its §2–§5 give the
  exact explicit formula for the weighted prime sum Σ Λ(n) χ(n) n^(-s) (1 − n/x), the behaviour at
  zeros, and statements equivalent to GRH. Use its results and notation where convenient.

Open nothing else under `deprecated-2026-11-12/`.

## 3. Part A. Calibration where everything is known: curves over finite fields

For a curve over a finite field the Riemann hypothesis is Weil's theorem, and there are two proofs
of opposite character.

- **Spectral (Weil).** There is a finite-dimensional space (the first cohomology, dimension 2g for
  genus g), an operator on it (Frobenius) whose eigenvalues are the zeros, and a positive form (the
  Rosati form) that forces them onto the circle of radius √q. This is Hilbert–Pólya, realised.
- **Auxiliary function (Stepanov, Bombieri).** Build by linear algebra a function of controlled
  degree vanishing to high order at every rational point; count zeros against degree.

**A1.** Write the Stepanov–Bombieri argument entirely in operator language: the function spaces
L(mP) (functions with a pole of order at most m at one point P), the Frobenius pull-back f ↦ f∘Frob
as a linear map that dilates the degree filtration by q, the two multiplication maps out of a
tensor space, the auxiliary function as (image under one map of a kernel vector of the other), and
the dimension count as an index theorem (Riemann–Roch). Prove each step.

**A2.** State and prove the exact relation between the two proofs. Both bound the same number (the
number of fixed points of Frobenius, equivalently the trace of Frobenius on cohomology). Is the
Stepanov–Bombieri inequality the non-negativity of a Hermitian or quadratic form on the cohomology,
or on a larger explicitly described space containing it? Is the auxiliary function a vector whose
"norm" in some form is the slack in the inequality? If there is a known answer in the literature
(for example through intersection theory on the product of the curve with itself, Frobenius-
non-classical curves, or the slope method), find it, cite it precisely, and reproduce the argument.
If there is none, say what you can prove and where it stops.

**A3.** The same in the adelic language of the author's dictionary: the function field as a lattice
in its adeles, Riemann–Roch as self-duality of the lattice state, the cohomology as the cokernel of
the map from test functions to their lattice sums (Connes's quotient), and Frobenius as the
dilation by one unit of degree. Where in this picture does the auxiliary function live?

**A4.** A worked example checked numerically: one curve of genus 1 and one of genus 2 over a small
field. Compute the function spaces as explicit matrices, the Frobenius map, the kernel vector, the
resulting bound, the actual point count, the Frobenius eigenvalues, and the positive form.

## 4. Part B. The proof's inequality against Weil's positivity criterion

Weil's criterion says the Riemann hypothesis for an L-function is equivalent to W(h ∗ h̃) ≥ 0 for
all test functions h, where W is the functional given by the explicit formula (a sum over zeros,
equal to pole terms minus a sum over primes and a term at the real place), ∗ is convolution on the
multiplicative group of positive reals, and h̃(u) = u^(-1) h(1/u) conjugated is the involution.

The proof establishes instead a one-sided bound, for a modulus q₀ and a prime d,

    R(x) = Σ_{n ≤ x, n ≡ 1 mod q₀} Λ(n) (1 − χ_K(n)) (1/n − 1/x) − log x / φ(q₀) − c  ≤  x^(−1/2+ε),

with χ_K the quadratic character of Q(√−d), and derives the zeros by Landau's lemma.

**B1.** Write R(x) exactly as a value of explicit-formula functionals on an explicit test function
(for the family of characters involved), using `beds/03-hecke-walk/derivation.md` (1).

**B2.** Is that test function, or any natural modification of it, of positive type for Weil's
involution, that is, of the form h ∗ h̃ or a positive combination of such? Note that
(1 − n/x)₊ is the multiplicative convolution of the indicator of (0, 1] with u·(indicator of
(0, 1]); work out what that is under the involution. Decide the question and prove the answer.

**B3.** Determine the logical relation, with proofs, between
(i) "R(x) ≤ x^(−1/2+ε) for all large x" for the family of (q₀, d) used in the proof, and
(ii) Weil positivity W(h ∗ h̃) ≥ 0 on a cone of test functions (which cone?).
Does either give the other directly, without passing through the location of the zeros? The note
of the proof's author says positivity of W on indicator-type test functions was obtained "via a
determinant"; say exactly which statements of that kind are consequences of (i).

**B4.** Numerical check of B1 and of whatever identities B2–B3 produce, for the quadratic character
modulo 7 and the trivial character, using zeros computed independently.

## 5. Part C. The proof's operator, extracted

From the Lean **statements** (not only comments):

**C1.** The spaces. For the "target forms" and the spaces along the chain: what is the vector
space, what is the Hermitian norm at each real or complex embedding, and what is the integral
structure at each prime? (`HeightLe`, `TwistedLattice`, `IndexLe`, `CovolumeLe`.)

**C2.** The operator. The chain Θ, `chainDeterminant` = det(Θ\*Θ) and `liftDeterminant`. Report
exactly what is proved about how the chain's Gram operator factors into the m single lifts
(`exists_chainDeterminant_one_div_eq` in `LongForms.lean`; the head of `ChainNorms.lean`), and what
the eigenvalues of the single-lift Gram operators are in terms of values of L-functions.

**C3.** The inequality as a trace. Restate `star_inequality` and its three inputs (Theorems A, B,
C) as an inequality about (1/dim)·Tr log(Θ\*Θ) summed over all places, with the prime sum on the
other side. Be exact about what is an identity and what is an inequality, and about the error
terms.

**C4.** The dependence on the cutoff. List every object that changes with x (the number field, the
ranks, the level, the weights, the number m ≈ √x of lifts) and every object that does not.

## 6. Part D. The target question

Using A–C, examine these candidate fixed spaces, and any better one you find:

1. **Connes's quotient**: functions on the adeles modulo the span of (rational squeeze − identity),
   with the dilation acting; in the function-field case this is the cohomology of Part A.
2. **A direct limit along the cutoff.** The spaces at different x, or the spaces Y₀ → Y₁ → … → Y_m
   along one chain, with connecting maps. This is the RG question: a direct (inductive) limit of
   Hilbert spaces needs connecting maps that are isometries, or at least a compatible system of
   forms. The theta lifts are injective but not isometric, and Θ\*Θ measures exactly the failure.
   Is there a renormalised connecting map (for instance the isometric part in a polar
   decomposition, at every place at once) for which the family is an inductive system of spaces
   carrying both a norm and an integral lattice? What does the product formula say about such a
   system? Is the m-fold chain a transfer operator applied m times, and if so on what space?
3. **The Heisenberg (oscillator) representation on the adeles of the proof's field** itself, in
   which the lifts are operators and the vacuum and lattice give the norm and the integral
   structure.

For each candidate decide: derivation, obstruction, or reduction (§0). In the commutative baseline
of `beds/03-hecke-walk/derivation.md` the zeros already appear as the exponents x^(ρ−1) with which
a cutoff-dependent spectrum approaches its limit; say whether "the zeros are the correction-to-
scaling exponents of the flow in log x" is a correct statement there, and whether the same reading
survives in the proof's setting.

## 7. Deliverables, in `beds/04-right-space/` only

- `right-space.md`: the note. A one-page summary a physicist can read alone comes first. Then
  Parts A–D with numbered, labelled statements and proofs. Then a closing section "What is
  established, what is not, and the sharpest open question".
- `checks/`: one script per check with captured `<name>.out`, printing PASS/FAIL lines with
  numbers, runnable as `python3 <script>` from `checks/`.
- `REPORT.md`: at most one page. What is proved, what is only checked, what is read in the Lean,
  what failed, where this brief was wrong, and the single sharpest open question.

## 8. Working rules

- Stay inside `beds/04-right-space/` for writing. Another agent is working in
  `beds/03-hecke-walk/` at the same time; read there, never write there.
- Git is read-only. Do not commit, stash, reset, add or check out.
- `python3` 3.12 with `mpmath`, `numpy`, `sympy`. No `gp` binary, no sudo. PARI only through
  `python3 -m venv <dir> && <dir>/bin/pip install cypari2` in a scratch directory outside the
  repository. Never put a virtual environment or a clone inside the repository.
- Verify every formula numerically before labelling it PROVED or STANDARD.
- Do not claim the target question is solved unless every step is proved. If Parts C and D turn
  out much harder than A and B, finish A and B completely, state exactly where C and D stand, and
  stop. Do not pad.
