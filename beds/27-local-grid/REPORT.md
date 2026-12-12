# A finite observation window changes the physical cost

**Result for the packet experiment in test 7.** For a fixed
finite family of compact BV log waves and a fixed time horizon,
one real oscillator and a finite cyclic digit register can
reproduce the normalized matrix elements with polynomial physical
resources in inverse accuracy. The error estimates hold throughout
the time interval, including negative times. Inputs are measured
on the lifts. The proof uses the pinned lifting inputs and the
Dirichlet zero line in the selected sector.

The distinction from [Bed 26](../26-grid-code/optimum.md) is in
which states must evolve correctly. A whole finite unitary clock
has eigenvectors that have to return to their own rays. Here a
packet can move through a padded window. The tests keep it away
from the edges. Other vectors can leave through the edges. No
estimate here simulates every eigenstate of a finite clock.

## What is prepared

1. [Move one cell](window.md#one-row-from-actual-motion) on the
   actual array. Read its correlations at finitely many time lags.
   They determine a matrix with constant diagonals. On a fixed
   interval its limiting smallest eigenvalue is bounded away
   from zero uniformly in the grid, although the bound can be
   very small.
2. [Divide out a sine taper](window.md#remove-a-taper-without-losing-positivity)
   before making a positive extension. Increase its length until
   the finite matrix passes a positivity test. One scalar waveform
   and its translates now have exactly the measured lag entries.
   The support in log position stays bounded as the grid is refined.
3. [Prepare that waveform](physical.md) along the diagonal of
   two position coordinates and replace the second coordinate by
   cyclic digits. A product squeeze shifts the actual waveform.
   There is no need to identify an energy, choose an eigenbasis,
   or place the reference correlation in the preparation.
4. [Split by translation scale](bands.md) to reduce excitation.
   Averages and differences at successively doubled steps preserve
   every correlation in sum. Place the fast, low-mass parts farther
   from the origin. They need the extra radius to tolerate unit
   translations. The slow parts can stay closer in.
5. [Average twice and reduce the code](reduced.md) if the
   target is the stated packet experiment. Discarding components
   with little weight in the tested correlations permits a
   smaller digit register.

## What is bounded

For error of order \(\epsilon\), the log mesh is of order
\(\epsilon^2/\log(1/\epsilon)\). The comparison includes packet
entry error, norm error to the independently encoded translate,
leakage from the whole window code on the tested packets and
residuals of the joint rational shifts and modulations. Any fixed
finite set of rational steps can be included at finite size.

| Requirement | Sufficient physical resources at fixed window |
|---|---|
| Displacement error \(O(\epsilon)\) on the entire window code | [Basic construction](physical.md#2-carry-the-waveform-into-position-and-digits). Excitation and digit levels each \(O(\epsilon^{-6}\log^2(1/\epsilon))\). |
| Displacement error \(O(\epsilon)\) on the tested packets and their motions | [Split construction](bands.md). Packet excitation \(O(\epsilon^{-2}\log^4(1/\epsilon))\), register levels and worst code excitation \(O(\epsilon^{-4}\log^3(1/\epsilon))\). |
| Same packet demand, allowing a different cell Gram | [Reduced construction](reduced.md). Packet excitation \(O(\epsilon^{-2}\log^4(1/\epsilon))\), register levels and worst reduced-code excitation \(O(\epsilon^{-3}\log^2(1/\epsilon))\). |
| Unit translation residual at most \(\epsilon\) on even one state | [Necessary excitation](physical.md#3-quantifiers-matter) plus one half at least \(\pi(1-\epsilon^2/2)^2/(4\epsilon^2)\). |

These count physical resources **after acquiring the measurements**.
The record schedule is very large. No efficient numerical
factorization, state synthesis, error-correcting decoder, uniform
bound in the length of the window, or small practical prefactor
is claimed. Compact support in log position can still mean an
enormous interval in real position.

## Direct tests and a warning about the constants

[The measured-row check](checks/window.out) uses the Bed 18
synthetic level \(B=30,P=153001\). A length-12 scalar sequence
recovers all the extended correlations within \(10^{-9}\).
The second lag is zero in this small example because the step
is nilpotent. It is a check of the procedure only.

A separate diagnostic uses the arithmetic limiting integral on
a log window of length 4.8. For the three reciprocal packets
at scales 1, 2 and 3 it computes all nine entries at 51
times through \(\pm\log3\). Maximum sampled entry error falls
from 0.2750 at 48 cells to 0.03374 at 768 cells. The norm error
and leakage at the latter size are still 0.3561 and 0.2794.
The taper length in log position doubles at every resolution
tested, reaching **614.4**. The eventual uniform bound from (6)
is not visible on these meshes. These measurements precede digit
discretization and do not test an admissible automorphic chain.

[A shorter option](short.md) trades exact agreement on all cells
for a prescribed error on the measured packet translations. At
768 cells it cuts log taper length from 614.4 to **19.2** with
a sampled maximum entry error of 0.03370. It falls back to the
full rule whenever necessary, preserving the asymptotic bounds.
The 32-fold shortening is a result on this example only.

[The band check](checks/bands.out) verifies exact translation
covariance and preservation of complex cross terms on finite
sequences. At 768 cells, matching the translation derivative
budget on one reciprocal packet gives relative position costs
62,830 for equal radii and 17,428 for the scale-dependent radii.
The unconstrained minimum in this comparison is 16,598 by
Cauchy–Schwarz. These numbers omit the common support factor
and the transverse derivative. They are separate from physical
mean excitation.

[The reduced-code check](reduced.md#finite-diagnostic) keeps
92 of 768 directions. The added change in correlations reaches
0.135006 at this size. Small motion error inside a new code is
compatible with substantial changes to the original readings.
This diagnostic uses the full row, separately from the short
taper benchmark.

From the repository root with Python, NumPy and SciPy run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/27-local-grid/checks/window.py
python3 -B beds/27-local-grid/checks/bands.py
python3 -B beds/27-local-grid/checks/short.py
python3 -B beds/27-local-grid/checks/reduced.py
~~~
