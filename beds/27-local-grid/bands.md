# A nearly quadratic excitation bound on the test packets

The largest derivative of the window code is a poor estimate for
the part of a fixed packet that actually moves fast. Split its
waveform into dyadic differences **before** placing it in the
oscillator. Small fast parts can occupy large positions without
charging that position cost to the entire state.

Keep all hypotheses of [the window experiment](physical.md),
including the fixed margins, and put \(B=1+\log(1/h)\).
The modified construction below gives the same \(O(\epsilon)\)
time, leakage and joint displacement errors on each fixed test
packet and its bounded motions. Its costs are
\[
 \begin{split}
 \text{mean real excitation on the test packets}
                      &\ll \epsilon^{-2}\log^4(1/\epsilon),\\
 \text{digit levels and worst real excitation on the full code}
                      &\ll \epsilon^{-4}\log^3(1/\epsilon).
                                                                    \tag{15}
 \end{split}
\]
The first bound is within logarithms of the single-translation
lower bound in [§3](physical.md#3-quantifiers-matter). The fast
displacement estimate is on the tested packets and their fixed
independent span. On the whole code the shift residual still
vanishes, at the slower bound \(O(B^{-1/2})\). Use (14) of
the earlier construction if the stronger full-code displacement
rate is needed. The time error is tested on interior packets
in either construction.

## A split that commutes with log translation

Let \(q_j=2^j h\), stopping at the first \(J\) with \(q_J\ge1\).
For a scalar waveform \(F\) of [equation (7)](window.md#one-scalar-waveform-from-the-row),
set
\[
 v_0=F,\quad
 F_j=(v_j-U_{q_j}v_j)/2,\quad v_{j+1}=(v_j+U_{q_j}v_j)/2
       \quad(0\le j<J),\quad F_J=v_J.
\]
Subscripts in this note index the split components. The
parallelogram identity gives \(\sum_j\|F_j\|^2=\|F\|^2\).
Every operation commutes with every real translation, and all
supports are in \([0,L+2]\) for unshifted code inputs. The map
to the direct sum therefore preserves all correlations.

For the normalized tested waveforms \(F=JP_h f/\|JP_h f\|\)
of the physical proof one has
\[
       \|F_j\|^2\ll q_j\log(4/q_j),\qquad
       \|F_j'\|^2\ll q_j^{-1}\log(4/q_j).                        \tag{16}
\]
Indeed \(v_j=2^{-j}\sum_{l=0}^{2^j-1}U_{lh}F\), so
\[
 \|F_j\|\le\tfrac12\|(I-U_{q_j})F\|\quad(j<J),\qquad
 (I-U_h)v_j=2^{-j}(I-U_{q_j})F .
\]
The unit-interval zero count argument of (10) gives
\(\|(I-U_{q_j})F\|\ll\sqrt{q_j\log(4/q_j)}\) while the
translate fits inside the margin. Here the translation is on
the exact grid, and the approximation error \(\delta_h\)
is absorbed. For the larger \(q_j\) use the ordinary bound 2
with constants depending on the fixed margin. For \(j=J\)
bound the amplitude by one. Apply (8) to \(v_j\) and use
\(\|F_j'\|\le\|v_j'\|\) to get the derivative estimate,
also at \(J\). On arbitrary unit code inputs the same identities
give \(\|F_j'\|\ll 1/q_j\).

## Disjoint strips of the same ratio

Take a smooth real unit function \(g\) supported inside \((1,4/3)\)
and set
\[
 R_j=B/(\epsilon\sqrt{q_j}),\qquad
 \lambda_j=\epsilon e^{-L-2}/R_j .
\]
Use the sum of (13) with \(F_j,R_j,\lambda_j\) in place of
\(F,R,\lambda\). This is still one oscillator and one digit
coordinate. The strips for \(u=(y-x)/x\) are disjoint because
successive widths have ratio \(\sqrt2>4/3\). A common squeeze
preserves the ratio and translates each waveform by the same
time. Orthogonality, also for the derivatives before digit
compression, gives the following estimates.

* For a tested packet the squared real position norm is at most
  \(e^{2(L+2)}\sum_j R_j^2\|F_j\|^2
       \ll B^4/\epsilon^2\), by (16) and
  \(\sum_j\log(4/q_j)=O(B^2)\).
* The squared derivative norm for translation of both coordinates
  is at most
  \(C\sum_j R_j^{-2}(\|F_j\|^2+\|F_j'\|^2)\ll\epsilon^2\)
  on the tested packets, by the same sum. On a general unit
  code input use \(\sum_j 1/q_j\le2/h\), giving
  \(O(\epsilon^2/(B^2 h))=O(1/B)\) instead.
* On every strip \(|x-y|\le4\epsilon/3\). The squared norm
  of the \(l\)-th digit-coordinate derivative for any unit
  input is at most \(C_l\epsilon^{-2l}\sum_j\|F_j\|^2\),
  since \(R_j\lambda_j\) is independent of \(j\). In particular
  the real-coordinate derivative, the difference between the
  joint derivative and the digit-coordinate derivative, costs
  \(O(1/\epsilon)\) in norm.

These calculations also apply on the fixed time interval with
fixed factors from the squeeze. In particular translation
residuals follow by integration of the joint derivative.
The bounds on the selected packets are unchanged under
fixed normalized linear combinations on an independent family
by its positive limiting minimum eigenvalue.

## Finite register

Use the second part of [the physical proof](physical.md#2-carry-the-waveform-into-position-and-digits).
The occupied digit radius including time evolution is
\(Y_*=O(R_0)=O(\epsilon^{-2} B^{3/2})\), since
\(h\asymp\epsilon^2/B\). Choose \(m\asymp R_0\) with the
same margins and divisibility. In the fourth-order estimate,
the residual is
\[
 \ll R_0^{-3}\epsilon^{-5}
        +R_0^{-1}\epsilon^{-1}+R_0^{-4}\epsilon^{-4}
          =O(\epsilon).
\]
The polar correction in operator norm is
\(O((R_0\epsilon)^{-2})=O(\epsilon^2/B^3)\).
For the packet **energy** this step needs care. Write the
inverse square root on the input as \(I+D\) with
\(\|D\|\ll(R_0\epsilon)^{-2}\). The extra position norm
cost is bounded by the full-code estimate
\(O(R_0\|D\|)\), and the extra derivative cost by
\(O(\epsilon^{-1}\|D\|)\). These terms are absorbed by the
packet estimates. The cell projection itself is a contraction
commuting with real position and real differentiation.
This proves (15). The polar operation only acts at preparation.
All physical motion still comes from the fixed squeeze and
the cyclic difference generator.
