# Uniform path error for fixed packets

Use [the record assumptions, norms and actual maps (1)–(3)](paths.md).
Fix a finite-dimensional space \(F\) of right-continuous, piecewise
smooth BV packets supported in \(W\), extended by zero. Let \(C\)
bound the four quantities in Bed 14 §1 on its ordinary \(L^2\) unit
ball, \(c_W=\max(|\log u|,|\log v|)\), and let the reference Gram
satisfy \(G\ge\lambda I>0\) in ordinary coordinates. Use Bed 14's
strict positivity input, including Dirichlet GRH only if needed.
The window ratio \(v/u\le13\) suffices for the full arithmetic
pairing. The vector estimates themselves need no such ratio.

## Bounds

Write \(b_j=\gcd(B_j,B_{j+1})\) and
\[
 A_0=8C(1+v)^2,\qquad
 e(\pi)=32(1+c_W)A_0\sum_{j=0}^n P_j^{-1/5}.
\]
Suppose either

* \(b_0\mid b_1\mid\cdots\mid b_{n-1}\) (here the subscript
  refers to an edge), or
* \(k_n=\min_{0\le j\le n} k_j\).

Then on the whole ordinary unit ball
\[
        \mathcal N_n(T_\pi J_0 f-J_n f)\le e(\pi).                \tag{4}
\]
In particular this covers **every pair and triple** regardless
of the order or relative sizes of the primes and depths. Indeed
\(b_0\nmid b_1\) for two legs forces \(k_2<\min(k_0,k_1)\).
It also covers arbitrarily long paths increasing depth, even with
nonmonotone \(P\), and paths with intermediate peaks between
increasing valleys for which the displayed divisibility holds.

For \(\pi_A=(R,A,R')\), \(\pi_B=(R,\mathsf B,R')\) and
\(\pi_*=(R,R')\), or **any** two allowed paths \(\pi,\rho\)
with matching marked ends, the requested score satisfies
\[
 \boxed{
 \sup_{G(f,f)=1}\|(T_\pi-T_\rho)V_R f\|_{+,R'}
      \le \sqrt{2/\lambda}\,[e(\pi)+e(\rho)] .
 }                                                              \tag{5}
\]
Use \((\pi_A,\pi_*)\), \((\pi_B,\pi_*)\) and \((\pi_A,\pi_B)\).
The direct comparison assumes distinct endpoint primes. For a
return to the very same marking one can compare to the identity
with zero error on its side. Apply the triangle inequality **at
the endpoint** after (4). In particular no positive operator norm
of a reverse step is needed here.

For arbitrary paths there is always the bound
\[
 \mathcal N_n(T_\pi J_0 f-J_n f)
 \le L_n C\sqrt{2\sum_{j<n}\delta_j+h_n},                         \tag{6}
\]
with \(L_n\) replaceable by \(\sqrt{L_n}\) for the positive norm
directly. Thus a sufficient further class for (4) is
\(\log L_n\le \min_{j<n}(\log P_j)/100\).
For (6), the **ordinary** error in a row after removing the
target normalization and character is bounded by the variation
measure of \(f\) within \(\sum_{j<n}\delta_j\) of \(y_n\).
This follows from (2) even for a killed row, using the first point
outside \(W\) in the backwards traversal. Bound one factor by
\(C\), integrate the other against this variation measure, and
count the final samples in each residue modulo \(B_n\) at spacing
\(h_n\). The weighted count in a radius \(r\) is at most \(2r+h_n\).
The endpoint derivative norm is at most \(\log P_n\). This proves
(6) and (4) under the further condition by (1). When \(k_n\) is
minimal, \(L_n\le e^{k_n}\le P_j^{.01}\) for every \(j\), as needed.

## Proof with nested block moduli

We give details because a factor \(\log P_n\) on the first rounding
error can be arbitrarily expensive. Use (2) for the exponents from
each final divisor separately, without testing the real window yet.
Write \(d_j=D_j^{\rm blk}\) in this proof only. Since \(a_j\mid
a_{j+1}\) we have
\[
 d_0\mid\cdots\mid d_{n-1}\mid a_n B_n,\qquad d_j\mid B_j^2.
\]
Thus the same final residue determines **every** offset in (2).
For a fixed unit offset \(c\bmod d_j\) take the positive
representative of \(-m_n\bmod d_j\) and put
\[
 \phi_{j,c}(y)=g_j\lceil y/g_j\rceil-c/\sqrt{P_j}.
\]
Start with \(F_0=f\). For the given exponent chain and compatible
residues define recursively on \(y>0\)
\[
                 F_{j+1}(y)=\mathbf1_W(y)F_j(\phi_{j,c}(y)).
                                                                  \tag{7}
\]
At step \(j\) use the residue at modulus \(d_j\), reducing it for
all preceding steps. These functions only describe the rows of the
**composite**. By (3), the result is the target sampling
[Bed 15 height (3)](../15-record-transport/height.md) of \(F_n\).
There is no intermediate packet identification. The same description
works when only a subset of final divisors is retained throughout
the estimate, since that subset can be applied to the sampling.

For each fixed residue, all the maps \(\phi\) are nondecreasing
and move an argument by at most \(\delta_j\) at step \(j\).
Consequently \(F_j\) is \(f\) on a nondecreasing list of arguments,
restricted to **one** interval by the successive window tests.
Its supremum is at most \(C\) and variation at most \(3C\) including
both endpoint jumps, independent of \(j\). For \(H_j=F_{j+1}-F_j\)
the supremum and variation are at most \(2C,6C\), and
\[
 \|H_j\|_2^2\le2\delta_j(3C)^2 .
\]
Indeed on \(W\) integrate the variation on a \(\delta_j\)-neighborhood
times the total variation. This argument also holds for step functions
with either convention at jumps, using a variation measure that
counts both sides of any exceptional value. Off \(W\) the difference
is zero. All four bounds of Bed 15 height are at most \(A_0\) for
both \(H_j\) and \(F_n-f\), including the absolute integrals with
weights \(1,y\). In particular \(\|H_j\|_2\le A_0\sqrt{\delta_j}\).

Here is the useful form of the full derivative estimate:
\[
 \begin{split}
 \mathcal N_n(T_\pi J_0 f-J_n f)\le A_0\bigg[&
 (1+c_W)\sqrt{2\delta_n}+\sqrt{100L_n E_n}\\
 &+\sum_{j<n}\sqrt{\delta_j}
 \big(1+c_W+4(1+|\log\delta_j|)+2\log B_j+\beta_*\big)\bigg].
 \end{split}                                                     \tag{8}
\]
Here \(\beta_*<14\) is the trivial character displacement sum in
[Bed 15 height (4)–(5)](../15-record-transport/height.md).
To see the placement of the sampling terms, use that proof on the
**total** \(F_n-f=\sum_{j<n}H_j\) at modulus \(d_{n-1}\).
The ordinary rectangular estimate uses the integral norm at most
\(A_0\sum\sqrt{\delta_j}\) and adds at most
\(A_0\sqrt{2\delta_n}\). Multiply by \(c_W\) for the position
part. On the frequency side the squared-weight quadrature of
[Bed 14 §4](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm)
uses only the four uniform bounds on the total at each residue,
so the square root of its cost occurs just once.

In the resulting frequency integral take the triangle inequality
over \(H_j\). For each such term its signed unit profile, including
\(\epsilon\chi(\epsilon m)\), depends only on the residue modulo
\(d_j\mid B_j^2\) (and the chosen final divisor). Expansion in
unit characters at the larger modulus just inflates these characters.
By Bed 15 height (5) after rescaling, each nontrivial local character
costs precisely its log conductor. The trivial shells cost at most
\(\beta_*\) together. The real log costs at most
\(4A_0\sqrt{\delta_j}(1+|\log\delta_j|)\) using the split at
\(\delta_j,1/\delta_j\) there. This proves (8) even with an arbitrary
final divisor mask. The splitting concerns the full frequency
integral, with the original finite order weights and zero height at
zero. No compression of \(D_n\) enters. Using
\(|\log\delta_j|, 2\log B_j\le\log P_j\) and (1) gives (4).

## Rates, benchmark and measured pairings

Put \(m=\min k_i\) over all vertices compared, and take \(m\to\infty\)
with the input space fixed. For strictly increasing depths, (1) gives
\[
 \sum_{j=0}^n P_j^{-1/5}
 \le \sum_{s\ge k_0} e^{-10^{10}s}<2 e^{-10^{10} k_0}.
\]
This holds simultaneously for **all lengths**, choices of later
records and subsequences. More generally one can sum with
multiplicity at each depth. Even \(e^s\) visits at each depth \(s\)
suffice under the hypotheses of (4). These tails are summable
over successive starting depths on a strictly increasing sequence.
For instance the sum of the suprema in (5) over successive starting
vertices is finite, including the supremum over all later common
endpoints for each start. The same holds for the one-step state
errors. This asserts neither a sum over all endpoints for a fixed
start nor a vanishing error with the start held fixed.

For \(W=[1,12)\) use \(f_r(y)=\sqrt r\,\mathbf1_{[r,2r)}(y)/y\),
\(r=1,2,3\). Take \(C=25,\ \lambda=.16\), or \(\lambda=.06\)
on the ten input cells of resolution 2 in \([1,6)\), by
[Bed 15's benchmark](../15-record-transport/theorem.md#measured-metric-and-a-numerical-bound)
and Bed 14's unconditional certificates. Then \(A_0=33800\),
\(32(1+c_W)A_0<5\cdot10^6\). Thus (5) is less than
\[
 3\cdot 10^7
 \left(\sum_{R_i\in\pi}P_i^{-1/5}+\sum_{R_i\in\rho}P_i^{-1/5}\right)
                 < 10^{-12} m^{-4}                              \tag{9}
\]
for the three comparisons of the diamond at **any** records,
and for any two strictly depth-increasing paths regardless of
length. The last inequality uses at most \(6e^{-10^{10}m}\)
in parentheses and \(m\ge28\). A single path compared with
the actual endpoint packet satisfies the same bound in these cases.
This is a finite upper bound on the worst complex superposition.
It does not estimate a typical measured error.

For mixed signed pairings of two outputs \(T_\pi J_0 f,T_\rho J_0 g\)
in the same target, the error from \(G(f,g)\) on ordinary unit inputs
is at most
\[
 a_{k_n}+\epsilon_{1,n}
       +Z_n[e(\pi)+e(\rho)]+e(\pi)e(\rho).                       \tag{10}
\]
Use [Bed 14 §1](../14-dilation-metric/theorem.md#1-data-and-theorem)
for \(a_k,\epsilon_1,Z\) and \(G=G_S\). Move \(D_n\) onto the
error in either mixed term. For the ordinary pairing against
\(\langle f,g\rangle_2\) replace the first two terms by \(2C^2h_n\).
For comparison to the measured source add its own Bed 14 error.
Divide by \(\lambda\) on reference-unit inputs. Thus the signed
forms converge, at \(O_F(1/m)\) in the cases of (9), with summable
successive bounds on the faster sequences in [paths](paths.md).
This gives positivity eventually on each individual transported
packet space when \(G>0\). Joint spans and normalized differences
require a separate test.
