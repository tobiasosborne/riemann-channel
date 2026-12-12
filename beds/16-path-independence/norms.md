# Why multiplying one-step positive norms fails

On \([1,12)\), or any fixed window of endpoint ratio greater than
two, there exist \(\eta>0\) and a starting depth such that for
**every** pair of distinct level primes with \(k'>k\) beyond
that depth,
\[
                     \|T_{R'R}\|_{+\to+}\ge1+\eta.                \tag{14}
\]
In particular even on the fast divisible chains in
[stability](stability.md) the product of individual positive norms
diverges with the number of steps. Uniform bounds on the **norms
of products** there follow from the composite calculation. This
distinction concerns arbitrary marked inputs. The following
witnesses are concentrated on individual layers.

## Approximating the positive norm from the signed measurement

Take an ordinary unit packet
\(f_c(y)=e^{c/2}\mathbf1_{[b,b+e^{-c})}(y)\) strictly inside
the window with room for \(U_2 f_c\), for large \(c>0\).
Use \(k\to\infty\) **at fixed \(c\)**. On one layer \(i_p=j\)
at \(p=2\) or \(3\) write
\(w=\sqrt{\ell_p}J_{i_p=j}f_c\), keeping all other exponents free.
The same estimates hold with \(U_2 f_c\). Then
\[
  \|w\|_0^2=1+o(1),\qquad \|(D-c)w\|_0\le C_*+o(1)
\]
where \(C_*\) is independent of \(c,p,j\). To see the second,
keep the bounded position part and subtract \(c\) in the frequency
part of [Bed 14 (9)](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm).
In the scaled real frequency integral the multiplier becomes
\(\log|t|-c\). Each half of the signed packet has Fourier transform
bounded by a constant times \(e^{-c/2}\min(1,e^c/|t|)\), also for
the dilate. The substitution \(s=e^{-c}t\) bounds the integral
by a constant times
\(\int \log^2|s|\min(1,|s|^{-2})\,ds<\infty\).
The finite displacement bound is uniform after layer normalization.
For fixed \(c\) the sampling errors still tend to zero after
multiplication by \(\ell_p\), by expanding the shifted square
and using Bed 14 §§2–4 (frequency alone for the mixed term).
A sum of two such vectors with bounded coefficients has the same
bound with a larger constant.

Since \(0\le |x|-x\le(x-c)^2/(2c)\) for real \(x\), these tests
satisfy
\[
 0\le\|w\|_+^2-\|w\|_0^2-Q(w,w)
            \le O_W(1/c)+o_c(1),\qquad Q(w,w)=c\|w\|_0^2+O_W(1)+o_c(1).
                                                                  \tag{15}
\]
Here \(o_c(1)\) tends to zero with the records for fixed \(c\).
We need this upper estimate only at the source. At the target
use \(|D'|\ge D'\).

By [packets (8)](packets.md) with the appropriate final mask,
the actual image of a single normalized layer is within \(o_c(1)\)
in graph norm of
\(\sqrt{\ell_p}J'_{\{i'_p\bmod\ell_p=j\}} f_c\).
The multiplier \(\sqrt{\ell_p}\) is harmless by (1).
All ordinary and signed entries can therefore be computed to
\(o_c(1)\) by [Bed 14 (7)](../14-dilation-metric/theorem.md#2-restricting-the-divisor-sum-in-the-proof).
In particular, put \(l=\ell_p,\ l'=\ell'_p\),
\(I=\{j,j+l,\ldots<l'\}\), \(s=l|I|/l'\). For a single layer
the source and target values of \(\|\cdot\|_0^2+Q\) are
\[
 \begin{split}
 C_c+(\log p)p^{j-l}+o_c(1),\qquad
 s\left(C_c+\frac{\log p}{|I|}\sum_{i\in I}p^{i-l'}\right)+o_c(1),
 \quad C_c=1+R(f_c,f_c).
 \end{split}                                                     \tag{16}
\]
Here \(R\) is the Bed 14 real and conductor background. The support
of the individual packet has ratio below two, so all directed shifts
vanish. Other diagonal terms are \(o(1)\). Common normalized dilation
leaves \(C_c\) unchanged and \(C_c=1+c+O_W(1)\) by (15).

## A uniform gap

Suppose there were a sequence with \(k\to\infty,\ k'>k\) and
operator norms bounded above by \(1+o(1)\). Pass to subsequences
as follows.

* First suppose \(k'/k\to\infty\). Put \(d=4k+1,\ d'=4k'+1\) and use
  \[
    w=\sqrt{d/2}\big(J_{i_2=d-1}f_c+iJ_{i_2=0}U_2 f_c\big).
  \]
  The two source layers have no connecting shift on this support.
  The source value in (16), averaged over the two components, is
  \(C_c+(\log2)/4+o_c(1)\). In the target both relative counts tend
  to one and both average diagonal corrections tend to zero by
  geometric summation. The last layer in one copy now connects
  **upwards to the bottom of the next**. The weight
  \[
       \frac d{d'}\sum_{1\le r,\ rd<d'}(1-2^{rd-d'})
  \]
  tends to one. The two orientations give \(+(\log2)/\sqrt2\)
  in total since \(\chi(2)=i\) and
  \(B_2(f_c,U_2 f_c)=1/\sqrt2\). Thus the target lower bound
  exceeds the source signed expression by a fixed positive
  amount. Choose \(c\) large enough for (15) to preserve a strict
  gap. The source norm stays bounded at that fixed \(c\).
* Otherwise we may take \(l=k+1,\ l'=k'+1\) with
  \(q=\lceil l'/l\rceil\ge2\) fixed and \(l'/l\to r\le q\).
  If \(r<q\), use the bottom 3-layer. Its relative count tends
  to \(q/r>1\). Equations (15)–(16) give a strict gain by taking
  \(c\) sufficiently large.
* If \(r=q\), put \(a=ql-l'=o(l)\). On any subsequence with
  \(3^a>q\) use the 3-layer \(j=l-a-1\). It has \(q\) copies,
  the last at \(l'-1\), and \(s\ge1\). The target gain in (16)
  is at least
  \[
                 \frac{\log3}{3}(1/q-3^{-a})+o_c(1).
  \]
  This has positive lower limit by integrality of \(a\).
  Again (15) suffices for a large fixed \(c\).
* The remaining case has \(3^a\le q\). Then \(d=4l-3\) and
  \(d'=qd+3(q-1)-4a\), with strictly positive bounded excess over
  \(qd\). Indeed for \(a\ge1\), \(3(3^a-1)>4a\), and \(a=0\)
  is immediate. The bottom 2-layer now has relative count tending
  to \((q+1)/q>1\). Apply (15)–(16) once more.

Every subsequence case contradicts the assumed upper bound, proving
(14). This argument uses the full spectral inequality (15). A
calculation only with the signed compression would not justify
the claimed gap.
