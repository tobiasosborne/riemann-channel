# A shorter waveform when only specified packets are tested

The full taper test in [equation (5)](window.md#remove-a-taper-without-losing-positivity)
guards directions that the tested motions may barely see. Here
is a finite alternative with an explicit tolerance and a fallback
to that test. Use exactly the same measured row \(m_j\), window,
horizon \(T>0\) and hypotheses. Work in exact arithmetic for
the construction. The code check below measures floating-point
errors separately.

## Choose a length by the observed packet error

First compute the length \(N_{\rm full}\) sufficient for (5).
For a shorter length \(2n\le N<N_{\rm full}\), use the original
positive matrix \(M\) as the Gram in the construction of the
unitary extension. That is, skip division by \(c_j\). After
multiplying the vector taps by the sine window and factoring,
the exact new first row on the requested lags is
\[
                        \widetilde m_j=c_jm_j .                  \tag{17}
\]
This is positive definite on the step coordinates because it
is the Gram of distinct shifts of a nonzero compact scalar
waveform. In particular it has the original diagonal. For this
shorter option neither factorization nor an energy computation
is needed to score a trial length.

For each tested \(f\) take the cell coefficient vector \(u_f\)
of \(P_h f\) divided by its measured \(M\)-norm. Let \(S_k\)
denote shift by \(k\) cells, with zero padding. Allow margins
for \(|k|\le\lceil T/h\rceil+2\), eventually automatic for a
fixed positive extra margin. Accept a trial length if
\[
 \max_{f,g,k}
 |u_f^*(\widetilde M-M)S_k u_g|
          \le r_h=\min(1/10,h\log(2/h)) .                       \tag{18}
\]
Try increasing multiples of \(n\) starting at \(2n\), keeping
the first that passes. One may cap the number of short trials.
If none passes, take the full construction with division by
the taper, so \(\widetilde M=M\). The choice is made entirely
with the measured row and launch coefficients. The exact
fallback retains the bounded support result as \(h\to0\).
No assertion of eventual success at a particular short length
is needed.

## Why the time and resource bounds survive

The comparison at shift zero in (18) controls the change of
normalization to \(1+O(r_h)\) on each launch. By exact waveform
translation and (18), at every tested grid lag their normalized
matrix elements differ from those of the full construction by
\(O(r_h)\). This holds also for the one-step autocorrelation.
Thus the squared translation difference through one cell is
still \(O(h\log(2/h))\), since the cost of the full construction
is of this order by (10). The derivative identity (8) now
controls motion between grid times exactly as before. In
particular each grid translate of a launch lies in the code,
so the norm of the component outside the code at intermediate
times is \(O(\sqrt{h\log(2/h)})\).

For clarity, the intended target at a nongrid time is the same
short-wave encoding of \(P_h U_t f\). If \(k\) is the nearest
grid step, the sum of absolute differences of its unnormalized
step coefficients from those of \(P_h U_{kh}f\) is at most
\[
            h^{-1/2}\|U_t f-U_{kh}f\|_{L^1}\ll_f\sqrt h .
\]
Each step vector has squared waveform norm \(m_0\ll\log(2/h)\)
by (4) and the real integral on a cell (split at \(h\)).
The triangle inequality gives the required waveform error,
which also controls normalization. This proves (11)–(12) of
[the physical comparison](physical.md) on the specified packets
without a uniform relative estimate on other superpositions.
Fixed independent linear combinations follow by the finite
Gram minimum and the pairwise tests. For the split version
of the construction, (16) of [the band proof](bands.md)
uses the autocorrelations of the launches at grid shifts up to
a fixed small positive time. Choose that cutoff inside the
horizon and the margin. The extra \(O(r_h)\) in squared norm
is absorbed by \(q_j\log(4/q_j)\) for \(q_j\ge h\).
The remaining physical bounds use the same support, orthonormal
interpolation and derivative estimates. They continue to hold.

## A benchmark at 768 cells

[The check](checks/short.py) uses the **limiting integral**
as a stand-in for the measured row. It selects a length before
comparison with the continuous reciprocal-packet integral.
Its input consists of the same three launches, time horizon
\(\log 3\) and log window of length 4.8 as in
[the full-row diagnostic](checks/window.out). At 768 cells the
allowed grid error is 0.036052. The first passing multiple
is \(4n\), with error 0.029907.

| Sampled quantity | Full row | Packet test |
|---|---:|---:|
| Log taper length | 614.4 | 19.2 |
| Maximum normalized entry error | 0.033736 | 0.033697 |
| Maximum motion error | 0.356115 | 0.355906 |
| Maximum leakage | 0.279423 | 0.279261 |

The last three rows compare to the continuous targets or to the
encoded translates on 51 times **before digit discretization**.
The small differences of errors have no asserted sign in general.
The shorter length matters because the bounds on position contain
the exponential of log support. The remaining support cost is
still substantial. This diagnostic does not establish an efficient
physical realization or any uniform shortening factor.

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B beds/27-local-grid/checks/short.py
~~~

[Saved results at all five resolutions](checks/short.out)
