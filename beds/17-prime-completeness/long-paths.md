# Summable one-step errors can coexist with unbounded path errors

The [large-support counterexample](limits.md#why-the-endpoint-qualification-matters)
can be realized on **one cofinal sequence** while adding at most
one requested prime and one auxiliary prime per step. Even taking
**every intervening step** can give unbounded errors.

Use the same maps (8)–(9), fixed window \([1,290)\) and fixed ordinary
unit packet \(f=\sqrt{301}\,\mathbf1_{[1,301/300)}/y\). There is a
sequence with \(k'\ge k^2,\ P'\ge P^{16}\) such that

* the successive positive state errors are summable on every fixed
  finite packet space. So are the successive commutator errors once
  each fixed index is supported.
* On disjoint consecutive stretches \(\pi_i\) from \(R_i\) to \(H_i\)
  going out this sequence, all three quantities tend to infinity,
  \[
    \|T_{\pi_i}J_{R_i}f-J_{H_i}f\|_{+,H_i},\qquad
    \|(T_{\pi_i}-T_{H_iR_i})J_{R_i}f\|_{+,H_i},\qquad
    \|T_{\pi_i}\|_{+\to+}.
    \tag{28}
  \]
  The signed pairings of these packet outputs still converge to
  the full arithmetic pairing.

The construction also shows that the power \(1/2\) of the endpoint
factor \(b(S_H)\) in the pure path bound (15) cannot be decreased
uniformly, even for arbitrarily large fixed starting records.
The [finite checks](checks/long_paths.py) test the prime contribution
on a signed step function and the exponent and offset identities in
a small integer model. They do not simulate the cofinal sequence.

## One stretch

Fix two sufficiently large preceding records \(R\prec A\) as in
[limits (21)](limits.md#why-the-endpoint-qualification-matters).
Keep these two fixed while constructing a finite continuation
\[
        R,\ A,\ C_1,\ldots,C_N=H .
\]
First compare the direct and two-leg maps to \(H\), ignoring the
extra vertices in between. In addition to the profiles for the
path difference there, use the profiles of
\[
      T_{HA}T_{AR}J_R f-J_H f,\qquad T_{HA}T_{AR}J_R f .
\]
These also form finite lists independent of the later vertices.
The first has positive mean squared norm because a step function
cannot equal the strictly decreasing \(f\) inside its interval.
The second is nonzero on the middle third of that interval since
the two moves cost at most \(\delta_R+\delta_A<1/900\).
The disagreement with the direct route uses the interior jump
from (21). The positive lower bounds can depend on \(R,A\).

Choose \(\theta\) working simultaneously for these lists as in
[the coherent shifts argument](limits.md#a-large-set-of-coherent-shifts).
For arbitrarily large \(X\) there are enough primes congruent to
1 modulo \(B_A^2\) in \([X,(1+\theta)X)\) to take an initial
segment \(p_1,\ldots,p_N\) just reaching
\[
 V_X=\sum_{s=1}^N\frac{\log p_s}{\sqrt{p_s}}
     =X^{1/4}+O_\theta(X^{-1/2}\log X).
\]
At step \(s\) take \(q_{0,C_s}=Q_{\rm prev} p_s\) and a new auxiliary
prime \(d_s>X^3\) satisfying \(2\log d_s/(\sqrt{d_s}-1)<2^{-s}\).
The [parameter construction](records.md#the-two-quantifiers)
allows this for every step. Choose \(X\) larger than all the old
primes. All additions are distinct. At the endpoint
\[
 b(S_H)=2V_X(1+o_{R,A}(1)),\qquad
 0\le 1-\mu_H/\mu_A
    \le \frac{V_X}{\sqrt X\log X}+\frac{N}{X^3}=o(1).
 \tag{29}
\]
Here \(N\le (1+\theta)X\) suffices. Thus an arbitrarily small
change in unit density after \(A\) is compatible with a large
positive norm.

For each fixed \(X\), take the final depth sufficiently large.
Equations (22)–(23) of [limits](limits.md) apply to all three
profiles above, counting the path difference as the third. The
auxiliary primes now have bounded **total** shell cost in (22)
and none can connect the windows \(W,XW\). All selected \(p_s\)
contribute coherently in (23). The old exponent classes retain
positive density as the final depth increases. Thus each of the
three vectors has positive norm at least \(c_{R,A}\sqrt{V_X}\)
with a common \(c_{R,A}>0\). For the two-leg state and path
errors the upper bound in (15) is \(O_{R,A}(\sqrt{b(S_H)})\).
This proves the claimed dependence on the endpoint. The argument
concerns absolute errors on a fixed input. It makes no claim
that the error divided by the positive length of the ideal
**output** diverges.

## Retaining every intermediate arrow

At every \(C_s\) choose the depth parameter \(t_s\) from (1)
in the progression
\[
       t_s\equiv t_A\pmod{\prod_{p\in S_A}\ell_{p,A}} .
\]
The valuations of \(Q_A\) at its primes do not change in this
stretch. Hence \(\ell_{p,A}\mid\ell_{p,C_s}\) for each old axis.
The parent at \(A\) of any final divisor is identical under direct
and repeated reduction. The relevant unit offsets there and at
\(R\) are identical too, by nesting of the block moduli.

In the notation of [paths (16)](paths.md#profiles-used-only-to-estimate-products)
the profile after the first two arrows is therefore precisely
the two-leg profile on the final residues. Sampling it immediately
at \(H\) would give \(T_{HA}T_{AR}J_R f\). The actual route
continues applying all later block and window tests. Subtracting
leaves just the increments with source among \(C_1,\ldots,C_{N-1}\).
The total difference still has the same uniform BV bounds,
since both profiles are clipped monotone samplings of \(f\).
The proof of (18), including the one final quadrature cost,
now gives
\[
 \|(T_\pi-T_{HA}T_{AR})J_R f\|_{+,H}
 \ll_F \sqrt{b(S_H)}\sum_{s=1}^N P_{C_s}^{-1/5}
 \ll_F \sqrt{b(S_H)} P_{C_1}^{-1/5}.
 \tag{30}
\]
Choose the parameters of the whole stretch first. At fixed \(X\)
the right side can be made less than one by choosing the first
new depth large. All later depths can then satisfy the fast
growth inequalities and the final sampling requirements.
The triangle inequality transfers all three lower bounds to
the product along the entire stretch, with a loss of at most one.

## Concatenation

Start with all primes below 290 included. To start stretch \(i\),
multiply the previous base by \(i\) for the next \(q_0\), and
choose an auxiliary prime and data by (1). For its second record
take \(q_{0,A_i}=Q_{R_i}\) and another auxiliary prime. Require
the fast growth inequalities throughout. Since \((i-1)!\) divides
the preceding base, \(i\) introduces at most one new prime.
At this point choose \(X\) for the stretch so large that the
three lower bounds after the loss in (30) exceed
\(i(1+\|J_{R_i}f\|_{+,R_i})\). This is possible for each fixed
pair \(R_i,A_i\). It proves (28), including the operator bound
by testing on the nonzero \(J_{R_i} f\).

The bases contain \(i!\) successively, hence give a cofinal
sequence. At absolute step number \(j\) one has \(b(S_j)=O(1+j)\)
by the two-prime bound on additions and (3). The summability
argument of [limits](limits.md#sequences-long-paths-and-order-of-limits)
therefore applies unchanged. Equation (19) proves the signed
convergence along the stretches. This exhibits the distinction
between controlling successive errors and controlling their
propagation along unrestricted products.
