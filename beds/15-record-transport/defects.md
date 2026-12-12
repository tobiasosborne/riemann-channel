# The six-vector test after transport

Use [theorem (6)–(9)](theorem.md) and Bed 14's three scales
\(f_j(y)=\sqrt j\,y^{-1}\mathbf1_{[j,2j)}(y)\), \(j=1,2,3\)
on \([1,12)\). Write
\[
 X=SJ,\quad Y=JU,\quad Z_2=\sqrt d\,(Y-X),\qquad d=4k+1
\]
and similarly at the target. [Bed 14](../14-dilation-metric/defects.md#1-six-vectors-with-one-negative-direction)
proves that the two triples \(X,Y\) together have inertia \((5,1)\)
at every record. In the coordinates \(X,Z_2\) the limiting forms
are two copies of the ordinary mass, and
\(G\oplus G_{\ne2}\) for the derivative, with
\[
 G_{\ne2}=R-(\log3)(\chi(3)B_3+\overline{\chi(3)}B_3^*).
\]
Here \(R\) is the real and conductor background in Bed 14. We now
compare **actual transported** columns in the second record.

## Sparse copies of the missing layer

Set \(A=H^c=\{i'_2=0,d,2d,\ldots<d'\}\), with the other exponents
free, \(n=\lceil d'/d\rceil,\ r=n/d',\ s=dr\).
Equations (7) for \(f\) and \(Uf\) give
\[
 \mathcal N(TZ_2 f-\sqrt d J'_A Uf)\le2\sqrt d\,\delta .
\]
Only the state estimate is needed on \(Uf\), which need not fit a
second doubling. In fact (7)'s state estimate requires just the
packet itself to fit. Write \(W_A=r^{-1/2}J'_A U\).
The ordinary squared Gram of \(W_A\) is that of \(J'U\) exactly.
For its derivative Gram the following error from \(G_{\ne2}\)
holds in ordinary input operator norm,
\[
 \frac{\epsilon_1'}r+
 \frac{\log 2}{n}\sum_{j=0}^{n-1}2^{jd-d'}+
 \sum_{p=3,7,11,9239}
       \frac{(1-p^{-\ell'_p})\log p}{(p-1)\ell'_p}
 +\frac{2\log3}{\sqrt3}(1-\tau'_{3,1}).                          \tag{11}
\]
Indeed apply Bed 14 (7). No shift at 2 within the support ratio
6 can join two selected layers, since \(d\ge113\). The other
coordinates are free, giving (11). The second term is at most
\((\log2)/(2n(1-2^{-d}))\). For a finite number of copies
this term can depend on where the last copy stops.

For clarity, the following are explicit costs to pass from the
ideal vectors to the actual six. Use the rows
\[
 \begin{array}{c|c|c|c}
 &\text{ideal}&\text{ordinary bound on ideal}&
   \text{graph error}\\ \hline
 TX&J'_H U&Z'&\delta\\
 TZ_2&\sqrt{s}\,W_A&\sqrt{s}\,Z'&2\sqrt d\,\delta\\
 Z'_2&\sqrt{d'}\,J'_{i'_2=0} U&Z'&\sqrt{d'}CL'\sqrt{h'}
 \end{array}
\]
Here \(Z'\) without subscript is Bed 14's scalar norm bound. For rows
with last two columns \(b_i,e_i\), add at most
\(b_i e_j+b_j e_i+e_i e_j\) in either pairing. For the ideal
\(TX,TZ_2\) cross block, the ordinary pairing is zero, and the
derivative has norm at most
\(\sqrt d(r H_F+\epsilon_1')\) by counting the smaller mask.
The ideal \(TX\) diagonal is controlled by (9), and the ideal
\(TZ_2\) diagonal by \(s\) times (11) against \(s G_{\ne2}\).

## Well separated increasing records

Take \(k'\ge k^2,\ P'\ge P^2\) as in
[geometry](geometry.md#nonempty-range). Then \(n\to\infty\),
\(1\le s<1+d/d'\to1\). Thus on **all six columns** \(TX,TZ_2\)
the limiting ordinary and signed forms are exactly those for
\(X,Z_2\), with operator errors \(O(k^{-1/2})\) in these coordinates.
This also gives uniform signed and ordinary pairing preservation
on the six-dimensional source span measured per unit of the source
**terminal** norm, since the limiting ordinary matrix is positive
definite. By the strict signs in Bed 14, \(TX,TY\) together have
inertia \((5,1)\) eventually. Their minimum per squared terminal
length tends to the same number in
\((-0.1366953963,-0.1366953962)\).
In particular no positive joint metric can approximate these signed
pairings in operator norm on that whole span.

There is nevertheless substantial disagreement of vectors.
The ordinary pairing of the ideal \(TZ_2,Z'_2\) is exactly
\(\sqrt{d/d'}\) times the ordinary Gram of \(J'U\), since
only the bottom layer is shared. Hence for ordinary unit \(f\)
\[
 \|TZ_2f-Z'_2 f\|_0\longrightarrow\sqrt2,\qquad
 \mathcal N(\sqrt d\,L_c f+TZ_2 f)\longrightarrow0 .
\]
For the second assertion use (7) on
\(\sqrt d\,(TY-S'TJ)\), bounded in graph norm by
\(\sqrt d(\delta+\Delta+K(1/d'))\).
Thus \(d\,Q'(L_c f,L_c f)\to G_{\ne2}(f,f)\), using the
uniform ordinary bound on \(TZ_2\) and moving the derivative to
the error. For \(g=f_1+(1+i/2)f_2/\sqrt2+i f_3/\sqrt3\)
the limit is between \(-.105706\) and \(-.105705\), while
\(G(g,g)>.298630\) by [Bed 14 signs §4](../14-dilation-metric/signs.md#4-a-negative-residual-on-a-supported-window).
Even the two paths around this square therefore span an indefinite
space eventually. This also explains why using signed length would
miss an error.

## Reverse direction

On the target bottom layer \(TSJ=0\) and \(TJU\) agrees there
with \(J'U\) up to ordinary error at most
\(A_0\sqrt{(\bar h+2\bar h')/d'}\) by the per-divisor rectangular
bound in [height](height.md#position-and-sampling). Consequently
\[
 \|TZ_2 f\|_+\ge\|TZ_2 f\|_0\ge
        \sqrt{d/d'}\,\big(\|J'U f\|_0-A_0\sqrt{\bar h+2\bar h'}\big)
\]
for ordinary unit inputs. On the reverse of the preceding sequence this diverges for fixed
nonzero \(f\), even though \(\|Z_2 f\|_+\) stays bounded by
Bed 14 (4),(6). Thus instability can occur on normalized differences
of genuine images, without taking single-translate probes. It is
compatible with (8) on reference-unit inputs in **both** directions.
We do not infer any obstruction to other choices of correspondence.

## The full commutator even in the forward direction

On the entire marked space the crude bound is
\(\|TS-S'T\|_{+\to+}\le2\sqrt{(1+\log P')\Gamma}\)
by the ordinary contractions and [geometry (4)](geometry.md#sizes-without-packets).
There is a positive lower bound along the well separated increasing
sequence, despite [forward stability of the transport](stability.md).

Take any fixed fitting ordinary unit \(f\) and
\(w=\sqrt d\,J_{i_2=d-1}f\). By Bed 14 §§3–4 its ordinary norm
tends to one and its positive norm stays bounded, with
\(\|w\|_+^2\le Z(Z+K_F+\sqrt{d\epsilon_2})\).
But \(Sw=0\). Transport selects exactly those target denominators
with \(i'_2\equiv d-1\pmod d\) before the second doubling.
After that doubling the selected denominators are precisely \(O\)
from (7), the positive multiples of \(d\). Thus
\[
 (TS-S'T)w=-\sqrt d\,\mathbf1_O S'TJ f .
\]
Here the mask just describes where the actual map places its
coefficients. In ordinary norm the result differs from
\(-\sqrt d J'_O Uf\) by at most \(\sqrt d\,\Delta\) by (7).
Since \(dq\to1\), its ordinary norm tends to one. This proves
failure of uniform commutation on even the positive unit ball of
the marked space. The input concentrated on the top layer changes
with the record.
