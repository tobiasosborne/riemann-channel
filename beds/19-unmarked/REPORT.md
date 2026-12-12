# What can be made intrinsic?

**Split verdict.** A metric on the original good forms that is
invariant under all changes of level frame fails the very first
doubling test. The mixed entry is identically zero. There is an
exact way to remove the selected seed, plane, place and twist from
the **measurements**, by using an invariant family of maps on the
lift. Within a specified class of local measurements, a one-orbit
variance experiment then fixes the angular prices. A second
experiment removes the scalar. The resulting cyclic Hamiltonian
has all the limits of [Bed 18](../18-rational-clock/REPORT.md).

This is conditional on the same pinned geometry and existence
results as Bed 17. The sign and discrete spectral interpretation
use GRH for the selected character as in Bed 18. The obstruction,
trace identities, price experiment and fixed-packet coefficient
tests need no zero-line assumption.

## The setting

Retain the finite level group acting through the actual lift,
the integer level data, terminal forms, integral intersection and
complex structure. Allow the group to conjugate all operations.
In the modulo-5 example specify one of the conjugate order-four
sectors. Algebraic orientation is an input. An unoriented
construction can keep the pair.

| Question | Result |
|---|---|
| Can an invariant metric on the same columns mix disjoint orders? | [No](geometry.md#a-sharp-obstruction-on-the-original-columns). The normalized overlap misses by \(0.751656\ldots\). Even approximate invariance has a mixed defect of at least \(0.564146\ldots\) in the limit at the target speed. |
| Can both the state and the measuring operator change frame together? | [Yes](geometry.md#the-full-multiplicity-space-supplies-matrix-units). The entire joint eigenspace supplies matrix units. The normalized trace gives each pairing on every successful frame, including the full absolute derivative used for errors. |
| Can this live in tensors of the original representation? | [Yes](geometry.md#a-tensor-realization-with-no-independent-frame-coordinate), with a potentially very large tensor order. No small integral cost is proved for this realization. |
| What fixes the height in a local real and finite comparison? | [A variance identity](height.md#a-variance-identity-before-the-fourier-operation) on the denominator copies of just one numerator. The unique minimum gives every prime price, including the conductor, at every fitting record. |
| Must the amplitudes on the divisor box be flat? | [No for the limiting entries](packets.md#dropping-exact-agreement-between-layers). One ordinary motion test at each prime forces every off-diagonal coefficient even for correlated complex amplitudes. A scalar can escape through new primes. |
| How can that scalar be detected? | [Disjoint returns](packets.md#the-scalar-is-observable-from-recurrences) distinguish it. For the canonical amplitudes a [finite calibration](calibration.md) also tolerates arbitrary common drift of the measurement at every record. |

## Why the trace works

Moving the apparatus alone and averaging washes out the signal.
Instead, at each successful frame use the projector onto **all**
possible seeds with the specified central character and zero
modulation. Translate that projector, retaining its input. This
gives operators on lifted forms. Multiply the output against the
rotated meter in the same frame and take the normalized trace.
The answer is identical in each component. The product of these
families is a matrix algebra. Its column ideal replaces the
pointed seed spaces used in Bed 15. Even when the dimensions of
the seed spaces at two records differ, the labelled incidence
acts on the ideals. No map of the unpointed original spaces of
forms is asserted.

## What selects the remaining choices

The local comparison postulates that changes of real length
depend on the ratio, finite changes depend on the isomorphism
class of an index step, and successive changes add. The logarithmic
time unit is fixed on the real axis. Within that class take an
ordinary unit superposition of the copies of \(m=1\). If the price
of a prime step is \(w_p\), its squared dispersion before rotation
is
\[
       \frac1{12}\sum_{p\mid B}
       ((1+v_p B)^2-1)(w_p-\log p)^2 .
\]
This singles out the Bed 11 angular height. If prices are fixed
across records, even sublinear standard deviation in depth suffices.
Bounded standard deviation for changing prices preserves the
spectral convergence estimates.

Use the unit character rule, simultaneous sign symmetry, counting
on the intermediate lattices, and all fixed compact envelopes.
This defines the sector without a particular launch. In the limit
any cyclic probe generates the same space. For the finite readout
the Bed 18 probe is one option. The optimal scalar can be measured
with smooth compact waves modulated on a mesh in \([-1,1]\).
At least one such frequency eventually lies in a fixed gap.
The smallest measured quotient recovers the offset to every
inverse power of the probe length. The experiment is blind to
where the gap is.

**Limits of uniqueness.** The choice to compare local lengths
and subgroup indices, to minimize layer dispersion, to use the
parameter order before reduction and to work on fixed smooth or
BV profiles is explicit. The group alone does not demand these
rules. The result gives natural observables and a conditional
selection principle. It leaves open a derivation of those
physical principles from an unmarked automorphic module.
[Bed 20](../20-prime-rigidity/REPORT.md) tests how far positivity
and compactness alone can go. [Bed 21](../21-integer-masses/converse.md)
uses a different selection principle involving integer masses.

## Checks

From the repository root with Python, NumPy and SciPy run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/19-unmarked/checks/frames.py
python3 -B beds/19-unmarked/checks/layers.py
python3 -B beds/19-unmarked/checks/calibration.py
~~~

* [Frames](checks/frames.out) uses synthetic finite representations
  with rank-two seed spaces, a rotation interchanging the two seed
  directions and two invariant terminal forms. It verifies matrix
  units, finite deformations, the full absolute derivative and the
  tensor Gram. At \(P=37\) a disjoint entry of magnitude 0.06390728
  vanishes to within \(10^{-11}\) under the unpaired group average.
* [Layers](checks/layers.out) checks all nonzero angular labels
  at \(P=6301,259201\), compares orbit variances and graph gaps,
  and builds the local Fourier matrices directly on up to 117,649
  residue classes. The conductor-5 matrix is the identity in
  units of \(\log5\).
* [Calibration](checks/calibration.out) uses the complete comparison
  integral with changing offsets and two quadrature orders. At
  \(L=12\) an inserted \(0.125\) is read as \(0.12500270\).
  The finite labels and missing-layer errors are omitted from
  that diagnostic. No complete admissible automorphic chain or
  Lean rebuild was performed.
