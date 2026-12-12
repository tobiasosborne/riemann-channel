# Directed limits and a failure of uniformity

Use [records (1)–(3)](records.md) and [paths (15)–(19)](paths.md).
The estimates here are for fixed \(W,F\) and fixed total indices.
For reference-unit tests use the lower bound convention in
[packets](packets.md#completeness-on-fixed-windows).

## The diamond, old indices and old windows

At the four [explicit parameter pairs](records.md#an-explicit-diamond)
compare \(T_{HA}T_{AR},T_{HC}T_{CR},T_{HR}\) at their common
marked \(H\), on all \(J_R f\) for ordinary unit inputs. The
state score against \(J_H f\) is at most
\(2A_0\sqrt{d_1 b(S_H)}\sum_{j\in\pi}P_j^{-1/5}\)
for each path. The path score between any two is at most the sum
of their state bounds. In particular both maxima are
\(O_{F,D}(k_R^{-D})\) for every fixed \(D>0\). This includes
all six test intervals with reference-unit factor \(1/\sqrt{.9}\).
No GRH is needed for those tests. One can first enlarge any
of the supports by fixed extra primes, taking the whole bases
into the join. The same conclusion holds, with the appropriate
endpoint cost.

**Numerical upper bounds on the benchmark.** For the six
specified reciprocal packets in \(W=[1,290)\) one can use
\(C=1000\) on their span. They are ordinarily orthonormal.
Each has variation \(2\sqrt{301/r}\), absolute first moment
\(\sqrt{301}\,r^{3/2}/300<300\) and absolute integral at most
one by support length. Take the Euclidean norms of the six
bounds. Here \(c_W<6,\ b(S_H)\le45\) by the eleven primes
and \(2\log p/(\sqrt p-1)\le4\). Thus \(A_0<7\cdot10^8\),
\(d_1<34\). For any realization of the explicit diamond, on
the **reference** unit ball, both maximum pure-path scores
above are bounded by
\[
     4\cdot10^{11} e^{-10^{10} k_R}<10^{-12} k_R^{-4}.
\]
Indeed at most six terms \(P_j^{-1/5}\) enter the sum for
two routes. Also at \(A,H\) the reference-unit 13 action
error on every fitting subspace with intended dilates in this
span is \(<100/\sqrt{k+1}\) at that record. In (7) use
\(K<4056,\ Z\le2,\ \sqrt{\epsilon_2},CL\sqrt h
\le1000 e^{-10^{10}k},\ \rho_{13}=1/(k+1)\), and divide by
\(\sqrt{.9}\). All sampling hypotheses hold by (2). These
are analytic bounds, independent of the smallest depth that
the upstream existence theorem actually yields.

For \(n\) supported at the source use (15) on \(T S_n J,\ S'_n T J\)
and \(S'_n J'\) against \(J' U_n\). By (14) their omitted
fractions are bounded respectively by
\(2\Omega(n)/(k+1),\ \Omega(n)/(k'+1),\ \Omega(n)/(k'+1)\).
Thus each comparison, including the commutator, costs
\(O_{F,n}(\sqrt{b(S')/k})\) for **any** one increasing pair.
With the four bases fixed this is \(O_{F,n}(k^{-1/2})\).
This also compares an actual action at \(A\) or \(C\) after
the first transport with the action after the last leg. For
example \(T_{HA}S_{13,A}T_{AR}J_R\) and \(S_{13,H}T_{HR}J_R\)
both approximate \(J_H U_{13}\), by the same path estimates.
One can similarly apply 13 on the first branch and 17 at the
join, or 17 on the other branch and 13 at the join, or 221
at the join. All three approximate \(J_H U_{221}\) on fitting
inputs. Replacing the intermediate action by \(S_{13,R}\) or
\(S_{17,R}\) gives zero, so the support restriction is necessary.

For **signed** measurements on two transported packets (19)
compares to the endpoint \(G_{S_H}\). To compare to the source
form add the source bound in (5) and keep the term
\[
             G_{S_H}-G_{S_R}
                 =-\sum_{\mathcal P_W,\ p\in S_H\setminus S_R} E_{p,r}.
 \tag{20}
\]
On supported old windows this term vanishes. On the enlarged
six-packet test it gives exactly the two increments of
[the single-record calculation](packets.md#first-new-prime-and-compositeness-tests),
in either order. On the four scales \(1,13,17,221\), order the
basis by the two exponents. The increments are the respective
two-by-two Hermitian off-diagonal matrices with upper entries
\(i\log(13)/\sqrt{13},-i\log(17)/\sqrt{17}\), tensored with
identity on the other axis. Hence the ordinary operator norm
of the sum is the sum of those two magnitudes. Requiring
isometry for the old signed form across this change would
contradict the desired new response. On a window seeing other
new primes (20) includes them all, even if they are auxiliary.

## Sequences, long paths and order of limits

For **any** strictly depth-increasing transport path the sum
of \(u_{R_j}\) is at most \(2\exp(-10^{10}k_0)\), by (2)
and the geometric series over integer depths. With actions,
multiply this bound by \(1+\Omega(N_*)\). On paths increasing
the level primes by \(P'\ge P^{16}\) one can use instead
\(2(1+\Omega(N_*))P_0^{-1/5}\). In particular the following
statements concern actual products, regardless of length.

* On pure paths the positive state and path errors tend to
  zero if \(\sqrt{b_l}\,\eta_\pi\to0\) on each route. For
  fixed total index also require \(b_l r_\pi\to0\).
  The remaining square-root sampling term in (15) vanishes
  by (2). For example \(b_l\le k_0^{1/2}\) suffices even
  with arbitrarily many transfers on the faster order in
  [records](records.md), by (14). This gives \(O_{F,N_*}(k_0^{-1/4})\)
  for actions. Pure paths there allow even \(b_l\le P_0^{1/4}\),
  giving \(O_F(P_0^{-3/40})\). There is no upper bound on the
  level primes or depths of the later vertices in these tests.
* For pure transport the **signed** form comparison (19)
  holds with vanishing error on all increasing paths without
  either relative growth condition, since \(a_l=O_W(\log k_l/k_l)\).
  The same is true with actions if (14) tends to zero, by
  the refined mask bound there. The ordinary pairing follows
  immediately from (5),(15). The signed limit on the directed
  tail containing all primes below \(v/u\) is \(G\). First
  fix the functions, window and indices. A finite list of
  supports can then be enlarged, and every fixed diagram on
  them realized with minimum depth tending to infinity. The
  estimates also allow a single sequence with changing support,
  as follows.

Start at \(R\), and at stage \(j+1\) multiply the current base
\(Q_j\) by the next integer \(j+1\) to form \(q_{0,j+1}\)
(start \(j=0\)). Choose \(d_{j+1}\), **then** choose data by
(1) with \(k_{j+1}\ge k_j^2,\ P_{j+1}\ge P_j^{16}\).
This is cofinal since \(j!\mid Q_j\). The increment of \(b\)
at each step is bounded by an absolute constant. Indeed at
most one prime is new from \(j+1\), and there is one auxiliary
prime. The summand \(2\log p/(\sqrt p-1)\) is at most 4 by
\(\log t\le t-1\). Hence \(b_j=O(1+j)\). Every one-step
state bound, successive signed comparison error on a complete
window, action error at a fixed supported index and successive
commutator bound is summable. For instance the latter two are
\(O_{F,n}(\sqrt{(j+1)/k_j})\). These charges include their
own endpoint primes, however large the thresholds for (1).

More strongly, take all increasing subpaths of this sequence
starting at \(j\) and ending at any common stage through
\(j+\lfloor k_j^{1/2}\rfloor\), inserting any fixed total
action once supported. The supremum of the path and state
errors there is \(O_{F,N_*}(k_j^{-1/4})\), summable over \(j\).
Indeed \(b_l=O(k_j^{1/2})\) for all these endpoints. Pure
transport allows \(j+\lfloor P_j^{1/4}\rfloor\) in the same
way. In particular the sequence supports unbounded lengths
and unbounded numbers of new primes. For a finite list of
packets compare paths inside a common fixed window. The same
sequence works eventually for **each** such list, at arbitrary
fixed resolution. Larger windows can change the clipping in
(8) at a boundary. Applying (15) separately gives agreement
on the common fitting inputs, in the same full target norm.
We claim no convergence uniform in the window, resolution,
packet dimension or inverse Gram eigenvalue.

## Why the endpoint qualification matters

Here is a counterexample for the literal maps (8)–(9). For
a **fixed** ordinary unit reciprocal packet on the first of
the six intervals, the suprema of the positive **state** and
**path** errors over unrestricted successors can both be infinite,
even with the two faster growth inequalities. This concerns
unbounded changes of support. It is compatible with (19).
The proof uses a test vector far outside the original window,
as is allowed in a norm with the full \(|D|\).

Fix two sufficiently large preceding records \(R\prec A\),
and \(W=[1,290)\). They can be the beginning of a diamond,
or can already include every prime below 290. Hold them fixed
for now. Compare at a later record \(H\) the two errors
\[
 (T_{HR}J_R-J_H)f,\qquad
 (T_{HA}T_{AR}-T_{HR})J_R f,\qquad
 f(y)=\sqrt{301}\,\mathbf1_{[1,301/300)}(y)/y .
 \tag{21}
\]
Take \(q_{0,H}\) a multiple of \(Q_A\). After removing the
target sampling mass, (8),(16) describe either error by a
finite list of signed BV profiles \(F\) independent of the
sizes at \(H\). They depend only on unit residues modulo
\(D_*=B_A^2\) and on the target exponents at \(S_A\) reduced
modulo the old side lengths (use a common period on each
axis). Here \(B_R^2\mid B_A^2\), and the last incoming block
uses the preceding level, independent of \(H\). Include the
character and signs as in the proof of (18). Thus the profiles
are independent of **all** new prime exponents and unit
coordinates. For ease of notation one can take \(k_H\)
large enough that \(D_*\mid B_H\).

For each error the mean squared profile norm, over target
divisors and units with the two real signs as in (18), has
a positive lower bound depending on \(R,A\) for all sufficiently
large \(k_H\). For the state this follows because the direct
profile is stepwise constant while \(f\) decreases strictly
inside its interval. For the path take exponents zero modulo
the common periods, so \(a_R=a_A=1\) on both routes, and fix
one unit residue. The direct profile has an interior jump
at a multiple of \(B_R/\sqrt{P_R}\) inside the packet where
adjacent samples are both inside. The indirect one is constant
on each \(B_A/\sqrt{P_A}\) block, including any earlier window
kill. The ratio of grid widths is irrational by the distinct
level primes. Hence the direct jump is interior to an indirect
block and the profiles disagree on a set of positive measure.
The specified residues have fixed positive probability, and
the specified exponent class tends to its positive period
density. This proves the claim without a uniform lower bound
as \(R,A\) vary.

### A large set of coherent shifts

Choose \(\theta>0\) small enough that for every nonzero
profile in these finite lists and \(1\le t\le1+\theta\),
\[
             \Re\langle F,U_{1/t}F\rangle\ge\tfrac12\|F\|_2^2 .
\]
This follows from continuity of dilation on \(L^2\), also
componentwise at each unit residue. In the reduced progression
\(p\equiv1\bmod D_*\) take all primes \(\mathcal C_X\)
in \([X,(1+\theta)X)\). There are arbitrarily large \(X\)
with
\[
             V_X=\sum_{p\in\mathcal C_X}\log p/\sqrt p
                      \ge X^{1/4}.
\]
Otherwise summing \(X^{-1/2} V_X\) over geometric bins
\(X=(1+\theta)^j\) would contradict divergence in the progression,
as used in [records](records.md#the-two-quantifiers).
Take exactly \(q_{0,H}=Q_A\prod_{p\in\mathcal C_X}p\)
and an auxiliary prime \(d_H>X^3\) in its required class.
For fixed \(X\), now take \(k_H\) sufficiently large by (1).

Write \(w\) for the actual vector in (21). On the full target
span take the test \(z\) obtained by sampling the same profiles
dilated by \(U_X\) in their real variable. It is supported
on \(XW\) in magnitude. For fixed \(X\) the sampling errors
for both vectors tend to zero by (2), (18)'s quadrature proof
on a larger fixed window. Below all \(o(1)\) sampling errors
are taken in that order. One has, with constants allowed to
depend on the two preceding records,
\[
 \|z\|_0=O(1),\qquad \|D_H z\|_0=O(1+\log X+V_X)+o(1).
 \tag{22}
\]
Indeed the position log shifts by \(\log X\), the real
frequency log by \(-\log X\), the character conductors divide
\(D_*\), and the trivial shell sum at the new primes is
\(O(1+V_X)\) by (3). The real log norm of the original finite
list is bounded by BV decay. This gives (22) before quadrature
with no dependence on \(k_H\).

For each \(p\in\mathcal C_X\) the local unit character is
trivial. The \(p\)-axis contribution to \(Q_H(w,z)\) in the
comparison integral is
\[
 -\tau_{p,1}\,\frac{\log p}{\sqrt p}\,
       \mathbb E\langle F,U_{X/p}F\rangle .                      \tag{23}
\]
Here the expectation is over the unaffected exponents and
the unit variables. To verify (23), use the character expansion
of (18) in both slots. Components at \(a\) and \(ap\) have
identical profiles, and the extra phase at every old unit
character is its value at \(p\), equal to 1 modulo its conductor.
All other coordinates must match. The real overlap of
\(\sqrt a F(a t)\) and \(\sqrt{ap}(U_X F)(ap t)\) is exactly
the displayed one. Sum the local forward coefficient
\(-(\log p)p^{-1/2}(1-p^{i_p+1-\ell_p})\) over the lower
exponents and use Parseval on units. Only this direction and
first power can meet the supports for sufficiently large \(X\).
The diagonal and the new auxiliary prime have no overlap.
At an old prime only powers in \([Xu/v,Xv/u]\) can contribute,
a bounded number per old prime, each bounded by the local
coefficient times the profile norm product. Nontrivial unit
characters there have only the diagonal. The real term is
\(O(1+\log X)\) by the same real estimate as (22).
These statements also follow by splitting the height as
in the proof of (19) with the two different windows.

The real parts in (23) therefore add with one sign and magnitude
at least \(c_{R,A}V_X\), since \(\tau_{p,1}\ge1/2\) eventually
and the mean lower bound above is positive. For large \(X\)
and sufficiently deep \(H\) the other terms and sampling error
cannot cancel even half. By the spectral theorem,
\[
 |Q_H(w,z)|\le\|w\|_{+,H}\|z\|_{+,H},\qquad
 \|z\|_{+,H}^2\le\|z\|_0(\|z\|_0+\|D_H z\|_0)=O_{R,A}(V_X).
\]
Thus **both** positive norms in (21) are
\(\gg_{R,A}\sqrt{V_X}\). One can include an additional fixed
branch by replacing \(Q_A\) in the last modulus by the lcm
of the preceding bases. Its finitely many extra primes belong
in the old-prime estimate. The same proof applies to a nonzero
direct transported profile alone, showing that uniform positive
operator bounds on all such forward arrows also fail. All
profiles in (21) used the given packet, without varying or
normalizing a difference in the source.

Finally let the preceding records themselves grow, choosing
\(X\) and then \(H\) afresh to exceed any prescribed error.
One can include the previous final base, and successively \(j!\),
in each next starting modulus. This gives even cofinal bad
diagrams. The example does not address every possible choice
of transport or every specially balanced sequence of supports.
It rules out dropping the growth qualification on the full
directed family for this prescription.
