# Dilation in the measured first variation

**Tests [4a and 4b](../10-lift-tests/REPORT.md#4a-superpositions-modulo-5) hold on the supported windows.**
Use the frozen Bed 11 columns \(J\), heights, rotation and scalar,
\(\chi(2)=i\) modulo 5, and exactly \(S_n=\sqrt n\,C_n^*\) for
[the unweighted coset mean](../13-index-response/origins.md#2-a-compatible-average-at-every-index)
in the unvaried pairing on \(V_0\). No output is projected onto cells.
The [theorem and proof](theorem.md) work on every fixed finite span of
compact piecewise smooth packets of bounded variation with room for their
dilates. A window with upper to lower endpoint ratio at most 13 covers
every required prime. Beyond that ratio the fixed construction can miss
terms. The isometry statement compares pairings on inputs with pairings
on their images. Positivity on combinations of images and intended
outputs is a separate question.

## The full vectors

Let \(Q=\langle\, ,D\,\rangle_0\) be the measured derivative with
Bed 11's seed normalization, \(U_nf(y)=n^{-1/2}f(y/n)\),
\(X_n=S_nJ,\ Y_n=JU_n,\ L_n=X_n-Y_n\). For supported \(n\), set
\[
 \rho_n=1-\prod_{p\mid n}(1-v_p(n)/(1+v_p(B)))_+,\qquad
 B=(18480\cdot9239)^k,\quad k=\mathtt{towerExp}+6 .
\]
Then \(\|L_nf\|_0^2=\rho_n\|f\|_2^2+O_F(B/\sqrt P)\).
The maps satisfy \(S_2S_3=S_3S_2=S_6\) exactly on the marked window.
On **all complex superpositions** of reference norm one,

* the action error is \(O_F(k^{-1/2})\), as are
  \(\|DL_nf\|_0\) and \(\||D|^{1/2}L_nf\|_0\),
* the isometry, residual and mixed errors
  \(|Q(X_nf,X_ng)-Q(Jf,Jg)|,\ |Q(L_nf,L_ng)|,\ |Q(L_nf,Y_ng)|\)
  are \(O_F(k^{-1})\), also with different fitting indices in the
  residual and mixed slots,
* the relative isometry defect measured in the positive **input**
  variation is \(\rho_n+O_F(k^{-2})\).

[Explicit bounds (4)–(9)](theorem.md#1-data-and-theorem) separate the
missing low divisor layers from a displacement smaller than one mesh
step. A fine block has a unique parent, so the loss is the fraction
of denominators not divisible by \(n\). The log pairing on those layers
can be evaluated before real sampling. Even the squared angular height
is controlled by grouping Fourier shells by their displacement from
the input valuation. Only the small mesh error pays the growing
operator bound \(\log P\).

[Joint positivity](signs.md#3-joint-positivity-on-the-benchmark-including-unprojected-images)
holds at every admissible record on a 126-column span containing
the 36 packets and every fitting image at indices 2 through 6. A second
70-column certificate covers the common two-cell test at resolution 12.
There is **no universal joint metric**. On \([1,12)\) take
\[
 g=f_1+(1+i/2)f_2/\sqrt2+i f_3/\sqrt3,\qquad
 f_r=\sqrt r\,y^{-1}\mathbf1_{[r,2r)} .
\]
Both doubled triples separately have positive Gram matrices, but
\((4k+1)Q(L_2g,L_2g)<-.04\) because fixing the missing 2-layer
removes its prime shifts. [Two certified witnesses](signs.md#4-a-negative-residual-on-a-supported-window)
explain why the stronger norm estimate matters.

[The joint sign count](defects.md#1-six-vectors-with-one-negative-direction)
is exactly five positive directions and one negative direction for
the intended and actual doubled triples. The residual shrinks, yet
normalizing a difference to unit terminal length can expose a persistent
negative value. On the six-dimensional span the minimum per unit squared
terminal length tends to a value between \(-0.1366953963\) and
\(-0.1366953962\). Thus a perturbation
of vanishing operator norm cannot make this entire span positive.
[The same calculation for several indices](defects.md#2-a-limit-for-several-indices-at-once)
groups the normalized differences by the primes in their indices.

## Packet scores and checks

On \([1,7)\) let \(G\) be the prescribed arithmetic Gram.
[The rational bounds](signs.md#2-two-complete-cell-families-without-grh)
give \(.08I<(k+1)(J^*DJ-G)<2.70I\) throughout. The following
intervals include sampling.

| Resolution | Cells | Minimum of \(G\) | \((k+1)\eta\) | \(\eta<1\) iff |
|---:|---:|---:|---:|---:|
| 6 | 36 | (0.0093574243, 0.0093574244) | (128.86, 129.46) | \(k\ge128\) |
| 8, held out | 48 | (0.0057720513, 0.0057720514) | (207.46, 208.49) | \(k\ge207\) |

For comparison the [integral scores](checks/verify.out) on the same
two inputs \(j=12,13,\ N=12\) give the following predictions if the
indicated \(k\) occurs. The latter three Bed 10 errors have a [common
main term](signs.md#the-common-two-cell-test-at-resolution-12).
These are floating-point evaluations, with a separate uniform proof
for the actual records.

| \(n\) | Action at 28 | Each form error at 28 | Action at 1414 | Each form error at 1414 |
|---:|---:|---:|---:|---:|
| 2 | 0.064862 | 0.009011 | 0.009167 | 0.000177 |
| 3 | 0.128035 | 0.034903 | 0.018329 | 0.000707 |
| 6 | 0.143021 | 0.043606 | 0.020493 | 0.000884 |

**Scope.** We assume the [pinned chain and record inputs](theorem.md#1-data-and-theorem)
of Bed 11. Dirichlet GRH is used only for the general strict sign
on arbitrary fixed spans. The bounds, finite certificates and
counterexamples do not use it. Increase \(k\) at fixed packets.
Only primes \(2,3,5,7,11,9239\) occur. A support ratio at most 13
suffices for the full target. On larger windows the omitted terms
matter in general and \(S_{13}=0\). [Geometry and costs](theorem.md#5-geometry-cost-and-support)
include the pre-reduction index and the scalar clearings \(\sqrt n\)
on the marked integral translate module and \(P\sqrt n\) on the
displayed extension. Neither a full-lattice action nor transport
between records is asserted.

## Reproduce

From the repository root with Python 3.10+, NumPy and SciPy, run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B beds/14-dilation-metric/checks/certificate.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/14-dilation-metric/checks/joint.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/14-dilation-metric/checks/defects.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/14-dilation-metric/checks/verify.py
OPENBLAS_NUM_THREADS=1 python3 -B beds/14-dilation-metric/checks/finite.py
~~~

* [Packet certificate](checks/certificate.out) and [joint certificate](checks/joint.out)
  use integer interval tests, including all seven Bernstein coefficients
  for each joint space.
* [Normalized differences](checks/defects.out) certify the doubled
  triple's limiting minimum, compare with Bed 10 quadrature and test
  the several-index limit on 66 columns.
* [Reference and integral checks](checks/verify.out) use independent
  Bed 10 quadrature, all-residue transforms at six moduli and
  [the divisor formula](checks/comparison.py). They include fitting
  input dimensions \(15,8,1\) and \(30,16,2\), and a six-column
  multiscale test with only four independent intended outputs. Its
  denominator is the direct sum of the three input reference forms.
* [Finite measurements](checks/finite.out) build label incidences and
  evaluate the angular family by full prime-length Fourier transforms.
  Paths 23 and 32 are measured separately against directly encoded
  dilates. At \(B=60,P=3686401\) both give the same common-input
  action error 0.568022 as the direct index 6. These small levels have
  short divisor boxes and coarse sampling, far outside admissible sizes.
  Neither this check nor the integral table runs an automorphic chain.
  The upstream Lean project was not rebuilt.

In both numerical tables `actionG`, `isoG`, `resG`, `mixG` are
the four reference-unit suprema in Bed 10 order. `isoQ` uses the
measured input instead. `mixAllG` tests the residual against every
encoded cell superposition of reference norm one on the window.
The suffix `0` denotes ordinary unit inputs and the unvaried output
norm. `Q pair gap` is the maximum absolute image Gram entry error
against the corresponding masked integral.
