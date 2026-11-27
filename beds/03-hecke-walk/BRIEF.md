# Bed 03: what does a random walk built from Hecke operators measure?

This is the brief for the derivation in `beds/03-hecke-walk/`. Read all of it first.
If something here is wrong, say so in your report and correct it; do not work around it silently.

## 0. Why this bed exists

The generalised Riemann hypothesis for Dirichlet L-functions (GRH) has been proved and accepted.
Throughout, treat **GRH for Dirichlet L-functions as a theorem**. Treat the Riemann hypothesis for
any other L-function (Hecke characters of number fields, modular forms, anything of higher rank) as
**open**, and say so wherever you use it.

The author, a quantum-information physicist, wants a *Lindbladian* (the generator of a quantum
Markov semigroup) whose spectrum carries the arithmetic. One exists in the commutative case (§2).
The question of this bed is whether the construction behind Ramanujan graphs and quantum expanders
(Lubotzky, Phillips, Sarnak: random walks whose steps are Hecke operators) gives a
non-commutative one, and exactly what its spectrum measures.

The target is a derivation with proofs and numerical checks. It is not a search for a proof of
anything open. A clean negative result ("this cannot work, for this reason") is a full success.

## 1. The reader and the standard of writing

The reader knows quantum channels, Lindbladians, linear algebra and complex analysis. They know
little number theory and no automorphic forms.

- Define every term and every symbol in plain words at the place it first appears. Unexplained
  jargon stops this reader dead. Length is cheap; skipping definitions is not allowed.
- Every statement carries one label: **PROVED** (full proof on the page), **STANDARD** (textbook
  fact, with a precise reference: author, title, year, theorem or section number), **CHECKED**
  (numerical evidence only; say what was computed and to what accuracy), **CONJECTURE**, or
  **CONDITIONAL** (name the unproved hypothesis).
- Do not cite anything from memory as if you had looked at it. If you could not open a source,
  write "cited from memory, not checked".
- Sober. No hype. If a proof has a gap, mark the gap.

## 2. The commutative baseline (verified at one point; you extend it)

Let χ be a primitive Dirichlet character modulo q (a multiplicative function on the integers,
periodic with period q, zero on integers sharing a factor with q; χ = 1, q = 1 is allowed). Let
Λ(n) be the von Mangoldt function: Λ(n) = log p if n is a power of the prime p, and 0 otherwise.
L(s, χ) = Σ χ(n) n^(-s) is the Dirichlet L-function. For a cutoff x ≥ 2 and a complex number
s = σ + iτ define the weighted prime sum

    S_χ(s; x) = Σ_{n ≤ x} Λ(n) χ(n) n^(-s) (1 − n/x).

The walk: state space G × R_{>0}, where G = (Z/q)^× is the group of residues prime to q and the
second coordinate u is a "dilation" variable. From (g, u) jump to (g·n, n·u) at rate
r_n = Λ(n) n^(-σ) (1 − n/x) for each n ≤ x prime to q. The functions χ(g) u^(-iτ) are
eigenfunctions of the generator, with eigenvalue S_χ(σ + iτ; x) − S_1(σ; x) (the second sum over n
prime to q).

What is already checked (`checks/seed_walk.py`, output `checks/seed_walk.out`): for χ the
quadratic character modulo 7, σ = 1, τ = 0,

    S_χ(1; x) = −L′/L(1, χ) − Σ_ρ x^(ρ−1) / (ρ(ρ−1)) + O(1/x),

the sum over the zeros ρ of L(s, χ) in the critical strip, and under GRH
√x · |S_χ(1; x) + L′/L(1, χ)| ≤ B with B = log(q/π) + ψ((1+a)/2) + 2 Re L′/L(1, χ)
(ψ the digamma function, a = 1 because this χ is odd). Numerically B = 0.2552 and the observed
maximum over 50 ≤ x ≤ 3·10⁶ is 0.1813.

### Part A. What you derive in the commutative case

- **A1.** State and prove that the generator above is a legitimate Markov generator for every
  σ and every finite x, and give one quantum realisation (jump operators that are unitaries, i.e. a
  random-unitary Lindbladian) with the same spectrum on the corresponding sectors.
- **A2.** The exact formula for S_χ(s; x) for general s = σ + iτ with 1/2 ≤ σ ≤ 1: every term
  (the L′/L term, the term from the pole when χ = 1, the sum over zeros, the trivial zeros, the
  residue at the second pole of the kernel), with signs, valid for all s where the terms make
  sense, and with a statement of how the sum over zeros converges.
- **A3.** The behaviour at and near a zero. At s = ρ the L′/L term and the zero's own term are each
  singular. Show what the finite value is, as a function of x and of the multiplicity of the zero.
  Then describe τ ↦ S_χ(σ + iτ; x) for σ = 1/2 (heights, widths, sign: is a zero a peak or a dip
  of the decay rate?) and for 1/2 < σ ≤ 1. The intended reading to confirm or refute: at the
  "critical weighting" σ = 1/2 the zeros appear as resonances whose height grows like log x; for
  σ > 1/2 the resonances saturate.
- **A4.** State precisely which properties of the function (x, τ) ↦ S_χ(σ + iτ; x) are *equivalent*
  to GRH for L(s, χ), and prove the equivalences you state.
- **A5.** Numerical checks for χ = 1 and for the quadratic character modulo 7: the formula of A2
  against a direct prime sum (x up to at least 10⁶, zeros to sufficient height, error budget
  stated), and the resonance picture of A3 at the first few zeros.

## 3. The Hecke case: the actual target

### Setting, local

Let F be a non-archimedean local field (think Q_p), O its ring of integers, ϖ a generator of the
maximal ideal, q_F the size of the residue field. A *lattice* is a free O-submodule of full rank in
F^n. Two lattices L ⊃ L′ are *neighbours* if L/L′ has q_F elements. The basic Hecke operator T
sends a function f on lattices to (T f)(L) = Σ over neighbours L′ ⊂ L of f(L′); it is the adjacency
operator of a graph in which every vertex has degree (q_F^n − 1)/(q_F − 1). For n = 2, up to
scaling of lattices, this graph is the (q_F + 1)-regular tree of Lubotzky, Phillips and Sarnak.

On a joint eigenvector of all such operators, T acts by q_F^((n−1)/2) (α_1 + … + α_n) for
n nonzero complex numbers α_i, the *Satake parameters* (normalised so that the "tempered" or
"Ramanujan" case is |α_i| = 1 for all i). The **Markov-normalised eigenvalue** is

    μ = q_F^((n−1)/2) (α_1 + … + α_n) / ((q_F^n − 1)/(q_F − 1)),

the eigenvalue of the stochastic matrix T/deg T.

### Setting, global

A finite set X (a "class set": for n = 2, the classes of maximal orders of a quaternion algebra
over Q that is a division algebra at the real place) on which, for every prime p outside a finite
set, the operator T_p acts, and all the T_p commute. The space of functions on X splits into joint
eigen-sectors π, each with Satake parameters α_i(π, p) at each p. Each sector has an L-function
L(s, π) = Π_p Π_i (1 − α_i(π, p) p^(-s))^(-1).

The walk: from a point of X, at rate r_p ≥ 0, jump to a uniformly chosen T_p-neighbour, with
optionally a simultaneous dilation u → p·u as in §2. Generator: Σ_p r_p (T_p/deg T_p ⊗ D_p − 1),
with a cutoff x on p.

### Part B. What you derive

- **B1.** State with references, and in the notation above, the facts about T, its degree, its
  eigenvalue in Satake parameters, and (n = 2) the relation of the Brandt matrices of a definite
  quaternion algebra to weight-2 modular forms. Fix conventions once.
- **B2.** For Satake parameters of the shape ∪_i { β_i q_F^((t_i−1)/2 − k) : k = 0, …, t_i − 1 }
  with |β_i| = 1 and Σ t_i = n (blocks of length t_i; this is the shape that theta lifts have, and
  t_i = 1 for all i is the tempered case, t_1 = n is a one-dimensional character), compute μ
  exactly and its size as q_F → ∞.
- **B3.** For rates r_p = log p · p^(-σ) (1 − p/x), identify the decay rate of sector π with a
  logarithmic derivative of L(s, π), or of whatever Euler-product-like object is the correct one,
  **at an explicit abscissa** depending on σ, n and the block lengths, plus corrections; say which
  corrections converge absolutely and which do not. Conjectured answer to confirm or refute: one
  dominant block of length t puts the sector at real part σ + (n − t); the tempered case is at
  σ + (n − 1)/2; so with σ = 1 only the one-dimensional sectors sit at the edge s = 1 of the
  critical strip and are exactly the commutative walk of §2.
- **B4.** The walk uses T_p at primes only. The logarithmic derivative of L(s, π) has terms at
  prime powers with coefficients α_1^k + … + α_n^k. Work out, for n = 2 completely: which
  operators have these power sums as eigenvalues; whether they can occur with non-negative rates
  on the vertex space X; the role of the walk that never turns straight back (the non-backtracking
  or Hashimoto operator on directed edges, and the Ihara zeta function of the graph); and what
  object a walk with non-negative rates on spheres of radius k samples instead. If the critical
  weighting produces a divergent prime-square term, compute it.
- **B5.** Decide: is there a choice of non-negative rates and a finite cutoff for which the decay
  rate of a tempered sector, as a function of the dilation frequency τ, has resonances at the
  zeros of L(s, π) in the sense of A3? State exactly what holds, what the total jump rate does,
  and what is conditional on the (open) Riemann hypothesis for L(s, π).
- **B6.** Give the quantum version: a Lindbladian in GKLS form on a finite-dimensional Hilbert
  space (or with the dilation mode added) whose jump operators are not all mutually commuting and
  whose spectrum contains the classical walk's. Say plainly whether the non-commutativity adds
  anything to the spectrum or is decoration.
- **B7.** Worked example, numerically checked: the definite quaternion algebra over Q ramified at
  11 and ∞. Its class set has two points; the two sectors are the constant functions
  (T_p eigenvalue p + 1) and one cusp form, the weight-2 newform of level 11, whose T_p eigenvalue
  a_p is p + 1 minus the number of points mod p of y² + y = x³ − x² − 10x − 20. Construct the
  Brandt matrices for small p by an independent method if you can and compare; then check B3 and
  B5 against direct sums over primes, using zeros of this L-function computed independently.

## 4. Deliverables, in this folder only

- `derivation.md`: the note. Numbered statements with labels and proofs, a one-page summary at the
  top that a physicist can read alone, and a closing section "What this does and does not give"
  that separates theorem, conditional statement and failure.
- `checks/`: one script per check, each printing PASS/FAIL lines with numbers, and its captured
  output as `<name>.out`. Scripts must run with `python3 <script>` from this folder's `checks/`.
- `REPORT.md`: at most one page. What is proved, what is only checked, what failed, every place
  this brief was wrong, and the single most useful next question.

## 5. Working rules

- Stay inside `beds/03-hecke-walk/`. Do not edit anything else in the repository. Do not open
  `deprecated-2026-11-12/`; nothing in it is to be used or assumed.
- Git is read-only. Do not commit, stash, reset, add or check out.
- Available: `python3` 3.12 with `mpmath` 1.2.1, `numpy`, `sympy`. There is no `gp` binary and no
  sudo. PARI is available through `python3 -m venv <dir> && <dir>/bin/pip install cypari2` in a
  scratch directory outside the repository (wheels bundle PARI; gives `lfunzeros`, `ellap`,
  `lfuninit`); if the install fails, compute zeros with mpmath and say so. Never put a virtual
  environment inside the repository.
- Check every formula numerically before you write it as PROVED or STANDARD. A sign error found by
  the reader costs more than an hour of your checking.
- If a part turns out to be much harder than the rest, finish the others, state exactly where the
  hard part stands, and stop. Do not pad.
