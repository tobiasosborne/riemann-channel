<a href="https://github.com/tobiasosborne/riemann-channel/raw/refs/heads/master/index.html"><img src="design/readme/cover.png" width="100%" alt="Riemann Channel. Can a change of scale tell us where the zeros of an L-function lie? The drawing joins each of 257 labels to its double. A red orbit returns to 7 after sixteen steps."></a>

<p align="center">
  <a href="https://github.com/tobiasosborne/riemann-channel/raw/refs/heads/master/index.html"><strong>Interactive essay ↓</strong></a> &nbsp; · &nbsp;
  <a href="summary/summary.pdf"><strong>Illustrated guide</strong> · 8 pages</a> &nbsp; · &nbsp;
  <a href="paper/paper.pdf"><strong>Research paper</strong> · 24 pages</a> &nbsp; · &nbsp;
  <a href="beds/RESEARCH.md">Notebook</a>
</p>

Place a wave between 1 and 2. Double its width and move it to the interval from 2 to 4. The two waves now touch at just one point. Their ordinary overlap is zero.

Give the measurement an echo at each prime power. At doubling, two echoes survive. The primes 2 and 3 contribute opposite quarter turns in the order-four character modulo 5. The resulting normalized overlap has magnitude **0.751656**.

**Riemann Channel** asks how much of this arithmetic can be recovered from the geometry of a moving wave. The movement is simple. On a logarithmic scale, doubling is a translation. The hard part is deciding which overlaps to measure.

## Start with the experiment

[Download the interactive essay](https://github.com/tobiasosborne/riemann-channel/raw/refs/heads/master/index.html) and open it in a browser. It works offline. If you have the repository, open [index.html](index.html) directly.

1. **Move the wave** to scale 2 and open *What adds up to this?* Reverse the character. Watch which part changes sign.
2. **Refine the clock** from 41 to 451 states. Magnify the six errors against independently located zeros.
3. **Wind the phase** once over 1,024 layers. Neighboring copies almost agree, yet the average arrow disappears.
4. **Mix in a hidden character** modulo 13. See why tests at 1, 5 and 7 all miss it.

<a href="summary/summary.pdf"><img src="design/readme/summary.png" width="100%" alt="Three pages of the short guide showing the multiplication diagrams, disjoint waves and the vanishing mean of a full turn."></a>

*The illustrated guide* &nbsp; [PDF](summary/summary.pdf) · [Download HTML](https://github.com/tobiasosborne/riemann-channel/raw/refs/heads/master/summary/summary.html) &nbsp; / &nbsp; A first reading without the operator theory.

## The results worth following

**A clock from one launch.** The finite shift runs off the edge. All its eigenvalues are zero. Record the overlaps of a single pulse with its successive translates, and the measurements give a sequence of Hermitian matrices. Under the [lifting inputs](beds/11-doubling/geometry.md) and Dirichlet GRH in the chosen sector, the [extended resolvents converge in Hilbert–Schmidt norm](beds/18-rational-clock/spectrum.md). Each distinct zero height has one energy direction. Its weight records the order of the zero.

The [finite experiment](beds/18-rational-clock/checks/spectrum.out) assembles the clock before looking up comparison zeros. In the 451-state run the largest of six absolute discrepancies is **0.000195**. This experiment evaluates the complete arithmetic integral directly. It omits the finite sampling of a lifted automorphic chain.

**Two short waves select the starting state.** Put them closer than the first possible prime echo, with disjoint supports. A scalar change in the metric drops out. In the specified coherent measurement the two pole terms [pick out the aligned layer vector](beds/28-coherent-pole/launch.md) with a limiting gap of at least **½**. The rule selects a state once the measurement has been chosen.

**A single sign test detects every prime power.** In the zeta sector, at zero scalar drift, [positivity forces every contractive response and the pole strength to be one](beds/28-coherent-pole/test.md). The necessity argument uses an integer polynomial identity and requires no hypothesis on zero locations. Existence of the positive ordinary form would itself imply RH.

**A finite list can be fooled.** Allow drift and a common preparation can [hide a quadratic twist](beds/28-coherent-pole/twist.md) beyond any prescribed list of conductors. Assuming GRH in the relevant sectors, each tested clock is positive and discrete. The missed conductor exposes a continuous component.

> Can a single preparation pass every primitive character at once while still giving the wrong arithmetic?

<a href="paper/paper.pdf"><img src="design/readme/paper.png" width="100%" alt="The research paper, with its tripling frontispiece, arithmetic form and two-wave selection argument."></a>

*Dilation, arithmetic overlaps and the measured clock* &nbsp; [PDF](paper/paper.pdf) · [Download HTML](https://github.com/tobiasosborne/riemann-channel/raw/refs/heads/master/paper/paper.html) &nbsp; / &nbsp; Equations, proof outlines, counterexamples and live links to the longer derivations.

## Follow the research

The 28 numbered studies are called *beds*. Each preserves a question, its assumptions, the calculations and the failures that changed the next experiment.

| Question | Entry points |
|---|---|
| Where did this begin? | [Hecke walks](beds/03-hecke-walk/REPORT.md) · [What two cutoffs lose](beds/05-two-cutoff/REPORT.md) · [November discussion](beds/06-stepanov/discussion.md) |
| What is the operator? | [Arithmetic dilation](beds/09-dilation/dilation.md) · [Seven tests for a lift](beds/10-lift-tests/REPORT.md) · [What a phase loop measures](beds/12-three-scale/REPORT.md) |
| Which geometry survives? | [Comparing records](beds/16-path-independence/REPORT.md) · [Including all primes](beds/17-prime-completeness/REPORT.md) · [Removing seed choices](beds/19-unmarked/REPORT.md) |
| What forces the prime weights? | [Compactness fails](beds/20-prime-rigidity/REPORT.md) · [Integer masses](beds/21-integer-masses/REPORT.md) · [Exact conductor](beds/24-fixed-conductor/REPORT.md) · [Common response](beds/25-common-response/REPORT.md) |
| Can an oscillator do it? | [Sharp exponential cost for a whole clock](beds/26-grid-code/optimum.md) · [Polynomial cost for selected waves](beds/27-local-grid/REPORT.md) |
| Where is the frontier? | [The coherent pole](beds/28-coherent-pole/REPORT.md) · [Open problems and research map](beds/RESEARCH.md) |

## What has been checked

These are AI-assisted mathematical research notes. The spectral identification takes GRH as input. The [positivity argument](beds/08-positivity/inputs.md) draws on extensive upstream results. This repository does not claim an independent Lean rebuild, a numerical run of a full admissible chain or an independent proof of GRH. The [higher-degree implications](beds/23-higher-degree/REPORT.md) remain provisional and play no role in the clock construction.

- [Reproduce the 26 recorded checks in Beds 19–28](beds/VERIFICATION.md). The notes distinguish exact certificates, floating-point diagnostics and paper proofs.
- [Design, sources and build instructions](DESIGN.md). The two PDFs, interactive essay and README plates all start in HTML.
- [Earlier notebook](deprecated-2026-11-12/HANDOFF.md). The frozen archive has its own review history and open questions.
