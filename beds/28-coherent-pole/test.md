# A single test for an unknown pole and independent prime powers

Use the conductor-one form of [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
with the following changes.

* Multiply the **pair** of pole terms by a real \(\kappa\le1\).
* At each prime power \(n=p^r\) put \(C_n\) in the forward
  direction and \(\overline{C_n}\) in the reverse direction,
  independently, with \(|C_n|\le1\).
* Add \(b\) times the ordinary inner product, \(b\) real.

**Theorem.** If the form is positive on compact smooth log waves,
then
\[
 b g(0) \ \ge\ 50(1-\kappa)
       +\sum_{n=p^r}\frac{2\log p}{\sqrt n}
                    [-g(\log n)]\,(1-\Re C_n).                    \tag{1}
\]
Here \(g(0)>0\) and \(g(t)<0\) for **every** \(t\ge\log2\).
Consequently \(b\ge0\), and at \(b=0\) one has \(\kappa=1\)
and \(C_n=1\) for every prime power. There is no assumption
on zeros, masses or discreteness. Existence at zero scalar
then implies RH for zeta, for instance by
[Bed 25 (8)](../25-common-response/zeta.md#why-the-reference-zero-line-is-available).

This bypasses the need to know the pole strength at zero drift.
[Bed 25 (5)](../25-common-response/zeta.md#the-test) gives a much
stronger large-prime estimate when the strength is known to be
one, and treats arbitrary drift with pure point spectrum.

## The positive test

Let \(s=1/2+ix\), and use the normalization
\[
 L(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s),\qquad
 X(s)=s(s-1)L(s),\qquad
 h(x)=(25+x^2+1/4)X(s)^2,\quad
 g(t)=\frac1{2\pi}\int_{\mathbb R}h(x)e^{-ixt}\,dx .
\]
Thus \(X(0)=X(1)=1\) and \(X(s)=X(1-s)\). The function \(X\)
is real on the middle line. Hence \(h\) is even and nonnegative
there, \(g\) is real and even, and \(g(0)>0\). Stirling and the
functional equation give exponential decay up to polynomial
factors in each fixed horizontal strip of the \(x\)-plane.
For the polynomial bounds on zeta subtract the integral from
the Dirichlet sum on \(\Re s\ge1/2\) and reflect. In particular \(h\) is Schwartz and \(g\) decays
faster than any fixed exponential by contour shifting.

Write \(A(x)=-\log\pi+\Re\psi(1/4+ix/2)\). Positivity carries over to
\[
 \frac1{2\pi}\int (A(x)+b)h(x)\,dx
   +\kappa[h(i/2)+h(-i/2)]
   -2\sum_{n=p^r}\frac{\log p}{\sqrt n}\Re C_n\,g(\log n)
       \ \ge\ 0 .                                                 \tag{2}
\]
Indeed convolve \(h\) with the squared Fourier transform of an
ordinary unit bump dilated to length \(N\), dividing by \(2\pi\).
This is a nonnegative mixture of squared transforms of compact
smooth modulated waves, as in [Bed 24 §1](../24-fixed-conductor/theta.md#1-positive-tests-outside-a-compact-frequency-window).
The real integral converges by the Schwartz approximate identity.
On the inverse side \(g\) is multiplied by a compact autocorrelation
bounded by one and tending pointwise to one. Dominated convergence
applies to the prime sum and also to the pole integral
\(\int (e^{t/2}+e^{-t/2})g(t)\,dt=h(i/2)+h(-i/2)\).
This last step is needed for an unknown pole.

For the ordinary coefficients the left side of (2) is **zero**.
For a direct verification integrate
\[
        \frac{L'}{L}(s) h((s-1/2)/i)\,\frac{ds}{2\pi i}
\]
up the line \(\Re s=2\) and shift to \(1/2\).
The factor \(X^2\) removes all zero singularities, regardless of
their locations. The pole of \(L\) at 1 contributes \(-25\).
The remaining integral has zero real part by reflection.
On the original line expand \(L'/L\) as the gamma derivative
minus the prime series. Shift the gamma term and each individual
Dirichlet integral to the middle line. The initial series
converges absolutely and the resulting series does too by the
decay of \(g\). Twice the real part gives
\[
       \frac1{2\pi}\int A h
       -2\sum_{n=p^r}\frac{\log p}{\sqrt n}g(\log n)=-50 .
\]
As \(h(i/2)=h(-i/2)=25\), subtracting this ordinary identity in
(2) gives (1). The sign of \(g\) is the central point.

## A sign certificate on the whole half-line

Set \(D=x\,d/dx\) on positive arguments here and
\(K_0(x)=\int_0^\infty e^{-x\cosh u}\,du\). The Mellin transform
of \(4K_0(2\pi x)\) is \(\pi^{-s}\Gamma(s/2)^2\) for \(\Re s>0\).
Indeed the exponential integral gives
\(4\Gamma(s)(2\pi)^{-s}\int_0^\infty(\cosh u)^{-s}du\).
Substitution \(v=\tanh u\) gives the beta integral and gamma
duplication gives the claimed factor. On \(\Re s=2\),
\(\zeta(s)^2=\sum_{m\ge1}d(m)m^{-s}\), with \(d(m)\) the divisor
count. Shift the inverse integral for \(g\) there, using the
entire integrand. In Mellin inversion multiplication by
\(s(s-1)\) acts as \(D^2+D\). Since \(x^2+1/4=-s(s-1)\)
in the original frequency variable, this gives
\[
 g(t)=-4e^{t/2}\sum_{m\ge1}d(m)
      \int_0^\infty P(2\pi m e^t\cosh u)
                      e^{-2\pi m e^t\cosh u}\,du ,                \tag{3}
\]
where \(P=P_3-25P_2\) and
\[
 P_0(v)=1,\qquad P_{j+1}(v)=
        e^v(D_v^2+D_v)(e^{-v}P_j(v)),\qquad D_v=v\,d/dv.
\]
All differentiations are justified by exponential decay on the
vertical line and in the resulting series, locally uniformly in
\(t\). In particular
\[
 \begin{split}
 P(v)&=v^6-18v^5+73v^4+16v^3-250v^2+92v,\\
 P(12+w)&=w^6+54w^5+1153w^4+12160w^3+
                    63398w^2+132332w+13488 .
 \end{split}
\]
Thus for \(t\ge\log 2\) every argument is at least \(4\pi>12\)
and the entire sum in (3) has the required strict sign.
The polynomial expansion is an integer calculation. The
theorem requires no numerical integration or interval certificate.

The choice of 25 is for a useful pole penalty with an easy
integer shift. More generally any constant \(c\) from \(-1/4\)
to 25 works in its place. Indeed \(P_2(v)=v^4-8v^3+14v^2-4v>0\)
on the same half-line, and \(c+x^2+1/4\ge0\). Denote the
resulting inverse transform by \(g_c\). For any finite real
\(\kappa\) this gives
\[
 b g_c(0)\ge 2c(1-\kappa)+
   \sum_{n=p^r}\frac{2\log p}{\sqrt n}
                  [-g_c(\log n)]\,(1-\Re C_n).                     \tag{4}
\]
Taking \(c=0\) detects every coefficient independently of the
pole. Taking \(c=25\) and \(c=-1/4\) bounds the two directions of
pole error. Thus the zero-drift conclusion even holds for an
**arbitrary real pole strength**. Only the inequality
\(1-\Re C_n\ge0\) is used for the sign. The disk condition
makes equality of the real parts sufficient for full complex
equality.
