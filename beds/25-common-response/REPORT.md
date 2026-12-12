# The principal sector determines the response shared by all characters

**Main result.** Test the action in the zeta sector with the two
[Bed 22 pole terms](../22-zero-mode/REPORT.md) at unit strength.
Allow a complex multiplier in the closed unit disk at **each**
prime power and any real scalar drift. Positivity on compact log
waves and pure point translation spectrum force every multiplier
to be one and the drift to be zero. At zero drift positivity
alone suffices. No integer spectral weights are assumed. If the
multipliers are common to all characters, this single test fixes
the prime response in all of them.

This is a converse with strong hypotheses. The test itself
implies RH for zeta. No positivity proof from the bare lift is
claimed. The odd character alone lacks the nonnegative prime
deficit used here. The result is compatible with the
[Bed 20 counterexamples](../20-prime-rigidity/REPORT.md).

## How the proof works

1. [A short wave in the principal sector](zeta.md) sees a
   nonnegative Dirichlet series after taking real parts. Bounded
   motion and the exact pole terms force a power saving for its
   mean square error. The same transform rules out any zeta
   zero to the right of the line.
2. [A long wave](torus.md) removes the cost of the reference
   zeros on any region with a negative predicted change of
   density, extending [Bed 24](../24-fixed-conductor/rigidity.md).
   This gives a sharp scalar bound. Different prime phases can
   be minimized independently. All the changes together must
   then be absolutely summable in the measured units.
3. Such a change adds a continuous spectral density. Pure point
   motion forces that density to vanish. The proof also gives
   this conclusion in a single nonprincipal sector under its
   GRH if the power saving is separately available.

## An implementation and a second criterion

[The layer construction](layers.md) measures both moments within
each denominator layer and sums the pairings. It agrees exactly
with Bed 22 on its flat packets and protects the pole coefficient
from arbitrary correlations of the amplitudes. The price is up
to one rank-one operation per layer per seed. The full operator
bound is unchanged.

With the canonical angular height and a common encoding across
sectors, a positive pure point zeta limit forces the ordinary
prime action errors to vanish, including the scalar defect from
new primes. Alternatively require positivity and that the
diagonal correction is uniformly concentrated on bounded
primes. If a positive limiting scalar survives, at least
**5.719 percent** of it must escape to arbitrarily large
primes. The proof uses the pinned lifting inputs for the
geometric application only.

## Returning to the original coherent measurement

[Bed 28](../28-coherent-pole/REPORT.md) treats the complementary
case of an unknown pole coefficient. It recovers the actual
amplitude vector at zero scalar, and gives a hidden conductor
example when the scalar can drift.

## Checks

From the repository root with Python, NumPy and SciPy run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/25-common-response/checks/blocks.py
python3 -B beds/25-common-response/checks/threshold.py
~~~

* [Denominator blocks](checks/blocks.out) compare flat, cancelling,
  single-layer and correlated states at a synthetic level. At
  conductor one cancellation erases the coherent reading. The
  separate readings all give 0.693177100 against log 2. A second
  test checks 256 shift identities on 1,120 layers.
* [Compact waves](checks/threshold.out) evaluate the arithmetic
  integrals directly. With the first coefficient at 2 deleted,
  the wave on a log interval of length 14 requires a scalar
  of at least 0.96881, or 98.83 percent of the sharp 0.98026.
  The two-power control shows why minima are taken once per
  prime. These are floating-point diagnostics. Neither a full
  automorphic chain nor a Lean rebuild was performed.
