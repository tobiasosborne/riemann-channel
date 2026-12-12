# Polynomial physical resources on fixed packet and time windows

Fix a finite family of nonzero compact piecewise smooth BV log
packets, a time horizon \(T>0\) and a displacement bound \(A\ge1\).
Assume the inputs of [the measured row construction](window.md).
Take \(I\) large enough for each initial packet and all its
translates through \([-T,T]\), with positive margins. Keep \(I\)
fixed in what follows. This is a different accuracy demand from
[simulating a whole finite unitary clock](../26-grid-code/optimum.md).

**Claim.** For \(0<\epsilon<1/2\) sufficiently small we can use
one oscillator and a finite cyclic digit register with a common
encoding of the selected packets. Uniformly on the time interval
the following errors are \(O(\epsilon)\).

* The physical matrix elements differ from the normalized
  arithmetic matrix elements by \(O(\epsilon)\).
* The moved state of each selected packet differs in ordinary
  norm by \(O(\epsilon)\) from the encoding of its translate.
  In particular leakage from the encoded window space on these
  inputs is \(O(\epsilon)\).
* The joint shift and modulation residuals of [Bed 26 (1)](../26-grid-code/realization.md#physical-operations)
  are \(O(\epsilon)\) on the **whole** window code, for all grid
  steps of absolute value at most \(A\). They are \(O(\epsilon)\)
  on the evolved test states too.

The sum of digit levels and maximum mean oscillator excitation
on the code through the whole time interval is
\[
                        O(\epsilon^{-6}\log^2(1/\epsilon)).       \tag{9}
\]
The constants can depend strongly on the fixed window, character,
displacement set and packet family. This bounds physical resources
after measurement, with no polynomial claim about the required
lift record, numerical conditioning, arithmetic precision or
preparation algorithm.

## 1. Approximation in the arithmetic space

Let \(P_h\) take ordinary cell averages on the whole log line,
using the grid of [§1](window.md#a-uniform-lower-bound-at-fixed-window).
For all the translates under test one has
\[
 \|P_h f-f\|_E+\sup_{|s|\le h}\|U_s f-f\|_E
                             \ll \sqrt{h\log(2/h)}=:\delta_h .    \tag{10}
\]
Indeed either difference has \(L^1\) norm \(O(h)\) by the
variation measure and uniformly bounded total variation.
Averaging does not increase variation, as follows by integrating
the differences of neighboring samples. Its Fourier transform
is bounded by \(C\min(h,1/|\xi|)\). The positive zero formula
and the unit-interval zero count, splitting at \(1/h\), give
the asserted bound. This estimate covers jumps. Cell averaging
commutes with integral cell translations whenever the translated
supports fit with their margin.

Identify step functions with their coefficient vectors in
the ordinary orthonormal basis \(e_j\). Write \(J e_j=F_j\)
for (7), with the ordinary scalar log norm on its image.
Then \(\|Ju\|_2^2=u^* M u\), with \(\|M-G\|\le h^2\) and
\(G\ge c_I I_n\). Thus the signed lift error is a uniform
relative squared-norm error at most \(h^2/c_I\) on this whole
step space. Moreover
\[
 \|U_h J P_h f-JP_h f\|_2\ll\delta_h
\]
by exact grid covariance, (10) and the metric estimate. Use
(8) on \(JP_h f\) for the residual fractional cell after
rounding time to the nearest grid step. The derivative estimate
gives
\[
 \sup_{|t|\le T}\|U_t J P_h f-JP_h U_t f\|_2\ll\delta_h .          \tag{11}
\]
In detail, motion to the rounded time is exact. The two
ordinary step approximations of the rounded and desired
translates differ by \(O(\delta_h)\) in \(E\) by (10), and
therefore by the same order after \(J\). The shift of the
waveform through the residual time costs at most
\(h\|(JP_h f)'\|_2\ll\delta_h\). The margin ensures that a
one-step difference still fits. We obtain the same estimates
after normalizing each launch and target, since their norms
approach the fixed positive arithmetic norms. By polarization
and (4), for \(f,g\) in the family,
\[
 \langle JP_h f,U_t JP_h g\rangle
                      =E(f,U_t g)+O(\delta_h).                  \tag{12}
\]
The proof uses the log-translation group on the scalar waveform,
without computing an energy spectrum.

## 2. Carry the waveform into position and digits

Here \(h\) still means the log mesh. Write \(h_d=1/m\) for the
digit mesh. Every \(F\) in the waveform code is supported in
\([0,L]\) for a common bounded \(L\) by (7). With a fixed smooth
unit bump \(g\) in \((0,1)\), use the isometry
\[
 (\mathcal J F)(x,y)=x^{-1} F(\log(x/R))\lambda^{-1/2}
                         g((y-x)/(\lambda x))\quad(x>0) ,        \tag{13}
\]
zero for \(x\le0\). Its two-real-coordinate squeeze translates
\(F\) **exactly**, with no long-envelope approximation.
The ordinary joint translation derivative on unit code inputs
is bounded by
\[
 D=\frac{1+2\|a'\|_2/h+\|g'\|_2}{R}
\]
by (8) and the derivative calculation of Bed 26. The symbol
\(a\) here denotes the interpolation function below (7).
For the other estimates use
\(Y_*=(1+\lambda)R e^{L+T}\) and
\(B_j=\|g^{(j)}\|_2(e^T/(R\lambda))^j\).
There is only one transverse strip.

Take the same normalized cell projection \(P\) of the real
\(y\) coordinate as in [Bed 26](../26-grid-code/realization.md#compression-to-finite-digits)
and its polar normalization on the entire scalar waveform
space \(J\mathbb C^n\). Denote the resulting isometry by \(V\).
It differs from \(P\mathcal J\) by at most
\(1-\sqrt{1-(h_d B_1)^2}\). The physical evolution uses the
[fourth-order derivative](../26-grid-code/optimum.md#increasing-the-order-of-the-digit-derivative)
of Bed 26 with \(r=2\). Explicitly the digit derivative is
\[
 (D_{h_d,2}v)_j=
       \frac{v_{j-2}-8v_{j-1}+8v_{j+1}-v_{j+2}}{12h_d}
\]
with cyclic indices. Choose
\[
 \begin{split}
 n&=\left\lceil W\,\epsilon^{-2}\log(2/\epsilon)\right\rceil,\quad
 h=W/n,\quad R=(h\epsilon)^{-1},\\
 \lambda&=\epsilon/(R e^L),\qquad
 m\ \ge\ 4(Y_*+A+5).
 \end{split}                                                     \tag{14}
\]
Take the smallest such even \(m\) divisible by the desired fixed
denominators. Then \(m=O(R)\). One can include an increasing
set of rational steps by also imposing divisibility by the
largest factorial at most \(R\). Its least common multiple with
the fixed denominators remains \(O(R)\). For fixed windows,
\(D=O(\epsilon)\), \(\lambda R e^L=\epsilon\),
\(Y_*=O(R)\), \(B_j=O(\epsilon^{-j})\) and \(h_d=O(1/R)\).

By (17) of Bed 26, the difference between physical motion on the
projected states and projection of the two-coordinate squeeze is
bounded through time \(T\) by a constant times
\[
        R h_d^4\epsilon^{-5}+h_d\epsilon^{-1}
                  +h_d^4\epsilon^{-4}=O(\epsilon^2).
\]
The same estimate holds in reverse. This compares to the
projection of the **moved** waveform, which need not belong
to the code. Combine this with (11) before applying the polar
normalization to the intended target. Its cost at input and
target is \(O((h_d B_1)^2)\). Since \(\delta_h=O(\epsilon)\),
the actual normalized states
\[
              \psi_f=VJP_h f/\|JP_h f\|_2
\]
satisfy all time and leakage claims. The shift and phase estimates
are (7) of Bed 26 with \(D,h_d\) above. On the moved packets
they also follow by proximity to the corresponding encoded
translates. Finally (10) of Bed 26 costs
\(O(R^2+(D+\|g'\|_2/(R\lambda))^2)=O(R^2)\).
The level count \(m^2\) has the same upper bound, proving (9).

## 3. Quantifiers matter

The code contains the \(n\) step coordinates of the entire
padded interval. Only fixed interior packets and their bounded
motions are required to stay close to the code under time
evolution. The argument does **not** make every vector of the
window code evolve like a finite-dimensional unitary group.
A translate can leave through an endpoint. This is how (9)
coexists with the [exponential lower bound](../26-grid-code/optimum.md)
for uniform simulation of a whole clock. Nor are we claiming
a controlled limit with \(T\) growing at a prescribed rate.
The taper length constant in (6) may grow rapidly with \(I\).

One lower bound survives even for a single physical state.
If the unit joint translation has residual \(r<1\), let
\(X\) be real position and \(U\) that unit translation.
Then \([X,U]=U\) and
\[
  1-r^2/2=\Re\langle\psi,U\psi\rangle
       \le 2 r\|(X-\langle X\rangle)\psi\|
\]
for a unit input, by subtracting identity in the commutator
and applying Cauchy–Schwarz. Thus excitation plus one half
is at least \(\pi(1-r^2/2)^2/(4r^2)\). There is room between
this quadratic lower bound and (9).
