# A clock and a cyclic Hamiltonian on the marked lifts

**Result for tests 5 and 6.** In the order-four sector
\(\chi(2)=i\) modulo 5, integer label operations and their ordinary
adjoints give an approximate rational action, continuous squeezing
in the limit and a bounded Cayley action on the marked arrays.
A single launch, its measured motion and the frozen Bed 11 variation
give finite Hermitian matrices with **Hilbert–Schmidt convergence
of the extended resolvents**. On bounded energy intervals with
endpoints in gaps, the spectral projections converge in norm and
the ranks eventually agree. There is one limiting direction per
distinct ordinate. The order of each zero is carried by its
spectral weight.

This is a paper proof on the marked lifts, with the geometric and
existence inputs of [Bed 17](../17-prime-completeness/records.md)
at the same upstream pin. Use Dirichlet GRH in this sector for
the limiting Hilbert space, cyclicity and spectral identification.
The rational action, real-time estimates, uncompressed Cayley test
and entry error estimates do not require a zero-line hypothesis.

## What moves

Imagine observing two expansions at the same finer scale. To
change scale by \(3/2\), split an input label into its three
children. Collect them against the pairs of children of every
possible output label. In the original terminal pairing this is
\(E_2^*E_3\). It acts on every marked coordinate. The ordinary
adjoint is essential since the signed variation used later to
measure arithmetic overlaps is indefinite on general inputs.

There are two sources of error. The real sample may round to
a neighboring cell. Also, a layer labelled by a divisor of the
record modulus can run out of exponents of 2 or 3. For each prime
the exact fraction of layers lost by a word, before clipping the
physical window, is the range of its partial exponent sums divided
by the number of layers, capped at one. This includes losses on a
round trip with net exponent zero. [Equations (1)–(5)](ratios.md)
give the construction, integer clearance and full-vector bounds.

To make time continuous, take a power of 2 very close to a power
of 3. Divide the larger by the smaller and call the log ratio \(t\).
One such rational squeeze \(V\) is a tick. At depth \(k\) the rule
in [equation (6)](time.md#choose-a-step-from-the-record) gives
\(k^{-1/8}\le t=O(1/\log k)\). There are enough divisor layers
to run this clock through any fixed time interval with vanishing
loss. In log position \(y\) the limit is translation by time \(s\)
and the generator is \(H=i\partial_y\).

With \(\alpha=e^{-t/2}\), apply
\[
       \mathcal C_R=(\alpha I-V)(I-\alpha V)^{-1}.
\]
It is a finite polynomial in the actual arrows. [Equation (12)](time.md#a-geometric-cayley-map)
compares its action on \(J_Rv_g\), where \(v_g=(\partial_y+1/2)g\),
with the separately encoded \(J_R(v_g-g)\). The full
\(1+|D_R|\) error vanishes. For every fixed nonzero input this
also bounds the relative error since the denominator dominates
the ordinary norm, which tends to \(\|v_g\|_2>0\). The bound
counts anything leaving the intended packet span. In the limit
this gives \(C=(H-i/2)(H+i/2)^{-1}\) on a cyclic family.

**The finite spectrum presents a trap.** Repeated forward motion
eventually exhausts a divisor axis. Hence \(V\) is nilpotent and
every eigenvalue of \(\mathcal C_R\) equals \(\alpha\). The
spectral assertion concerns the dynamics measured on the evolving
cyclic trial spaces. It would be false for the spectrum of the raw
finite map.

## How to read the motion

1. Launch the same smooth compact profile \(g\) at time zero.
   From each rounded translate \(Z\) and its next state \(VZ\)
   form \(X=(Z-\alpha VZ)/t\), \(Y=(\alpha Z-VZ)/t\). Then
   \(Y=\mathcal C_R X\) exactly. Both come from the launch.
2. Measure \(G_R=X^*D_RX\) and \(K_R=X^*D_RY\) on the lifted
   columns. [Equations (13)–(15)](spectrum.md#two-successive-outputs)
   give a quantitative bound for the joint entries and full
   input and output errors. The conditioning test uses
   only the measured input Gram and the record depth.
3. Whiten \(K_R\) by \(G_R\) on both sides, take its unitary
   polar factor and invert the Cayley transform away from phase 1.
   This last operation gives the finite Hermitian matrix.
   [Equations (16)–(19)](spectrum.md#finite-rule-and-quantitative-comparison)
   prove convergence, including the packet masses. Neither the
   reference pairing nor any zero location enters the rule, even
   for deciding when to enlarge the trial family.

For example, set \(A=\log k\), try times \(j/n\) for
\(|j|\le n^2,\ n\le\sqrt{\log A}\), and use the largest supported
mesh with measured Gram minimum at least \(A^{-1/4}\).
[The schedule](spectrum.md#a-schedule-using-only-the-marked-record)
eventually reaches every resolution on a cofinal increasing
sequence. The full positive errors on measured-unit superpositions
are bounded by \(A^{-1/8+o(1)}\). The extra Hilbert–Schmidt error
of the measured compression against the ideal one on that mesh
is at most \(A^{-1/4+o(1)}\). The finite mesh approximation has
a separate vanishing error. These are sufficient asymptotic
bounds. They give no practical resource estimate for building a
large admissible chain.

**Different records.** For actual transfers satisfying
\(Q\mid Q',\ k'\ge k^2,\ P'\ge P^{16}\), [the path bound](ratios.md#comparing-different-records)
allows interleaved rational steps of growing length with bounded
partial times. [Applying the clock before or after transfer](time.md#motion-before-or-after-a-change-of-record)
agrees asymptotically on fixed inputs if
\(b_{\rm end}=o(\log k_{\rm start})\), including for the whole
Cayley action. Such cofinal stretches exist. The spectral theorem
compares independently launched trials on each record. It does
not need to propagate an arbitrary residual along that sequence.

## Four checks with different scopes

* [Finite arrays](checks/finite.out) test 5,184 words for the
  divisor formula and compare exact integer child intersections
  with independently assembled rows at \(3/2\) and \(9/8\).
  The full derivative is applied before taking norm bounds. At
  \(B=30,P=6301\) direct even-sector diagonalization gives a
  relative Cayley error of **0.34275247** and the three-time
  Gram has minimum **−0.00722818**. The rule must reject that
  Gram. At \(B=360,P=5184001\) the \(9/8\) relative error lies
  between 0.1702 and 0.2273 numerically. These small arrays use
  separately checked padding on every child. They are outside
  the admissible size hypotheses and do not form a convergence
  sequence.
* [Changes of record](checks/changes.out) test the block transfer
  \(30\to900\) on 424 and 28,269 even labels with the whole
  intermediate state retained. Moving the \(3/2\) Cayley action
  across this synthetic transfer changes the answer by 0.0914
  in ordinary norm. The different-step comparison also has a
  visible error. The levels satisfy the nesting of moduli and
  lack the separation required for the asymptotic estimate.
* [Time discretization](checks/limits.out) isolates real motion
  and counts lost layers by integer arithmetic. At
  \(t=0.00102224\ldots\) the sampled relative ordinary Cayley
  errors are \(9.59\,10^{-7}\) for the smooth input and
  \(4.00\,10^{-4}\) for the sharp one. These omit real sampling
  on the lifted labels. The illustrative depth for this step
  under (6) has \(\log_{10}k\) about 1851.
* [Spectral check](checks/spectrum.out) uses the **complete
  arithmetic comparison integral** for the measured entries,
  retaining the discrete two-state differences of (13). It omits
  divisor and label mesh loss. At 451 states the six raw energies
  nearest zero agree within \(2\,10^{-4}\) with six sampled sign
  changes of the phase-corrected L-function. The independent
  scan runs after assembly. The seed weights agree with the
  simple-zero prediction to relative error below \(10^{-4}\).
  The measured condition number in this model is about
  \(6.9\,10^7\). These floating-point results are diagnostics.

For that last check the scalar step sends \(\gamma\) to
\(\tfrac12\coth(t/4)\tan(t\gamma/2)\) under inverse Cayley.
The extra column labelled **adjusted** undoes this dispersion
on the central branch. It has no role in the theorem. With
\(N=485\) and stride 32 the initial 287- and 341-state meshes
missed the tighter adjusted tolerance \(2\,10^{-5}\), with maxima
about \(3.01\,10^{-5}\) and \(2.80\,10^{-5}\). The saved run
uses stride 22 and 451 states, giving \(1.74\,10^{-5}\). This
was mesh refinement after inspection. The score is exploratory.
The comparison uses
\[
 \left|\mathcal V(\gamma)\right|^2
 \frac{|1-\exp(t(-1/2+i\gamma))|^2}{t^2(1/4+\gamma^2)}
\]
as the unit weight for the actual difference input, tending to
\(|\mathcal V(\gamma)|^2\). No numerical result here evaluates
a complete admissible automorphic chain or rebuilds Lean.

## Reproduce

From the repository root with Python 3.10+, NumPy, SciPy and mpmath
run the following. The full finite check diagonalizes an even matrix
of size 3,151 and uses FFTs up to 5,184,001 labels.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/18-rational-clock/checks/finite.py
python3 -B beds/18-rational-clock/checks/changes.py
python3 -B beds/18-rational-clock/checks/limits.py
python3 -B beds/18-rational-clock/checks/spectrum.py
~~~

## Scope and later developments

The seed, frame, origin choices, character, scalar normalization
and angular variation are marked inputs here. This proof asserts
neither positivity on all finite differences nor arbitrary-path
stability. [Bed 17's obstruction](../17-prime-completeness/long-paths.md)
remains.

[Bed 19](../19-unmarked/REPORT.md) uses a correlated trace to
remove the chosen frame from measurements and gives two selection
tests. [Bed 22](../22-zero-mode/REPORT.md) extends the derivative
to include both conductor-one pole terms. [Bed 25](../25-common-response/REPORT.md)
gives a converse for common contractive responses. [Bed 26](../26-grid-code/REPORT.md)
encodes this measured clock in normalizable states with bounded
time error and explicit resource growth.
