# Which divisor amplitudes does the coherent pole select?

The question is how to recover a launch from the geometry while
allowing arbitrary complex amplitudes on the denominator layers.
There are two distinct answers. One asks which states a sign test
can exclude. The other chooses a state by maximizing a measured
overlap. The original variation is the one in [Bed 22](../22-zero-mode/REPORT.md)
with a single coherent vacuum operation. It reads the squared
overlap of the divisor state with the flat vector. It can therefore
detect a phase rotating slowly around a long divisor axis.

## The shortest route to a working clock

[Take two disjoint short waves](launch.md). Their combined log
width is below \(\log 2\). No prime displacement joins them and
a scalar multiple of the ordinary metric contributes zero.
The Hermitian mixed measurement in the zeta sector consequently
has just one preferred line up to sampling error. The limiting
gap is at least \(1/2\), from the two vacuum moments.

Maximize this reading in the ordinary coefficient norm. The
resulting launch is within \(O(P^{-1/5})\) of flat up to phase,
enough to use it in [Bed 18's growing Hamiltonian calculation](../18-rational-clock/spectrum.md).
Under the corresponding Dirichlet GRH, resolvent convergence
and the spectral readout survive. No zeta zero list enters
the maximization. It is an added variational rule. Its success
depends on the coherent pole variation and does not derive that
choice from the terminal metric.

## What positivity alone can force

[One completed-zeta test](test.md) has nonnegative spectral
weight and a strictly negative inverse transform at every
positive prime-power displacement. It cancels the entire
ordinary response by a contour shift, including possible
off-line zeros. The sign certificate is a polynomial with
positive integer coefficients after shifting by 12.

Allow complex multipliers of modulus at most one independently
at all prime powers. At zero scalar drift, positivity forces
every multiplier and the pole strength to be one. The pole
strength can even start as an unknown real number. With
\(0\le\kappa\le1\) and scalar \(b\), a necessary inequality
is \(b\ge 50(1-\kappa)/g(0)\), with \(50/g(0)\) approximately
1.10252. Full positivity of the selected zeta form would itself
imply RH. This is a converse.

On the lifts one can test much less than full positivity. Use
compact truncations of a **single explicit wave** formed from
the ordinary Gaussian theta series. Take records to infinity
first, then increase the truncation length. The following
claims need the pinned lifting inputs, with no GRH for selection.

| Choice of finite measurement and inputs | What selects the flat line up to phase |
|---|---|
| Original coherent variation, arbitrary divisor amplitudes | [One short scalar calibration and a nonnegative limiting theta reading](geometry.md). Together they are equivalent to flatness and vanishing scalar drift. |
| Original variation, vanishing weighted mass on the last layers | [The theta reading alone](boundary.md), with a sign penalty of at least \(42/5\) per unit of squared orthogonal mass in the limit. Leaving one outer layer free at every prime suffices. |
| Changed variation, arbitrary divisor amplitudes | [Average the height over one unresolved valuation digit](refinement.md). The theta reading alone suffices and the leading eigenvalue is separated by at least \(42/5-o(1)\). Averaging to all depths gives \(50-o(1)\). |

In the last row the height changes only where a residue is zero
on some local axis. The prediction on those unresolved classes
is extra information relative to a finite subgroup order. The
infinite average is uniquely selected by consistency under
uniform refinement and a growth condition. The same choice had
appeared as a comparison integral in [Bed 11 (S1)](../11-doubling/sampling.md).

## Why a finite set of character tests can be fooled

[The hidden quadratic twist](twist.md) uses the **original**
height and coherent measurement with unrestricted layers.
Choose a prime \(l\equiv1\bmod4\) outside all the tested
conductors. A single common divisor vector can make the limiting
form in each of those sectors the mixture
\[
                  (1-\theta)E_\chi+\theta E_{\chi\psi_l}.
\]
Thus under the corresponding GRH every sector on any prescribed
finite list can be positive with compact resolvent while the
layers remain far from flat. The hidden prime supplies a
conductor change through scalar mass at new primes. With
\(l=13\), conductors 1, 5 and 7 all pass. An additional quartic
sector at 13 has a continuous component of strength
\(\theta\log13\). Whether simultaneous pure point tests at
**every** conductor suffice remains open here.

A second example at 5 has zero scalar and mixes a character
with its conjugate. It exhibits the need to tie prime powers
in [Bed 24](../24-fixed-conductor/REPORT.md). The
[layerwise operation](../25-common-response/REPORT.md) protects
the pole against these examples, at the price of losing the
coherence information that selects the vector itself.

## Reproduction and limitations

Run from the root with Python, NumPy, SciPy and mpmath.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/28-coherent-pole/checks/sign.py
python3 -B beds/28-coherent-pole/checks/coherence.py
python3 -B beds/28-coherent-pole/checks/boundary.py
python3 -B beds/28-coherent-pole/checks/twist.py
python3 -B beds/28-coherent-pole/checks/launch.py
~~~

* [Polynomial signs and contour normalization](checks/sign.out).
  The signs are exact. Independent numerical inverse transforms
  and contour checks agree within \(6\cdot10^{-11}\).
* [Compact theta wave](checks/coherence.out). With a single
  winding of phase on the 2-axis at 1,048,576 layers, the
  ordinary motion error is 0.000977 and the signed reading is
  \(-49.99985\). The flat control gives \(+0.00015\).
* [One-layer gap](checks/boundary.out). Rational arithmetic
  verifies the constants of (13)–(16).
* [Twist controls](checks/twist.out). Direct finite tensor
  contractions, separate blocks of new primes and a check of
  772 prime-power responses across four sectors.
* [Launch selection](checks/launch.out). Two small bases at
  comparable level sizes give quite different results. At
  about 1.5 million labels the mixed launch distances are
  0.00585 and 0.31122. The larger base misses the common
  numerical targets.

These are paper arguments and local checks. The finite arrays
are synthetic. No full admissible chain was run and no Lean
rebuild or independent specialist review of this bed is claimed.
