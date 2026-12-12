# The oriented three-packet loop on the lifted columns

**Result for [test 2](../10-lift-tests/REPORT.md#2-can-it-recover-a-phase-that-cannot-be-chosen-by-hand).**
The fixed [Bed 11 variation](../11-doubling/REPORT.md#1-prescription-before-comparison)
gives the predicted loop. With the first slot antilinear, \(\chi(2)=i\)
modulo 5 and scales in increasing order, its limit satisfies
\[
\begin{aligned}
 0.170541868297355&<\Re W_\infty<0.170541868297356,\\
 0.028281106038910&<\Im W_\infty<0.028281106038911,\\
 0.164335357783411&<\arg W_\infty<0.164335357783412
       \qquad\text{(radians)} .
\end{aligned}
\]
For **every** applicable record the derived metric on this triple has
smallest eigenvalue greater than \(0.04\) in the prescribed basis, and
\(\Im W_R>0.014\). The same bounds hold for the doubled triple. Conjugating
the character conjugates the loop exactly. Doubling all three scales
preserves the comparison integral exactly and the measured loop up to
a uniform sampling error.

This is a paper proof conditional on the same pinned upstream declarations
as Bed 11, including admissible data, the source and integrality results,
the good projection, primitive label vanishing and transport through the
chain. The [entry calculation](entries.md) specifies these inputs and
derives the formulas from the lifted action. No GRH assumption is needed.
The metric here is the **first variation**, with the original angular units
and scalar normalization. Positivity is asserted on each indicated
three-packet span. We have no uniqueness assertion for that normalization.

## 1. Quantitative statement

Use Bed 11's records with \(x\ge e\), \(q_0=18480,\ d_0=9239\),
\(k=\texttt{towerExp}+6,\ B=(q_0d_0)^k\) and \(P=\texttt{levelPrime 0}\).
Write
\[
 h=B/\sqrt P,\qquad E=10^4 B^4(1+\log P)^2/\sqrt P .
\]
By [the record bounds](../11-doubling/REPORT.md#4-error-sign-and-doubling),
\(k\ge28,\ k\ge11\log_2 x+6,\ B\le x^{760}\) and
\(P\ge x^{10^{13}}\). In particular \(h<1/32\) and
\(E\le x^{-10^{12}}<10^{-6}\), using
\((1+\log P)^2\le P^{1/4}\). Admissible records exist at every
sufficiently large integer \(x\) under the cited existence input.

For \(\rho=1,2\), use the same encoding of
\(f_{\rho r}(y)=\sqrt{\rho r}\,y^{-1}\mathbf1_{[\rho r,2\rho r)}(y)\),
\(r=1,2,3\). All integer cell resolutions \(N\ge1\) give exactly these
columns. Denote the matrix measured by the derivative on the terminal
image by \(\widetilde G_R^{(\rho)}\), and set
\[
 W(G)=\frac{G_{12}G_{23}G_{31}}{G_{11}G_{22}G_{33}},
 \qquad W_R^{(\rho)}=W(\widetilde G_R^{(\rho)}) .
\]
Let \(K_k\) be the explicit comparison matrix in
[entries (9)](entries.md#5-evaluated-entries), and \(K_\infty\) its
limit. With \(W_\infty=W(K_\infty)\) our bounds are
\[
 \boxed{\begin{aligned}
 |W_R^{(\rho)}-W(K_k)|&\le5E,\\
 |W_R^{(\rho)}-W_\infty|&\le5E+\frac5{k+1}
       \le5x^{-10^{12}}+\frac5{11\log_2 x+7},\\
 |W_R^{(2)}-W_R^{(1)}|&\le10E .
 \end{aligned}}                                                     \tag{1}
\]
Thus at given \(k\) the only remaining record discrepancy from the
displayed prediction is the first error in (1). Even the absolute error
from the limiting loop differs from \(|W(K_k)-W_\infty|\) by at most
\(5E\). All estimates are uniform in the successful source, place,
rows and fixed twist used in Bed 11.

## 2. Why the phase has this sign

The [exact level calculation](entries.md#1-exact-measurement) uses the
columns of Bed 11 (1), their simultaneous integral representatives,
the same four rows, their angular weight (3) and deformation (4).
The two log terms come from the original and rotated \(Z\)-components.
The conjugated first slot makes a forward change of divisor
\(a\mapsto ap^j\) in the second slot carry \(\chi(p^j)\). The rotation
supplies a negative log coefficient, with a positive finite-order
correction. Averaging over the available divisors also shortens the
range of each shift. Both effects are in [entries (6)](entries.md#3-finite-coordinates-and-the-order-correction).

For 23 the intervals overlap on \([3,4)\) at \(\rho=1\). This contributes
to the unvaried pairing, the real integral, the conductor term and the
finite-order correction. There is only one nonzero directed shift, at 2.
For 13 the two-step shift at 2 has character \(-1\), adding a **positive**
real term. The loop uses 31, reversing the sign of the imaginary part of
13. The resulting limit in loop order is approximately
\[
\begin{array}{c|rr}
 &\Re K_\infty&\Im K_\infty\\ \hline
 rr& 0.375269289519&0\\
 12&-0.257301278408&-0.115591835998\\
 23&-0.046476460069&-0.141488075752\\
 31& 0.012929556679&-0.217094872478
\end{array}
\]
The identification with the arithmetic score follows after evaluation
from the finite support and [Bed 07, (8) and §4.1](../07-theta-overlap/proof.md#41-the-real-place-and-the-limit).
No reference entries, prime weights or zero data enter the measurement.

### Uniform bounds on the measured entries

For \(p\mid B\) put \(\ell_p=v_p B+1\). Here \(\ell_2=4k+1\) and the
others are \(k+1\). In the notation of [entries (9)](entries.md#5-evaluated-entries)
we have
\[
 0\le C_k<1/(k+1),\quad
 0\le1-t\le2/(4k+1),\quad
 0\le1-v_3\le3/(2(k+1)),\quad
 0\le1-w\le3/(4k+1).
\]
Indeed \(\sum_{p=2,3,7,11,9239}(\log p)/(p-1)<2\), and the losses in
entries (6) are at most \((j+1/(p-1))/\ell_p\). With the entrywise error \(E\)
of [entries (3)](entries.md#2-uniform-comparison-for-both-triples), this
gives the following single box for the measured matrices, \(K_k\) and
\(K_\infty\). Write their entries in the form
\[
 G_{rr}=x_r,\quad G_{12}=-a-ib,\quad G_{23}=-c-id',\quad G_{31}=e'-if.
\]
All endpoints in this table are exact rationals in units of \(1/1000\).

| | \(x_r\) | \(a\) | \(b\) | \(c\) | \(d'\) | \(e'\) | \(f\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lower | 375 | 257 | 111 | 32 | 138 | 10 | 200 |
| Upper | 411 | 258 | 123 | 47 | 142 | 13 | 220 |

For example \(c=-R_{23}-2u C_k\) up to \(E\), with \(u=\sqrt6/12\).
The [rational certificate](checks/certificate.py) checks every endpoint
allowing \(10^{-6}\) in each real coordinate, and encloses the limiting
loop and its angle directly from the interval norms in entries (7)–(8).

For \(\mathcal P=G_{12}G_{23}G_{31}\), multiplication gives
\[
 \Re\mathcal P=(ac-bd')e'+(ad'+bc)f>0.0075,\qquad
 \Im\mathcal P=(bd'-ac)f+(ad'+bc)e'>0.001 .
\]
Hence \(\Im W(G)>0.001/0.411^3>0.014\). The phase survives the errors
already at the smallest allowed \(k\).

### Positive metric

The box gives \(|G_{12}|<0.29,\ |G_{23}|<0.15,\ |G_{31}|<0.23\)
and a sum of the three squared moduli below \(0.153\) using the individual
coordinate bounds. Lower all three diagonals to \(0.375\) and subtract
\(0.04 I\). With common diagonal \(y=0.335\) the first two leading
minors are positive, and the determinant is at least
\[
 y^3-0.153y+2(0.0075)>0.
\]
Sylvester's criterion and restoring the nonnegative diagonal difference
give \(G>0.04 I\). This proves positivity on every superposition in the
triple and in particular independence of the three columns. It also
applies after conjugation.

### Error of the loop

In entries (9), put \(L_p=\log p\). Since \(\ell_2\ge3(k+1)\), the absolute
entry errors of \(K_k\) from \(K_\infty\), multiplied by \(k+1\), are
bounded on the three edges by
\[
 \sqrt2(L_2/6+L_3/8),\qquad
 u(2+2L_2/3),\qquad
 \tfrac{\sqrt3}{12}(5L_2/3+3L_3),
\]
respectively. Each is less than 1, and the diagonal bound is 1 as
well. For two matrices in the box let \(\epsilon\) be their maximum
absolute entry difference. Telescope the numerator and the product of
the three reciprocal diagonals separately. With
\(A=0.29,\ D=0.15,\ F=0.23,\ m=0.375\) the loop difference is bounded by
\[
 \left(\frac{AD+AF+DF}{m^3}+\frac{3ADF}{m^4}\right)\epsilon<5\epsilon
 \qquad(\epsilon>0).
\]
Combining with the sampling error proves (1).

## 3. Controls and normalization

**Character.** At the very same level, changing \(\chi\) to \(\bar\chi\)
conjugates every coefficient of entries (1) in the translate basis because the
envelopes are real. In [entries (2)](entries.md#1-exact-measurement),
\(F\bar u(t)=\overline{Fu(-t)}\) and \(A(-t)=A(t)\). Thus the entire
derived matrix and its loop conjugate exactly. No real structure on
the ramified seed or on the chain is needed.

**Common doubling.** In the comparison integral the ordinary overlaps,
all \(B_n\), and the sum of the two real logs are invariant under
normalized common real dilation. The same \(C_k,t,v_3,w\) therefore
apply to both triples, even at finite \(k\). At the actual prime level
the intervals sample different sets of unit numerators. Multiplying
a numerator by 2 even takes it outside the unit set since \(2\mid B\).
There is no exact such relabeling in the encoding. The difference that can remain
in the two loops is bounded by \(10E\), independently of the divisor
and finite-order errors.

**Scalar normalization.** Constant nonzero rescalings of the individual
columns by \(c_1,c_2,c_3\) multiply the numerator and denominator of
\(W\) by the same \(|c_1 c_2 c_3|^2\). A scalar depending on the deformation
parameter has a different effect, as in [Bed 11, §4.1](../11-doubling/REPORT.md#41-what-survives-a-scalar-change-of-metric).
Write \(H_R(z)\) for the metric family in [entries §1](entries.md#1-exact-measurement).
Replacing it by \(e^{2az}H_R(z)\) would add \(2aH_R(0)\) to the
derivative. Exactly at finite level this changes the three diagonals
and the real 23 entry, leaving 12 and 31 fixed. By entries (4), for
\(z_{ij}=(K_\infty)_{ij}\), \(d=(K_\infty)_{11}\), the hypothetical
limit when \(d+a\ne0\) would be
\[
      \frac{z_{12}(z_{23}+2au)z_{31}}{(d+a)^3}.
\]
Even its angle can change. For example at \(a=-7/100\) the limiting
matrix remains positive definite, with leading two-by-two minor
above \(0.013\) and determinant above \(0.0015\), but the loop has
imaginary part between \(-0.002074\) and \(-0.002073\). The certificate
checks these inequalities separately. In particular positivity alone
cannot select the sign. We use **\(a=0\)** as fixed in Bed 11 throughout
the test, with no adjustment based on its result.

The scalar-invariant response of Bed 11 §4.1 also extends to the
overlapping pair. A positive common scalar cancels before differentiation
in the following expression. By entries (4), (9) and the quotient rule,
\[
 \left.\frac{d}{dz}\right|_{0}
 \frac{H_R(z)_{rs}}{\sqrt{H_R(z)_{rr} H_R(z)_{ss}}}
 \longrightarrow 2(z_{rs}-2d T_{rs}).
\]
The subtraction inside the parentheses is \(2du\) on edge 23 and zero
on 12 and 31. This is a separate diagnostic. The loop in (1) uses the
derivatives of the original entries.

### 3.1 Can a scalar reverse the loop while preserving test 1?

**No.** In fact, for either triple on every applicable record, a scalar
change that makes the loop imaginary part nonpositive while retaining a
positive metric increases the normalized doubling overlap by **more than
one ninth** of its original value. In the limit it must move that overlap
from \(0.751656\ldots\) to at least \(0.916039\ldots\).

Write \(G=\widetilde G_R^{(\rho)}\), \(H=H_R^{(\rho)}(0)\). Up to constant
rescaling, the derivative of any differentiable positive scalar times
the metric family has the form \(G(a)=G+2aH\), with \(2a\) the logarithmic
derivative of that scalar at zero. Put \(x_i=G_{ii}\) and \(h_i=H_{ii}\).
Since \(H_{12}=H_{31}=0\) and \(H_{23}\) is real, the two observables obey
\[
 \begin{aligned}
 c_2(a)&=\frac{|G_{12}|}{\sqrt{(x_1+2ah_1)(x_2+2ah_2)}},\\
 \Im W(G(a))&=\frac{N+aS}{\prod_{i=1}^3(x_i+2ah_i)},\\
 N&=\Im(G_{12}G_{23}G_{31}),\qquad S=2H_{23}\Im(G_{12}G_{31}).
 \end{aligned}
\]
The doubling overlap is strictly decreasing wherever the diagonals are
positive. In particular keeping its exact unshifted value forces \(a=0\).
The box of §2 gives \(N>0.001\) and
\[
 0<0.257\cdot0.200-0.123\cdot0.013
 \le\Im(G_{12}G_{31})\le0.258\cdot0.220.
\]
By [entries (4)](entries.md#2-uniform-comparison-for-both-triples),
\(0<H_{23}<0.205\) and \(h_i>0.499\). Therefore \(S>0\) and \(0.042S<0.001\).
For a nonpositive imaginary part we need \(a\le-N/S<-0.042\). This forces
\(x_i+2ah_i<0.9x_i\), since \(2\cdot0.042\cdot0.499>0.1\cdot0.411\).
Substitution gives \(c_2(a)>(10/9)c_2(0)\).

In the limit the unique zero of the numerator and its doubling overlap are
\[
 a_*=-\frac{\Im(z_{12}z_{23}z_{31})}{2u\,\Im(z_{12}z_{31})},
 \qquad c_*=\frac{|z_{12}|}{d+a_*}.
\]
The [rational check](checks/certificate.py) gives
\(-0.067342277<a_*<-0.067342276\) and
\(0.916039901<c_*<0.916039903\). The limiting matrix remains positive
there by convexity between \(a=-0.07\) and \(a=0\).
Thus the two tests together detect this particular freedom. This argument
does not exclude changes to the angular weights or packet encoding.

## 4. Rational certificate

Run from the repository root with Python 3 and assertions enabled.

~~~sh
python3 -B beds/12-three-scale/checks/certificate.py
~~~

[The script](checks/certificate.py) uses rational interval arithmetic.
It reuses the log and arctangent series bounds in
[Bed 10](../10-lift-tests/checks/grid_bound.py), Machin's identity
for \(\pi\), and the harmonic bounds on Euler's constant with \(n=1024\)
proved in [Bed 11, §6](../11-doubling/REPORT.md#6-checks-and-scope).
It rounds logarithm bounds outwards to multiples of \(10^{-22}\) and
brackets square roots by integer square roots at the same precision.
For the argument it uses the positive real and imaginary parts and
the alternating series at their ratio \(\Im W/\Re W<1\).

## 5. Independent numerical checks

Run from the repository root with Python 3, NumPy and SciPy.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B beds/12-three-scale/checks/finite.py
~~~

[The check](checks/finite.py) and [saved results](checks/verify.out)
separate four comparisons.

1. For three small congruent prime examples, the script builds the columns in entries (1) and
   rounds the actual eigenangles to the nearest roots by integer arithmetic.
   It uses the two terms in entries (2) to measure the three diagonals and
   the six squared norms for \(v_i+v_j,\ v_i+i v_j\) on the directed edges.
   In particular the latter squared norm is \(G_{ii}+G_{jj}-2\Im G_{ij}\).
   The recovered entries agree with direct pairing within \(2\cdot10^{-11}\).
   Both controls are measured afresh. Conjugation agrees within the same
   tolerance. The largest common-doubling loop difference is about \(0.001637\).
2. The script integrates (S2) at six small moduli using **all** \(B^2\)
   residues, their cyclic Fourier transform, the residue heights
   \(\log(B/\gcd(\lambda,B^2))\) and the ordinary real overlaps. It computes the real place by
   quadrature in log coordinates from Bed 07 (10). This avoids the
   local coefficients (5)–(6) and interval calculation (7)–(8) in the
   independent evaluation. The maximum absolute entry discrepancy from
   (9), with the corresponding exponents, is below \(10^{-11}\).
3. For the actual exponent pattern we tabulate (9) before sampling.
   At \(k=28,50,94,182,358,710,1414\) the largest absolute complex loop
   error from the limit is about \(0.042211\) at \(k=28\), falling to
   \(0.000995\) at \(k=1414\). The reported rate is the base-two log of
   successive error ratios per doubling of \(k-6\). These are evaluations
   of the formula, with no assertion that each listed exponent occurs.
   The uniform theorem for records is (1).
4. Only at the end does the script load [the Bed 10 scorer](../10-lift-tests/checks/targets.py).
   All entries and the complex loop in the limit agree with its five-cell
   calculation within \(10^{-12}\).

**Scope of the small examples.** These exercise the finite measurement
formula outside the admissible record sizes. The largest observed
discrepancies from the corresponding integral are about \(0.128428\)
for an entry and \(0.002901\) for the loop. At \(B=60,\ P=3686401\)
the undoubled loop has imaginary part about \(-0.000795\) while its
integral has imaginary part \(+0.000348\) to six decimal places, so
sampling alone can change the sign here. At \(B=120\) even the integral
has negative imaginary part. The rational certificate verifies the
integral signs at \(B=30,60,120\). Small exponents and coarse sampling
have no uniform phase guarantee from the theorem. No full automorphic
chain was computed numerically and the upstream Lean project was not
rebuilt.
