# A converse on the lifts with arbitrary layer correlations

Use the canonical height of [Bed 19](../19-unmarked/height.md)
and all the data and pinned geometric inputs of
[Bed 22 (1)–(5)](../22-zero-mode/operator.md#finite-rule).
There is a finite extension of the vacuum measurement for which
a positive, discrete limiting zeta sector alone forces ordinary
motion at **every** fixed prime and the full signed measurements
in **every** fixed primitive sector. It also forces the absence
of the scalar defect from primes escaping every bounded window.
No GRH is used for this implication.

## Make the pole measurement insensitive to layer phases

At each record use a unit vector \(a=(a_d)_{d\mid B}\) in place
of the flat \(M^{-1/2}\) in (1) of Bed 22. It may have arbitrary
complex correlations between prime axes and vary with the record.
The same vector is used for all envelopes and all characters.
Keep the unit numerator rule, signs, ordinary measure and height.
There is no adjustable scalar in this experiment.

Write \(\Pi=\sum_d\Pi_d\) for the disjoint pieces of the Bed 22
window with denominator \(d\), determined by the gcd of the
centered label times \(B\) with \(B\). Replace \(B_0\) in its
(2) by
\[
       B_{\rm lay}=M\lambda_R
                  \sum_{d\mid B}\Pi_d N_X\Pi_d e^{-A}.            \tag{9}
\]
Equivalently average \(B_0\) over independent sign changes of
the denominator blocks and multiply by \(M\). This is an extra
finite operation. It is the unique block-diagonal restriction
obtained by this sign average with scalar chosen to preserve the
flat packet answer. Use the same metric variation as in Bed 22
with this new operator.

In a single block the two rank-one readings in that proof acquire
factors \(a_d/\sqrt M\) relative to the old flat readings summed
over all layers. Their crossed product is multiplied by \(M\)
in (9). Thus the answer on any pair of packets is **exactly**
\[
        \sum_d |a_d|^2
             (\overline{L_1(f)}L_0(g)+\overline{L_0(f)}L_1(g)),
\]
equal to the flat answer, at finite size. In contrast the
original coherent measurement multiplies it by
\(|\sum_d a_d|^2/M\), possibly zero. The two measurements agree
on the entire old flat packet span. The new operator has up to
\(M\) rank-one pieces per seed, in place of one. Each is a copy
of the old nonzero rank-one block with the same singular value.
Indeed the two squared norms of the restricted vectors in Bed 22
are each divided by \(M\), and the blocks are orthogonal with
identical numerator sets. The full bound
\(\|B_{\rm lay}+B_{\rm lay}^*\|\le4H_R\) therefore survives.
One still uses the same group sum and the same finite-place
gauges. This construction uses the known denominator labels.

## Three equivalent conditions

Take an increasing cofinal sequence as in Bed 17, with the regulator of Bed 22.
Put \(\ell_p=1+v_p B\), let \(T_p\) send \(d\) to \(pd\) on
the divisor box, killing the top layer, and define
\[
 \eta_p=\|T_pa-a\|,\qquad
 \alpha_p=\sum_{d\mid B}|a_d|^2p^{v_p(d)-\ell_p},\qquad
 D_R=\sum_{p\mid B}(\log p)\alpha_p .
\]
Consider the following conditions on this sequence.

1. The measured zeta forms converge on all pairs of smooth fixed
   compact waves to a positive form with pure point translation
   spectrum.
2. The same convergence and positivity hold, and
   \(\lim_{Y\to\infty}\limsup_R\sum_{p\mid B,\ p>Y}
                       (\log p)\alpha_p=0\).
   No spectral condition is required in this version.
3. RH holds for zeta, \(\eta_p\to0\) for each fixed prime, and
   \(D_R\to0\).

These conditions are equivalent. Under any of them all fixed
compact measurements converge to the full Bed 09 formula in
every fixed primitive character sector with conductor eventually
dividing the base. This last assertion is about **entries**.
Positivity and discreteness there follow under the corresponding
GRH. There is no uniform assertion for growing packet families.

## Exact defect at the first prime step

For \(p\mid B\) and \(r\ge1\) set
\[
 C^R_{p,r}=\sum_{p^r d\mid B}
       \bar a_d a_{p^r d}(1-p^{v_p(d)+r-\ell_p}),\qquad
 |C^R_{p,r}|\le1.                                                \tag{10}
\]
The bound follows by Cauchy–Schwarz. Number the layers downwards
from the top by \(j=\ell_p-1-v_p(d)\), and let \(v_j\) be the
corresponding vector in the other coordinates, with
\(v_{\ell_p}=0\). Then
\[
 2(1-\Re C^R_{p,1})=
    (p+1)\alpha_p+
    \sum_{j=0}^{\ell_p-1}(1-p^{-j-1})\|v_{j+1}-v_j\|^2.            \tag{11}
\]
Indeed the edge weights are \(w_j=1-p^{-j-1}\), \(w_{-1}=0\).
The coefficient left over at \(v_j\) is
\(2-w_{j-1}-w_j=(p+1)p^{-j-1}\). The unweighted sum of
differences is precisely \(\eta_p^2\), including the missing
bottom input. In particular
\[
   \eta_p^2\le\frac{2(1-\Re C^R_{p,1})}{1-1/p},\qquad
   (p+1)\alpha_p\le2(1-\Re C^R_{p,1}).                           \tag{12}
\]
This quantifies how the signed first harmonic tests the ordinary
motion error before any projection.

## Proof of the equivalence

With (9) the finite expansion on every fixed family is (5) of
Bed 22 with \(d_p=(\log p)\alpha_p\) and \(\tau_{p,r}=C^R_{p,r}\)
in the forward term, conjugated in the reverse term. For clarity,
a conductor prime still gives exactly its conductor exponent
times \(\log p\). Its distinct translated shells are disjoint
and sum with \(\sum|a_d|^2=1\). Away from the conductor the
diagonal truncation and the directed \(r\)-step give these two
coefficients by [Bed 19 (13)](../19-unmarked/packets.md#dropping-exact-agreement-between-layers).
Each such step is multiplied by \(\chi(p^r)\) from the other
axes as in Bed 22. The sampling error is \(O_F(P^{-1/5})\)
as in Bed 19, independent of \(a\). Equation (9) contributes
the same two \(L\)'s as in Bed 22, converging to the two pole
terms at conductor one and to zero elsewhere.

Suppose condition 1 or 2 holds. A single zeta wave on log support
shorter than \(\log 2\) determines the limit \(b=\lim D_R\) by
subtraction of the fixed real and pole terms and division by its
ordinary squared norm. This is finite and nonnegative. From any
subsequence take a diagonal further subsequence on which (10)
converges at every power and \(\alpha_p\) converges at every
fixed prime. Write the limits \(C_{p^r},\alpha_p^\infty\).
The limiting form is exactly the one of [the principal-sector
theorem](zeta.md). Only finitely many powers occur on a fixed
pair. Thus RH for zeta follows in both cases. Condition 1
immediately forces \(C_{p^r}=1,\ b=0\).

For condition 2 the tail condition gives
\(b=\sum_p(\log p)\alpha_p^\infty\). From (5) and (11)
\[
 b\ \ge\ \sum_p\frac{\log p}{\sqrt p}(1-\Re C_p)
 \ \ge\ \sum_p\frac{p+1}{2\sqrt p}(\log p)\alpha_p^\infty
 \ \ge\ \frac{3}{2\sqrt2}\,b.                                   \tag{13}
\]
The uniform factor \(3/(2\sqrt2)>1.06066\) forces \(b=0\).
Now (5) again gives every coefficient. More generally, if
\(b>0\) and only positivity and convergence hold, at least
\(1-2\sqrt2/3=0.05719\ldots\) of the scalar must escape to
unbounded primes on each such subsequence.

In both cases (12) proves \(\eta_p\to0\) on the subsequence.
The limits are independent of extraction, giving condition 3
on the original sequence. Conversely condition 3 implies
\(C^R_{p,r}\to1\) by the bound
\(|1-C^R_{p,r}|\le r\eta_p+\sqrt{\alpha_p}\)
from [Bed 19 (14)](../19-unmarked/packets.md#dropping-exact-agreement-between-layers).
The scalar in any sector lies between zero and \(D_R\). The
finite expansion now gives all asserted limiting entries.
The zeta spectrum is pure point and positive by RH and Bed 09,
and the tail condition follows from \(D_R\to0\). This proves
both converse implications.

By [Bed 19 (12)](../19-unmarked/packets.md#dropping-exact-agreement-between-layers)
the \(\eta_p\) conclusion is the actual ordinary action test on
the translation lattices. It does not force literal equality of
the layer amplitudes at finite size. For example slowly varying
phases along a growing layer axis need not approach a constant
vector. The conclusion also leaves the local height rule, common
encoding across sectors and choice (9) as geometric inputs.
