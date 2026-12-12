# Path independence on marked lift records

**[Test 5b](../10-lift-tests/REPORT.md#5b-does-the-route-through-the-records-matter)
holds asymptotically on fixed packet inputs.** Exact equality fails
even on the first packet. On the full marked spaces there are
admissible forward diamonds with operator discrepancy bounded
away from zero, and increasing sequences with unbounded products.
There are also cofinal families with uniformly bounded products
and even asymptotic operator agreement.

Use exactly [Bed 15's pointed transport](../15-record-transport/geometry.md),
its positive mass factors and \(\chi(2)=i\) modulo 5. We assume
Bed 11's pinned inputs. [The composite](paths.md) follows every
individual parent, keeping every intermediate window test. Changes
of successful seed, rows, place or twist cancel at intermediate
vertices with consistent markings. The \(2,3\) and \(3,2\)
subdivisions agree exactly with \(6\) as cell identities. We give
actual four-record realizations. No coefficients are recovered
or re-encoded between legs.

## Packet score

On a fixed finite space of Bed 14 packets with positive reference
Gram let \(m\) be the least depth visited and take \(m\to\infty\).
For the three maps \(P_2=T_{R'A}T_{AR}\),
\(P_3=T_{R'\mathsf B}T_{\mathsf B R}\), \(P_6=T_{R'R}\),
for all admissible choices with distinct primes on each edge,
\[
 \max_{a\ne b}\sup_{G(f,f)=1}\|(P_a-P_b)V_R f\|_{+,R'}
                 =O_{F,N}(m^{-N})\qquad(N>0).
\]
On scales \(1,2,3\) in \([1,12)\) the maximum is
**below \(10^{-12}m^{-4}\)** without a GRH assumption. These same bounds
hold for **any lengths** on strictly depth-increasing paths, with
no relative growth condition on the level primes. The errors
are summable over successive starting depths, uniformly over
later common endpoints. [Proof and constants (4)–(10)](packets.md).
The full derivative cost of each increment uses its own finite
conductor. The endpoint quadrature is paid once. Signed pairings
on the supported windows converge at \(O_F(1/m)\).

* [Unordered paths](groups.md) include all three-leg paths and
  growing diagrams under an extra size condition met by the
  fixed-exponent existence construction.
* On a cofinal chain with \(k'\ge k^2,\ P'\ge P^{16}\),
  [arbitrary walks](walks.md) including any number of returns
  have packet error \(O_F(P_{\min}^{-1/5})\), where \(P_{\min}\)
  is the smallest prime visited. On rational windows loops based
  at their minimum are exactly the identity with exact masses.

## What changes off fixed packets?

* [Product criterion (11)](stability.md) characterizes stability
  and path agreement by counts of repeated exponent residues
  for \(k'\ge k,\ P'\ge P^{16}\). Products are uniformly bounded
  on the faster chains above. When both side lengths divide
  their successors, the operator path error is \(O_W(P_R^{-2})\).
  [Individual positive norms](norms.md) nevertheless exceed
  \(1+\eta_W\) eventually on every strict depth increase for
  windows of ratio greater than two. Multiplying them would
  give a divergent bound.
* [A genuine diamond (18)–(23)](defects.md) separates two routes
  by \(\sqrt2+o(1)\) in terminal norm on a normalized Bed 14
  difference for ordinary unit input. This witness alone gives
  a positive operator discrepancy of at least \(\sqrt2/11-o(1)\).
  The transported six columns retain inertia \((5,1)\) on the
  faster chains, and even a difference of routes sees the negative
  direction. Smaller depth increments can give unbounded norms
  on the same normalized tests.
* [Varying the phase across divisor layers (30)](phases.md)
  strengthens the lower limit to **at least \(\sqrt2\)** for
  the two-leg route through \(A\) versus the direct route in
  that diamond. In general take any strictly depth-increasing
  triple with layer counts \(l,L,H\) at 2 or 3. If \(l\nmid L\),
  the squared positive operator discrepancy is at least
  \(2(1-L/H)-o(1)\), with no prime separation assumption.
* [Local indices (24)–(26)](integrality.md) distinguish endpoint
  clearing from integrality at every step. Exact masses cost
  \((\log P')/4\) per live coordinate at a new larger prime.
  The Bed 15 unit alternative clears the raw marked modules and
  preserves the forward limits but can contract repeated loops
  to zero. [A unit fixed once per record (29)](integrality.md#units-chosen-once-per-record)
  gives zero finite-place cost on the raw modules even for route
  differences, preserves exact return identities and costs only
  an endpoint factor. Each product scalar has degree at most 64.
  External packet clearings and other infinite embeddings still
  carry costs.

There is no assertion of a canonical unmarked bridge, a positive
signed metric on joint spans, or uniformity on growing packet
spaces. For general reference positivity use Bed 14's hypotheses.
Unrestricted unordered paths through all admissible records outside
the stated classes, and a general operator criterion without prime
separation, remain open for these maps.

## Reproduce

From the repository root with Python 3.10+, NumPy and SciPy run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B beds/16-path-independence/checks/finite.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/16-path-independence/checks/layers.py
python3 -B beds/16-path-independence/checks/walks.py
~~~

[Finite diamonds](checks/finite.out) independently reproduce the
Bed 10 scores with full spectral absolute values and test an
unscaled window at prime 921601. [Layer checks](checks/layers.out)
include rational bounds, sparse sums, phase counts and the negative witness.
[Walk checks](checks/walks.out) use integer parent tests through
an 8192-step loop and check prefix indices, unit drift and its
removal with a unit at each vertex.
These are synthetic or integral-model diagnostics. The admissible
record conclusions are paper proofs. No full automorphic chain
was evaluated and Lean was not rebuilt.
