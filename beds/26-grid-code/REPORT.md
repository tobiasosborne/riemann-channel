# A finite-energy realization of the measured clock

**Test 7, with joint rational displacements.** There is an
asymptotic construction on one real oscillator and one finite
cyclic register. It squeezes the actual physical states by a
fixed product evolution. For every fixed packet family and
bounded time interval it reproduces the normalized arithmetic
matrix elements in the limit, with vanishing stabilizer residuals
and leakage from the encoded clock space. The arithmetic part
uses the pinned lifting inputs and GRH for the selected character.
The physical construction and its error and energy bounds apply
to any given finite Hermitian clock, without these assumptions.

This is an existence result with **very high energy and digit
cost**. The small registers tested here have large errors. No
error-correction guarantee, efficient state preparation or
intrinsic determination of the arithmetic from the stabilizers
is claimed.

## How the state works

Imagine a second position coordinate beside the oscillator.
Concentrate the joint amplitude close to the line where they
agree. Shifting both positions together hardly changes the
state if the envelope varies slowly far from the origin. Opposite
modulations cancel because the positions are close. The real
squeeze and the accompanying digit motion move the envelope
along that line. Log position advances at constant speed.

Prepare the finite clock's orbit along log position, with each
component in a separate strip of the ratio of the two coordinates.
A common squeeze preserves the strip labels. At finite size
replace the second coordinate by normalized cell integrals and
a cyclic array with a skew-adjoint nearest-neighbor generator.
All logical information is in the two physical factors. Neither
factor evolves by a copy of the input clock matrix.

* [The physical proof](realization.md) gives normalized states,
  exact cancellation of the displacement commutator, mean
  excitation, digit dimension and a uniform full-state estimate
  (9). It controls the leakage before compressing to a packet.
* [The input rule](clock.md) projects arbitrary compact waves
  using the actual moved launch and measured derivatives from
  Bed 18. Equation (13) separates physical error, preparation
  error and convergence of the logical clock. No list of zero
  locations enters the code.
* [A lower bound](cost.md) shows that the exponential expense
  has a necessary component. For a literal product squeeze,
  returning one eigenstate to its ray with norm error at most
  \(\delta\) at time \(t>0\) requires mean excitation plus
  one half at least
  \(\exp(t\lfloor1/(2\delta)\rfloor)/(20\sqrt{10})\).
  The condition is stronger than matching one scalar overlap.

## Sharp asymptotic cost

[The sharp bound](optimum.md) adds one unit translation constraint
to the eigenstate argument. At fixed finite clock and horizon
\(T>0\), require full-state error and launch stabilizer residuals
at most \(\epsilon\). If \(E\) is worst mean real excitation
plus one half and \(D\) counts digit levels, then
\[
  \lim_{\epsilon\downarrow0}\epsilon\log\inf E
   =\lim_{\epsilon\downarrow0}\epsilon\log\inf(E+D)=2\pi T.
\]
Unit translation keeps the position distribution away from the
origin. This leaves an effective interval of length half the
log energy for an almost invariant wave. Its best leading profile
is a sine. Higher-order skew-adjoint digit differences attain
the same leading rate for the combined cost. The result concerns
state-norm simulation of a fixed clock. It does not estimate
the growth of the clock needed to resolve arithmetic energies.

[Independent profile checks](checks/optimal.out) at \(T=\log3\)
give 6.9011 and 6.9022 at 4,096 steps against the limiting
6.9028. They also verify the first 16 digit stencils by exact
rational identities.

For the packet experiment alone, [Bed 27](../27-local-grid/REPORT.md)
uses a finite observation window with polynomial physical cost.
It only tests time motion on the specified interior packets.

## Quantitative tests

The [small experiment](checks/physical.out) starts at the same
synthetic level \(B=30,P=153001\) as Bed 18. Its three-time
measurement gives a finite clock with one energy above 2,100.
This is a coarse measurement, with no claim that its eigenvalues
approximate the first zeros. Three input profiles have reciprocal
scales \(1,2,3\) with common factor \(1/6\) to fit the window.

We integrated the physical states using exact polynomial cell
integrals and numerical quadrature in log position. The digit
evolution uses the full cyclic matrix. At the six times
\(\pm\log(3/2),\pm\log2,\pm\log3\), the 784-level register has
worst sampled leakage 0.99929 and maximum packet entry error
0.85360 against this **finite** clock. At launch the two unit
displacement residuals are 1.41600 and 0.98754 in operator norm.
The largest mean excitation on the code is about 1.03 million.
These small tests fail to approximate the desired motion. A
global quadrature with 384 and 768 nodes was also inadequate
for the highest mode. The saved comparison uses 512 and 1,024
panels with 20 nodes in each. It tests agreement on the indicated
times only.

A [rational calculation](checks/resources.out) bounds a different,
much larger construction for **all** three-dimensional clocks
of norm at most 2,200, all \(|t|\le\log3\), and all supported
grid steps of absolute value at most one. For requested error
0.1 it gives shift residual below 0.050, phase residual below
0.051 and full motion error below 0.086. The register size in
that construction is below \(10^{114}\) and mean excitation
plus one half below \(10^{59}\). These are sufficient upper
bounds. We did not allocate such a register.

The script uses \(w=\sqrt{8/3}\sin^2(\pi s)\) on the unit
interval and a normalized \(s^4(1-s)^4\) for the narrow strips,
both zero outside. Only one square-integrable derivative of
the former and three of the latter are used. It bounds the
linear and quadratic mesh errors in (8) separately to save
digits compared with the simple general schedule. The code
assumes a norm bound on the logical matrix. The synthetic
matrix eigenvalues were evaluated in floating point.

## Reproduce

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/26-grid-code/checks/physical.py
python3 -B beds/26-grid-code/checks/resources.py
python3 -B beds/26-grid-code/checks/optimal.py
~~~

The first uses NumPy and SciPy. The second uses only rational
and integer arithmetic for its inequalities. The third uses the
standard library. None executes
a full admissible chain or rebuilds Lean.
