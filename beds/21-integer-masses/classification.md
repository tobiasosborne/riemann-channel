# The same test classifies both parities without prime phases

There is more information in [the converse](converse.md) than
the modulo-5 case uses. One can discard **all** the assumptions
on the first-prime rays. The answer is then an unspecified
primitive Dirichlet character, including a precise dichotomy for
the pole term.

Use (1) there with parity \(\delta=0,1\), putting
\((1+2\delta)/4\) in the digamma and
\(e^{-(1/2+\delta)x}\) in the numerator of the real integral.
Allow any \(Q>0\). For even parity allow an additional term
\[
  \kappa\int_{\mathbb R}
        (e^{x/2}+e^{-x/2})R(t-x)\,dx,\qquad \kappa=0,1 .       \tag{13}
\]
For odd parity use \(\kappa=0\). Formula (13) is exactly the
two constant-mode terms of Bed 09 in log coordinates, by
substitution in each of the two products of Mellin evaluations.
Assume the same subcritical growth of the complex coefficients,
positivity, compact resolvent and integer normalized masses as
before.

**Conclusion.** There is a primitive Dirichlet character
\(\xi\) of conductor \(Q\), with \(\xi(-1)=(-1)^\delta\), and
\[
             b_{p,r}=\xi(p)^r,\qquad
             \kappa={\bf1}_{Q=1} .                            \tag{14}
\]
In particular a pole-free sector with the even kernel and
conductor one is impossible under these hypotheses. If \(Q=5\)
and the kernel is odd, just the observation \(b_{2,1}=i\) fixes
the entire oriented sector. If \(Q=7\), evaluation at the
generator 3 suffices. No values on the higher powers are needed.

## Proof

Equations (3)–(4) of the converse apply. The extra term at
lag zero on the fixed compact modulated bump is uniformly bounded,
since the two exponentials are bounded on the support of the
correlation. In (5) take
\[
 \Lambda(s)=(Q/\pi)^{(s+\delta)/2}
       \Gamma((s+\delta)/2)L_b(s),\qquad
 \Xi(s)=[s(s-1)]^\kappa\Lambda(s).
\]
The Poisson test for (13) is
\[
  2\kappa\Re\{1/s+1/(s-1)\}
\]
by integrating separately on the two half-lines. It converges
absolutely at the testing points of (6), also after cutting off
and smoothing. The general digamma difference uses
\(2\exp(-(1/2+\delta)t)/(1-e^{-2t})\). Thus (6) holds with
\(\Xi\), and (7)–(9) give the entire product and symmetry for
\(\Xi\). The polynomial is itself invariant under conjugate
reflection. Hence \(\Lambda\) has the same functional equation,
and just two simple poles at 0 and 1 if \(\kappa=1\), since the
zeros of \(\Xi\) are on the middle line.

Use
\[
       T_a(y)=\sum_{n\ge1}n^\delta a_n e^{-\pi n^2 y/Q}.
\]
Its Mellin transform is \(\Lambda(2w-\delta)\).
For \(\delta=1\) the odd distribution of the converse gives
(11) with exactly the same proof, without using any phases of
the primes. For \(\delta=0\), let \(r_0,r_1\) be the residues of
\(\Lambda\) at 0 and 1, zero if absent. Then
\(r_1=-\omega\overline{r_0}\). Shifting the line gives
\[
 T_a(y)=\omega y^{-1/2}T_{\bar a}(1/y)
                     +(r_0+r_1 y^{-1/2})/2.
\]
Take \(S_a\) with coefficients \(a_{|n|}\) away from zero and
central coefficient \(a_0=-r_0\) on the same lattice as in the
converse. On \(e^{-\pi yx^2}\) the last equation gives
\(\mathscr F S_a=\omega S_{\bar a}\), where the central
coefficient on the right before multiplication by \(\omega\)
is \(\overline{a_0}\). Differentiating gives all even monomials
times the Gaussian, and the same entire-function argument as
in §4 of the converse proves the distribution identity.

For both parities, this forces \(Q\in\mathbb Z_{>0}\) and
periodicity of the signed sequence. Its restriction to units is
a character by the CRT argument in §5 there. This includes \(Q=1\),
when periodicity gives the constant sequence 1. In general
decompose the group of units over the prime powers of \(Q\).
In each component take the least exponent through which its
character factors, possibly zero. The product of these prime
powers is \(q\mid Q\) and their characters give a primitive
character \(\xi\) of that conductor. Evaluation at \(-1\)
gives the parity claimed, so the real gamma factors coincide.

Now compare to the known completion for \(\xi\) from
[Bed 07 §4.2](../07-theta-overlap/proof.md#42-the-zero-mode-on-this-plane).
As in (12),
\[
 \frac{\Lambda(s)}{\Lambda_\xi(s)}
     =(Q/q)^{(s+\delta)/2}
       \prod_{p\mid Q}(1-\xi(p)p^{-s})H_p(p^{-s}).
\]
This is an identity of meromorphic functions, using the
**completions before pole removal** on both sides. The rational
local functions in the product have no zeros or poles for
\(\Re s>\theta\). Reflection and the incommensurable-progression
argument of §5 force every local ratio to be one. Comparing
moduli under reflection gives \(Q=q\), and the local formal
logarithms give (14). Finally the known completion has poles
exactly when \(q=1\). This forces the asserted value of
\(\kappa\), completing the proof.

## Scope of the classification

The outcome selects the pole convention among the two tested
possibilities. It does not construct the pole term on a lift.
The hypotheses refer to the full continuum of compact packet
measurements and their **actual** spectral normalization. They
are not inferred from finitely many approximate integer readings.
The argument supplies a criterion for the limit and a check on
possible generalizations of the lifted construction.
