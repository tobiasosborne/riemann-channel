# Bed 03, part C: the Lindbladian built from Weil–LPS quantum expanders

This is the brief for the second derivation in `beds/03-hecke-walk/`. Read all of it first, then
read `BRIEF.md` §1 (the reader and the standard of writing; it applies here unchanged) and
`derivation.md` (the first derivation; you build on its results and its notation). If something
here is wrong, say so in your report and correct it.

## 0. Why this part exists

The first derivation answered "is there a quantum version?" with the cheapest one: one basis state
per vertex of a classical walk, and jump operators that hop between basis states. That is a
classical Markov chain in Lindblad form, and its verdict ("the non-commutativity is decoration") is
about that embedding only.

The author meant something else: the **quantum expander** construction (Hastings; Ben-Aroya and
Ta-Shma; Harrow, "Quantum expanders from any classical Cayley graph expander"), in which the
generators of a Cayley graph are applied as unitaries in an irreducible representation of the
group. No basis is preserved, and the channel is genuinely quantum. The author built these earlier
for the Lubotzky–Phillips–Sarnak generators in the Weil representation. This part takes that object,
sums it over primes into a Lindbladian, and asks precisely what is and is not quantum about it.

As before: GRH for Dirichlet L-functions is a theorem; the Riemann hypothesis for every other
L-function is open and must be flagged where used. A clean negative result is a full success.

## 1. The construction (restated; rebuild it yourself)

Letters: **N** is an odd prime, the modulus of the Weil representation. **p** is a prime that
labels a Hecke step. (The author's earlier note uses p for the modulus and q for the Hecke prime;
this brief uses the letters of `derivation.md`.)

1. **Generators.** For a prime p ≡ 1 mod 4, the p + 1 integer quaternions
   α = a₀ + a₁i + a₂j + a₃k of norm a₀² + a₁² + a₂² + a₃² = p with a₀ > 0 odd and a₁, a₂, a₃ even.
2. **Images.** Choose x, y mod N with x² + y² + 1 ≡ 0. Send i ↦ I = [[x, y], [y, −x]],
   j ↦ J = [[0, 1], [−1, 0]], k ↦ IJ. This maps α to a 2×2 matrix mod N of determinant p. If p is a
   nonzero square mod N, divide by a square root of p to get g_α in SL₂(F_N), the group of 2×2
   matrices of determinant one over the field with N elements.
3. **The Weil representation.** On the N-dimensional space of functions on F_N, with shift X and
   clock Z, there is for each g in SL₂(F_N) a unitary W(g), unique up to phase, with
   W(g) X^u Z^v W(g)† ∝ X^{u′} Z^{v′}, (u′, v′) = g·(u, v). In quantum-information terms W(g) is the
   Clifford unitary of the symplectic matrix g for one qudit of dimension N. It splits into the
   even functions W₊ (dimension (N+1)/2) and the odd functions W₋ (dimension (N−1)/2), each
   irreducible.
4. **The channels.** Φ_p^±(ρ) = (1/(p+1)) Σ_α W_±(g_α) ρ W_±(g_α)†, on matrices of size (N±1)/2.

Already computed by the author for (N; p) = (5; 29), (7; 29), (11; 5), (13; 17), (13; 29),
(17; 13), (19; 5), (19; 17), (29; 5), (29; 13): every nontrivial eigenvalue of (p+1)·Φ_p^± lies
within the Ramanujan bound 2√p; every eigenvalue lies in the spectrum of the Cayley graph of
PSL₂(F_N) ("Harrow containment", to 5·10⁻⁷); Φ_{p₁} and Φ_{p₂} commute (to 3·10⁻¹⁵) although their
Kraus operators do not. **Not done there:** identifying the joint eigenvalues with specific modular
forms; anything about summing over primes; anything about N → ∞.

You may *read* two files of the archived notebook as the author's earlier construction:
`deprecated-2026-11-12/notes/weil-lps-channels.md` and `deprecated-2026-11-12/scripts/weil_lps.py`.
They are unreviewed material, not truth. Do not copy code from them; rebuild independently and
compare numbers. Open nothing else under `deprecated-2026-11-12/`.

## 2. What you derive

- **C1. Rebuild and reproduce.** Your own implementation of steps 1–4. Reproduce the extreme
  eigenvalues for at least (N; p) = (13; 17), (13; 29) and (19; 5), and the commutation of Φ₁₇ and
  Φ₂₉ at N = 13.
- **C2. The structure theorem.** State and prove exactly how the spectrum of Φ_p^± is determined:
  the decomposition of the operator space (matrices on W_±) into irreducible representations of
  PSL₂(F_N) under conjugation, which irreducibles occur and with what multiplicity for W₊ and for
  W₋, and that on each the channel acts as the group-algebra element (1/(p+1)) Σ_α g_α. Prove the
  commutation across primes (state what fact about quaternions it rests on) and describe the joint
  eigen-sectors. Prove Harrow containment as a theorem, not a numerical observation.
- **C3. The precise sense in which this is, or is not, classical.** A channel that applies a random
  unitary from a group representation is a compression of the classical random walk on the group.
  State this as a theorem (semigroup level: the Lindbladian's semigroup is the image of the
  classical walk's semigroup under a specific map) and prove it. Then answer, with proof or
  explicit example: is there *any* property of the quantum semigroup that is not determined by the
  classical walk on PSL₂(F_N) together with the representation theory of that group? Consider at
  least: the spectrum with multiplicities; the eigen-operators; the stationary state; the
  non-backtracking superoperator and its Ihara-type zeta function; entanglement generated on a
  bipartite input (a system and a reference); whether the channel is entanglement-breaking for
  large t. Say plainly which of these, if any, are quantum features with no classical counterpart,
  and whether any of them carries arithmetic information beyond the Hecke eigenvalues.
- **C4. Which primes, and what that does to the prime sum.** Only primes p ≡ 1 mod 4 that are
  squares mod N are admissible above. (i) Can the others be included (p ≡ 3 mod 4; non-squares mod
  N; p = 2; p = N), for instance by passing to PGL₂ or to the conjugation action alone? Work it
  out. (ii) For the admissible set as it stands, the indicator of the set is an average of
  quadratic characters; derive exactly which combination of L-functions (the sector's L-function
  and its twists by those characters) the decay rate of a sector samples.
- **C5. The Lindbladian.** For rates r_p ≥ 0 with a cutoff x, and optionally the dilation mode of
  `derivation.md` §1, write the generator Σ_p r_p (Φ_p ⊗ D_p − 1) in GKLS form and give its
  spectrum sector by sector, using `derivation.md` (1), (3), (4) and §§9–12 for the analytic side.
  Prime powers: the first derivation showed the "power-sum" operator has negative entries on the
  tree but becomes a stochastic matrix on a small quotient. The quantum question is new: **is the
  normalised power-sum superoperator on matrices of size (N±1)/2 completely positive?** Decide it
  (Choi matrix), numerically for small cases and with a proof of whatever general statement holds
  (for instance: completely positive for all but finitely many prime powers at fixed N, with an
  explicit threshold).
- **C6. Identification with modular forms.** As far as is feasible: which weight-2 modular forms
  (what level, in terms of N; which local behaviour at N) have Hecke eigenvalues equal to the joint
  eigenvalues found, separately for W₊ and W₋. Give the general statement with references and
  label it STANDARD or CONJECTURE honestly; then verify at least one sector numerically against
  independently computed Hecke eigenvalues (for an integer eigen-system, an elliptic curve and
  point counts will do). If the identification cannot be completed, say exactly what is missing.
- **C7. Verdict, in ten lines a physicist can read alone.** Is the Weil–LPS Lindbladian a quantum
  object whose spectrum carries arithmetic that a classical walk does not? If not, what is the
  minimal change to the construction that would escape theorem C3 (for example: jump operators
  that are not unitaries from one group representation; non-unital terms; channels for different
  primes that do not commute), and is there any arithmetic reason to make that change?

## 3. Deliverables, in `beds/03-hecke-walk/` only

- `weil-lps.md`: the note. A one-page summary a physicist can read alone comes first, written in
  ordinary words with no undefined term; then numbered statements with labels (PROVED / STANDARD /
  CHECKED / CONJECTURE / CONDITIONAL) and proofs; then C7. The first derivation was correct but too
  dense: this time prefer short sentences, define each object where it first appears, and put one
  worked small example (N = 5 or 7) early so the reader can see every object as a small matrix.
- `checks/weil_lps_*.py` with captured `*.out`, printing PASS/FAIL lines with numbers, runnable as
  `python3 <script>` from `checks/`.
- `REPORT-C.md`: at most one page. What is proved, what is only checked, what failed, where this
  brief was wrong, and the single most useful next question.

Do not modify `derivation.md`, `REPORT.md`, `BRIEF.md` or the existing checks.

## 4. Working rules

Same as `BRIEF.md` §5: stay inside this folder except for reading the two named archive files; git
is read-only (no commit, add, stash, reset, checkout); `python3` 3.12 with `mpmath`, `numpy`,
`sympy`; no `gp`, no sudo; PARI only through a virtual environment in a scratch directory outside
the repository; verify every formula numerically before labelling it PROVED or STANDARD; do not
cite a source you have not opened without saying so; if one part is much harder than the rest,
finish the others, state exactly where it stands, and stop.
