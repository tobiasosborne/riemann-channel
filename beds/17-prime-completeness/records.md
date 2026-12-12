# Which records can be joined?

## The two quantifiers

Use the same pinned upstream hypotheses and paper argument
[(G1)–(G5)](../11-doubling/geometry.md) as in Bed 11, for each
parameter separately. All upstream links here refer to
`72fead102f663d5c7a407964a13dc0cf9d977207`. This is a paper proof.
In particular we do not infer existence of a record just from
a pair of primes in the right congruence classes.

1. Choose **parameters**. The fields of
   [`New.Parameters`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L58-L74)
   require \(18480\mid q_0,\ d\) prime,
   \(q_0\mid2(d+1),\ q_0\nmid d+1\). Given any positive multiple
   \(q_0\) of 18480, the class \(q_0/2-1\) is odd and coprime
   to \(q_0/2\), hence a unit modulo \(q_0\). Use Dirichlet's
   theorem in that progression. In fact we use only divergence
   of \(\sum_{p\equiv a\bmod m}(\log p)/p\) for any fixed reduced
   class, the input
   [`not_summable_residueClass_prime_div`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean#L817-L835)
   used at the pin. Thus \(d\) can exceed any fixed threshold
   and is prime to \(q_0\). No zero-free condition on a twist
   is required here.
2. With parameters **fixed**, choose a record. Invoke
   [`New.eventually_exists_data`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906)
   with, say, \(\varepsilon=1/200\) at \(x=2^{2t-1}\).
   For every sufficiently large integer \(t\), the least power
   of 2 above \(\sqrt{x}\) is \(2^t\). Hence the record has
   \[
   k=\mathtt{towerExp}+6=22t+6,\quad
   Q=q_0d,\quad B=q_2=Q^k,\quad B^2\mid P-1,
   \qquad 10x^\varepsilon\le\log P\le11(x^\varepsilon+1).
   \tag{1}
   \]
   Here \(P\) is either level prime. See
   [`q₂`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L173-L186)
   and the [data fields](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L95-L148).
   The conclusion includes the sparse places, weights, norm
   equations and additional level of the chain. The threshold
   in \(t\) can depend on both parameters. One may impose any
   finite list of lower bounds on \(k\) and on both level primes
   and take \(t\) in any infinite progression.

Let \(S=\operatorname{supp} Q,\ \ell_p=1+kv_p(Q)\) (also off
\(S\)), \(M=\prod_{p\in S}\ell_p,\ \mu=\prod_{p\in S}(1-1/p)\).
Use the following order on marked records, with identity arrows.
A strict arrow requires
\[
        Q\mid Q',\quad k'>k,\quad P'>P .
\]
This implies \(S\subseteq S'\) and \(B\mid B'\). One can instead
order by \(S\subseteq S'\), \(B\mid B'\) and the two strict
inequalities. A useful stronger order imposes also
\(k'\ge k^2,\ P'\ge P^{16}\). All are transitive and directed.
Indeed take \(q'_0\) the lcm of 18480, the **whole bases** \(Q_i\)
of any finite list of records, and any prescribed additional
integers. Choose \(d'\) as above, then apply (1). In particular
the extra primes \(d_i\) are included at the join even though
the new quadratic field generally changes. This proves directedness
also with any fixed finite list of additional targets for the
prime support. There are cofinal increasing sequences, for instance
at step \(j\) include the previous base and \(j!\), and grow
both sizes as above. Cofinality follows since any given base
eventually divides \(j!\). One need not realize all valuations
at the same rate.

## An explicit diamond

Use the following four parameter pairs. Each letter labels one
vertex of the diagram.

| vertex | \(q_0\) | \(d\) | \(2(d+1)/q_0\) |
|---|---:|---:|---:|
| \(R\) | 18480 | 9239 | 1 |
| \(A\) | 2219577360 | 5548943399 | 5 |
| \(C\) | 2902524240 | 15963883319 | 11 |
| \(H\) | 3342474074631557404077187368720 | 1671237037315778702038593684359 | 1 |

In order, the two middle moduli are \(13Q_R,17Q_R\) and the
last is \(\operatorname{lcm}(Q_A,Q_C)\).
[The integer certificates](checks/records.py) prove primality
by exhibiting an element of order \(d-1\) modulo each \(d\),
recursing on the prime factors of \(d-1\). Thus the support at
\(H\) is exactly
\[
 \{2,3,5,7,11,9239,13,17,d_A,d_C,d_H\}.
\]
It contains all primes on both routes. If a larger test requires
more, include them in the lcm and choose the last auxiliary prime
again. With these four pairs fixed use \(t,2t,3t,6t\) in (1),
respectively. This realizes all five arrows \(RA,RC,AH,CH,RH\)
for **every sufficiently large** \(t\), since the lower log
bound at each next vertex exceeds the preceding upper bound.
Both routes end at one and the same chosen marked \(H\). To
require the stronger order, one can instead choose the depths in
turn by (1). The parameter pairs are explicit. Existence of
the other numerical data of a full lift is by the pinned theorem.

## Uniform size estimates after existence

Even without the more specific construction (1), the admissible
data provide useful uniformity. Denote the weight by \(b\)
(distinct from \(B\)). By
[`le_constantBound` and `scale_inequalities`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L84)
and the data fields,
\[
 \begin{split}
 \max(q_0,d,64)&\le\mathtt{constantBound}
 \le10^{-12}\log\log b\le10^{-14}\log x,\\
 11\log_2 x+6&\le k\le 32\log x+6\le 38\log x,\qquad
 \log P\ge 10\log b\ge 10(10^6\log x)^6 .
 \end{split}
\]
In particular \(k\ge28,\ \log Q\le2\log k,\ \log B\le 2k\log k\)
and \(B\le P^{10^{-6}}\). For the last estimate use
\(\log x\ge1,\ \log(38\log x)\le 5\log x\). This replaces the
fixed-base exponent 760 of Bed 11. Put
\[
 h=B/\sqrt P,\quad \delta=B^2/\sqrt P,\quad L=1+\log P,\quad
 E=10^4B^4 L^2/\sqrt P,\quad u_R=P^{-1/5}.
\]
Then uniformly
\[
 \delta\le P^{-.49},\quad
 L\sqrt\delta,\ \sqrt{100LE}\le u_R\le e^{-10^{10}k}.
 \tag{2}
\]
Use \(L,10^6\le P^{.01}\) and \(\log P\ge10^{13}\log x\).
The rank exceeds four and \(b>2\), so the geometric hypotheses on
size hold. Also \(M\mu=\prod\ell_p(1-1/p)\ge1\) and \(M\le B\).
Consequently none of the sampling arguments needs a uniform
lower bound on \(\mu\) itself.

A separate, important quantity is the displacement bound
\[
 \begin{split}
 \beta(S)&=\sum_{p\in S}\log p
 \left[p^{-1/2}+(1-1/p)\frac{p^{-1/2}}{(1-p^{-1/2})^2}\right],\\
 b(S)&=1+\beta(S)\le 1+6\log Q\le1+12\log k .
 \end{split}                                                     \tag{3}
\]
Indeed the bracket equals \(2/(\sqrt p-1)\le 5\). We keep the
looser 6. The bound involves the depth of the **record on which
the derivative is measured**. Equation (2) at an earlier record
does not by itself control a product with (3) at a later one.
