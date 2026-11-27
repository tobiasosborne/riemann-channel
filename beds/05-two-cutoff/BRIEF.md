# Bed 05: does the proof's divisibility count already contain the pairing between two cutoffs?

This is the brief for the derivation in `beds/05-two-cutoff/`. Read all of it first.
If something here is wrong, say so in your report and correct it; do not work around it silently.

## 0. Where we are, and the question

The generalised Riemann hypothesis for Dirichlet L-functions (GRH) has been proved in Lean 4 and
accepted. Treat it as a theorem. Treat the Riemann hypothesis for every other L-function as open.

Two earlier derivations in this repository set the scene. Read them before starting:

- `beds/03-hecke-walk/derivation.md` §§2–5: the exact explicit formula for the weighted prime sum
  S_χ(s; x) = Σ_{n ≤ x} Λ(n) χ(n) n^(−s) (1 − n/x), equation (1), and statements equivalent to GRH.
- `beds/04-right-space/right-space.md`, Part B and D.5–D.5a. Its results that matter here:
  - (B.1) the proof's prime weight 1/n − 1/x is the convolution square, under Weil's involution,
    of u^(−1) on [1, x];
  - (B.3) for a Dirichlet character χ, C_χ(x) = Σ_ρ x^(ρ−1) / (ρ(1−ρ)), the sum over zeros ρ, and
    S_χ(x) = b log x + A_χ + C_χ(x) + e_χ(x) with every term explicit;
  - (B.8) with K_χ(t) = e^(t/2) C_χ(e^t), extended by K_χ(−t) = conj K_χ(t): Weil's positivity
    criterion for that character is **equivalent** to K_χ being a positive-definite function, that
    is, every matrix [K_χ(t_j − t_i)] for a finite list of real "log-cutoffs" t_i is positive
    semidefinite. Then there is a Hilbert space spanned by "cutoff states" |t⟩ with
    ⟨s|t⟩ = K_χ(t − s), on which shifting the log-cutoff is unitary and its generator has the zeros
    as spectrum;
  - (D.5a) the exact slack of the Lean's final inequality is a squared norm on that space;
  - what is missing: the proof only ever tests **one lag at a time**. A construction of the
    positive matrices [K(t_j − t_i)] from the proof's own data, for many lags jointly and before
    the zeros are located, would be a spectral interpretation read out of the proof.

**The observation that motivates this bed** (the commissioning agent's, unchecked; confirm or
refute it). In the Lean, the quantity that measures divisibility is

    primeSum(y, σ) = Σ_{1 ≤ ν ≤ a} Λ(ν) (1 − χ_K(ν)) · (y/ν − κ(−ν·σ))₊ ,

(`D.primeSum` in `src/New/Reduction/Data/AdmissibleData.lean`), where σ runs over the infinite
places of the proof's number field, identified with a finite abelian group of residues,
κ(σ) = `D.weight σ` is a positive integer "weight" attached to each place (the order of a
derivative there), ν·σ is the place obtained by multiplying by the residue of ν, and (·)₊ is the
positive part. The total is Σ_σ primeSum(κ(σ), σ).

So each term couples **two places**, σ and its partner −ν·σ, and depends on their weights only
through (κ(σ)/ν − κ(partner))₊ = κ(partner)·(y/ν − 1)₊ with y = κ(σ)/κ(partner). The cutoff is the
**ratio of two weights**. The proof uses a weight function with only two or three values, which is
why only one or two cutoffs appear. For a general weight function, many ratios appear at once, and
the lags are differences of log-weights. A back-of-envelope computation suggests that the
fluctuating part of the total is then

    ½ Σ over character sectors ψ of [ ⟨Z_ψ| K_ψ |Z_ψ⟩ − ⟨Z_ψχ| K_ψχ |Z_ψχ⟩ ] − (diagonal terms),

a difference of quadratic forms of exactly the kernels K of B.8, evaluated on vectors
Z_ψ(t) = Σ over places σ with log κ(σ) = t of √κ(σ)·ψ(σ). If that is right, the proof's
"size against divisibility" inequality, stated for a family of weight functions, is a family of
inequalities on Gram-type quadratic forms across many cutoffs, and the two-cutoff pairing is
already in the proof's own formula.

**The target question.** Is that right, exactly? And if so: which inequalities on the quadratic
forms ⟨Z|K|Z⟩ does the proof establish, which would a version for general weight functions
establish, and would any such family imply that each K_ψ is positive-definite directly, without
passing through the location of the zeros?

A clean negative answer (the structure is there but the signs or the cone make it useless, for a
stated reason) is a full success. Do not claim more than is proved.

## 1. The reader and the standard of writing

The reader knows quantum mechanics, operator theory, tensor networks, the renormalisation group and
complex analysis. They know little number theory and no algebraic geometry.

- Define every term and symbol in plain words where it first appears. Short sentences. One small
  worked example early in each part, with actual numbers.
- Every statement carries one label: **PROVED** (full proof on the page), **STANDARD** (textbook
  fact with a precise reference), **CHECKED** (numerical evidence only; say what and how
  accurately), **CONJECTURE**, **CONDITIONAL** (name the hypothesis), or **READ IN THE LEAN**
  (file and declaration name; say whether you read the statement or only a comment).
- Do not cite a source you have not opened without saying "cited from memory, not checked".
- The two earlier notes were correct but too dense. Put a one-page summary first that uses no
  symbol it has not defined in that page.

## 2. What you derive

### Part A. What the Lean actually says (reading, no building)

The proof clone is at
`/tmp/claude-1000/-home-tobias-Projects-riemann-channel/263dffb5-c3e9-434b-bcac-fcb5ce1539f7/scratchpad/grh-lean-src/repo/grh`
(if cleared, clone https://github.com/lsernau/grh-lean into a scratch directory outside this
repository). Start from `GUIDE.md`. From **statements**, not only comments, report:

- **A1.** The exact definitions of `primeSum`, `localPrimeSum`, `gain`, `weight`, `liftWeight`,
  `aPlaces`, `bPlaces`, `placeOfInt`, `jetSize`, `directionAmount`, `mainAmount`, `mainPrimeSum`,
  `totalRemainder`, and the statements `totalRemainder_eq`, `sum_aPlaces_primeSum` and
  `star_inequality`. Fix the sign conventions (the minus sign in −ν·σ, complex conjugate places,
  what happens when ν shares a factor with the modulus).
- **A2.** Every constraint the Lean places on the weight function κ and on the sets of places
  (which values κ may take, the "sparse" condition on the b-places built after Behrend, the sizes),
  and, as far as file heads and statements show, **where each constraint is used**: in the
  divisibility theorem for derivatives of theta functions (`src/New/Derivatives`), in the upper
  bound (`src/New/UpperBound`), in the lower bound and its Galois-theoretic part
  (`src/New/Determinant`, `src/New/OneLift`, `src/New/Congruences`), or only in the final
  bookkeeping (`src/New/Reduction`).
- **A3.** The divisibility theorem itself in its most general stated form: for which weight data
  is the predicted divisibility of a jet (a Taylor coefficient of a theta function) proved
  (`predictedDivisibility`, `norm_jet_minorProd_jetSeries_le` and neighbours in
  `src/New/Derivatives/Divisibility` and `src/New/Derivatives/Vacuum`), and is it stated for a
  general weight function or only for the special one?

### Part B. The exact formula for a general weight function (pure derivation)

Forget automorphic forms. Let G be a finite abelian group of residues (the invertible residues
modulo q₁, possibly modulo ±1; use the Lean's convention from A1), κ any positive real function on
G, χ_K a quadratic character, and define

    P(κ) = Σ_{σ ∈ G} Σ_{ν ≥ 1} Λ(ν) (1 − χ_K(ν)) · (κ(σ)/ν − κ(−ν·σ))₊ .

- **B1.** Derive the exact formula for P(κ) in terms of the functions S_χ, hence of the main terms
  b log x + A and of the kernels C_χ (equivalently K_χ) of the earlier notes, summed over the
  characters ψ of G and their twists by χ_K. Every term, with signs: the main term, the diagonal
  (pairs of places of equal weight, lag zero), the role of the ordering (the positive part keeps
  only pairs with κ(σ)/ν > κ(partner)), prime powers, residues not prime to the modulus, the
  elementary corrections e_χ.
- **B2.** State precisely the quadratic-form reading: for which vectors Z and which kernels is the
  fluctuating part of P(κ) a quadratic form, and what is left over. If the motivating observation
  in §0 is wrong in its details (the weights √κ, the factor ½, the diagonal, the sign of the
  twisted sector), give the correct statement.
- **B3.** Numerical verification from primes alone, for at least two small moduli and a quadratic
  character (for instance the quadratic character modulo 7), with random weight functions taking
  many distinct values: the left side by direct summation, the right side from the one-variable
  functions. Then one check of the zero side for a small case.

### Part C. What the inequalities say about the quadratic forms

- **C1.** For the weight functions the Lean actually uses, translate `star_inequality` (with
  `totalRemainder_eq`) into a statement about the quadratic forms of B2, and show that the
  squared-norm formula of `beds/04-right-space/right-space.md` D.5a is this special case.
- **C2.** Suppose the inequality "the total size is at least the total divisibility, up to the
  proof's error terms" were available for a family 𝔉 of weight functions. Write exactly which
  inequalities on ⟨Z|K|Z⟩ follow. Then decide, with proof: is there a family 𝔉 (describe the
  smallest) for which these inequalities imply that every K_ψ is positive-definite, hence Weil
  positivity and the zeros on the line for the characters of G, **without** Landau's lemma and
  without choosing a twist free of zeros? Or is there an obstruction: the inequalities bound a
  difference of two sectors from one side; the vectors Z have non-negative weights √κ times
  character values; the diagonal enters with a fixed sign? Prove whichever holds. A separating
  example (a family of functionals satisfying all the inequalities but not positive-definite) is a
  proof of obstruction.
- **C3.** The converse, which is now a theorem's consequence: since every K_ψ is positive-definite
  (GRH), what is the sharpest inequality on P(κ) for a general weight function? State it and prove
  it. This is "what the proved theorem says about divisibility counts with many cutoffs".
- **C4.** The renormalisation-group reading. In this language a weight function is a distribution
  of places over log-scales, and P(κ) is a two-point function of that distribution with kernel K.
  Say precisely what is and is not justified in calling K the propagator of a unitary flow in the
  log-scale, and the zeros its frequencies.

### Part D. Could the proof's method cover general weight functions? (assessment, not a proof)

Using A2–A3: list each place where the special shape of κ is used, and for each say whether it
looks like convenience or necessity, citing the file and statement. Do not attempt to extend the
proof. The deliverable is an honest map of what would have to be redone.

### Part E. Grounding on one curve (do this; it is small)

Take the lattice of Gaussian integers and its Weierstrass sigma function, an entire function with
a simple zero at each lattice point (complex multiplication by Q(i); the primes that do not split
are those congruent to 3 modulo 4). Its Taylor coefficients at 0 are rational multiples of powers
of one period. Compute them exactly for orders up to at least 400, and for each prime p ≡ 3 mod 4
up to at least 50 compare the exact power of p dividing the a-th derivative at 0 with the
prediction a/p + a/p³ + a/p⁵ + … (odd powers only) and with the alternative a/p + a/p² + … .
Report which holds and with what error. State what this confirms about where the prime sum comes
from. If the proof's normalisation of the theta function differs from sigma for this lattice, say
how.

## 3. Deliverables, in `beds/05-two-cutoff/` only

- `two-cutoff.md`: the note, with the one-page summary first, Parts A–E with numbered, labelled
  statements and proofs, and a closing section "What is established, what is not, and the sharpest
  open question".
- `checks/`: one script per check with captured `<name>.out`, printing PASS/FAIL lines with
  numbers, runnable as `python3 <script>` from `checks/`.
- `REPORT.md`: at most one page. What is proved, what is only checked, what is read in the Lean,
  what failed, where this brief was wrong, and the single sharpest open question.

## 4. Working rules

- Write only inside `beds/05-two-cutoff/`. You may read `beds/03-hecke-walk/` and
  `beds/04-right-space/`. Open nothing under `deprecated-2026-11-12/`.
- Git is read-only. Do not commit, stash, reset, add or check out.
- `python3` 3.12 with `mpmath`, `numpy`, `sympy`. No `gp` binary, no sudo. PARI only through
  `python3 -m venv <dir> && <dir>/bin/pip install cypari2` in a scratch directory outside the
  repository. Never put a virtual environment or a clone inside the repository. Do not build the
  Lean project.
- Verify every formula numerically before labelling it PROVED or STANDARD.
- Parts B, C and E are well-posed and must be finished properly. If Part A or D turns out much
  heavier than expected, report exactly what was read and stop there. Do not pad.
