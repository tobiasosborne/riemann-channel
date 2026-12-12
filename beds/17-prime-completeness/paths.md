# Errors on forward paths

Use [the products (8)–(14)](arrows.md) and
[packet hypotheses (4)–(7)](packets.md). Fix total index \(N_*\)
(1 for pure transport) and include the intended dilates in the
space used for \(C\). In subscripts \(l\) denotes the final
vertex. Set
\[
 A_0=8C(1+v)^2,\quad
 d_N=24+c_W+4N_*(1+\log N_*),\quad
 \eta_\pi=\sum_{j=0}^l u_{R_j},\qquad b_l=b(S_l)
\]
using [records (2)–(3)](records.md). For
\(w_\pi=T_\pi J_0 f-J_{l,I_\pi} U_{N_*} f\)
we have
\[
 \begin{split}
 \|w_\pi\|_0 &\le 2A_0\eta_\pi,\qquad
 \mathcal N_l(w_\pi)\le A_0 d_N b_l\eta_\pi,\\
 \|w_\pi\|_{+,l}&\le 2A_0\sqrt{d_N b_l}\,\eta_\pi,\\
 \|T_\pi J_0 f-J_l U_{N_*} f\|_{+,l}
 &\le e_\pi:=2A_0\sqrt{d_N b_l}\,\eta_\pi+
 \sqrt{Z_l(Z_l+K_l)r_\pi+Z_l\sqrt{r_\pi\epsilon_{2,l}}}.
 \end{split}                                                     \tag{15}
\]
Every norm uses the full derivative when indicated. On two
routes \(\pi,\rho\) with the same ends and total index the
positive path error is bounded by \(e_\pi+e_\rho\). For the
reference unit score divide by \(\sqrt\lambda\) when the reference
is bounded below by \(\lambda I>0\). A proof follows. In particular
the cost of finite conductors introduced by **old** roundings
will be paid at their own scales, while \(b_l\) from trivial
characters really does refer to the endpoint.

## Profiles used only to estimate products

Fix a surviving exponent chain, before window tests. Put
\(D_j^*=a_j B_j\). These moduli nest by divisibility even
across actions. The final unit residue modulo \(D_l^*\)
determines every earlier residue modulo \(D_j^*\). For a transfer
just reduce. In (12) shifting the child by \(n_jD_j^*\) shifts
the parent by \(D_j^*\). In either case the character and sign
are unchanged.

Hold each such chain of unit residues fixed. On \(y>0\) define
\(\phi_j(y)\) as follows.
* On a transfer use \(m_j/\sqrt{P_j}\) from (8) at argument
  \(y\) with the prescribed residue.
* On an action take the unique positive integer of the prescribed
  child residue in the block
  \(((q-1)D_{j+1}^*,qD_{j+1}^*]\) where
  \(q=\lceil y\sqrt{P_j}/D_{j+1}^*\rceil\).
  Apply (12) to that representative and divide by \(\sqrt{P_j}\).
  At a child sample this uses exactly its actual integer.

Both maps are nondecreasing. In the action case increasing the
block by one increases the parent by \(D_j^*\). The first map
moves its argument by at most \(\delta_j\). In the second,
selection of the child moves by at most \(\delta_j\), and (12)
differs from division by \(n_j\) by at most \(h_j\) in real
units. Thus \(|\phi_j(y)-y/n_j|\le2\delta_j\) in both cases.
Write
\[
 F_0=f,\quad
 F_{j+1}(y)=\mathbf1_W(y)n_j^{-1/2}F_j(\phi_j(y)),\quad
 L_j g=\mathbf1_W U_{n_j}g,\quad H_j=F_{j+1}-L_j F_j .
 \tag{16}
\]
These definitions use the residue at the relevant vertex and
the induced earlier residues. Extend by zero off \(W\). The
sample of \(F_l\) in (4) at the endpoint, on \(I_\pi\), equals
the literal product by (13), including all window failures.
The profiles are proofs about individual rows. They are never
computed from the input by the map. Telescoping gives
\[
 F_l-U_{N_*}f=\sum_{j<l} L_{l-1}\cdots L_{j+1}H_j
             =:\sum_{j<l} h^{(j)} .
\]
Indeed the successive intended dilates fit. For fixed residues
\(F_j\) is a scaled copy of \(f\) along a monotone list, cut
to a single interval by all preceding window tests. Its supremum
is at most \(C\), variation at most \(3C\). Thus \(H_j\) has
supremum at most \(2C\), variation at most \(6C\) (clipping an
already zero-extended function to one interval cannot increase
its total variation). Further,
\[
 \|H_j\|_2^2\le4\delta_j(3C)^2 .
\]
On \(W\) bound the squared change by total variation times
variation within \(2\delta_j\) of \(y/n_j\), divided by \(n_j\).
Integration cancels this division. A variation measure counting
both one-sided changes at isolated values gives the same estimate
for the endpoint conventions in (16), as in
[Bed 16 (7)](../16-path-independence/packets.md#proof-with-nested-block-moduli).
The \(L_i\) contract ordinary norm. Consequently \(h^{(j)}\)
has norm at most \(A_0\sqrt{\delta_j}\). Its four BV bounds
and those of the **total** difference and of \(F_l\) are
\(\le A_0\), independently of the length.

### Which residue does one increment need?

A function at a parent of modulus \(c\mid D_i^*\), \(5\mid c\),
needs only that modulus after transfer. After an action it still
needs only \(c\) if \(c\mid B_i\), by (12). Otherwise
\(n_i\operatorname{lcm}(c,B_i)\) suffices and divides
\(D_{i+1}^*\). Indeed a shift by this modulus moves the parent
by its quotient by \(n_i\). Initially \(H_j\) needs \(D_j^*\)
for transfer and \(D_{j+1}^*\) for action, both dividing \(B_j^2\).
A common upper modulus for the increment, **across all final
divisors**, is initially \(B_j^2\). Carry this bound forward
unchanged until an action at \(i\) where it does not divide \(B_i\).
There replace it by \(B_i^2\), since the individual child moduli
all divide this square. After a replacement at depth \(k_r\),
the next replacement needs \(k_i<2k_r\) by \(Q_r\mid Q_i\).
There are at most \(\log_2 N_*\) nonidentity actions. It follows
that every \(h^{(j)}\), multiplied by the character and sign
of (4), uses finite unit characters of conductor dividing a
common integer with log at most
\[
                   m_j^*=4N_* k_j\log(N_* k_j).
 \tag{17}
\]
Indeed the last common square is taken at depth at most
\(N_*k_j\), and \(\log Q\le2\log k\) there. Individual
moduli still divide \(a_l B_l\), as required for actual sampling.
This argument handles an action even when \(B_i\) has many
primes absent at the preceding step.

## Full derivative bound

For clarity apply [Bed 15 height (3)–(5)](../15-record-transport/height.md)
at the **last** record, with its own \(\mu_l\), to the profiles
just obtained. Its proof works for arbitrary \(S_l\) containing 5.
For each final divisor use real magnitude \(y\) and a unit
\(z\) in the product of the local unit groups with probability
Haar measure. Include the two signs via
\(\epsilon\chi(z)F_{a,-\epsilon z}(|y|)/\sqrt2\) on the real
half with sign \(\epsilon\). Evaluation at \(z=\epsilon m\)
recovers the signed coefficients in (4). The integral norm
squared is the average over divisors and units of the real
squared norms, setting missing divisors to zero. This uses
\(\mu_l\) exactly once in the denominator to normalize the unit
measure. The largest spacing within one unit class modulo
\(a_l B_l\) is \(\delta_l\). Thus ordinary rectangular summation
on the total difference costs at most \(2A_0^2\delta_l\) on
the square. The integral norm is at most
\(A_0\sum_{j<l}\sqrt{\delta_j}\). Position costs at most
\(c_W\) times the ordinary bound.

For frequency sample the square with the true angular weight
on the **total** difference, once. The proof of
[Bed 14 §4](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm)
costs at most \(100A_0^2 L_l E_l\), by the four uniform bounds
and \(M_l\mu_l\ge1\). In the integral apply the triangle inequality
to the increments. For one increment expand in multiplicative
characters on units. Distinct local exponents and characters
give orthogonal factors before and after the additive transform.
On the term for \(a\), \(i_p=v_p(a)\), the frequency height is
\[
      \log|t/a|-\sum_{p\in S_l}(\log p)
        \{\min(v_p(x_p),v_p(B_l))-i_p\}.
\]
After rescaling, the real term costs
\(4A_0\sqrt{\delta_j}(1+|\log\delta_j|)\) in norm, by splitting
the frequency at \(\delta_j,1/\delta_j\) as in Bed 15. For a
nontrivial local character of conductor \(p^d\), the transformed
factor is supported at valuation \(i_p-d\). Its multiplier
is exactly \(d\log p\), so the total ramified cost is at most
\(m_j^* A_0\sqrt{\delta_j}\) by (17) and orthogonality.
For trivial characters the shell displacement sum is bounded by
\(\beta(S_l) A_0\sqrt{\delta_j}\) by Bed 15 (5). This last step
sums over **all** endpoint primes. In particular it does not
reuse a six-prime constant.

Combining gives
\[
 \begin{split}
 \mathcal N_l(w_\pi)\le A_0\bigg[&
 (1+c_W)\sqrt{2\delta_l}+\sqrt{100 L_l E_l}\\
 &+\sum_{j<l}\sqrt{\delta_j}
  \{1+c_W+4(1+|\log\delta_j|)+m_j^*+\beta(S_l)\}\bigg].
 \end{split}                                                     \tag{18}
\]
Use (2), \(|\log\delta_j|\le L_j^{\rm size}=1+\log P_j\)
and \(m_j^*\le4N_*(1+\log N_*)L_j^{\rm size}\) to obtain the
first two estimates of (15). The spectral bound after (4)
gives the positive estimate, and (5) on the missing mask gives
the last line of (15). Here \(L_j^{\rm size}\) distinguishes
the logarithm from the clipping operator in (16).

## Signed pairings admit an estimate without the distant displacement sum

One can immediately compare signed forms by moving \(D_l\)
onto each error in a mixed term and using (18). In fact for
any two paths ending in the same record, with intended final
inputs \(f',g'\) in the fixed comparison space, one has
\[
 \begin{split}
 |Q_l(T_\pi J f,T_\rho J g)-G_{S_l}(f',g')|
 \ \le\ &a_l+\epsilon_{1,l}+(r_\pi+r_\rho)H_l\\
 &+O_{F,W,N_\pi^*,N_\rho^*}(\eta_\pi+\eta_\rho).
 \end{split}                                                     \tag{19}
\]
Here \(J\) uses the respective source and \(N_\pi^*,N_\rho^*\)
denote the total indices. The constant in the last term is
independent of the final support. In the mask term one may
also replace \(H_l\) by a constant depending only on \(F,W\)
at the cost of adding \(2a_l\). Indeed bound all diagonal order
corrections by their full positive average instead of the
largest single-layer value.

To prove this refinement compare each actual slot in turn to
its masked intended slot. For a difference against either actual
or ideal profiles the first-moment quadrature on the totals costs
\(A_0^2 E_l\) by [Bed 11 (S3)](../11-doubling/sampling.md),
using the same coset argument as for (18). In the integral consider
one increment against profiles of norm at most \(A_0\) at each
divisor. The preceding position, real-frequency and nontrivial
character bounds suffice by Cauchy–Schwarz. For the trivial
characters at a prime \(p\), the local term in the frequency
split above is the finite log in position plus the truncated
frequency log, since the position valuation was \(-i_p\).
Its matrix between unit shells has diagonal
\(p^{i_p-\ell_p}\log p\) and off-diagonal magnitude at most
\((\log p)p^{-r/2}\) for displacement \(r\), by (6)'s calculation.
It cannot connect to a different unit character by unit symmetry.
The other finite coordinates must agree. On an off-diagonal
the real overlap vanishes unless \(p^r<v/u\), by Plancherel
and the supports of the rescaled profiles. Thus all off-diagonals
cost at most
\(2A_0^2\sqrt{\delta_j}\sum_{\mathcal P_W}(\log p)p^{-r/2}\).
Here and in this argument allow **also 5** in the sum if its
local character has become trivial. The diagonals cost at most
\[
  A_0^2\sqrt{\delta_j}
           \sum_{p\in S_l}\frac{\log p}{(p-1)\ell_p}
       \le A_0^2\sqrt{\delta_j}\,\frac{2\log k_l}{k_l+1}
\]
by per-divisor Cauchy–Schwarz on the character expansion and
averaging the geometric series. The same bounds hold exchanging
slots. Sum as in (18), then use (5) for the two intended masks.
This proves (19). This improvement uses **both** real profiles
in \(W\). It would be invalid when testing against arbitrary
vectors to estimate the full absolute value.
