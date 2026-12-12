# A larger path discrepancy from phases on the divisor layers

The [six-column witness](defects.md#a-separated-diamond-with-nonvanishing-path-error)
tracks the negative direction of Bed 14. For a lower bound on
the **whole** marked space we can choose other inputs. There is
a simple quantitative test involving only one prime axis.

Consider any strictly depth-increasing triple \(R,A,R'\) for
which both routes are defined, with the original marked maps.
Take \(p=2\) or \(3\) and denote the three side lengths on that
axis by \(l,L,H\), respectively. Suppose \(l\nmid L\). On any
fixed nonempty window as \(k_R\to\infty\),
\[
 \boxed{\quad
 \|T_{R'A}T_{AR}-T_{R'R}\|_{+\to+}^2
       \ \ge\ 2(1-L/H)-o_W(1).
 \quad}                                                        \tag{30}
\]
There is **no level-prime growth condition**. In particular
if \(H/L\to\infty\) the lower limit of the norm is at least
\(\sqrt2\). On the fast chains this sharpens the lower bound in
the [divisibility dichotomy](defects.md). If both side lengths
divide their successors at the first step, [stability (11)](stability.md)
instead gives \(O_W(P_R^{-2})\) on the fast chains.

## Counting the phases

On source layer \(i=v_p(a)\) give the entire packet the phase
\(\zeta^i\), where \(\zeta=\exp(2\pi i s/l)\). The direct parent
of a final layer \(j\) carries phase \(\zeta^j\), the indirect
parent carries phase \(\zeta^{j\bmod L}\). The mean squared
difference of these phases is
\[
 b_s=\frac1H\sum_{j=0}^{H-1}
        |1-(\zeta^L)^{\lfloor j/L\rfloor}|^2 .
\]
Write \(t=l/\gcd(l,L)>1\). As \(s=1,\ldots,t-1\) varies,
\(\zeta^L\) runs through all nonidentity \(t\)-th roots. The
average summand is zero for \(t\mid\lfloor j/L\rfloor\) and
\(2t/(t-1)\) otherwise. The number of zeros is
\[
 Z=L\lfloor H/(tL)\rfloor+\min(L,H\bmod(tL))
    \le H/t+(1-1/t)L .
\]
Thus some \(s\) gives \(b_s\ge2(1-L/H)\). This choice uses only
the three side lengths. If \(l\mid L\), every phase difference
here vanishes.

## Passing to the full positive norms

Choose the ordinary unit interval packet \(f_c\) from
[norms (15)](norms.md), inside the window and of support ratio
less than two. We only use the undilated packet, so no room for
doubling is required. Fix a large \(c\) first. Use the actual
source vector
\[
 w_s=\sum_{i=0}^{l-1}\zeta^i J_{R,\{v_p(a)=i\}}f_c ,
 \qquad C_c=1+R(f_c,f_c)=1+c+O_W(1),
\]
with \(R(\cdot,\cdot)\) the real and conductor term of Bed 14.
Then uniformly in \(s\),
\[
 \|w_s\|_+^2\le C_c+O_W(1/c)+o_c(1).
\]
Indeed the layer phases leave the position bound and all
single-coset sampling estimates in [Bed 14 §4](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm)
unchanged. In the frequency integral for \(D-c\), orthogonality
over divisors for the real term and at each fixed shell displacement
for the finite terms is unchanged by these phases. The real
frequency substitution in [norms](norms.md) therefore still gives
\(\|(D-c)w_s\|_0=O_W(1)+o_c(1)\). The bound for \(|D|-D\) in
(15) applies. In the signed form all directed shifts vanish
by the short support and the average finite diagonal correction
is \(O(1/k_R)\) by [Bed 14 (7)](../14-dilation-metric/theorem.md#2-restricting-the-divisor-sum-in-the-proof).

For each route split the final divisors by their **actual**
source layer. Apply [packets (8)](packets.md) on each mask
and sum. The two transported vectors differ in graph norm from
the corresponding phase-weighted final samples by at most
\(l\,e(\pi)\) each, which tends to zero for fixed \(c\).
In particular the masks describe the output of the original
arrows even when some rows die in the intermediate window.
Write \(z\) for the difference of the two ideal final samples.
Its weights are the phase differences above. Then
\[
 \|z\|_0^2+Q_{R'}(z,z)=b_s C_c+o_c(1).
\]
Indeed apply Bed 14 (7) to the at most \(2l\) masks. All shifted
terms again vanish. The diagonal error is bounded by four times
the average finite correction, since the weights have modulus
at most two. The sampling error is at most \(4l^2\epsilon_{1,R'}\),
which tends to zero by [paths (1)](paths.md). The ordinary part
follows directly by counting equal-size layers. The same formula
holds for the actual difference since the graph error tends to
zero and \(\|z\|_0\) stays bounded.

The positive squared norm dominates this last signed expression.
Divide by the source upper bound and take the large-depth limit
at fixed \(c\), then let \(c\to\infty\), using \(0\le b_s\le4\).
This proves (30). The layer phases depend on the records. They
are absent from the encodings of fixed packet inputs in test 5b.
