# What the Euler product sees

This check applies to both constructions. It also explains why real
residues alone leave room for the counterexamples. Write
\(\mathcal X\) for the spectrum and \(m_\xi\) for the mass in
the packet normalization of [Bed 09 (4)](../09-dilation/dilation.md#2-where-the-assumption-enters).
In each construction \(\sum_{|\xi|\le T}m_\xi\ll 1+T\log(2+T)\).
Use \(d_p=0\) in the first construction.

In \(\Re s>1\) define
\[
 \mathcal L(s)=
 \left(\frac{5e^b}{\pi}\right)^{s/2}\Gamma((s+1)/2)
 \exp\left(\sum_{p\ne5}\sum_{r\ge1}
       \frac{c_p\chi(p)^r}{r p^{rs}}\right),\qquad
 D(s)=\mathcal L'(s)/\mathcal L(s).
\]
This is an absolutely convergent definition with a fixed branch.
The same is true for \(\Re s>1/2\) in the first construction and
for \(\Re s>1/2+\varepsilon\) in the second, by their coefficient
bounds. We will only use the series on \(\Re s>1\) to identify
the continuation of the derivative.

**Claim.** With some real \(\beta\), the meromorphic continuation is
\[
 D(s)=i\beta+\sum_{\xi\in\mathcal X}m_\xi
    \left(\frac1{s-1/2-i\xi}-\frac{i\xi}{1+\xi^2}\right).
                                                                    \tag{18}
\]
In particular \(D(s)=-\overline{D(1-\bar s)}\).
These are actual spectral residues, including the fractional ones.

**Proof.** Write \(s=1/2+a+it\), initially \(a>1/2\). In the
spectral identity take
\[
 g(u)=e^{-a|u|-itu},\qquad h(x)=\frac{2a}{a^2+(x-t)^2}.
\]
To justify this extension multiply \(g\) by a smooth even cutoff
equal to one on \([-N,N]\), supported on \([-2N,2N]\), scaled
from a fixed function. Then convolve with a nonnegative smooth
even mollifier of mass one and radius \(1/N\). The result remains
bounded by \(C_a e^{-a|u|}\), so the prime sums converge by absolute
domination. The functions before mollification have uniformly
bounded \(L^1\) norms and second distributional derivatives of
uniformly bounded total variation, including the jump of the first
derivative at zero. Thus their transforms and those after
mollification are \(O_{a,t}((1+x^2)^{-1})\). This suffices for
the spectral sum and archimedean integral by the mass bound.
Pointwise convergence follows by ordinary approximation.

In the digamma integral the average of \(1-\cos(xu)\) with weight
\(h(x)/(2\pi)\) is \(1-e^{-au}\cos(tu)\) for \(u>0\). Tonelli
applies since the integrand is nonnegative. Hence the archimedean
average including the scalar is
\(\log(5/\pi)+b+\Re\Psi((s+1)/2)\).
The prime part gives twice the real part of the logarithmic
derivative of the exponential in \(\mathcal L\), with its minus
sign. The spectral identity therefore gives
\[
 \Re D(s)=\sum_\xi m_\xi\frac{a}{a^2+(t-\xi)^2}.
\]
The regularized sum in (18) converges normally away from its poles
since the summand without the mass is \(O_s((1+\xi^2)^{-1})\)
at infinity, locally uniformly in \(s\). The two holomorphic
functions on the right half-plane have equal real parts and hence
differ by an imaginary constant. Reflection is termwise. This
proves the claim.

The primitive of \(D\) exponentiates to a holomorphic continuation
of \(\mathcal L\) on \(\Re s>1/2\). Around \(1/2+i\xi\) the local
factor of the continued function is a nonvanishing analytic function
times \((s-1/2-i\xi)^{m_\xi}\), on a slit neighborhood. A loop
multiplies it by \(e^{2\pi i m_\xi}\). Thus the logarithmic derivative
has the reflection symmetry even when the completed degree-one
function cannot be single-valued across the line.

For example, (10) gives mass \(1/K\) at the origin and at every
other node. When \(K\) is a sufficiently large integer, multiplying
(18) by \(K\) makes its residues one. Integrating then gives a
single-valued entire continuation of \(\mathcal L^K\) with simple
zeros at those nodes, since every period of the derivative is in
\(2\pi i\mathbb Z\) and all local orders are positive. This
operation raises the real-place gamma factor to the same power.
It does not give integer masses in the original normalization.

**A nonsummability check at the boundary.** Neither construction
can have \(\sum_p c_p/\sqrt p<\infty\). If it did, the logarithm
in the exponential would converge absolutely and uniformly right
up to \(\Re s=1/2\), giving a nonzero continuous limit there.
This contradicts the local positive order just proved. In particular
even the small coefficients in the first example, taken on their
own, lie outside that summability regime.
