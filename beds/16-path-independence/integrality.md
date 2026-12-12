# Finite-place costs along a path

Use the pointed free coefficient modules of
[Bed 15 integrality](../15-record-transport/integrality.md) on the
chosen integral translates, over the integers of a common number
field for a finite diagram. Fix a place over \(p\), normalize
\(v_p(p)=1\) and divide log indices by the local degree over
\(\mathbb Q_p\). Count the domain index for integral output and
the index of the resulting image in its saturation, ignoring
unused target directions. All formulas are relative to the marked
modules. At every vertex the seed has its own Bed 11 §1 clearing
\(\lceil (\dim\mathtt{SourceForm})\,\mathtt{divisibilityError}(p)\rceil\)
available, and (G3) adds no denominators. In these coordinates the
level projectors just select translates and the pointed line maps
have coefficient 1. A phase or rescaling of an unpointed line is
not an allowed free arithmetic identification.

## Endpoint and intermediate integrality

For the prefix through \(R_j\) let \(N_{[j]}\) be the raw matrix
and \(I_j\) its live source coordinates. Take \(N_{[0]}=1\)
(the identity), so the sets \(I_j\) decrease. Put
\[
  \nu_j=\tfrac14(\mathbf1_{p=P_0}-\mathbf1_{p=P_j})
       +\tfrac12(v_p(M_0)-v_p(M_j)).
\]
By [paths (3)](paths.md#lifted-arrows-at-every-vertex), these
prefix valuations telescope. The raw product is a partial
parent matrix with disjoint columns of ones, hence all nonzero
elementary divisors are units. With \(r=|I_n|\) the two endpoint
log indices, in the order domain and image, are
\[
             r(-\nu_n)_+\log p,\qquad r(\nu_n)_+\log p.          \tag{24}
\]
The same formula applies to the **difference** of routes with
the same ends, with its own rank. The scalar is identical and
a raw difference has rows with at most one \(+1\) and one \(-1\).
Every square minor is zero or a unit by expanding a row with at
most one nonzero entry, or using the constant kernel vector if
every row has two.

If **all** intermediate outputs have to be integral, the minimum
valuation required of each source coefficient \(t\) is
\[
  b_p(t)=\max_{j:\,t\in I_j}(-\nu_j),\qquad
  \text{domain cost}=(\log p)\sum_t b_p(t).
                                                                  \tag{25}
\]
This maximum is nonnegative since \(j=0\) occurs. No cancellations
are possible at any stage. The resulting final image index in
its saturation is \((\log p)\sum_{t\in I_n}(b_p(t)+\nu_n)\)
by disjoint supports. For simultaneous paths take the maximum
over their prefixes as well. If a single scalar is required take
the largest \(b_p(t)\), rounding up for rational integer clearing.
For independently clearing each entire intermediate module use
the one-leg version of (24) at each step. This generally overcounts
the constraints on the original input. For increasing primes, at
each new \(P_j\) every coordinate still live then costs at least
\((\log P_j)/4\) in (25), since \(M_0<P_0<P_j,\ M_j<P_j\).
This charge is absent from the endpoint denominator if the
endpoint valuation is nonnegative there. For instance a higher
loop can be the identity and still incur a large intermediate
clearing.

The raw incidence has zero excess over the sampling mass allowance,
also on differences. Without that allowance there is no vanishing
cost per live coordinate, even for one upward step. At a new larger
prime a primitive input with a live unit coefficient there pays
the same scalar denominator. For the integral scale packets
of Bed 11 (2), any live coefficient in the support is a unit
at a new larger prime beyond 3 since neither \(C_{P_0}\) nor
the source numerator contains it. In the separated forward regime
such live samples exist inside each support by (4). These statements
do not assert integrality of a reference-unit complex superposition.

The rational parameter indices before reduction also remain those
of [Bed 15 geometry](../15-record-transport/geometry.md#before-reduction)
on each leg. Explicitly, with \(A_a=a^{-1}\mathbb Z\),
\(L_{a,d}=(d/a)\mathbb Z\), the local log index of \(L_{a,d}\)
in \(A_a\) is \(v_p(d)\log p\). On leg \(j\) the two subdivisions
from \(B_j,B_{j+1}\) to \(b_j\) have index exponents
\(v_p(B_j/b_j),v_p(B_{j+1}/b_j)\). Regrouping to blocks
\(a_j b_j\) costs \(v_p(a_j)\) on each side. The two inclusions
for change from \(a_j\) to \(a_{j+1}\) have exponent
\(v_p(a_{j+1}/a_j)\) each, telescoping along a live row to
\(v_p(a_n/a_0)\) each. Add the other individual log costs for
each operation performed. These are indices in parameter lattices.
There is no assertion of subgroup indices in the finite root groups.

## Packet normalizations

If instead the lattice at \(R_j\) is rescaled by the external
multiplier of the normalized reciprocal cells at resolution \(N_j\),
write
\[
  s_j=\frac{P_j^{1/4}}{C_{P_j}\sqrt{2N_j M_j\mu}},\qquad
  C_P=\operatorname{lcm}(1,\ldots,(P-1)/2).
\]
In (24)–(25) add \(v_p(s_0/s_j)\) to each \(\nu_j\), where
\(v_p(C_P)=\lfloor\log_p((P-1)/2)\rfloor\).
This includes a possible change of the external resolution at
a vertex. The original three scale packets can always use \(N_j=1\).
The factor \(C_P\) is a separate packet clearing. No cell matrix
is inserted along the path. For fixed resolutions prime to the new
larger level \(P_n\), the endpoint domain cost on these scaled
modules is \((\log P_n)/2\) per active coordinate. For a route
carrying one genuine doubling add \(-\mathbf1_{p=2}/2\) from
the point where it is performed, with the appropriate live sets.
The normalized defect \(\sqrt d\,(Y-X)\) also has its explicit
factor \(\sqrt d\). All statements are silent about saturation
or a bridge on the full twisted modules.

## The Bed 15 unit alternative

The main theorems use exactly \(\sigma\) in (3) on each leg.
Consider separately the [Bed 15 alternative](../15-record-transport/integrality.md#a-variant-with-zero-transport-index-at-all-finite-places)
with \(u_0=1+\sqrt2\),
\(\tau_j=u_0^{\lfloor P_j\log_{u_0}\sigma_j\rfloor/P_j}\)
for the leg **out of** \(R_j\). Then
\[
 T_\pi^{\rm int}=\alpha_\pi T_\pi,\qquad
 0\le 1-\alpha_\pi\le-\log\alpha_\pi
                    \le(\log u_0)\sum_{j<n}1/P_j.                \tag{26}
\]
Each scalar and its inverse are integral. On raw marked modules
(24)–(25) for a single route have zero valuations. On scaled
ones keep \(v_p(s_0/s_j)\), giving cost \((\log P_n)/4\) at a
new larger prime in the preceding example. Each route unit lies
in a field of degree at most \(2\operatorname{lcm}_{j<n} P_j\)
by adjoining a common radical to \(\mathbb Q(\sqrt2)\).
Conjugate moduli are at most
\(\exp(|\log\sigma_{\rm total}|+\sum_{j<n}1/P_j)\).
There is no uniform degree or height assertion. The separate
Bed 15 alternative that clears both conventions at once adds
\((-v_p(s_j/s_{j+1}))_+\) per leg on the raw modules, trading
domain costs for image indices.

Differences of two unit routes have zero **domain** cost on the
raw modules. Their endpoint units can differ. For the image
index divide by one unit and write each two-entry row as
\(x_a-\theta x_b\) for the unit ratio \(\theta\), allowing \(a=b\).
Single entries are units. On each connected component of this
edge graph use a spanning tree to pivot out all but one variable
by unit operations. A single-entry constraint leaves a unit
pivot. Otherwise the remaining column consists up to units of
\(1-\theta^h\) for signed exponent sums around the extra cycles,
by substitution along the tree. Its nonzero elementary divisor,
if present, has the minimum valuation of the nonzero entries.
This explains why the raw difference argument of (24) need
not give zero image index for two unit routes.

On increasing depths with summable \(1/P_j\) and vanishing
tails, (26) adds at most
\((1-\alpha_\pi)\|J_n\|_{G\to+}\) to a packet state bound
by subtracting \(\alpha_\pi J_n\) first. Add both allowances
for a route comparison. On bounded products the operator change
is small too. Thus the fast forward limits and obstructions
persist. The product on the increasing sequence of
[unbounded norms](defects.md#unbounded-products-even-with-increasing-primes-and-depths)
still diverges since \(\alpha_\pi\to1\).

There is a genuine exception for **unrestricted repetition**.
On rational windows a loop \(C_i,C_{i+1},C_i\) in [walks](walks.md)
is the identity with exact masses. Each rounding in (26) is
strict. Indeed \(\sigma_j^4=P_j M_j^2/(P_{j+1}M_{j+1}^2)\)
is rational and different from one by prime valuation parity.
No nonzero rational power of \(1+\sqrt2\) has rational fourth
power, by raising to a common integer power and comparing the
absolute values of the two conjugates. Hence the unit loop is
a strict scalar contraction. Repeat it sufficiently often at
each starting depth so its scalar tends to zero. Even for a fixed
nonzero packet this destroys the uniform return assertion, and
appending a forward leg gives different endpoints of the walk
with the same failure against the shortcut. Finite-place
integrality alone does not ensure path independence.
