# Transport between two marked lift records

**[Test 5a](../10-lift-tests/REPORT.md#5a-transport-between-two-records)
holds on the marked data.** Both errors go to zero for every pair
of admissible Bed 11 records with different level primes as
\(\min(k,k')\to\infty\). This includes changes of \(k,B,P\)
with no relative growth requirement. To link the two level actions
we identify one chosen seed vector with its counterpart in the other
record. We assume Bed 11's pinned geometric and existence
inputs. The result gives no canonical bridge of unmarked forms or
identification of full twisted modules.

## The map and its errors

At each target translate with signed numerator \(\epsilon m'\) and
denominator \(a'\), repeat the source divisor chains by taking
\(v_p(a)=v_p(a')\bmod(1+v_p(B))\). Put \(b=\gcd(B,B')\).
Take the source block of length \(ab\) containing
\(m'\sqrt{P/P'}\) and within it the numerator congruent to
\(m'\bmod ab\). Copy that coefficient with the same sign and
factor \(\sigma=(P/P')^{1/4}\sqrt{M/M'}\), with zero extension.
Here \(M\) counts divisors. [The incidence](geometry.md) acts on
all marked translates by level projections, root translations and
the pointed line map. It uses no packet basis or arithmetic Gram.

Keep Bed 14's \(J,D\) and \(S=\sqrt2 C_2^*\) with the original
adjoint. Let \(d=4k+1,\ d'=4k'+1,\ q=\lfloor(d'-1)/d\rfloor/d'\).
For any fixed finite space of fitting BV packets as in
[the theorem](theorem.md), take the suprema on the reference unit
ball. With \(m_*=\min(k,k')\) and any fixed \(A>0\),
\[
 \begin{split}
 \|TJ-J'\|_{G\to+}&=O_{F,A}(m_*^{-A}),\\
 \|TSJ-S'TJ\|_{G\to+},\quad\|TSJ-S'J'\|_{G\to+}
       &\le O_F(\sqrt q)+O_{F,A}(m_*^{-A}).
 \end{split}
\]
The extra missing layers are the positive multiples of \(d\) among
the target 2-exponents. The other errors come from moving between
two real meshes. [The full derivative bound](height.md) controls
the finite conductor of those errors even for arbitrarily large
target prime. In particular the norm uses \(1+|D'|\) on **all**
target translates. Measured signed pairings on inputs and genuine
images agree up to \(O_F(k^{-1}+(k')^{-1})\) by (9).

On the three scales \(1,2,3\) in \([1,12)\), the state error is
below \(e=10^{-10}m_*^{-2}\) and the commutator error lies between
\(1.88\sqrt q-e\) and \(28\sqrt q+e\). All ten fitting cells at
resolution 2 satisfy the same bounds with 46 in place of 28.
These benchmarks use Bed 14's unconditional positive reference
bounds. On general fixed spans use positivity as in Bed 14, with
Dirichlet GRH only if needed for that sign. A window of endpoint
ratio at most 13 covers the full arithmetic pairing.

## Stability and costs

* For sufficiently large \(k'\ge k, P'\ge P\) the [forward operator](stability.md)
  is uniformly bounded in the positive norms on **all marked inputs**.
  The reverse operator can grow without bound even on normalized differences.
* [For every admissible pair](all-pairs.md), the actual and intended
  doubled triples transported from the source together have five positive
  directions and one negative direction. For every \(k'>k\) this also
  holds for the two paths of doubling and transport. In a common
  difference direction the variation per unit squared terminal length
  is below \(-0.021\). On the entire marked space the commutator norm
  exceeds \(1/16\) at each such increase in depth. A unit vector
  concentrated on the highest source 2-exponent detects the failure,
  even as the fixed-input error in (8) tends to zero.
* Along \(k'\ge k^2, P'\ge P^2\), available by the same upstream
  lower bounds and existence at sufficiently large integers, the
  [six transported vectors](defects.md) have a minimum variation per unit
  squared terminal length tending to \(-0.136695396\ldots\). The transported normalized
  difference and its target counterpart separate by \(\sqrt2\)
  in terminal norm for ordinary unit input. The negative signed
  direction persists despite convergence on every fixed input.
* [Local indices](integrality.md) are exact on the marked translate
  modules. The raw incidence has unit elementary divisors. The exact
  mass factor costs \((\log P')/4\) per active coordinate at a new
  larger prime. An algebraic unit variant gives zero transport cost
  there and at all finite places with relative real error below
  \(1/P\), allowing increased field degree and conjugate size.
  Packet clearings and the doubling denominator are separate.

## Reproduce

From the repository root with Python 3.10+, NumPy and SciPy, run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B beds/15-record-transport/checks/finite.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/15-record-transport/checks/layers.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/15-record-transport/checks/pairs.py
~~~

[Finite checks](checks/finite.out) build all arrows in both directions
and score full angular derivatives against Bed 10's reference and
norm enclosures. Dense diagonalization at primes 1201 and 1601 tests
the absolute values and all marked inputs on a rescaled window.
[Layer checks](checks/layers.out) verify the benchmark constants by
rational arithmetic and test signed sampling, local conductor
cancellation by direct additive transforms and the six-column masks.
[Pair checks](checks/pairs.out) certify the uniform inequalities and sum
the 2-layers directly for several ways the last copy can end.
The spectral and integral calculations are floating-point diagnostics.
These checks do not execute an admissible automorphic
chain, assert that particular exponents occur or rebuild Lean.
