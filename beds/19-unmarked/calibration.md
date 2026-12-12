# Removing even a moving scalar before the spectral readout

In [the recurrence argument (16)](packets.md#the-scalar-is-observable-from-recurrences)
the record limit came first. Here is a **finite calibration** on
the trace ideal at each record. It tolerates an arbitrary common
derivative shift, with no bound on its size, in exact arithmetic.
It uses the equal-layer family and the meter of (6) with
\(\sigma_R=O(1)\), including the exact minimizer. Assume the
discrete arithmetic representation of Bed 09 as in Bed 18.
No individual energy or gap is supplied to the procedure.

Let \(D_w\) be the unshifted derivative in (5) with this meter and
let \(D_{\rm obs}=D_w+c_R I\). This models changing the varying
squared norm by a positive common factor equal to 1 at zero and
of derivative \(c_R\). Let \(p_*\) be the first prime absent from
the record base and take
\[
 A=\log k,\qquad
 L=\left\lfloor\min(\sqrt A,\tfrac14\log p_*)\right\rfloor .
\]
Use only records with \(L\ge2\). Along any increasing cofinal
sequence \(L\to\infty\). Fix any nonzero smooth test \(\psi\)
compactly supported in \((-1,1)\) with ordinary norm one. In log
coordinates use the \(2L+1\) probes
\[
 z_j(y)=L^{-1/2}\psi(y/L)e^{-ijy/L},\qquad -L\le j\le L.
\]
Write \(J=J_R\) for the equal-layer encoding (11), with the usual
conversion to physical functions. Compute
\[
 \widehat c_R=\min_{|j|\le L}
        \frac{\langle Jz_j,D_{\rm obs}Jz_j\rangle_0}
             {\langle Jz_j,Jz_j\rangle_0},\qquad
 D_{\rm cal}=D_{\rm obs}-\widehat c_R I .                       \tag{17}
\]
The same height and derivative are used on all labels. In
particular the calibration is applied to **both** measured matrices
in Bed 18, subtracting \(\widehat c_R X^*X\) and
\(\widehat c_R X^*Y\), respectively. A measured input Gram that
needs a correction cannot be repaired by changing the input
alone.

For every fixed \(N>0\),
\[
                |\widehat c_R-c_R|=O_{\psi,N}(L^{-N}) .          \tag{18}
\]
The implied constants may depend on the bound for \(\sigma_R\)
and the fixed character. For the proof the scalar cancels
**exactly** with the sampled denominator. All probes fit in
\([e^{-L-1},e^{L+1})\), a complete window by the definition
of \(L\). Under \(f(x)=x^{-1/2}z_j(\log x)\) their four profile
bounds of Bed 17 are \(e^{O(L)}\), uniformly in \(j\). The
log-coordinate derivatives of the modulations have frequencies
of magnitude at most one. The prime-power set has at most
\(e^{2L+2}\) elements with exponents \(O(1+L)\).
The ordinary denominators differ from 1 by \(e^{O(L)}O(h)\).
By [Bed 17 (5)](../17-prime-completeness/packets.md#quantitative-estimates)
and [the stability calculation (9)–(10)](height.md#stability-after-rotation)
the unshifted measured numerators differ from \(E(z_j,z_j)\)
by at most
\[
              e^{O(L)} O((1+b_R)/k+P^{-1/5}).
\]
Here \(b_R\) is the displacement bound of Bed 18, growing at
most logarithmically in \(k\). These errors are smaller than any
inverse power of \(L\), since \(A\ge L^2\). This gives the lower
estimate in (18) by positivity.

For an upper estimate choose an open subinterval of \((-1,1)\)
whose closure misses the discrete spectrum. Such an interval
exists by local finiteness. Some grid point \(j/L\) is eventually
separated from the spectrum by a fixed positive distance. By the
weighted unit-interval count in Bed 09 and rapid Fourier decay,
\[
 E(z_j,z_j)= L\sum_\gamma m_\gamma
          |\widehat\psi(L(\gamma-j/L))|^2
             =O_{\psi,N}(L^{-N})
\]
for every \(N\). Indeed bound the transform by
\(C_M(1+|s|)^{-M}\), use the fixed distance in the bounded
part and sum \(O(\log(2+n)n^{-2M})\) in the tail. The minimum
in (17) needs no knowledge of the chosen gap. This proves (18).

## One measured schedule including calibration

Use (13) and (16) of [Bed 18](../18-rational-clock/spectrum.md)
with \(D_{\rm cal}\). Try \(1\le n\le\lfloor\sqrt{\log L}\rfloor\)
and retain the largest supported mesh with calibrated Gram minimum
at least \(L^{-1/4}\). Skip a record if necessary. Every fixed
mesh eventually passes. The proof of Bed 18 (18)–(19) applies
as follows. Its unshifted entry error is
\[
 e^{O(n)}O(A^{-1/2}\log(2A))
     \le L^{-1+o(1)}
\]
using \(A\ge L^2\) and eventual decrease in \(A\). The extra
entry error from (18) is superpolynomially small in \(L\) since
ordinary input and output lengths are at most \(e^{O(n)}\)
by (14) there. The dimension is \(L^{o(1)}\). Thus the reference
minimum is eventually at least \(L^{-1/4}/2\) and
\(\sqrt d\,h_*\le L^{-3/4+o(1)}\) in the notation of (17)–(18)
there. The full positive errors on measured-unit superpositions
are bounded by \(L^{-3/8+o(1)}\) using (14) there with the
graph bound of [height.md](height.md#stability-after-rotation).
This uses the absolute derivative **after calibration**, since the
raw shift can be arbitrarily large. Hence the extended resolvent,
spectral projections and seed masses retain the same limits.

The rule is stable to an additional absolute error \(\delta\) in
each of the calibration ratios by the Lipschitz bound for the
minimum. Numerical subtraction of a very large common offset can
still lose significant digits. The claim concerns exact measured
values and the stated asymptotic error, with no floating-point
precision guarantee.
