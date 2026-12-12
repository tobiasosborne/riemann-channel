# The original coherent measurement selects the entire layer vector

Keep the canonical height and the **original** two-term variation
of [Bed 22 (2)](../22-zero-mode/operator.md#finite-rule).
Allow a common arbitrary unit vector \(a_R=(a_d)_{d\mid B}\) on
denominators as in [Bed 25](../25-common-response/layers.md).
Use its pinned geometric and existence inputs on an increasing
cofinal sequence. Write
\[
 u_R=M^{-1/2}(1,\ldots,1),\qquad
 \kappa_R=|\langle u_R,a_R\rangle|^2,\qquad
 D_R=\sum_{p\mid B}\log p\sum_d |a_d|^2p^{v_p(d)-\ell_p}.
\]
In this note \(D_R\) is a nonnegative scalar. Denote the measured
zeta form by \(G_R\). No extra dephasing or separate pole
measurement on each denominator block is used.

**Two tests.** The following pair of requirements is equivalent
to \(D_R\to0\) and
\[
             \min_{|\omega|=1}\|a_R-\omega u_R\|_2\to0 .          \tag{5}
\]

1. On a single fixed nonzero short wave \(f\) defined below,
   \(G_R(f,f)\) tends to the even real-place reading alone.
2. On the compact truncations \(w_L\) of one explicit wave below,
   \(\liminf_{L\to\infty}\liminf_R G_R(w_L,w_L)\ge0\).

In particular, positivity of any limiting zeta form with zero
ordinary scalar suffices. The two tests themselves use no zero-line
hypothesis, either for necessity or for sufficiency. They select
the entries and ordinary motions. They do **not** prove general
positivity of those entries.

## What the two tests read

On every fixed compact window the coherent calculation is
[Bed 25 (10)](../25-common-response/layers.md#exact-defect-at-the-first-prime-step)
with the pole coefficient \(\kappa_R\) instead of one.
Indeed the two linear readings of the constant vector both pick
up \(\langle u_R,a_R\rangle\), and their product picks up its
squared modulus. Thus \(G_R\) is the form of
[the sign test](test.md) with \(b=D_R,\ \kappa=\kappa_R\) and
\(C_{p^r}=C^R_{p,r}\), up to a vanishing error for each fixed
pair, uniformly in the unit vector \(a_R\). Values at primes
absent from the record can be extended by 1. They lie outside
the window eventually, and all coefficients have modulus at
most one. This expansion is a finite arithmetic calculation
before any positivity assertion.

First choose a smooth nonzero compact log wave \(v\) on an
interval shorter than \(\log 2\). Use \(f=v'-v/2\), normalized
in ordinary log norm. Its moment against \(e^{-y/2}\) vanishes
by parts. Its prime terms vanish by support, so
\[
             G_R(f,f)=A_\infty^0(f,f)+D_R+o(1).
\]
Here \(A_\infty^0\) is the real term of Bed 22 without poles.
This determines the scalar in the original measurement units.

For the other test, put \(D=x\,d/dx\), and define
\[
 \Phi(y)=e^{y/2}
    (D^2+D)\left[2\sum_{m\ge1}e^{-\pi m^2 x^2}\right]_{x=e^y},
 \qquad
 w(y)=(\sqrt{25+1/4}-\partial_y)\Phi(y).
\]
For \(y<0\) one may compute \(\Phi\) by even reflection. Indeed
the Mellin transform of the bracket is \(L(s)\) for \(\Re s>1\).
Integration by parts twice gives \(X(s)=s(s-1)L(s)\). Mellin
inversion and shifting the entire transformed function to
\(\Re s=1/2\) give \(\widehat\Phi(x)=X(1/2+ix)\) in the log
convention \(\widehat\Phi(x)=\int\Phi(y)e^{ixy}dy\).
The functional equation gives evenness. Thus
\[
                         |\widehat w(x)|^2=h(x)                  \tag{6}
\]
on the real line with exactly the normalization of (1). All
fixed derivatives of \(\Phi\) decay as \(O_j(e^{-c e^{2|y|}})\)
for some \(c>0\), by the Gaussian series on \(y\ge0\).
Let \(w_L\) be \(w\) times a smooth cutoff equal to one on
\([-L,L]\), zero outside \([-L-1,L+1]\), with uniformly bounded
first derivative. Use translated copies of a fixed transition.

## A quantitative comparison before taking the record limit

For every fixed \(L\ge1\) and sufficiently large records,
\[
 \begin{split}
 50(1-\kappa_R)&+\sum_{n=p^r}
     \frac{2\log p}{\sqrt n}[-g(\log n)]\,(1-\Re C^R_{p,r})\\
 &=D_Rg(0)-G_R(w_L,w_L)
       +O((1+D_R)e^{-c' e^{2L}})+o_{R\to\infty,L}(1) .          \tag{7}
 \end{split}
\]
The last error is for fixed \(L\). To see the uniform truncation
bound, the tail \(w-w_L\) has unit-order Sobolev norm and
weighted integral and weighted supremum norms
\(O(e^{-c'e^{2L}})\), with exponential weight.
The last norm means
\(\sup e^{|y|}|w-w_L|\). The real-place multiplier grows at most
logarithmically. The pole moments are bounded by the weighted
integral. In a cross correlation at \(t\), the two exponential
weights give an extra \(e^{-|t|}\) by the triangle inequality.
Thus the prime sum error is bounded using
\(\sum_{n\ge2}(\log n)n^{-3/2}<\infty\), uniformly over all
permitted coefficients. Apply (6) and the ordinary cancellation
identity in [the proof of (1)](test.md#the-positive-test).
This proves (7) for the signed reading, including if it is
negative. No frequency measurement of the lift is required.

The terms on the left are nonnegative. If \(D_R\) is bounded
and test 2 holds, then
\[
 \limsup_R(1-\kappa_R)\le \frac{g(0)}{50}\limsup_R D_R,\qquad
 \limsup_R\min_{|\omega|=1}\|a_R-\omega u_R\|^2
       \le \frac{g(0)}{25}\limsup_R D_R .                         \tag{8}
\]
For the last step use \(2-2\sqrt{\kappa_R}\le2(1-\kappa_R)\).
This proves necessity in (5) with test 1. Conversely if (5)
holds, every fixed coefficient tends to one since (10) of
Bed 25 is a quadratic form of a contraction, and its value on
\(u_R\) tends to one. Dominated convergence applies to the series
in (7). With \(D_R\to0\) the two tests follow, with equality
in the second limit.

## What is recovered

For any fixed prime, the ordinary motion defect satisfies
\[
       \|T_p a_R-a_R\|\le
           2\min_{|\omega|=1}\|a_R-\omega u_R\|+\ell_p^{-1/2}
\]
by contraction and the lost bottom layer. [Bed 19 (12)](../19-unmarked/packets.md#dropping-exact-agreement-between-layers)
transfers this to the actual ordinary action on any fixed fitting
packet. The scalar in every primitive sector is between zero
and \(D_R\), and the pole in each nonprincipal sector tends to
zero. Thus all fixed entries converge to Bed 09 in every
primitive sector. The spectral interpretation in each sector
still uses the corresponding GRH. There is no uniform claim
for increasing families or for propagation of arbitrary errors.

This identifies the whole divisor vector up to a common phase,
a stronger conclusion than convergence of every fixed prime step.
For example \(a_d=M^{-1/2}e^{2\pi i v_2(d)/\ell_2}\) has
\(\kappa_R=0\) exactly and \(D_R\to0\). The step errors vanish
at all fixed primes, even at 2, by the one-step phase difference
and the lost boundary layer. Yet the iterated signed reading in
test 2 is **\(-50\)** by (7). This is precisely the coherence
information removed by measuring the layers separately.
