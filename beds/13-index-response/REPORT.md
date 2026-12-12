# Index restrictions on the lifted unit sectors

**Result for [test 3](../10-lift-tests/REPORT.md#3-does-the-geometry-separate-prime-powers-from-composites).**
The frozen variation passes all 20 probes in the limit. There is also
an index action on the actual lifted translates. It uses sublattices
of the integer translation parameters within each unit residue sector,
with an explicit choice of origins. It composes exactly before compression
and asymptotically after compression. Literal restriction of the unsplit
unit-supported numerator function fails at all five tested indices.

We assume the same pinned upstream declarations as
[Bed 11](../11-doubling/geometry.md), with the prescription at 6f57ee3.
No GRH is used. Take any applicable record with \(x\ge e\), any successful
seed and rows and a fixed twist. Put \(k=\texttt{towerExp}+6\ge28\),
\(B=(18480\cdot9239)^k,\ P=\texttt{levelPrime 0},\ h=B/\sqrt P\) and
\(E=10^4B^4(1+\log P)^2/\sqrt P\le x^{-10^{12}}\).
Use \(\chi(2)=i\) modulo 5 and the 36 ordinary normalized reciprocal
cells at resolution 6 on \([1,7)\).

## What the rotation measures

Take the strict upper triangle of
\(A_\infty+(\log5)I-\widetilde G\), with \(\widetilde G\) the original
first variation divided only by the squared terminal seed length.
[Equations (4)–(8)](output.md#strict-upper-triangle-and-maximum-error)
give every entry. In row 6, scaling columns \(6n\le r<7n\) by
\(\sqrt{r(r+1)/42}\) gives limits \(i\log2,-i\log3,-\log2,0,0\)
for \(n=2,\ldots,6\). The maximum absolute complex error satisfies
\[
 \left|\Delta_R-\frac{\log3}{2(k+1)}(3-3^{-k})\right|
    \le\sqrt{41}\,E,\qquad \Delta_R<0.056825 .
\]
The two zero blocks separately have error at most \(\sqrt{41}E\).
In the finite Fourier integral the character at 5 has disjoint frequency
shells, and a single log cannot move both 2 and 3. No scalar is adjusted.

## What acts on the columns

In the parameter of \(X\), use \(L_a=(B/a)\mathbb Z\) for \(a\mid B\).
Write positive numerator magnitude as \(Bl-c\), \(0<c<B,\ (c,B)=1\).
At each sign and offset, restrict the matrix coefficient on \(L_{an}\)
to \(L_a\) when \(an\mid B\). This samples \((an,c,nl)\) at \((a,c,l)\).
[Equations (9)–(12)](restriction.md#1-which-sublattice) implement this
by right translations and spectral selection through the chain. It
preserves the integral translate module. On the full simultaneous
module a scalar \(P\) clears the displayed extension.

Use orthogonal compression in the **unvaried** terminal pairing and
Euclidean operator norm in cell coordinates. The maps converge to
\(T_n\) for every \(n\) on this window. With \(\delta=1526h/(1-14h)\),
the product defects for \(2,2\), \(2,3\) and \(3,2\) differ respectively
from \(1/(2(4k+1)^2),0,0\) by at most \(3\delta+\delta^2\).
[The compression proof](restriction.md#3-ordinary-compression-and-its-error)
also exhibits squared leakage tending to \(7/26\) for cell 13 at index 2.

The unweighted map at 5 survives. Pullback on the conductor quotient
gives its zero **weighted** response. The log derivative on the
translate span keeps \(\log4-\log2\) and cancels
\(\log6-\log2-\log3\). [Equations (17)–(24)](logarithm.md) separate
the raw index response from the finite angular cutoff. Counting the
available frequency layers by flags of the same restrictions gives
agreement with the inferred upper triangle within \(42h\log12+E\)
per entry, before scaling.

## What the cells cannot distinguish

[The two ends of a block](origins.md#1-two-origins-at-doubling)
give the same limiting doubling matrix. Yet their adjoints send the
first normalized packet to orthogonal vectors at every level. Each
choice leaves half the squared length outside the cell span in the
limit. This ambiguity would be invisible in all 20 probes.

There is a further criterion that selects among these choices. Take a
normalized mixture of the \(n\) restrictions to the cosets of the
index-\(n\) inclusion in one block. For \(2\le n\le6\) the limiting
squared length outside the span after applying its adjoint to the first
packet is \(\sum_{q=0}^{n-1}|w_q-1/n|^2\). Thus **equal weights are
forced** within this class if the adjoint is to preserve the span
in the limit. [Equations (27)–(30)](origins.md#2-a-compatible-average-at-every-index)
show that the averages compose exactly and that their adjoints converge
on all 36 cells before projection. They give the same limiting logarithmic
response. The forward discarded squared norm still tends to \(7/26\)
on cell 13 at doubling. These statements use the unvaried metric.

**Scope.** The index is in the pre-reduction lattices of the four-row
parameter. The reduced group has order \(P\), and the construction
does not identify an index-\(n\) subgroup there or an index-\(n\)
inclusion of the full twisted module. It needs the marked window and
block convention. We have no uniqueness beyond the specified mixtures
or general Hecke action result.
Only primes dividing \(B\) can occur. For example, on a wider window
requiring index 13 this fixed family would miss it entirely. The
proof is for the stated compression and character.

## Reproduce

From the repository root with Python 3.10+, NumPy and SciPy, run

~~~sh
python3 -B beds/13-index-response/checks/certificate.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/13-index-response/checks/indices.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/13-index-response/checks/rotation.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/13-index-response/checks/origins.py
~~~

* [Rational certificate](checks/certificate.out) bounds logarithms by
  the first 50 terms of \(2\operatorname{atanh}((p-1)/(p+1))\) and a
  geometric tail. It certifies the rounded errors including sampling
  if the indicated exponents occur. The rates per doubling of \(k-6\)
  are floating-point diagnostics.
* [Index checks](checks/indices.out) verify all 49 products on the
  labels at three small levels and for all distinct residue cuts.
  At fixed \(B=60\), as \(1/h\) grows from 32 to about 131072, the
  measured defects reach \(0.0555562,0.0000066,0.0000057\), consistent
  with the fixed-\(B\) limits \(1/18,0,0\). A second computation uses
  the gcd test in (23) and solves on divisor indices first. Every
  surviving path from \(a\) to \(an\) samples the same \(nl\), so its
  coefficient can be computed before the block sum (14). This agrees
  with the full label calculation within \(10^{-12}\) at all three
  small levels. The maximum scaled error against the all-residue
  integral falls from \(0.082940\) to \(0.0000201\) on the finer meshes.
* [Rotation checks](checks/rotation.out) compute all 630 upper entries
  at two small congruent levels. The maximum discrepancies over the
  20 scaled probes from their corresponding integrals are 0.118705
  and 0.175612 rounded up, and from the ultimate target are 0.839575
  and 0.866098 rounded up. These examples are far outside admissible
  sizes. All-residue integrals at six moduli agree with (7) within
  \(10^{-11}\), and all limiting directed entries agree with the
  independent Bed 10 scorer within \(10^{-12}\).
* [Origin checks](checks/origins.out) verify the 64 products of the
  averaged restrictions at indices 1 through 8 by clearing denominators.
  At \(B=210\) the 384 arrows at index 7 illustrate the boundary term
  in (29). The two leakage columns give the discarded squared lengths
  under the adjoint of the right endpoint and the mean at doubling.
  The adjoint error column measures the difference of the squared error
  operator in the proof of (30) from its leading term, maximized over
  indices. The last column compares the averaged cut response with the
  all-residue integral on the 20 scaled probes.

These are checks of the finite formulas. No full automorphic chain
was run numerically and the upstream Lean project was not rebuilt.
