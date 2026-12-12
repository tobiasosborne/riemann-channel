# A smaller register when only packet correlations are prescribed

Keep the fixed window, packets, times and assumptions of
[the band construction](bands.md). Set \(B=1+\log(1/h)\), with
\(h\asymp\epsilon^2/B\). There is a **reduced** window code giving
the same \(O(\epsilon)\) errors on the packets, with
\[
 \begin{split}
 \text{packet excitation}&\ll\epsilon^{-2}B^4,\\
 \text{digit levels and worst excitation on the reduced code}
                   &\ll \epsilon^{-3}B^2.                       \tag{19}
 \end{split}
\]
The full reduced code has joint shift residual
\(O(\epsilon^{1/4})\) and modulation residual \(O(\epsilon)\).
Time accuracy and leakage from that code are asserted on the
tested interior states only. The estimates include all bounded
test times in both directions. The preparation changes and no
longer realizes the entire measured cell matrix.

The reason a reduction works is that a band of squared norm
\(O(\epsilon)\) in both packets contributes only \(O(\epsilon)\)
to their correlation. Simply dropping that band can still move a
state by \(O(\sqrt\epsilon)\). We compare motion **within** the
new encoding using a contraction that commutes with translation.
A second average bounds derivatives on the reduced code.

## Two averages and a singular value cutoff

Use the scalar waveforms of [equation (7)](window.md#one-scalar-waveform-from-the-row)
or [the shorter option](short.md). Write \(H_h\) for the finite
span of the window waveforms, in ordinary log norm. For \(j\le J\)
as in [the split](bands.md#a-split-that-commutes-with-log-translation)
put
\[
 q_j=2^j h,\qquad A_j=2^{-j}\sum_{l=0}^{2^j-1}U_{lh}.
\]
Let \(a\) be the first index with \(q_a\ge\epsilon/B\).
For small \(\epsilon\), \(q_a<2\epsilon/B\) and \(0<a<J\).
Apply the original split to \(A_aF\), keeping just the bands
of indices \(a,\ldots,J\). Thus the retained map \(K\) has
components
\[
 K_jF=(I-U_{q_j}) A_j A_a F/2\quad (a\le j<J),\qquad
 K_JF=A_J A_a F .
\]
This contraction is defined on the entire log line. It commutes
with translations and \(\|KF\|^2=\|A_a^2 F\|^2\) by telescoping.
For a normalized tested launch or encoded translate \(F\),
\[
 0\le 1-\|KF\|^2
       \le 2(1-\|A_aF\|^2)
       \ll \sum_{j<a}q_j\log(4/q_j)
       \ll q_a\log(4/q_a)\ll\epsilon.                            \tag{20}
\]
The first bound follows from \(1-|z|^4\le2(1-|z|^2)\)
on the Fourier multiplier of \(A_a\). The sum uses (16).
For a nongrid translate in the short construction,
[the one-cell comparison](short.md#why-the-time-and-resource-bounds-survive)
changes the waveform by \(O(\epsilon)\) in norm from a grid
translate. This also preserves (16), by applying the difference
identity (8) after averaging, at cost \(O(\epsilon/q_j)\)
in derivative norm. Its square is \(O(\log(4/q_j)/q_j)\) since
\(q_j\ge h\). The loss in (20) is translation invariant.

Let \(Q\) be the spectral projection of
\((K|_{H_h})^*(K|_{H_h})\) for eigenvalues at least \(\epsilon\).
Use the reduced space \(KQH_h\) in the ordinary direct sum norm.
Prepare each waveform as \(KQF\) divided by its norm. This is
a linear map followed by normalization, as for the original
packets. On tested inputs,
\[
 \|(I-Q)F\|^2\le(1-\|KF\|^2)/(1-\epsilon)=O(\epsilon),\qquad
 \|K(I-Q)F\|=O(\epsilon).                                        \tag{21}
\]
In particular the new normalization factor is \(1+O(\epsilon)\).
For two tested inputs the change of their correlation under
\(K\), even after a time shift in one slot, is at most the
geometric mean of their losses in (20). Apply Cauchy–Schwarz
to the positive operator \(I-K^*K\) on the full line, using its
translation invariance. Equation (21) handles the two cutoffs.
For motion compare \(U_t KQF\) with \(KQF_t\), where \(F_t\)
is the separately encoded translate. Remove \(Q\) on each side
by (21), then use contraction and [equation (11)](physical.md#1-approximation-in-the-arithmetic-space).
This gives \(O(\epsilon)\) norm error after normalization too.
No commutation of \(Q\) with translations is assumed. The proof
applies to normalized fixed independent combinations by the
positive limiting Gram minimum.

## Radii and derivatives

Averaging and splitting put the retained components of every
untranslated code vector in \([0,L+3]\). In the disjoint strips
of [the band proof](bands.md#disjoint-strips-of-the-same-ratio)
take
\[
 b_j=\min(2^{(j-a)/2},B),\quad R_j^2=\frac{B b_j}{\epsilon^2 q_j},
 \qquad \lambda_j=\epsilon e^{-L-3}/R_j,\qquad
 R_* = R_a \asymp\epsilon^{-3/2}B .
\]
Here \(R_j/R_{j+1}\ge 2^{1/4}\). Take the smooth real unit bump
supported inside \((1,9/8)\) to keep all strips disjoint. The
identity \(\sum_{j=a}^J b_j^{-1}=O(1)\) follows from the initial
geometric progression and \(J=O(B)\). This allocation saves
one logarithm in \(R_*^2\) compared with \(b_j=B\) throughout.

On a tested \(F\), the additional average is a contraction on
each original component and its derivative. Hence (16) gives
\[
 \begin{split}
 \sum R_j^2\|K_jF\|^2
  &\ll\epsilon^{-2} B\sum b_j\log(4/q_j)
      \ll \epsilon^{-2} B^4,\\
 \sum R_j^{-2}(\|K_jF\|^2+\|(K_jF)'\|^2)
  &\ll (\epsilon^2/B)\sum \log(4/q_j)/b_j
      \ll \epsilon^2.                                            \tag{22}
 \end{split}
\]
These are the position and joint translation derivative estimates
before \(Q\). Removing \(K(I-Q)F\) adds at most \(O(R_*\epsilon)\)
to the position norm. For its joint derivative use
\[
 \|(K_jG)'\|\ll q_j^{-1}\|A_aG\| ,
\]
which follows from (8) and
\((I-U_h)A_j=2^{-j}(I-U_{q_j})\).
The amplitude satisfies \(\|K_jG\|\le\|A_aG\|\).
Taking \(G=(I-Q)F\), the squared derivative cost is at most
\[
 C\,\frac{\epsilon^2}{B}\|G\|^2\sum_{j=a}^J\frac1{q_j b_j}
       \ll \frac{\epsilon^3}{B q_a}\ll\epsilon^2 .
\]
Thus (22) survives the cutoff.

For any unit vector of the reduced code write it as \(KG\)
with \(G\in QH_h\). Then \(\|G\|\le\epsilon^{-1/2}\) and
\[
 \|A_aG\|^2\le\|G\|\|A_a^2G\|\le\epsilon^{-1/2}.
\]
Use Cauchy–Schwarz in frequency for the first inequality.
The same derivative calculation now costs
\(O(\epsilon^2\epsilon^{-1/2}/(B q_a))=O(\epsilon^{1/2})\)
in squared norm. This gives the full-code shift rate above.
The largest occupied position is \(O(R_*)\). On all unit
inputs, \(|x-y|\ll\epsilon\) and the \(l\)-th digit-coordinate
derivative has norm \(O_l(\epsilon^{-l})\), since all strips
have the same \(R_j\lambda_j\). As in the original split,
the real derivative therefore costs \(O(\epsilon^{-1})\) in
norm. All support and derivative estimates allow fixed squeeze
factors over the prescribed times.

## Finite digits at this radius

Choose \(m\asymp R_*\) with the old divisibility conditions and
room for the radius, translations and six neighboring cells in
either direction. Use \(h_d=1/m\) and the skew-adjoint stencil
of [Bed 26 (17)](../26-grid-code/optimum.md#increasing-the-order-of-the-digit-derivative)
with \(r=4\). In that estimate improve the centering term to
\(h_d^2\|f''\|/2\). Indeed on each digit cell the integral of
\(y-y_j\) vanishes. Subtract the cell mean of \(f'\) before
multiplying by \(y-y_j\), then apply the cell Poincaré estimate
to \(f'\) and the contraction of the normalized cell integral.
Summing the squared errors gives the stated bound. Thus the
generator error on the occupied states is at most a constant
times
\[
 R_*^{-7}\epsilon^{-9}+(R_*\epsilon)^{-2}
                         +(R_*\epsilon)^{-8}=O(\epsilon).        \tag{23}
\]
Integrating as in Bed 26 gives the required uniform motion error.
Polar normalization of the cell projection on \(KQH_h\) costs
\(O((R_*\epsilon)^{-2})=O(\epsilon/B^2)\) in operator norm.
For packet energy its extra position norm costs at most this
times \(O(R_*)\), absorbed in (22). The digit projection itself
contracts and commutes with real position and differentiation.
The physical shift and phase estimates now follow from (7) of
Bed 26 on this code. The actual physical motion differs by
\(O(\epsilon)\) from the separately encoded translated packet,
so leakage from the reduced code and displacement errors on
these motions are \(O(\epsilon)\). The real squeeze and digit
unitary preserve the excitation bounds up to fixed factors.
This proves (19). Neither a lower bound of this order on digit
levels nor a uniformly invariant reduced code is claimed.

## Finite diagnostic

[The check](checks/reduced.py) sets \(\epsilon=\sqrt{hB}\) and
uses the conductor-5 limiting integral on an extended interval.
It applies each average by convolution, diagonalizes the retained
Gram relative to the original one, and evaluates the cutoff and
shift in both orders. The extra lags are used to evaluate the
boundary tail of the translated cutoff. A separate Gaussian test
checks the second-order cell-centering estimate.

At 768 cells the cutoff leaves 92 directions. On the three
launches at 15 grid times the maximum norm difference between
the translated and re-encoded reduced states is 0.002508. The
maximum normalized entry change from the original **cell**
calculation is much larger at 0.135006, for \(\epsilon=0.19486\).
These two diagnostics need not track one another. The averaging
width doubles at this resolution and the entry change rises
slightly from 384 cells. The [saved output](checks/reduced.out)
is a check before digit projection. The reduced dimension is
distinct from the number of digit levels in (19).
