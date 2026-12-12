# A uniform forward bound beyond packets

There is a stronger stability property of [the block rule](geometry.md).
For every fixed \(W\), all sufficiently large records with
\(P'\ge P,\ k'\ge k\), and **every** marked vector,
\[
                    \|Tw\|_{+,R'}\le C_W\|w\|_{+,R}.                \tag{13}
\]
Here \(C_W\) denotes an unspecified finite constant depending only on
the window and the fixed prime set. This supplements the explicit
bounds [on packets](theorem.md) and [on operators](geometry.md#sizes-without-packets).
It permits non-packet states depending on the record. It gives
neither asymptotic isometry nor a bound on arbitrarily long products.
We use the full derivative on both sides. The **input** in (13) is
supported on the marked window, with no assertion of a uniform bound
for first cutting an arbitrary full input down to that window.

## A comparison on relatively coarse steps

In this proof use \(B\le P^{10^{-6}}\), \(M\le B\) and the analogous
target bounds. Pad the positive interval a fixed amount, away from
zero. More precisely let \(N=2^J\) with
\(J=\lfloor(\log_2 P)/16\rfloor\), and use \(N\) consecutive bins
of equal length \(w_0=\bar h\lceil v_*/(N\bar h)\rceil\), starting
at \(\bar h\lfloor u/(2\bar h)\rfloor\), \(\bar h=B^2/\sqrt P\).
Their union \(K\) contains \(W\) with room to spare, has length
comparable to 1 with constants depending on \(W\), and fits the
record inequalities eventually. Use both signs. The signed bins
have endpoints on every source grid of step \(aB/\sqrt P\).
Whether the interval endpoints are included has no effect on the
source samples, since no unit lies at the endpoint of a block.

For a divisor \(a\) let \(z\) run over units modulo \(aB\) with
probability measure. Use arbitrary functions \(f_a(y,z)\) of signed
real argument, constant on each signed bin for each unit. Put
\[
 \|f\|^2=M^{-1}\sum_{a\mid B}\int\!\mathbb E_z|f_a(y,z)|^2\,dy,
 \quad
 (Lf)_{m/a}=\frac{P^{-1/4}}{\sqrt{M\mu}} f_a(m/\sqrt P,m\bmod aB).
\]
Here \(m\) is signed and the subscript is reduced in the field.
The sampling map \(L\) is an isometry by counting a whole number
of periods in every bin. The letter \(L\) here is local to this
proof. Extend the *input* of \(T\) to the padded window by the same
parent rule, with the original target window. Call this map \(T_e\).
Its ordinary norm still satisfies (4) of geometry. Crucially,
\(L'=T_e L\) is exactly the target sampling of
\[
 f'_{a'}(y,z)=\mathbf1_W(|y|) f_a(y,z\bmod aB),                 \tag{14}
\]
with the primed normalization. Indeed \(aB\mid a'B'\) and
the real source parent is in the same bin as the target argument.
The two distinct primes give an irrational ratio of square roots,
so a target sample cannot be a source bin endpoint.
The modulus \(aB\) in the parent rule is essential here. Copying
the profiles to the target before sampling costs at most \(8\) in
norm by the six copy counts in geometry (4) and uniform reduction
of units. Thus large changes of modulus incur no growing factor.

Expand the finite argument in multiplicative characters and the
real one in normalized Haar functions on each of \(K,-K\). The
constant on each interval is included. Let \(H\) multiply level
\(j\) and character \(\psi\) by
\[
            j\log 2+\log\operatorname{cond}(\psi),
            \qquad 0\le j<J ,
\]
where the coarsest wavelet and the constant both have level zero.
Conductor is the product of the local conductors and is unchanged
under inflation. We claim the **ordinary** operator bounds
\[
              \|DL-LH\|+\|D'L'-L'H\|\ll_W 1 .                    \tag{15}
\]
Here \(L'H\) clips *after* applying \(H\). No invariance of the
clipped or sampled spaces is presumed.

### Real frequency estimate

For any interval cut \(I\) (including no cut), on either real
interval let \(g_j\) be the Haar level components of \(g\).
Uniformly in the depth,
\[
 \left\|\sum_j (\log|t|-j\log2)\,
                   \widehat{\mathbf1_I g_j}(t)\right\|_2
                     \ll_W \|g\|_2 .                            \tag{16}
\]
Here are details. On \(2^l\le |t|<2^{l+1}\), \(l\in\mathbb Z\),
the Fourier norm before the log multiplier is
\(O_W(2^{-|l-j|/2}\|g_j\|_2)\).

* For \(l<j\), keep whole wavelets first. Their primitive, zero
  at cell ends, has norm \(O_W(2^{-j}\|g_j\|_2)\) by Cauchy–Schwarz
  on disjoint cells. Differentiate back in frequency. The two
  cut cells and any constant use the absolute integral bound
  \(O_W(2^{-j/2}\|g_j\|_2)\) times the square root of band length.
* For \(l\ge j\), write the derivative of the step function as
  point masses. The squared jump coefficients sum to
  \(O_W(2^j\|g_j\|_2^2)\) by the Haar normalization. Except for
  two possible endpoints, the locations are on one grid of step
  \(|K|2^{-j-1}\). Integrate the squared trigonometric sum over
  whole periods of reciprocal length covering the band, using
  orthogonality. This costs \(O_W(2^l)\) times the squared
  coefficients, also for the two exceptions by the triangle
  inequality. Divide by the squared frequency to obtain the bound.

The extra multiplier costs at most \((1+|l-j|)\log2\) on the band.
The resulting sequence in \(l-j\) is summable. The triangle inequality
for translates on \(\ell^2\) proves (16).

### Transporting this estimate through the actual Fourier pairing

Use the sampling proof of [height (4)–(5)](height.md). Its general
input here is already the signed unit profile \(f_a(y,z)\) in
place of \(H_a(y,z)\) there, and similarly for (14).
Only the zero extension and the profile bounds enter the quadrature.
In the comparison integral subtract the transform of the profile
for \(LH\) or \(L'H\) from the height times the transform for
\(L\) or \(L'\). In (5) of height, each nontrivial local character
contributes exactly its log conductor. These terms cancel **before
squaring**. The trivial-character displacement estimate there
costs at most \(\beta_*\) times the input profile norm, using the
root mean square over divisors. The real part after rescaling is
exactly (16) for each divisor and character, by the finite
orthogonality. The two signs can be added by the triangle inequality.
This bounds the resulting integral norm by \(O_W(\|f\|)\).

For completeness the sampling error in this argument tends to zero
even in operator norm. For \(\|f\|=1\) the four profile bounds
(supremum, variation, absolute integral and absolute first moment)
are \(O_W(N\sqrt{M B^2})\) at every fixed divisor and residue.
Indeed variation costs at most twice the sum of absolute bin
values. Use Cauchy–Schwarz and the bin length comparable to
\(1/N\). Clipping costs two more endpoint jumps. Applying \(H\)
first costs at most \(O(\log P)\) more by its norm. Thus all
these bounds are at most \(P^{1/10}\) eventually, also after
copying to the target. For a level with prime \(p_0=P\) or \(P'\)
and modulus \(B_0\), expand the frequency norm square of the
difference. For the squared height term use Bed 14 §4, for the
mixed term the frequency part of Bed 11 (S3), and for the
unweighted norm use Fourier isometry and the rectangular rule
in position. Together their absolute error is
\[
 O_W\big(P^{1/5} B_0^4(1+\log p_0)^3/\sqrt{p_0}\big)=o(1).
\]
The position multiplier in \(D\) or \(D'\) is bounded on these
windows. Fourier isometry now proves (15) on the full output.

## The remaining inputs

Write any marked \(w=Lf+z\) with \(z\perp\mathrm{ran}(L)\)
in the ordinary norm, padding by zero. Two estimates suffice,
\[
 \langle z,Dz\rangle_0\gg_W (\log P)\|z\|_0^2,\qquad
 \|D'T_e z\|_0\ll_W(\log P)\|z\|_0 .                            \tag{17}
\]

For the first, the sum of coefficients of \(z\) is zero on each
signed bin for fixed \(a\) and numerator class modulo \(aB\).
At frequency label \(s/B\) with centered \(s\), write
\(t=s/(B\sqrt P)\). By Bed 11 (S4) the finite phase is constant
on each such class, since the centered source numerator for the
phase is \(Bm/a\bmod B^2\). The real phase is
\(\exp(2\pi i (m/\sqrt P)t/a)\). Subtract its value at a bin
endpoint. With \(O_W(M\sqrt P)\) positions this gives
\[
 |(\mathcal F z)_{s/B}|\ll_W
 P^{-1/4}\sqrt M\,(|t|/N)\|z\|_0 .
\]
At height below \((\log P)/64\) one has
\(|t|\le BP^{1/64}\), including zero. There are at most
\(1+2B^2\sqrt P P^{1/64}\) such frequencies. Thus the squared
mass there is at most
\(O_W(MB^4 P^{3/64}/N^2)\|z\|_0^2=o(\|z\|_0^2)\).
Everywhere the height is at least \(-(\log P)/2\). The position
term on the padded interval is bounded, proving the first claim.

For the second, if \(P'\le P^{16}\) use the ordinary bound on
\(T_e\) and \(\|D'\|\le\log P'\). Otherwise express an arbitrary
ordinary unit source array as a profile exactly as for \(L\), now
holding each value fixed over its **own** full block of width
\(aB/\sqrt P\) in that signed residue. Counting still gives profile
norm one. Formula (14) remains exact since the child chooses this
very block. Its profile norm is at most 8, its finite conductors
at most \(B^2\). The same four profile bounds are now at most \(P\)
eventually by the previous bin estimate with at most
\(O_W(\sqrt P)\) bins. On the target, the frequency square
sampling error is \(O_W(P^2(B')^4(1+\log P')^3/\sqrt{P'})=o(1)\).
In the integral the finite estimate of height (5) costs at most
\(8(\log B^2+\beta_*)\). For real log size split the frequency
*after rescaling* at absolute values \(P^{-4},P^4\). The middle
costs at most \(32\log P\) by Plancherel. The tails together
cost \(O_W(P^{-2}(1+\log P)^2)\) in squared norm by the bound
\(O_W(P\min(1,1/|t|))\) on each transform at fixed residue
and Parseval over characters. Adding the bounded position term
proves (17). No upper bound on the new level has been used.

## Absolute values on the full spaces

By (15), the cross term between \(Lf\) and \(z\) in the source
form costs \(O_W(\|f\|\|z\|_0)\) since \(LHf\perp z\). Thus
(15),(17), \(|D|\ge D\), and the ordinary isometry give
\[
 \langle f,(1+H)f\rangle+(\log P)\|z\|_0^2
       \ll_W \|w\|_{+,R}^2 .
\]
Indeed any fixed multiple of the ordinary norm square in the
lower estimate can be added back on the right. On the target,
(17) and Cauchy–Schwarz bound \(\|T_e z\|_+^2\) by
\(O_W(\log P)\|z\|_0^2\). For the coarse part let
\(A=L'^* |D'|L'\), positive semidefinite. In quadratic form order
\[
 A^2\le\|L'\|^2 L'^*(D')^2 L'\le C_W'(1+H)^2
\]
by (15) and boundedness of \(L'\). Taking the order-preserving
positive square root gives \(A\le\sqrt{C_W'}(1+H)\).
For example integrate \(X(t+X)^{-1}\) against
\(dt/(\pi\sqrt t)\) using inverse order for \(t+X\).
Add the ordinary norm and apply the triangle inequality to
\(Tw=L'f+T_e z\) to get (13). This proof estimates the absolute
value after forming the true derivative. It does not take an
absolute value of the packet or marked compression.
