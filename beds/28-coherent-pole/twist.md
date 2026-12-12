# A hidden conductor can pass every sector in a finite list

The [calibration](geometry.md) has content even when the data
come from actual lifted layers. With the original coherent pole
operation, a positive compact limit in a prescribed finite list
of sectors does not by itself select the flat amplitudes.

Fix a finite list of primitive characters, possibly including
zeta. Choose a prime \(l\equiv1\bmod4\) dividing none of their
conductors. One can take a prime factor of \(N^2+1\) for \(N\)
even and divisible by all the conductors. Let \(\psi\) be the
quadratic character modulo \(l\), which is even. For example
\(l=13\) works for conductors 1, 5 and 7. Fix \(0<\theta\le1\).

**Realization.** There is an increasing cofinal sequence with
common unit divisor vectors and the original Bed 22 variation
such that for **every** fixed primitive \(\chi\) of conductor
coprime to \(l\) the limiting measured form is
\[
             (1-\theta) E_\chi+\theta E_{\chi\psi}.              \tag{9}
\]
The right side uses the exact ordinary forms, including the
usual pole if \(\chi\) is trivial. Thus assuming the corresponding
Dirichlet GRH, all sectors in the list are positive with compact
resolvent on their cyclic completions. Yet in the tested zeta
sector
\[
 \kappa=1-\theta,\qquad b=\theta\log l,\qquad
 C_{p^r}=1-\theta+\theta\psi(p^r).                                \tag{10}
\]
In particular the multipliers can all be real in \([0,1]\)
by choosing \(\theta\le1/2\). The construction changes only
the common layer vector and record schedule. It does not adjust
the height, the variation, or introduce a scalar by hand.

## Construction and cost

Include \(l\), the previous whole base and \(j!\) at stage \(j\).
Use the [escaping scalar construction](../19-unmarked/packets.md#a-defect-escaping-to-new-primes)
with \(c=\log l\) to include a nonempty set \(S_j\) of new primes
tending to infinity with
\[
                   \sum_{p\in S_j}(\log p)/p\longrightarrow\log l.
\]
Take these larger than \(l\) and all previously included primes.
Choose the actual records by [Bed 17](../17-prime-completeness/records.md#the-two-quantifiers).
On the box of divisor exponents use the flat vector \(u_R\) and
the following unit tensor \(v_R\).

* On \(p\in S_j\) concentrate at the last layer.
* At \(l\) concentrate at exponent 0.
* At every other prime use the coordinates
  \(\psi(p)^i/\sqrt{\ell_p}\), \(0\le i<\ell_p\).

Let \(a_R\) be the normalization of
\(\sqrt{1-\theta}\,u_R+\sqrt\theta\,v_R\). The overlap of the
two tensors is bounded by \(\ell_l^{-1/2}\to0\), so normalization
tends to one and the coherent pole coefficient tends to \(1-\theta\).
Each fixed \(p\ne l\) eventually lies outside \(S_j\).
Its \(r\)-step coefficient on \(v_R\) is the flat coefficient
times \(\psi(p)^r\), tending to \(\psi(p^r)\).
At \(l\) every positive step has zero expectation. The mixed
coefficients go to zero by the untouched \(l\)-axis at \(p\ne l\)
and by an untouched fresh axis at \(p=l\), since each shift
matrix is a contraction. This gives (10) at all fixed powers.

The diagonal \(D_R\) on \(u_R\) is \(O((1+\log k)/k)\) by
Bed 22. On \(v_R\) the new axes contribute exactly the sum above,
the \(l\)-axis contributes \(l^{-\ell_l}\log l\), and the rest
are bounded by the flat cost. The mixed term tends to zero by
Cauchy–Schwarz for the positive diagonal. Removing any fixed set
of conductor primes leaves the same limiting scalar. Thus (10)
holds also for the scalar without any convergence assumption
on the spectrum.

For \((q,l)=1\) the product \(\chi\psi\) is primitive of conductor
\(ql\), by the product decomposition of the unit groups and
primitivity on each factor. Its parity is the original one.
Consequently the weighted change of the real term is precisely
\(\theta\log l\). Multiplying the prime coefficients by (10)
and scaling the coherent pole now gives (9) by the finite
expansion in [the geometric proof](geometry.md#what-the-two-tests-read).
Under the zero-line assumptions the direct sum of the two
weighted ordinate spaces has compact resolvent by local
finiteness and finite multiplicities. The closed span of the
diagonally launched waves reduces translations, so the same
holds there. Overlapping ordinates simply add their probe masses.

## How to detect it

The short calibration of Bed 28 reads \(\theta\log l\) directly.
Equivalently a suitable additional sector detects lost
discreteness. Choose a primitive \(\chi\) modulo \(l\) different
from \(\psi\), for example \(\chi(2)=i\) modulo 13. Both \(\chi\)
and \(\chi\psi\) are now nonprincipal with conductor \(l\).
The calculation at this sector gives
\[
     (1-\theta)E_\chi+\theta E_{\chi\psi}
                   +\theta\log l\,\langle\, ,\,\rangle_2 .        \tag{11}
\]
Indeed the prime terms still match, the pole is absent and the
conductor change from the product character is now zero. Under
the corresponding GRH the last summand contributes a nonzero
continuous spectral component for any nonzero packet. Hence
this sector fails the pure point test. The example establishes
the failure of **any prescribed finite list**, with the hidden
prime chosen afterwards. It leaves open the simultaneous test
on all conductors.

With the [layerwise vacuum](../25-common-response/layers.md)
the pole would have strength one already at conductor one.
The changed coefficients and pure point claim could then never
both hold by Bed 25. For the family here positivity itself fails
with that operation. Indeed (9) in the principal sector would
acquire an extra \(\theta\) times the two pole terms. Under the
same hypotheses the correlations in (9) are bounded, whereas
the added terms grow exponentially on translates of a positive
bump.

## A zero-drift control on just the odd conductor-five sector

There is a second use of the construction at \(l=5\). Omit all
fresh axes, so \(D_R\to0\). Retain the bottom vector at 5 and
the same phases elsewhere. For \(\chi(2)=i\) modulo 5 one has
\(\chi\psi=\bar\chi\), with the same conductor, parity and no
pole. The cross terms away from 5 still disappear by that axis.
The limiting form in this sector is exactly
\[
              (1-\theta)E_\chi+\theta E_{\bar\chi}.
\]
It is positive with compact resolvent under the character's
GRH, and has no scalar change. Yet at 2 the multiplier is
\(1-2\theta\) and at 4 it is 1. This shows directly on the
lift data why the ties across powers in
[Bed 24](../24-fixed-conductor/REPORT.md) matter. For
\(0<\theta\le1/2\) all multipliers are nonnegative contractions.
By (1) the same vector fails zeta positivity, even though its
odd sector passes.
