# The sign obstruction at every pair of records

Use the hypotheses and exact mass factor of [the transport theorem](theorem.md).
Keep \(W=[1,12)\) and \(F=\operatorname{span}(f_1,f_2,f_3)\), with
\(X=SJ,\ Y=JU\) as in [the six-vector test](defects.md). All
statements concern distinct level primes. Write \(\|\cdot\|_0\) for the
seed-normalized terminal norm of the relevant record.

* For **every** pair, the target variation on the six columns \(TX,TY\)
  has exactly five positive and one negative direction.
* If **\(k'>k\)**, the same sign count holds on the two paths \(TSJ,S'TJ\).
  The norm of \(TS-S'T\) on the whole marked input space, from the
  source positive norm to the target positive norm, is greater than
  \(1/16\). This holds even if the change of depth is just one.
* In both sign tests a fixed combination of the three packet
  differences has signed Rayleigh quotient below \(-0.021\) relative
  to its terminal squared norm. This does not prevent the unnormalized
  differences from tending to zero.

There is no ordering assumption on \(P,P'\). For \(k'\le k\) the
second test has no leading missing mask and we give no sign count
for the two paths. The argument below concerns the specified map,
not all maps between marked orbits. It uses no GRH input.

## Two differences, one calculation

Put \(d=4k+1,\ d'=4k'+1,\ n=\lceil d'/d\rceil\).
On the target 2-exponents \(0\le i<d'\), let
\[
 A=\{0,d,\ldots,(n-1)d\},\qquad O=A\setminus\{0\},\qquad H=A^c.
\]
Use all other exponents freely. For \(E=A\) or nonempty \(E=O\)
write \(r_E=|E|/d'\), and set
\[
 Z_A=(TY-TX)/\sqrt{r_A},\qquad
 Z_O=(S'TJ-TX)/\sqrt{r_O}.
\]
Each pair in the statement has the same span and inertia as \(TX,Z_E\)
by an invertible change of columns. The models for the latter are
\(J'_H U,\ J'_E U/\sqrt{r_E}\) by (7). The masks are disjoint.

Here and below matrix bounds are in ordinary \(L^2\) input coordinates.
Replacing the actual columns by the models and then using the
[masked integrals](../14-dilation-metric/theorem.md#2-restricting-the-divisor-sum-in-the-proof)
costs less than \(10^{-10}\) in each block, for either the ordinary
or signed pairing. Indeed \(r_A\le 1/d+1/d'\le2/113\), and
\(r_A\ge\max(1/d,1/d')\). When \(O\ne\varnothing\),
\(r_O=q\ge1/(2d)\). Thus \(1/\sqrt{r_E}\le\sqrt{2(4m+1)}<m\)
for \(m=\min(k,k')\ge28\). The [benchmark estimates](theorem.md#measured-metric-and-a-numerical-bound)
give graph errors at most \(2m\cdot10^{-12}m^{-2}\) in the normalized
columns and sampling costs at most \(m^2\epsilon'_1\) or
\(m^2\,2C^2h'\). The models have ordinary norm at most \(Z'\le2\).
Use self-adjointness to place the derivative on the error. In
particular the ordinary Gram of \(Z_E\) differs from identity by
less than \(10^{-10}\).

## A common negative vector

For the normalized \(E,E\) block the 2-shifts vanish, since distinct
selected levels differ by at least 113. Only the 3-shift remains on
the support ratio 6. The integral differs from \(G_{\ne2}\) of
[Bed 14 (11)](../14-dilation-metric/defects.md#1-six-vectors-with-one-negative-direction)
by a scalar diagonal and the loss on that shift. Put
\(l=d'-(n-1)d\). The scalar from the 2-axis satisfies
\[
 c_E=\frac{\log2}{|E|}\sum_{i\in E}2^{i-d'}
 \le\frac{(\log2)\,2^{-l}}{|E|(1-2^{-d})}.
\]
For \(n=1\) we have \(l=d'\ge113\). For \(n=2,3,4\) the positive
integer \(l\) is at least \(4,3,2\), respectively, since \(d,d'\)
are 1 modulo 4. For \(n\ge5\) use \(l\ge1,\ |E|\ge4\).
Consequently \(c_E<.0434\) if \(n\le3\), and \(c_E<.0867\)
otherwise. In the latter range \(d'>3d\), so \(k'\ge85\).

The two orientations at 3 together have norm at most
\((\log3)/\sqrt3\). On \([1,6)\) the forward shift maps
\([3,6)\) into \([1,2)\) in the sense of supports, so the two
off-diagonal blocks are adjoints on disjoint subspaces. Compression
to \(F\) cannot increase that bound. Common doubling leaves it
unchanged. Thus the whole difference in operator norm is below
\[
 c_E+\frac{1.12+1.5(\log3)/\sqrt3}{k'+1}+10^{-10}<.115 .
\]
Here the other diagonal coefficients sum to less than \(1.12/(k'+1)\)
as in [Bed 14 §4](../14-dilation-metric/signs.md#4-a-negative-residual-on-a-supported-window).
Use an ordinary unit minimizing vector of \(G_{\ne2}\) on \(F\).
Its value there is below \(-.1366953962\) by Bed 14's rational
certificate. Hence the same vector on each \(Z_E\) has quotient
below \(-.021\) in the terminal norm.

## Five positive directions

Let \(F_0=\operatorname{span}(f_2,f_3)\). The \(Z_E\) block on
\(F_0\) exceeds \(.459 I\), since the ratio is only 3, the scalar
correction is nonnegative, and \(R|_{F_0}>.46 I\) by Bed 14.
Write \(z=(\log2)(1/\sqrt2+1/2)<.839\) and \(r=r_A\).

For \(TX\), compare its \(H,H\) integral to \(1-r\) times the
full target integral \(K'\) on \(F\). Only the 2-coordinate can
differ. The normalized diagonal cost is at most \(r(\log2)/2\)
by bounding the removed average and \(r\) times the full average
separately in \([0,r(\log2)/2]\). For each forward shift of size
\(j=1,2\) the omitted weight lies in \([0,2r]\), counting the
two endpoints. Its distance from \(r\tau'_{2,j}\) is at most
\(r(1+3/113)\). Both orientations together therefore cost at most
\(2zr(1+3/113)\). The full integral exceeds \(.16 I\) by
[Bed 14 (10)](../14-dilation-metric/signs.md#2-two-complete-cell-families-without-grh)
and its triple certificate. Indeed the three packets are in the
resolution-6 span and the sampling allowance is smaller than the
positive margin \(.08/(k'+1)\). Common dilation preserves \(K'\).
Thus the actual \(TX\) block exceeds
\[
       [.16(1-r)-2.07r-10^{-10}] I > .120 I .
\]
The cross block can use only 2-shifts in either orientation.
Each shift meets at most a fraction \(r_E\) of endpoints before
normalization. Its total operator norm is bounded by
\(2z\sqrt{r_E}+10^{-10}<.224\).
Since \(.120\cdot.459>.224^2\), the form is strictly positive in
the five coordinates \(TX F+Z_E F_0\). The negative vector adds
a sixth independent direction, proving both sign counts.

## Failure of uniform commutation at every increase of depth

Use the [top source layer](defects.md#the-full-commutator-even-in-the-forward-direction)
\(w=\sqrt d J_{i_2=d-1}f\) for any ordinary unit \(f\in F\).
Its doubling is zero. Its positive norm is below 11.01 by the
benchmark bounds \(K_F<120,\ Z<1+10^{-10},\
\sqrt{d\epsilon_2}<10^{-10}\) at the source. For \(k'>k\),
\[
 \|(TS-S'T)w\|_+
 \ge\sqrt{dq}\,\|J'Uf\|_0-\sqrt d\,\Delta
 > .707(1-10^{-10})-10^{-10}.
\]
This follows from \(dq\ge1/2\) and the ordinary error in (7).
Dividing proves the \(1/16\) bound. The layer used here depends
on the source record. The fixed-input estimates in (8) are unaffected.

[Checks](checks/pairs.out) include rational comparisons of the constants
and direct summation on the 2-axis for examples covering every case
of the final copy. The latter are evaluations of integrals, without
assuming those exponents occur.
