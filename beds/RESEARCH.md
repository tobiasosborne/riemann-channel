# A guide to the dilation programme

Start with the [seven experimental tests](10-lift-tests/REPORT.md)
for the operator, or the [November discussion](06-stepanov/discussion.md)
for the questions that led to it. The earliest beds cover
[interactive explanations](01-first-plate/BRIEF.md), [ways to
navigate the frozen notebook](02-interaction-surface/BRIEF.md),
[Hecke walks](03-hecke-walk/REPORT.md), [the search for the
right space](04-right-space/REPORT.md) and [the information
lost at two cutoffs](05-two-cutoff/REPORT.md). The older
[handoff](../deprecated-2026-11-12/HANDOFF.md) records its own
review standards.

**Latest entry point.** [Selecting the divisor amplitudes](28-coherent-pole/REPORT.md)
connects the original coherent pole to the measured clock.
Two short disjoint waves select a launch. A separate sign test
distinguishes flat states from slow phase rotations. A hidden
quadratic twist shows what a finite list of sectors can miss.

## What operator is being built?

In log position a change of scale is a translation. On smooth
waves its generator is \(i\,d/dy\). What changes is the norm
in which the waves are completed. The norm has a real-place
term, correlations at prime-power shifts, and in the zeta sector
two boundary terms. With the appropriate Dirichlet GRH premise
the completion gives one energy per distinct zero ordinate.
The order of a zero is a weight measured by a packet. It need
not equal the dimension of that energy space.

| Starting question | Where to read |
|---|---|
| How are the mixed entries obtained and why is the form positive? | [Theta variation](07-theta-overlap/proof.md), [positivity and its upstream inputs](08-positivity/REPORT.md) and [the arithmetic reference operator](09-dilation/REPORT.md). |
| Can the columns recover magnitude, phase and prime powers? | [Doubling](11-doubling/REPORT.md), [the three-scale loop](12-three-scale/REPORT.md), [index action](13-index-response/REPORT.md) and [superpositions](14-dilation-metric/REPORT.md). The original terminal pairing misses the first test. |
| Can different records be compared? | [Transport](15-record-transport/REPORT.md), [path dependence](16-path-independence/REPORT.md), [adding all primes](17-prime-completeness/REPORT.md). Uniform operator path independence fails. |
| Can one actually move the waves? | [Rational steps, continuous time and the measured clock](18-rational-clock/REPORT.md). The spectral theorem concerns the measured cyclic space. Reading raw finite eigenvalues fails. |
| Which choices can be removed? | [A frame-independent trace and two selection tests](19-unmarked/REPORT.md). An invariant form directly on the original columns has zero doubling overlap. The angular height follows in a specified local comparison class. |
| Where do the poles and different conductors enter? | [One finite vacuum operation](22-zero-mode/REPORT.md) and [an extension to arbitrary divisor amplitudes](25-common-response/layers.md). |
| Can a physical squeeze implement the measured clock? | [Oscillator and digit code](26-grid-code/REPORT.md). The clock is in the state preparation. The physical evolution is independent of it. The [sharp leading cost](26-grid-code/optimum.md) is exponential in inverse state error for a full finite clock. The [fixed observation window](27-local-grid/REPORT.md) permits polynomial resources on the selected packets. |

## Which assumptions actually force the arithmetic?

These implications have different domains. A counterexample on
abstract log waves need not be a counterexample on the lifted
arrays.

| Given | Conclusion |
|---|---|
| Positive form, compact resolvent, free scalar and one real multiplier per prime tower in the odd mod-5 sector | [Not unique](20-prime-rigidity/REPORT.md). Even the first several prime coefficients can vanish. |
| Same real-place speed, exact scalar zero and one real multiplier per tower in that sector | [Positivity forces every multiplier to be one](24-fixed-conductor/REPORT.md). A paper argument uses an Arb interval certificate, without assuming GRH for necessity. |
| Integer masses in the original packet normalization, positive compact model and subcritical coefficients | [A primitive Dirichlet sector is forced](21-integer-masses/REPORT.md), including the conductor and pole convention. This does not derive integrality from the lift. |
| Shared unit-disk multipliers at arbitrary powers, the full zeta pole, positivity and a pure point zeta sector | [All responses and the zeta scalar are forced](25-common-response/REPORT.md). With no scalar, positivity alone suffices. Existence implies RH for zeta. |
| Canonical angular height, common divisor amplitudes and the layerwise pole operation | [A positive discrete zeta limit forces ordinary motion at every prime](25-common-response/layers.md). Tightness of the diagonal correction at bounded primes can replace discreteness. |
| Unknown pole, unit-disk responses in zeta and zero scalar | [One completed-zeta sign test](28-coherent-pole/test.md) forces every response. On the [original coherent layers](28-coherent-pole/geometry.md) this selects the entire amplitude vector up to phase. |
| Unrestricted coherent layers and a prescribed finite list of positive discrete sectors | [A hidden quadratic conductor](28-coherent-pole/twist.md) defeats this test under the respective GRH assumptions. A [single outer layer](28-coherent-pole/boundary.md) or [one digit of height averaging](28-coherent-pole/refinement.md) suffices for the sign criterion. |

The [higher-degree question](23-higher-degree/REPORT.md) is separate
and **provisional**. Raising a fractional-mass model to clear its
denominators also changes its degree. A proposed variant uses
unitary Euler polynomials. Both require expert scrutiny. None
of the operator results uses this implication.

## What remains to establish

* Derive the locality and dispersion assumptions selecting the
  angular height from independent geometry of the original
  modules, or give a counterexample to that selection. The
  invariant trace keeps a family of operations correlated with
  the columns. It does not construct an automorphism-invariant
  metric on the same columns that passes the doubling test.
* Decide whether positive pure point limits in every primitive
  sector, with the original coherent measurement and the same
  layer vector, rule out all hidden twists and scalar escape.
  The counterexample for each finite list depends on the list.
* Control the constants in the fixed-window construction. In
  the first three-packet benchmark the [short taper](27-local-grid/short.md)
  cuts log length from 614.4 to 19.2 at 768 cells, before digit
  projection. The separate [reduced code](27-local-grid/reduced.md)
  lowers the asymptotic register cost but incurs appreciable
  error at that resolution. Establish practical constants, a
  digit lower bound and the sharp logarithmic power in the
  packet excitation bound.
* Independently review the infinite-dimensional arguments, in
  particular the proposed high-degree functions, before treating
  them as established mathematics.

[Reproduce all 26 checks in Beds 19–28](VERIFICATION.md).
The geometric chain cites [pinned declarations](11-doubling/geometry.md).
The papers and finite checks in these beds do not constitute a
fresh Lean build or an execution of an admissible automorphic
chain. Each report separates finite diagnostics, certificate
calculations and limiting claims and gives reproduction commands.
