# Products on the entire marked window

Use [paths (1)–(3)](paths.md). Each operator norm below is from
the source positive norm **on the marked window** to the full target
positive norm. We keep both derivatives on all translates. Take
\(k_{j+1}\ge k_j,\ P_{j+1}\ge P_j^{16}\) here. The restriction
on prime growth is convenient for resolving arbitrarily rough
source arrays. The [fixed packet theorem](packets.md) has much
weaker hypotheses.

## A counting criterion

Write \(\gamma_\pi(a_n)=a_0\) for the repeated remainders in (2),
without any real window test. For a path and for two paths with
common ends, respectively, put
\[
 \begin{split}
 \Lambda_\pi&=\max_{a\mid B_0}\frac{M_0}{M_n}
                   \#\{a_n:\gamma_\pi(a_n)=a\},\\
 \Delta_{\pi\rho}&=\max_{a\mid B_0}\frac{M_0}{M_n}
   \#\{a_n:\gamma_\pi(a_n)\ne\gamma_\rho(a_n),\
                    a\in\{\gamma_\pi(a_n),\gamma_\rho(a_n)\}\}.
 \end{split}
\]
The ranges of \(a_n\) are the divisors of \(B_n\). For all
sufficiently large starts, with constants depending only on the
window and fixed prime set,
\[
 \begin{split}
 c_W'\sqrt{\Lambda_\pi}
      &\le\|T_\pi\|_{+\to+}\le C_W'\sqrt{\Lambda_\pi},\\
 c_W'\sqrt{\Delta_{\pi\rho}}-O_W(P_0^{-2})
      &\le\|T_\pi-T_\rho\|_{+\to+}
          \le C_W'\sqrt{\Delta_{\pi\rho}}+O_W(P_0^{-2}).
 \end{split}                                                     \tag{11}
\]
All constants are independent of length. Boundedness is therefore
equivalent to bounded maximum relative multiplicity in this class.
Operator path agreement in the limit is equivalent to vanishing
maximum relative disagreement. The powers in the remainders matter
even when the two meshes are extraordinarily fine.

### Separating the real error

For analysis define \(U_\gamma\) on the same pair of endpoints with
the same mass, using divisor parent \(\gamma(a_n)\) and the **first**
block of (2) evaluated at \(y_n\), with offset from \(m_n\). It
has only the endpoint tests. This is a comparison matrix. The
actual product still tests every step in (2). We claim
\[
   \sup_{\|w\|_0\le1}\mathcal N_n((T_\pi-U_{\gamma_\pi})w)
       \ll_W P_0\sum_{j=1}^n P_j^{-1/5}\ll_W P_0^{-2}.             \tag{12}
\]
For \(n=1\) the difference is zero. For general \(w\), divide
each source coefficient by its packet sampling constant **including**
\(\epsilon\chi(\epsilon m)\), of modulus
\(P_0^{-1/4}/\sqrt{2M_0\mu}\). For each source divisor, sign and
residue modulo \(a_0B_0\), hold these values on the original blocks
of width \(a_0B_0/\sqrt{P_0}\), with zero outside the listed samples.
Clip the result to \(W\). This is exactly \(F_1\) in
[packets (7)](packets.md#proof-with-nested-block-moduli), now
for arbitrary arrays. Sampled directly at the end it gives \(U_\gamma w\).
Applying (7) for \(j=1,\ldots,n-1\) gives the actual product since
the residues nest. The signs may have unrelated functions. The
proof of Bed 15 height applies separately on each real half-axis
with unchanged finite orthogonality and at most a fixed factor
in the estimates.

The four bounds on \(F_1\) are \(O_W(P_0)\), since every absolute
value is at most \(\sqrt{2M_0} P_0^{1/4}\) and there are at most
\(O_W(\sqrt{P_0})\) occupied blocks in one list. The restriction to
one interval in (7) gives the same order uniformly for every
subsequent \(F_j\). Therefore exactly the proof of (8), starting
with \(F_1\), proves (12). In the last inequality use \(P_1\ge
P_0^{16}\) and sum the rapidly decreasing powers. This controls the
operator error in a stronger norm than needed without assuming any
bound on the number of exponent copies.

### A bound for the comparison matrix

Allow a partial assignment \(\gamma\) on any subset of target
divisors, zero elsewhere, with \(\gamma(a_n)\mid a_n\) and
\(\gamma(a_n)\mid B_0\). Denote its maximum relative multiplicity
by \(\Lambda\) as in (11). Then
\[
                    \|U_\gamma\|_{+\to+}\ll_W\sqrt{\Lambda}.       \tag{13}
\]
Here are details of the extension of
[Bed 15 stability](../15-record-transport/stability.md) to this
case. The empty assignment is trivial. Divide by \(\sqrt\Lambda\)
in the proof. Counting target points per source block and residue
gives ordinary norm squared at most \(1+\sqrt{P_0/P_n}\), including
for the padded source used in that note. Copying any family of
signed unit profiles from source to target with this factor has
integral norm at most one by reducing units uniformly modulo
\(a_0 B_0\mid a_n B_n\) and counting the preimages of each divisor.
This holds also after applying any operator on the source profiles
before copying. No monotonicity of \(\gamma\) or adjacency of the
copies is required.

For precision, use the isometric padded sampling \(L_s f\) with
\(2^J\asymp P_0^{1/16}\) real bins and the Haar level plus log
conductor operator \(H\) of Bed 15 stability (14)–(16).
Let \(L_t\) sample the copied profiles clipped to \(W\), including
the factor \(1/\sqrt\Lambda\). It equals the padded normalized
comparison matrix applied to \(L_s\) exactly, since each bin
consists of whole source blocks. In the proof of
\(\|D_nL_t-L_tH\|\ll_W1\), the nontrivial conductors still cancel
by inflation, the trivial shells use the copy norm above, and
the real estimate (16) holds on each clipped interval before
averaging. The source estimate is unchanged. For the target
quadrature the four bounds \(P_0^{1/10}\) in that proof now have
the extra factor \(\Lambda^{-1/2}\le\sqrt{M_n}\). Thus the error
in the squared comparison is
\[
 O_W(M_n P_0^{1/5} B_n^4 L_n^3/\sqrt{P_n})=o(1).
\]
Here \(L_n=1+\log P_n\) and \(M_n\le B_n\le P_n^{10^{-6}}\).
This accounts for very small partial masks as well.

For an arbitrary ordinary unit remainder the full source block
profiles have bounds at most \(P_0\) eventually, as in (12).
The frequency square sampling error is now
\(O_W(M_n P_0^2 B_n^4 L_n^3/\sqrt{P_n})=o(1)\).
For the integral estimate of Bed 15 (17), the real tails outside
\([P_0^{-4},P_0^4]\) in absolute frequency after rescaling cost
\(O_W(P_0^{-2}L_0^2)\) in squared norm. Indeed use the original
source bound \(P_0\min(1,1/|t|)\) up to a window constant at
each residue, then sum the copied **squares with their multiplicities**
before taking the maximum over source divisors. This removes
\(\Lambda^{-1}\) and incurs no factor \(M_n\) in the integral.
The middle costs \(4\log P_0\) in norm by Plancherel, the finite
part at most \(2\log B_0+\beta_*\). Thus the normalized comparison
maps the remainder into graph norm \(O_W(L_0)\).

In more detail, pad \(w=L_s f+z\) with \(z\perp\mathrm{ran}(L_s)\).
The unchanged source half of Bed 15 (15),(17) gives
\[
 \langle f,(1+H)f\rangle+L_0\|z\|_0^2\ll_W\|w\|_{+,0}^2 .
\]
On the target use the graph bound just obtained and the ordinary
norm bound on \(z\). For the coarse part
\((L_t^*|D_n|L_t)^2\le\|L_t\|^2 L_t^*D_n^2 L_t
\ll_W(1+H)^2\) by the comparison with \(H\).
Taking the order-preserving square root as in Bed 15 proves (13).
In particular these are estimates for the absolute value of the
**full** derivative.

Apply (13) to the whole assignment for one path and to each of
the two assignments restricted to disagreeing divisors for a
difference. On all other divisors the two comparison matrices
are identical. This proves both upper bounds with (12), using
\(\Lambda_\pi\ge1\).

### Lower bounds

Fix any one ordinary unit BV packet \(f\) inside \(W\).
For a maximizing source divisor \(a\) take
\(w=\sqrt{M_0} J_{0,\{a\}} f\), using the original normalization
on each mask. Its ordinary norm tends to one and its positive
norm is bounded by the masked estimates of
[Bed 14 §§3–4](../14-dilation-metric/theorem.md#4-controlling-the-derivative-in-the-original-norm),
since \(M_0\epsilon_{2,0}\to0\). In the comparison matrix each
matching target divisor receives the same block sampling of \(f\),
independent of which divisor matched. Its ordinary norm per divisor
is \(\sqrt{M_0/M_n}(1+o(1))\), uniformly by the rectangular
estimate of Bed 15 height, or by the displacement bound (6) on
one direct block. For the difference exactly one term survives at
each counted disagreement, with either sign. Sum squares and use
(12) to finish (11).

The **necessary** conditions extend to all strictly depth-increasing
paths, even with arbitrary changes of prime. Indeed apply masked
[packets (8)](packets.md) directly to the same \(w\). The actual
output equals \(\sqrt{M_0}J_{n,\gamma_\pi^{-1}(a)} f\) up to
graph error \(\sqrt{M_0}\,e(\pi)\). This tends uniformly to zero
since \(M_0=(4k_0+1)(k_0+1)^5\). For two routes use the symmetric
difference of the two preimages with their respective signs.
Thus the lower bounds persist with an additive \(o(1)\), by exact
ordinary orthogonality of the masks. The upper bounds of (11)
still use prime separation.

## Bounded products and bounded products of norms

For one exponent side the ratio of the maximum copy count to
the average is at most \(1+\ell_{pj}/\ell_{p,j+1}\) per step.
Relative multiplicities multiply as upper bounds by summing
over intermediate parents. Thus
\[
 \Lambda_\pi\le\prod_{j<n}\prod_{p\in S}
        (1+\ell_{pj}/\ell_{p,j+1}).
\]
In particular on \(k_{j+1}\ge k_j^2,\ P_{j+1}\ge P_j^{16}\)
this is \(1+O(1/k_0)\), uniformly even over all subsequences,
since \(\ell_{pj}/\ell_{p,j+1}\le2/k_j\). This proves the
uniform positive bound on arbitrarily long products, including
all tails. The product of individual **ordinary** norm bounds
is bounded too by [Bed 15 geometry (4)](../15-record-transport/geometry.md#sizes-without-packets).
There is a [different answer for the product of individual
positive norms](norms.md).

There are even cofinal chains with **operator** path agreement up to
\(O_W(P_0^{-2})\). Choose each next \(t'\) sufficiently large and
congruent to \(t\) modulo \((4k+1)(k+1)\), using
[the realization in paths](paths.md#which-records-can-occur).
Require the two growth inequalities as well. Then each old side
divides its successor, so repeated reductions give the direct
assignment on every subsequence. Use (11) with \(\Delta=0\).
This is a property of a restricted set of records. Real block
rounding can still break literal equality, as shown [here](defects.md).
