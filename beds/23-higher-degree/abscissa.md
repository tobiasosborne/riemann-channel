# A boundary test for the proposed example

Use the hypotheses and notation of [the conditional implication](implication.md).
In particular \(K\) is a sufficiently large integer, \(a\) is
the strip width of [Bed 20 §2](../20-prime-rigidity/equal-masses.md#2-analytic-quadrature),
and \(d=a/2\). Increase the threshold on \(K\) so \(K d>1/2\).
We obtain two precise tests, both with divergence on the boundary.
\[
 \begin{split}
 \inf\{\sigma:\sum_{n\ge1}|a_n|n^{-\sigma}<\infty\}
      &=s_*=\frac12+\frac1{2K},\\
 \inf\{\sigma:\sum_p |a_p|^2 p^{-\sigma}<\infty\}
      &=\frac1K .                                                 \tag{7}
 \end{split}
\]
The second infimum is unchanged if all integers replace the primes.
The upper bounds are a constraint from the quadrature. The lower
bounds follow from a theorem on a nonlinear twist. These two
arguments have different inputs.

## Upper bounds from a smaller contour shift

In the rest of the proof \(w\) is the fixed point and \(Y=2+|x|\).
By the uniform digamma asymptotic and (17) of Bed 20,
\[
 w(x+iy)=\frac{\log Y}{2\pi}+O_K(1+(\log Y)^{8a})
                          \qquad(|y|\le a).
\]
Choose \(1/(2K)<d'<d\). We claim
\[
             \int_0^\infty |Q_w(u)|^2 e^{-2d'u}\,du<\infty .       \tag{8}
\]
In (11) of Bed 20 the positive harmonics on \(+id\) are
\(O_K(e^{-du})\) in sum on this half-line. For \(k=-m<0\)
move the line from \(-id\) to \(-id'\). On the latter line the
amplitude before the factor \(e^{iuz}\) is
\[
 H_m(x)=w(x-id')\exp(-2\pi i m F_w(x-id')) .
\]
Integrating the real part of \(w\) down the vertical gives
\[
 |H_1(x)|\ll_K (\log Y)Y^{-Kd'+o(1)},\qquad
 |H_m(x)|\le |H_1(x)|Y^{-2\pi (m-1)Kc_0 d'} .
\]
Thus \(H_1\) is square integrable and \(\sum_m\|H_m\|_2<\infty\).
Absolute integrability on the smaller shift is unnecessary.

Here is the limiting argument. For each fixed \(u\) close the
truncated rectangle at \(\pm X\). The connecting pieces vanish
as \(X\to\infty\) by the same uniform vertical estimate on
\(d'\le |y|\le d\), with at most \(e^{d|u|}\) lost at fixed
frequency. The integral on the original line converges absolutely.
Multiplication by \(e^{-d'u}\) leaves the truncated ordinary Fourier
transform of \(H_m\) on the other line. By Plancherel it converges
in \(L^2\), so a subsequence identifies its almost-everywhere
limit with the pointwise limit just computed. The partial sums
over \(m\) also converge in \(L^2\) by the summable bounds. They
agree almost everywhere with the original absolutely converging
series after weighting, again by a subsequence. This proves (8).

For \(p\ne5\) write \(L_p(u)=k_u(\log p)/Z(u)\) for \(u\ge u_0\),
zero otherwise. It is nonnegative, is supported at \(u<\log p\)
within \(O(p^{-1/4})\) of \(\log p\), and has integral
\(O(p^{-1/2})\). Thus by weighted Cauchy–Schwarz in (14) there,
\[
 c_p^2\ll p^{-1/2}\int |Q_w(u)|^2 L_p(u)\,du .
\]
Tonelli and (13) at \(z=0\) give
\[
 \sum_p (\log p)c_p^2p^{-2d'}
 \ll\int_0^\infty |Q_w(u)|^2e^{-2d'u}
          \underbrace{\sum_{p\ne5}\frac{\log p}{\sqrt p}L_p(u)}
                    _{\sum_\nu P_\nu(u,0)=O(1)}\,du <\infty .
\]
For every \(\sigma>1/K\) we can take \(2d'<\sigma\).
For any \(\sigma>0\), (2) of the implication shows
\[
 \sum_{r\ge1}|a_{p^r}|^2p^{-r\sigma}
       \le \frac{|a_p|^2p^{-\sigma}}{1-2^{-\sigma}} .
\]
The Euler product for the nonnegative square series proves the
upper bound on the full square sum. Cauchy–Schwarz against
\(\sum n^{-2s+\sigma}\) for \(1/K<\sigma<2s-1\) yields absolute
convergence for real \(s>s_*\).

## The lower bounds from a compulsory pole

Use the standard twist of
[Kaczorowski and Perelli, (1.2) and (1.11)–(1.13)](https://arxiv.org/pdf/1911.10497#page=3)
\[
      T(s)=\sum_{n\ge1}a_n e^{-2\pi i\alpha n^{1/K}}n^{-s},
       \qquad \alpha=K q_F^{-1/K}=K/Q .
\]
The theorem applies after the five axioms have been checked.
The internal shift vanishes and
\(n_\alpha=q_F K^{-K}\alpha^K=1\), where \(a_1=1\).
Thus the first pole at \(s_*\) is simple with nonzero residue.
In particular \(|T(s_*+\delta)|\gg_F\delta^{-1}\) as
\(\delta\downarrow0\). The series represents this continuation
for \(\Re s>s_*\) by the upper bound. Absolute convergence at
\(s_*\) would bound these values. If the prime square sum
converged at \(1/K\), so would the full square sum by the local
inequality above. That would give
\[
 |T(s_*+\delta)|\le
 \bigg(\sum_n |a_n|^2 n^{-1/K}\bigg)^{1/2}
 \zeta(1+2\delta)^{1/2}=O_F(\delta^{-1/2}),
\]
also impossible. This proves (7).

## A different twist exposes a missing axiom

The ordinary Dirichlet twist by \(\bar\chi\) has **nonnegative**
coefficients \(a_n\bar\chi(n)=|a_n|\), including zero on the
multiples of 5. On the real line its sum tends to infinity at
least as fast as a positive constant times \(1/\delta\) at
\(s_*+\delta\), by comparison with \(|T|\). It cannot continue
holomorphically through \(s_*\). This conclusion concerns an
ordinary character twist, distinct from the nonlinear twist used
in the proof. Requiring all ordinary character twists to be
holomorphic in \(1/2<\Re s<1\) would exclude these examples.
That requirement is absent from the five axioms used here.
