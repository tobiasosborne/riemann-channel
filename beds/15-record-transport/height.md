# A height estimate uniform in the other level

The mesh error coming *from the source* need not be small compared
with \(1/\log P'\). Here is a version of
[Bed 14 §4](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm)
that permits different errors on different unit residues. Throughout,
use [the marked orbits](geometry.md), \(L'=1+\log P'\),
\(E'=10^4(B')^3 h'(L')^2\), \(c_W=\max(|\log u|,|\log v_*|)\)
and the sampling assumptions of Bed 14 on the target
(\(h'\le1/32,\ v_*<1/(2h'),\ u/B'\ge1/P'\)).

Put \(\bar h=Bh=B^2/\sqrt P\) and similarly \(\bar h'=B'h'\).
For each \(a'\) allow a modulus \(b_{a'}\) divisible by 5,
supported on the record primes and dividing \(a'B'\). Let \(b_*\)
be a common multiple of the moduli. For a subset \(I\) of target divisors write \(J'_I[F]\) for
\[
 \frac{(P')^{-1/4}}{\sqrt{2M'\mu}}
 \sum_{a'\in I}\sum_{m',\epsilon}
 \epsilon\chi(\epsilon m') F_{a',-m'\bmod b_{a'}}(m'/\sqrt{P'})
                          e'_{\epsilon m'/a'} .                  \tag{3}
\]
Sum over the marked labels. A common profile gives Bed 14's masked
encoding with its original normalization. This notation is for
estimating vectors, and is not an operation used to define \(T\).

Suppose the profiles are supported in \(W\), extended by zero,
and for each \(F_c=F_{a',c}\), \(c\) a unit modulo \(b_{a'}\),
\[
 \max(\|F_c\|_\infty,{\rm Var}(F_c),\|F_c\|_1,\|y F_c\|_1)\le A_0,
 \qquad \|F_c\|_2\le A_0\sqrt{\bar h},\qquad 0<\bar h\le1/32 .
\]
Total variation counts the values
actually sampled, including endpoints. Define
\[
 \beta_* = \sum_{p\in S}\log p\left[
 p^{-1/2}+(1-1/p)\frac{p^{-1/2}}{(1-p^{-1/2})^2}\right],\qquad
 \mathcal N(w)=\max(\|w\|_0,\|D'w\|_0).
\]
Then uniformly in the mask,
\[
 \begin{split}
 \mathcal N(J'_I[F])\le A_0\big[&
 (1+c_W)\sqrt{\bar h+2\bar h'}
 +\sqrt{100L'E'}\\
 &+\sqrt{\bar h}\{4(1+|\log\bar h|)+\log b_*+\beta_*\}\big].                  \tag{4}
 \end{split}
\]
In particular \(\|w\|_+^2\le\|w\|_0^2+\|w\|_0\|D'w\|_0
\le 2\mathcal N(w)^2\) by the spectral theorem. We use both norms
on the entire target translate span.

## Position and sampling

On each signed unit class modulo \(a'B'\) the profile is fixed.
Rectangular summation with spacing \(a'h'\) costs at
most \(2\bar h'A_0^2\) on its square. Average over those classes, signs
and denominators to get \(\|w\|_0\le A_0\sqrt{\bar h+2\bar h'}\).
The position multiplier is \(\log(m'/\sqrt{P'})\), of magnitude
at most \(c_W\).

For frequency use the real and finite comparison of
[Bed 11 (S2)–(S5)](../11-doubling/sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient)
at the **target**. More explicitly write \(x=(x_p)_{p\in S}\)
and, in the summand at \(a'\), put \(z=a'x\) on the finite side,
\(r=a't\) on the real side. With \(\epsilon=\operatorname{sgn} r\)
use the function
\[
 H_{a'}(r,z)=\epsilon\chi(z) F_{a',-\epsilon z\bmod b_{a'}}(|r|)/\sqrt2
 \quad (z\in\prod_p\mathbb Z_p^\times).
\]
Residues are taken by CRT. Extend by zero off the units. The function
to sample is \((M'\mu)^{-1/2}\sum_{a'\in I}H_{a'}(a't,a'x)\).
On a target residue coset of step \(B'\) at most one divisor occurs,
and all unit data are constant since \(z\) changes by multiples of
\(a'B'\). Sampling at
\(x_p=d/B',\ t=d/(B'\sqrt{P'})\) and multiplying by \((P')^{-1/4}\)
gives (3), since \(z=\epsilon m'\), \(-\epsilon z=-m'\) and
the real sign is \(\epsilon\).

After division by \(A_0\), each real profile in this sampling has
supremum at most 1, total variation, absolute integral and absolute
first moment at most \(\sqrt2\), since \(M'\mu\ge1\).
Thus the **frequency square** estimate of Bed 14 §4 applies verbatim.
It uses only those bounds on each coset, the support in
\(u/B'\le |t|\le v_*\) and the true finite order weights.
In particular the error in the squared norm for the frequency part
is at most \(100 A_0^2 L'E'\), with frequency zero treated by the
actual zero weight. Taking a square root costs the second term
of (4). It remains to estimate the integral with no dependence
on \(\log P'\).

## Finite conductors and the real transform

For each \(a'\) suppress its subscript and expand \(H(r,z)=\sum_\psi H_\psi(r)\psi(z)\) on units using all
multiplicative characters modulo \(b_{a'}\), with probability Haar measure
on units. Parseval gives
\[
 \sum_\psi\|H_\psi\|_2^2\le A_0^2\bar h,\qquad
 \sum_\psi |\widehat H_\psi(t)|^2
       \le A_0^2\min(2,|t|^{-2}).
\]
Indeed each real function at fixed unit has absolute integral and
variation at most \(\sqrt2 A_0\), so the second inequality follows
from the same Parseval identity after the real transform.

Apart from \(1/\sqrt{M'}\) and a phase of modulus one, a summand
now consists of \(\sqrt{a'}H_\psi(a't)\) and local factors
\[
 p^{-j/2}(1-1/p)^{-1/2}
 \mathbf1_{\mathbb Z_p^\times}(p^j x_p)\psi_p(p^j x_p),
 \qquad j=v_p(a').
\]
They are orthonormal in \((j,\psi_p)\) before and after the unitary
additive transform. At frequency \((t,x)\) split the actual log on
this summand just as in Bed 14 (9),
\[
 \log|t/a'|-
 \sum_{p\in S}(\log p)\{\min(v_p(x_p),v_p(B'))-j\}.              \tag{5}
\]
For the real term use finite orthogonality and rescale by \(a'\).
Its squared norm is bounded by the maximum over divisors of the
integral of \(\log^2|t|\sum_\psi|\widehat H_\psi(t)|^2\).
On \(\bar h\le |t|\le1/\bar h\) charge \(A_0^2\bar h\log^2\bar h\).
The two tails together cost at most
\(6 A_0^2\bar h(\log^2\bar h-2\log\bar h+2)\) by integration. This gives
the coefficient 4 in (4).

For a nontrivial local character of conductor \(p^d\) the transform
at \(j=0\) is supported on valuation \(-d\). Translation by \(p^d\)
excludes lower valuations. A unit stabilizing the additive phase
on the shell but acting nontrivially under the character excludes
higher ones, using the definition of the conductor. Dilation moves
that support to \(j-d\). The brace in (5) there is exactly \(-d\).
These terms therefore cost at most \(v_p(b_*)A_0\sqrt{\bar h}\) before
the logarithm, summing squares by orthogonality also over all
divisors with their \(1/\sqrt{M'}\) factor. Characters are understood
as functions on units, including when written at different moduli.
The bound uses **only the moduli of the profiles** even if the
target modulus is arbitrarily large.

For the trivial local character group terms by
\(s=v_p(x_p)-j\). On each fixed displacement different \(j\)'s
have disjoint shells and all other coordinates retain orthogonality.
The brace has magnitude at most \(|s|\). By the unit-shell Fourier
formula in [Bed 11 §3](../11-doubling/REPORT.md#finite-places)
the shell norms are \(p^{-1/2}\) at \(-1\),
\((1-1/p)p^{-s/2}\) for \(s\ge0\), zero otherwise. The triangle
inequality over \(s\) gives precisely the coefficient in
\(\beta_*\), now allowing the trivial character even at 5.
Adding over primes and including the real and sampling terms
proves (4). No signed cancellation in the first variation is used.
