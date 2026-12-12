# What the transport costs

## Modules and indices

Use [the incidence and lift realization](geometry.md) over the
algebraic integers on the displayed translates. For index computations
descend these free coefficient modules to the integers of any common
number field containing the finitely many scalars in use. Equivalently
use formal free modules with these bases and their **injective** maps
to the respective columns. Freeness follows from orthogonality.
At each finite place over \(p\) use \(v(p)=1\).
We quote log indices divided by the local degree over \(\mathbb Q_p\),
so one coordinate of valuation \(a\ge0\) contributes \(a\log p\).
This follows by counting powers of the uniformizer. Multiply by
the local degree for the actual log cardinality.

For a map \(F\) of rank \(r\) count the domain index of
\(\{x\in\Lambda:F x\in\Lambda'\}\) in \(\Lambda\). Separately
one can count the index of the integral image in its saturation
inside the target. No finite index in the *whole* target is meant
when the rank is deficient. The numbers below are in addition to
the pre-reduction lattice indices in [geometry](geometry.md#before-reduction).

The raw incidence \(N\) has only unit nonzero elementary divisors.
Indeed it has disjoint columns of ones on its active supports.
Choose one child per live parent and subtract its row from the
other child rows. This works over \(\mathbb Z\) with determinant
one. Its rank \(r\) is the number of live parents and is at most
\(2M((v_*-u)\sqrt P+1)\). For \(T=\sigma N\) put
\[
 a_p=\tfrac14(\mathbf1_{p=P}-\mathbf1_{p=P'})
       +\tfrac12(v_p(M)-v_p(M')).
\]
The exact scalar clearing valuation is \((-a_p)_+\) if \(r>0\).
The domain and saturated image log indices are respectively
\[
          r(-a_p)_+\log p,\qquad r(a_p)_+\log p.                \tag{12}
\]
Here the second index uses the image of the integral domain just
specified. A single algebraic integer clearing all denominators
is \((P')^{1/4}\sqrt{M'}\). A rational integer clearing is
\(\prod_p p^{\lceil(-a_p)_+\rceil}\).

In particular for increasing levels \(P'>P\) we have
\(M\le B<P\) and \(M'\le B'<P'\). Thus the cost **per active
direction** at the new prime is exactly \((\log P')/4\). It
also costs this much on any primitive source coordinate combination
with a unit live coefficient there, since there is no cancellation
between columns. This absolute normalized cost does not vanish.
Counting only excess over the displayed sampling mass ratio gives
zero, but that is a substantial allowance. Absorbing the scalar
into the complex comparison of external normalizations would
also leave it out of the incidence cost.

Each \(S\) is its own incidence times \(1/\sqrt2\), using the
adjoint of the coset mean. For \(TS,S'T\) and their difference
replace \(a_p\) in (12) by \(a_p-\mathbf1_{p=2}/2\) and use
the actual rank of the indicated matrix. Indeed each product
incidence has at most one 1 per row. In the difference a row has
at most a single 1 and a single \(-1\). Every square minor is
0 or \(\pm1\), by expanding a row with at most one entry, or
using zero row sums when all have two. Hence all nonzero elementary
divisors are 1. This counts even the commutator before applying
it to packets.

## A variant with zero transport index at all finite places

One can avoid any scalar allowance for the transport itself, at a
cost at other Archimedean embeddings and in field degree. This variant
changes **only the transport**, leaving both \(J\)'s, both \(S\)'s,
the angular speed and the scalar of the metric family unchanged.
Fix the positive unit \(u_0=1+\sqrt2\) and set
\[
 j=\lfloor P\log_{u_0}\sigma\rfloor,\qquad
 \tau=u_0^{j/P}>0,\qquad T_{\rm int}=\tau N=\alpha T .
\]
The comparison defining \(j\) can use exact algebraic powers.
Both \(\tau\) and its inverse are integral by the monic equations
over the algebraic integers. Thus all indices (12) vanish on the
marked modules. In the two paths and the difference the only
allowance is the same \(\sqrt2\) clearing as for doubling, with
zero excess at every place, even before division by the number
of active directions. This makes no surjectivity claim.
The unit is an extra convention unrelated to packet data.
Its degree is at most \(2P\), and the largest conjugate modulus is
at most \(\exp(|\log\sigma|+1/P)\) since the two conjugate
moduli of \(u_0\) are reciprocal. This does not give bounded height
or simultaneous approximation at all infinite places.

At the chosen embedding \(0\le1-\alpha\le(\log u_0)/P<1/P\).
The commutator is multiplied by \(\alpha\), and the state bound
in [theorem (8)](theorem.md) increases by at most
\(\sqrt2 K(1)/P\) on ordinary unit inputs. In (7),(9) for rows
containing \(T\), add \(K(1)/P\) to the graph allowance by
subtracting \(\alpha\) times the ideal vector first. On the six
columns just multiply the transported vectors by \(\alpha\).
All limits and stability distinctions persist. The possible
nonvanishing cost of the exact mass ratio in (12) is specific to
that normalization.

## Earlier clearings and limits of the claim

* Bed 11 [geometry §1](../11-doubling/geometry.md#1-the-module-on-which-to-operate)
  allows the initial seed clearing with valuation
  \(\lceil(\dim\mathtt{SourceForm})\,\mathtt{divisibilityError}(p)\rceil\)
  at each side separately, zero off a finite set. The unnormalized
  sum (G3) adds no denominators. Work relative to these fixed seeds.
* For reciprocal unit cells of resolution \(n\) use the
  [Bed 14 §5](../14-dilation-metric/theorem.md#5-geometry-cost-and-support)
  integral representatives with \(C_P=\operatorname{lcm}(1,\ldots,(P-1)/2)\).
  Their external multiplier is
  \(P^{1/4}/(C_P\sqrt{2nM\mu})\), of local valuation
  \(\mathbf1_{p=P}/4-\lfloor\log_p((P-1)/2)\rfloor-v_p(2nM\mu)/2\).
  For the three scale packets take \(n=1\) and coefficients
  \(\chi(\epsilon m)\sqrt j C_P/(\epsilon m)\) on scale \(j\).
  Doubling the intended scale contributes another \(\sqrt2\)
  in those representatives. Use the same rule with primes for
  target packets. Scalar valuations add along each path. For example
  for a map on the *external-multiplier-scaled* translate lattices
  add the source valuation minus the target valuation to \(a_p\)
  in (12), also for the unit variant starting from zero. The result
  need not vanish. In fact for \(P'>P\), at the new prime
  these scaled lattices cost \((\log P')/2\) per live parent with
  the exact mass ratio, and \((\log P')/4\) with the unit variant.
  Neither \(C_P\) nor \(C_{P'}\) contains \(P'\). The zero transport
  cost above is on the actual integral translate modules, with packet
  clearings accounted separately. There is no small-height or integrality assertion
  about arbitrary complex superpositions or reference normalization.
* Formula (3) of [geometry](geometry.md#on-the-lifts) uses a
  projector with denominator \(P\), but on the marked module
  it just selects coordinates, with zero cost. Within its own
  record \(P E_t\) preserves the full simultaneous intersection
  by (G1), and \(P\sqrt2\) clears the within-record extension of
  doubling from Bed 14. There is **no** analogous extension of the
  seed bridge supplied here. In particular these computations give
  no saturation, index or map between the two full twisted lattices.

## If both translate normalizations must be integral

There is also a choice with zero **domain clearing** for both
conventions at once. Let \(s_R=P^{1/4}/(C_P\sqrt{2M\mu})\)
and set \(d_p=v_p(s_R/s_{R'})\). This ratio is independent of
the common resolution. Put
\[
 c=\prod_p p^{(-d_p)_+},\qquad
 \tau_c=c\,u_0^{\lfloor P\log_{u_0}(\sigma/c)\rfloor/P}.
\]
This convention uses only record data. As above replace \(\sigma\)
by \(\tau_c\) with relative real change below \(1/P\).
The valuations are \((-d_p)_+\) on the raw modules and
\((d_p)_+\) on the externally scaled ones. Both are nonnegative,
so no additional denominator is required in either implementation,
apart from the same doubling allowance on the paths. This trades the
clearing cost for the **image** indices in (12), which can be large.
In particular a single scalar cannot give both saturated images and
zero domain costs at a place with \(d_p\ne0\). Here \(c^4\) is an
integer, the new scalar has degree at most \(8P\), and its conjugate
moduli are bounded by \(c\exp(|\log(\sigma/c)|+1/P)\).
These two alternatives involve no change of the packet representatives
or the metric. The main theorem and the numerical checks use the
exact ratio (2).
