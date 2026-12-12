# A fixed interval of measured lags has a bounded-length realization

Work in log position with the metric \(E\) of
[Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
for a fixed primitive character. Assume GRH in this sector.
Use the same pinned geometric inputs and increasing cofinal records as
[Bed 18](../18-rational-clock/REPORT.md), including the
[Bed 22 extension](../22-zero-mode/REPORT.md) when needed.
The global spectral data are used in proving convergence only.
The preparation below reads a row of measurements of one
moving wave.

Fix a bounded log window \(I\) of length \(W>0\). Include
margins on both sides for all packet motions being tested.
Divide it into \(n\) equal half-open cells of width \(h=W/n\).
Let \(e_j\) be their ordinary \(L^2\)-normalized indicators,
\(0\le j<n\). The target matrix has entries
\(G_{ij}=g_{j-i}\), \(g_j=E(e_0,U_{jh}e_0)\),
\(g_{-j}=\bar g_j\). As usual \(U_t v(y)=v(y-t)\).

## A uniform lower bound at fixed window

There is a constant \(c_I>0\), independent of \(n\), with
\[
                        G\ge c_I I_n.                            \tag{1}
\]
To prove this on all compact BV profiles in \(I\), the real
spectral density times \(2\pi\) is
\(\log(2+|\xi|)+O_q(1)\) by the digamma asymptotic. The prime
shifts meeting \(I\) are finite in number and bounded on
ordinary \(L^2\). The two pole moments at conductor one are
bounded on this fixed interval too. Consequently
\[
 \int \log(2+|\xi|)|\widehat u(\xi)|^2\,d\xi
                       \ll_I E(u,u)+O_I(\|u\|_2^2).               \tag{2}
\]
If (1) failed, there would be ordinary unit profiles \(u_k\)
with arithmetic norm tending to zero. Equation (2) makes
their Fourier tails uniformly small in \(L^2\). On each bounded
frequency interval, the transforms and their first derivatives
are uniformly bounded by the fixed support and Cauchy–Schwarz.
Extracting on increasing intervals gives a strong \(L^2\) limit,
whose inverse transform is supported in \(I\) and has norm one.
At each reference ordinate the transforms tend to zero by the
positive zero sum. The limiting transform therefore vanishes
at every such ordinate. It is entire of exponential type, with
at most linearly many zeros by Jensen's formula, whereas
[Bed 14 §1](../14-dilation-metric/signs.md#1-strict-positivity-of-the-target-on-fixed-spans)
gives superlinearly many distinct ordinates. This contradiction
proves (1). Neither the bound \(c_I\) nor the zero set is needed
as an algorithm input.

## One row from actual motion

On an enlarged window containing the full path with fixed
margins, use the rational step \(V_R\), step time \(t_R\),
encoding \(J_R\) and full derivative \(D_R\) of Beds 18 and 22.
Measure
\[
 m_j=\langle J_R e_0,D_R V_R^{[k_j]} J_R e_0\rangle_0,\qquad
 k_j=\operatorname{nearest}(jh/t_R),\qquad 0\le j<n .             \tag{3}
\]
The input log cells are converted to real position by the
Bed 09 unitary change. Form the Hermitian Toeplitz matrix
\(M_{ij}=m_{j-i}\) by conjugate extension. The movement in (3)
uses the ordinary arrows, without orthogonalizing on a measured
packet span. In the trace version take the paired trace of the
same measurement. For fixed \(n\), [Bed 18 (9)](../18-rational-clock/time.md#from-time-steps-to-translations)
and the fixed-pair estimates imply \(m_j\to g_j\). Compare the
second slot first with the translate at **exactly** \(k_jt_R\).
Only the missing layers and the real sampling mesh enter that
comparison against the graph bound on the first slot. Then
pass to the arithmetic pairing at this rounded time. Control
the remaining time difference in \(E\) alone, as detailed below.
The [time estimates](../18-rational-clock/time.md#choose-a-step-from-the-record)
and [enlarged graph bound](../22-zero-mode/operator.md#controlling-unprojected-motion)
do not justify multiplying the ordinary time-rounding error
by the graph bound.

Use records large enough at each resolution that
\[
              \|M-G\|\le n\max_j |m_j-g_j|\le h^2 .              \tag{4}
\]
This is an accuracy requirement for the proof, with a way of
meeting it independent of the desired entries. For example
at fixed \(I,q\) use the first eligible cofinal record with
\(\log k\ge n^{20}\), complete on the enlarged window, with
the Bed 18 step and the Bed 22 regulator covering it. This
suffices eventually, as follows. In the notation \(A=\log k\)
the step has \(t_R=O(A^{-1})\) and \(1/t_R=O(k^{1/8})\).
The four profile bounds of Bed 17 for each cell are \(O_I(\sqrt n)\).
Ordinary motion loses at most
\[
 O_I\left(\sqrt{A k^{-7/8}}+\sqrt{n t_R}
                   +\sqrt n(1+k^{1/8})P^{-1/5}\right)
\]
by the missing-layer and mesh calculation of Bed 18 (9).
Here \(\sqrt{n t_R}\) bounds the ordinary norm change of a
box translated by at most \(t_R\). The graph bound on the
other slot is at worst
\(O_{I,q}(\sqrt n(1+\sqrt A\log(2A)))\) by homogeneity applied
to the uniformly BV cells \(e_j/\sqrt n\). Multiplying
these crude bounds at \(t_R=O(A^{-1})\) alone would not give
the required estimate. Instead first compare to the **rounded**
translate, with the first and third errors only. Apply the
intended entry estimate of Bed 22 (5) at that translate, with
error \(O_{I,q}((1+A)/k+n E_{\rm samp}+\sqrt n B/\sqrt P)\).
The remaining rounding error is in the limiting metric.
For a cell its transform is bounded by
\(C_I\sqrt n\min(1,1/|\xi|)\). The unit-interval zero count
and \(|1-e^{i\xi t}|\le\min(2,|\xi t|)\) give
\(\|U_t e_0-e_0\|_E^2\ll_{I,q}n |t|\log(2/|t|)\)
for \(0<|t|<1/2\), and \(\|e_0\|_E^2\ll_{I,q}n\).
Thus the last entry cost is
\(O_{I,q}(n\sqrt{\log(2A)/A})\). All errors after multiplication
by \(n\) are \(o(h^2)\) with the stated schedule. The enormous
record cost is separate from the physical size of the code.

### An aligned mesh with a smaller record requirement

If the endpoints of the padded interval can move, keep its
left endpoint and choose
\[
 h'=t_R\left\lceil W/(nt_R)\right\rceil,\qquad
 n'=\lceil W/h'\rceil .
\]
The interval now covers the old one and extends it by less than
\(h'\). Choose \(A=\log k\ge C_W n\) so that \(t_R\le W/n\).
Then \(W/n\le h'\le2W/n\), \(n/2\le n'\le n\), and every
lag is an exact number of steps. Work in a fixed slightly larger
interval with its original margins for all the uniform estimates.
The rounding term is zero and all other costs above, even after
the factor \(n'\), decay faster than any power of \(1/n\) by
[the record bounds](../17-prime-completeness/records.md).
This proves (4) with primes on the mesh variables and the same
subsequent rates. Completeness, the regulator and the cofinal
conditions still apply. The linear condition on \(\log k\)
is sufficient here, without a claim about the size of the first
record meeting all the requirements.

## Remove a taper without losing positivity

For \(N\ge4n\) define the real unit vector
\(b_k=\sqrt{2/(N+1)}\sin(\pi(k+1)/(N+1))\) for \(0\le k<N\),
extended by zero. Its autocorrelations \(c_j=\sum_k b_k b_{k+j}\)
satisfy
\[
        0\le1-c_j\le\tfrac12(\pi j/(N+1))^2,\qquad c_0=1 .
\]
This follows from the one-step sine difference norm and
telescoping \(j\) steps. Try \(N=4n,8n,16n,\ldots\) and stop
at the first positive definite matrix
\[
                         B_{ij}=m_{j-i}/c_{j-i}.                  \tag{5}
\]
If \(M\) itself is not positive, use a later record. Eventually
(1) and (4) give \(M\ge c_I I_n/2\), and the test succeeds
with \(Nh\) bounded by a constant depending only on the fixed
window and character.

For this last assertion it is essential to control the off-diagonal
entries without a factor \(\log n\). In fact
\[
              \sum_{j=1}^{n-1}(jh)^2|g_j|\ll_{I,q}1 .            \tag{6}
\]
Write \(\rho_h(t)=(1-|t|/h)_+\). Each prime-power shift contributes
a bounded weight times \(\rho_h(jh-\log p^r)\), meeting at most
two indices, with only finitely many shifts in range. The pole
entries are \(O_I(h)\) each. Off the diagonal the real kernel
contributes the negative integral of \(\rho_h(jh-s)\) times
\(e^{-(\delta+1/2)s}/(1-e^{-2s})\) over \(s>0\).
For \(j\ge2\) this is \(O_I(1/j)\). For \(j=1\) the triangular
factor is \(s/h\) at the origin and the integral is bounded.
This proves (6). The bound transfers to the measured row by
(4). Thus maximum absolute row sums give
\(\|B-M\|\ll_{I,q}(Nh)^{-2}\), proving the claim. The taper
leaves the divergent diagonal untouched.

## One scalar waveform from the row

Write \(B\) as the Gram of \(v_0,\ldots,v_{n-1}\) in dimension
\(n\), antilinear first convention. Toeplitz structure makes
\(v_j\mapsto v_{j+1}\) on \(0\le j<n-1\) an isometry. Complete
it to a unitary \(U\) in this finite space, for instance by
matching the residual directions of the omitted columns with
positive real residual coordinates. The vector sequence
\(b_k U^{-k}v_0\) has inner product with its right shift by
\(j\) equal to \(c_j\langle v_0,U^j v_0\rangle=m_j\)
for \(0\le j<n\). Its full autocorrelation polynomial is
nonnegative on the unit circle, being the squared norm of
the corresponding vector polynomial. Replace it by a scalar
sequence \(a_0,\ldots,a_{N-1}\) with the **same** autocorrelations.
Indeed its Laurent polynomial has conjugate reciprocal pairs of
off-circle roots and even-order zeros on the circle. After
removing zero extreme coefficients, choose one of each pair
and half of each circle multiplicity. The squared modulus of
the resulting polynomial is a positive constant multiple of
the original on the circle by matching all roots after clearing
the powers of the variable. Normalize and pad with zeros. This
is the finite Fejér–Riesz factorization. The vector version
itself also works with \(n\) transverse channels.

Choose a real \(H^1\) function \(\beta\) supported on \([0,2]\)
with orthonormal integer translates and constant periodization
one. One explicit choice on \([0,1]\) is
\[
 a(t)=t+c\sin(2\pi t),\quad c=1/\pi+\sqrt{1/\pi^2+1/3},
 \qquad \beta(t)=a(t),\quad \beta(t+1)=1-a(t).
\]
Indeed \(\int_0^1 a(1-a)=1/6+c/\pi-c^2/2=0\),
giving orthogonality at one step and unit norm. Endpoints
match continuously. With
\(\beta_h(s)=h^{-1/2}\beta(s/h)\) let
\[
     F_0(s)=\sum_{k=0}^{N-1}a_k\beta_h(s-kh),\qquad
     F_j=U_{jh}F_0 .                                             \tag{7}
\]
Thus \(\langle F_i,F_j\rangle=m_{j-i}\) exactly. The total
support is in \([0,L]\) with \(L=(N+n)h=O_{I,q}(1)\). For
any finite linear combination \(F\) of the grid translates,
including shifts beyond the listed window,
\[
       \|F'\|_2=\frac{\|a'\|_{L^2(0,1)}}h\|U_h F-F\|_2
                     \le\frac{2\|a'\|_2}h\|F\|_2 .               \tag{8}
\]
On each cell the derivative multiplies the difference of adjacent
coefficients, while the translates are orthonormal. The first
equality, stronger than the last bound, controls motion of
packets with jumps between grid times.

The lifting data enter in (3) and determine the row before the
finite factorization. The auxiliary \(U\) supplies a positive
extension of a finite lag sequence. It is discarded after (7).
Physical evolution uses only an actual translation of this
waveform in log position.
