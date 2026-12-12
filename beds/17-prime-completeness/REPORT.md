# Prime completeness on marked theta lifts

**[Test 5c](../10-lift-tests/REPORT.md#5c-can-the-records-incorporate-every-prime)
holds with specified refinements.** Every fixed compact packet
family eventually sees the full modulo-5 arithmetic form. Every
fixed positive integer dilation eventually acts on fitting inputs
with vanishing error in the full \(1+|D|\) norm. Adding 13 then 17,
adding 17 then 13 and transferring directly to a common genuine
record agree asymptotically on fixed packets. There are cofinal
sequences with summable errors and paths of growing length.

**Uniformity has a limit.** With unrestricted changes of prime
support, even the positive state and path errors of a single fixed
packet can be arbitrarily large for these transfers. [The counterexample](limits.md#why-the-endpoint-qualification-matters)
uses new primes in a short multiplicative interval in one residue
class. The signed pairing on the original window still converges.
[A single cofinal sequence](long-paths.md) exhibits the failure
even when each step adds at most one requested prime and one
auxiliary prime. The one-step errors are summable, yet products
along some uninterrupted stretches have unbounded errors.

This is a paper proof using Bed 11's [pinned declarations and
geometric argument](../11-doubling/geometry.md) at upstream
`72fead102f663d5c7a407964a13dc0cf9d977207`. General strict
positivity of the reference on independent packets uses Dirichlet
GRH for this character as in [Bed 14](../14-dilation-metric/signs.md#1-strict-positivity-of-the-target-on-fixed-spans).
The signed estimates, ordinary-input norm estimates and the six
benchmark packets require no GRH assumption.

## The construction and the first missing prime

Keep the marked seed and four rows, \(\chi(2)=i\) modulo 5,
the angular height, scalar and coset adjoints of Beds 11–14.
At each record write \(Q=q_0d,\ k=\mathtt{towerExp}+6,\ B=Q^k\),
\(P\) for the chosen level prime and \(S\) for the prime support
of \(Q\). Order by base divisibility and strictly increasing
depth and level prime. [Actual common successors](records.md)
exist by incorporating the **whole** preceding bases in the
next \(q_0\), choosing a new auxiliary prime in the required
class and only then applying the data existence theorem. Its
threshold can depend on the parameters. The data inequalities
give \(\log Q\le2\log k\) and \(B\le P^{10^{-6}}\) uniformly
after existence.

Starting at \((18480,9239)\), take \((2219577360,5548943399)\)
for the first extension. The [four parameter pairs](records.md#an-explicit-diamond)
give a common target containing the three original and intermediate
auxiliary primes and its own. For an ordinary unit packet \(f\)
on an interval joined to its 13-fold dilate only by 13, the new
mixed term in slot \((f,U_{13}f)\) is
\[
                        +i\log(13)/\sqrt{13}.
\]
The old \(S_{13}=0\). At the extended base the action error is
\(O_F(k^{-1/2})\). [The calculation](packets.md#first-new-prime-and-compositeness-tests)
gives the following limiting changes in the first row for
\(f(y)=\sqrt{301}\,\mathbf1_{[1,301/300)}(y)/y\).

| scale | 13 | 17 | 169 | 221 | 289 |
|---|---:|---:|---:|---:|---:|
| added entry | \(i\log(13)/\sqrt{13}\) | \(-i\log(17)/\sqrt{17}\) | \(\log(13)/13\) | 0 | \(\log(17)/17\) |

The two actions compose exactly to \(S_{221}\) at the join.
The reference form on the six test intervals dominates \(0.9 I\)
in ordinary coordinates, including when either increment is omitted.
On the prescribed six-packet span [both maximum state and path scores](limits.md#the-diamond-old-indices-and-old-windows)
are below \(10^{-12} k_{\rm start}^{-4}\) at every realization
of the explicit diamond, using the reference unit ball. The 13
action error at the corresponding vertices is below
\(100/\sqrt{k+1}\) on fitting inputs in that test.

## What converges

* [Single records (5)–(7)](packets.md#quantitative-estimates)
  give signed error \(O_F((1+\log k)/k)\) and full positive
  action error \(O_{F,n}(\sqrt{(1+\log k)/k})\) on the directed
  tail containing all primes below the window ratio and all primes
  in \(n\). Fix the window, functions and indices first. No
  uniformity in packet resolution is used.
* [The transfer (8)–(10)](arrows.md) repeats old divisor chains
  and follows the old numerator offset modulo \(aB\) in the
  block containing the new real sample. It uses a pointed seed-line
  map and actual lifted translate projections and shifts. With
  \(M\) the divisor count and \(\mu=\varphi(B)/B\), the factor
  is \((P/P')^{1/4}\sqrt{M\mu/(M'\mu')}\). Dropping density
  preserves telescoping but gives the wrong state. No packet
  coefficients are recovered. Changes of consistent intermediate
  markings cancel.
* [Products (13)–(19)](paths.md) act on every intermediate
  output. For pure paths the positive state bound is
  \[
       O_F\left(\sqrt{b(S_{\rm end})}
                  \sum_{j\in\pi}P_j^{-1/5}\right),\qquad
       b(S)=1+\sum_{p\in S}\frac{2\log p}{\sqrt p-1}.
  \]
  Add two bounds for a route comparison. Commutation with fixed
  supported actions on one transfer costs
  \(O_{F,n}(\sqrt{b(S_{\rm end})/k_{\rm start}})\).
  Compare an index only after it becomes available. The signed
  form comparison for pure transport holds without relative
  growth conditions. [Equation (20)](limits.md) preserves old
  supported overlaps and retains the actual new prime sum on
  larger windows.
* [A cofinal sequence](limits.md#sequences-long-paths-and-order-of-limits)
  incorporates \(j!\) successively, with \(k'\ge k^2,\ P'\ge P^{16}\).
  Successive errors are summable. Even the supremum over all
  increasing subpaths within the next \(\lfloor\sqrt{k}\rfloor\)
  stages, including any fixed total supported action, costs
  \(O_{F,n}(k^{-1/4})\). Pure paths can extend through
  \(\lfloor P^{1/4}\rfloor\) stages with summable error.
  [The lower bound (28)–(30)](long-paths.md) shows that the
  square-root dependence on the endpoint factor \(b(S_{\rm end})\)
  is necessary in general with the preceding records fixed.
  In particular one-step summability alone gives no uniform
  comparison with all future endpoints.
* [Local indices (24)–(27)](costs.md) account for \(\mu\)
  at every prefix. Exact mass costs \((\log P')/4\) per live
  coordinate at the new level prime. A unit chosen once per
  record gives zero transport cost on raw marked modules, also
  for differences, with relative change at most \(3/P_{\rm start}\)
  and product scalar degree at most 64. External packet clearings,
  action indices and conjugate sizes remain separate.

These conclusions concern marked spans. They give no canonical
map of full twisted modules, positivity on joint residual spans,
or action of all rational ratios.

## Reproduce

From the repository root with Python 3.10+, NumPy and SciPy run

~~~sh
python3 -B beds/17-prime-completeness/checks/records.py
python3 -B beds/17-prime-completeness/checks/arithmetic.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/17-prime-completeness/checks/rotation.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/17-prime-completeness/checks/finite.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/17-prime-completeness/checks/support.py
python3 -B beds/17-prime-completeness/checks/long_paths.py
~~~

* [Record certificates](checks/records.out) use integer order
  witnesses. To reproduce the final source-marker line too,
  pass the pinned GitHub source tarball as the optional argument
  to `records.py`. [Arithmetic checks](checks/arithmetic.out)
  verify exact rational valuations, masks and residue propagation.
* [Local transforms](checks/rotation.out) test the angular
  corrections at 5, 13 and 17 and the two-prime cancellation.
  Small level FFTs check the actual label action at 13.
* [The smaller diamond](checks/finite.out) diagonalizes the
  full even sector at \(P=6301\), including 419 negative modes,
  and checks both commutators and routes with actions.
  [The 13 and 17 diamond](checks/support.out) uses 8,800 signed
  pairs at \(P=4884101\). It scores all six comparisons on the
  Bed 12 reference unit ball using the full derivative moments
  and cross-checks a complex superposition by direct FFT.
* [Long path controls](checks/long_paths.out) check the agreement
  of the first two divisor and offset assignments under intermediate
  refinements. A separate model integral tests the sign and size
  of the new prime contributions on a signed step function.

The FFTs and spectral scores are floating-point diagnostics on
synthetic levels outside the admissible size range. They do not
evaluate a full automorphic chain. Lean was not rebuilt.
