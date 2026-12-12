# Walks with arbitrary returns

Fix a cofinal chain \(C_i\), one record at each index, satisfying
\(k_{i+1}\ge k_i^2,\ P_{i+1}\ge P_i^{16}\) as constructed in
[paths](paths.md). Allow **any finite word** of these vertices with
adjacent indices distinct, using the same markings on returns.
Its length and the multiplicities of visits have no upper bound.
Let \(s\) be the least index visited. Uniformly as \(s\to\infty\),

* the error of transporting \(J_{\rm start}f\) along the word
  against \(J_{\rm end}f\) is \(O_{F,W}(P_s^{-1/5})\) in the final
  positive norm on reference-unit inputs. Add the bounds for any
  two paths to compare them. This includes returns, paths starting
  above their minimum and paths ending below their start.
* if the start is a minimum, the products are uniformly bounded on
  **all marked inputs** in the positive norms. If the ends are
  ordered upwards and the window endpoints are rational, the part
  of the walk beginning at its last minimum equals a strictly
  increasing subsequence product **exactly**, allowing the empty
  product. A loop based at its minimum is the identity in this case.
* Downward steps on arbitrary inputs can have unbounded norm.
  Even a walk starting and ending at a high record through one
  much lower record has deficient rank by the dimension count.
  There is no general erasure of an excursion to a lower index.

The packet error tails here are summable over successive minima.
In particular no assumption about summing a per-visit error is
needed. We prove the statements for exact masses.

## A displacement lemma independent of the number of visits

Temporarily ignore the window in [the parent recursion (2)](paths.md#lifted-arrows-at-every-vertex),
on **positive integer unit numerators** with sign held fixed.
The recursion always returns another such numerator. Call this
the unrestricted recursion. In a backwards traversal through a
list of source vertices all of index at least \(i\), the net
displacement in \(y\) has absolute value at most
\[
             H_i=\sum_{r\ge0}2^r\delta_{i+r}
                         \le 2P_i^{-.49}.                        \tag{17}
\]
The end vertex where the traversal starts need not have index
at least \(i\). In particular (17) holds on every sublist, using
the appropriate lower bound for its source indices.

Prove this by induction on the list length. If a pair of equal
indices \(a\) has only higher indices between the two occurrences,
the intervening backward traversal moves the argument by at most
\(H_{a+1}<1/\sqrt{P_a}\) by induction. All the intermediate
exponents equal the ones at the returning \(C_a\), since the boxes
there are larger. Every intervening block modulus is a multiple of
\(a_{\rm div} B_a\), with \(a_{\rm div}\) the returning divisor.
The numerator at \(C_a\) is at distance at least one integer unit
from its own block boundary. Thus the last backwards selection
returns precisely that numerator and divisor. Delete this loop,
retaining one occurrence, and apply induction. Without such a pair
the minimum occurs at most once, the next index at most twice,
and in general the index \(i+r\) at most \(2^r\) times. Indeed
between consecutive occurrences there must be a smaller index.
Now sum the shifts directly. The numerical bound in (17) follows
from (1) and the prime growth. This argument bounds movements to
intermediate samples too, by applying it to every suffix. Restore
the original rule by killing the row if any of these samples leaves
the window.

## Reduction at the successive minima

Starting with the **last** occurrence of \(s\), next take the last
occurrence of the least index strictly to its right, and continue
until the final vertex. The retained indices are strictly increasing.
Between two consecutive ones \(i<j\) all intervening indices exceed
\(j\). Starting backwards at a sample of \(C_j\), they move it by
at most \(H_{j+1}\le2P_j^{-7.84}\) and preserve its divisor and
residue modulo the required first block \(a_iB_i\). A boundary
of the block at \(C_i\) is \(b/\sqrt{P_i}\) for some integer \(b\).
For \(m/\sqrt{P_j}\) in \(W\) its distance from such a boundary
in a fixed enlargement of \(W\) is at least
\[
 \frac{|m^2P_i-b^2P_j|}
 {P_iP_j(m/\sqrt{P_j}+b/\sqrt{P_i})}\gg_W(P_i P_j)^{-1}
\]
since the primes are distinct. Hence the unrestricted parent at
\(C_i\) is exactly the direct one. The only possible change in the
marked operator is loss of rows within \(H_{j+1}\) of the window
ends. For rational ends their distances from a sample are
\(\gg_W P_j^{-1}\), again by comparing squares. There is then no
extra loss. The same argument for a loop at its minimum uses the
exact return proved above, with possible losses only in this same
boundary strip at the returning record. Applying the loop argument
to excursions between successive visits proves the assertion even
for repeated visits.

For arbitrary real ends the segment operator is the direct map
plus an error of norm \(O_W(P_i^{-3})\). Indeed at most one
positive numerator per endpoint lies in this strip, so at most
\(4M_j\) rows change. The ordinary Frobenius norm is at most
\(2(P_i/P_j)^{1/4}\sqrt{M_i}\) by (3). Multiply by \(\sqrt{L_j}\)
for the positive norm and use (1). Products of all the direct
segments, including every subproduct of consecutive segments,
are bounded by one constant \(K\ge1\) by [stability (11)](stability.md).
Expanding the product of perturbed maps shows that the total change
in positive operator norm is at most
\[
 K\left[\prod_{i\ {\rm retained},\,i\ne{\rm end}}
            (1+K\,O_W(P_i^{-3}))-1\right]=O_W(P_s^{-3}),
\]
where the big O factors inside the product are nonnegative bounds.
The sum over retained indices converges independently of the walk.

## The prefix ending at the last minimum

By (17) every numerator encountered on this prefix starting
backwards at \(C_s\) is within \(H_s\) of the sample there.
The ordinary variation-measure argument of [packets (6)](packets.md)
gives an error at most \(C\sqrt{2H_s+h_s}\) against \(J_s f\)
on ordinary unit inputs. Its graph norm is at most \(L_s\) times
this, hence \(O_F(P_s^{-1/5})\). Propagate it by the uniformly
bounded remaining product. On \(J_s f\) the remaining strictly
increasing product costs \(O_{F,W}(P_s^{-1/5})\) by (4) and the
strong prime separation. The perturbation costs \(O_{F,W}(P_s^{-3})\)
since \(\|J_s f\|_+\) is bounded by Bed 14 §4. Divide by
\(\sqrt\lambda\) for the asserted packet result.

When the walk starts at its minimum the prefix is a product of
loops as above. For real endpoints this is the identity with
a subset of at most \(4M_s\) coordinates deleted. The deletion
has uniformly bounded positive operator norm too. To verify it
use the source decomposition \(w=L_s f+z\) in the proof of
[stability (13)](stability.md#a-bound-for-the-comparison-matrix)
at \(C_s\). The remainder satisfies
\(\sqrt{L}\|z\|_0\ll_W\|w\|_+\), \(L=1+\log P_s\), enough
even after deletion. For the coarse part every profile value is
at most \(P_s^{1/10}\|f\|\) eventually by Bed 15 stability (15).
Each coefficient carries the sampling factor
\(P_s^{-1/4}/\sqrt{M_s\mu}\), so all deleted coordinates together
cost \(O_W(\sqrt L\,P_s^{-3/20}\|f\|)\) in positive norm.
Subtract this deletion from the identity. This finishes the
operator bound and explains the role of the endpoints for exact
identities.
