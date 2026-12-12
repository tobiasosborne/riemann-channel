# Averaging over one unresolved digit is enough

There is a second way to use the gap in [equation (16)](boundary.md#a-quantitative-sign-gap).
Keep **every** divisor coordinate, with completely arbitrary
correlated amplitudes. Keep the original coherent pole variation.
Change the finite height by averaging the unresolved part of
the valuation. One digit suffices for selection. Averaging to
all depths gives a particularly simple formula and an exact
refinement principle.

This is a new choice of the Archimedean measurement on the same
columns. The underlying group, level, character, supports and
integral lattices stay fixed. In particular there is no assumption
that the level group contains rotations of higher order than
those in Bed 11.

## The finite prescription

Write \(m_p=v_p B\), \(\ell_p=m_p+1\). On each nonzero centered
label \(j/B\) the original height is
\(A_0(j/B)=\log(|j|/(\sqrt P\gcd(j,B^2)))\). For
\(s=0,1,\ldots,\infty\) use
\[
  A_s(j/B)=A_0(j/B)-
      \sum_{\substack{p\mid B\\p^{2m_p}\mid j}}
         \frac{1-p^{-s}}{p-1}\log p,\qquad A_s(0)=0 .             \tag{17}
\]
Use \(p^{-\infty}=0\). Even \(s=\infty\) takes just a finite sum,
determined by the same nearest root and its order. In that case
(17) is precisely the conditional mean of
[Bed 11 (S1)](../11-doubling/sampling.md#1-two-sizes-from-the-same-label),
now used **in the actual variation**. On a packet label
\(j=\pm Bm/d\), with \((m,B)=1,\ d\mid B\), the correction
vanishes because \(v_p(j)\le m_p<2m_p\). Thus the position
dispersion test in Bed 19 is unchanged. The rotated labels
can see the difference. Apply (17) on both sides of the
rotation in [Bed 22 (2)](../22-zero-mode/operator.md#finite-rule).
Its inverse height on the monitored pole window is unchanged.

At a prime where the numerator vanishes modulo \(p^{2m_p}\),
each further digit is unresolved. The uniform fraction with at
least \(r\) additional zero digits is \(p^{-r}\). Summing those
fractions to depth \(s\) gives the coefficient in (17). For
\(s=1\) the correction is simply \((\log p)/p\).

Here is a uniqueness statement for the infinite average. Suppose
a local estimate of the numerator valuation is exact when a
nonzero digit is visible, agrees with the uniform average of
its immediate refinements, and grows at most polynomially in
the observed depth along the all-zero string. Write \(z_d\) for
its value on that string of length \(d\). Then
\[
 z_d=(1-p^{-1})d+p^{-1}z_{d+1},\qquad
 z_d=d+\sum_{r=1}^s p^{-r}+p^{-s}(z_{d+s}-d-s).
\]
Thus \(z_d=d+1/(p-1)\) uniquely. This adds an assumption about
unresolved digits to [Bed 19's local rules](../19-unmarked/height.md#geometric-data-and-locality).
An endpoint correction changes the last subgroup increment,
so (17) for \(s>0\) is outside the original finite-increment
class on the truncated quotient. It uses the same prices on
the refined data. Refinement consistency is an explicit choice.

## The response on arbitrary inputs

The sampling proof [Bed 11 (S3)](../11-doubling/sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient)
allows every weight (17). Its residue part lies between the two
old choices and satisfies the same \(2\log B\) bound. Use the
arbitrary-amplitude estimate of [Bed 19 (13)](../19-unmarked/packets.md#dropping-exact-agreement-between-layers).
In the comparison integral each old correction from truncating
the local log size is multiplied by \(p^{-s}\) exactly. Indeed
its entire support is the frequency ball with numerator divisible
by \(p^{2m_p}\), and (17) has removed \(1-p^{-s}\) of its weight.
At a ramified prime the ball is disjoint from the Fourier shells,
so the conductor reading is unchanged. At an unramified prime
the ordinary scalar and forward multiplier are consequently
\[
 \begin{split}
 D_{R,s}&=\sum_{p\mid B}(\log p)
               \sum_{d\mid B}|a_d|^2p^{v_p(d)-\ell_p-s},\\
 C^{R,s}_{p^r}
    &=\sum_{p^r d\mid B}\bar a_d a_{p^r d}
                       (1-p^{v_p(d)+r-\ell_p-s}).               \tag{18}
 \end{split}
\]
The scalar is written for zeta. Omit primes of the conductor
elsewhere. These multipliers have modulus at most one by
Cauchy–Schwarz. The pole coefficient stays \(\kappa_R\).
All errors on a fixed window are uniform on the ordinary
unit sphere of layer amplitudes. At \(s=\infty\) there is **no**
scalar correction in the integral and the multiplier is just
the plain shift pairing. The finite signed reading still has
sampling error.

## One probe and a separated eigenvalue

Write \(\mathcal M_{R,s,L}\) for the Hermitian matrix of the
measured signed derivative on the single zeta wave \(w_L\)
as a quadratic form in the divisor amplitudes. Form it by
polarization on the denominator inputs at the fixed record.
No information about zeros, reference entries or the desired
vector is needed to form this matrix.

For every \(s\ge1\) the diagonal in (18) has operator norm
at most \(c_*<13/20\) by [equation (13)](boundary.md#how-much-scalar-is-available-off-the-last-layers),
even on the outermost layers. On the flat vector it is \(o(1)\).
The proof of (14) now gives
\(D_{R,s}\le(13/20)(1-\kappa_R)+o(1)\) without a boundary term.
From (7) and (15), uniformly for all unit \(a\),
\[
 \begin{split}
 \langle a,\mathcal M_{R,s,L}a\rangle
 &\le -c_s(1-|\langle a,u_R\rangle|^2)+e_{R,L},\\
 |\langle u_R,\mathcal M_{R,s,L}u_R\rangle|&\le e_{R,L},\qquad
 c_s=\begin{cases}42/5&1\le s<\infty,\\50&s=\infty.\end{cases}   \tag{19}
 \end{split}
\]
Here \(e_{R,L}\ge0\) tends to zero in the sense
\(\lim_{L\to\infty}\limsup_R e_{R,L}=0\).
For the second bound use dominated convergence in (7) on the
flat vector, as in [the two-test proof](geometry.md#a-quantitative-comparison-before-taking-the-record-limit).
For example take the sum of the uniform positive part of the
first inequality's error and the absolute flat reading. The
bounds are uniform over \(s\ge1\).

By the variational principle the largest eigenvalue lies in
\([-e_{R,L},e_{R,L}]\). The second largest is at most
\(-c_s+e_{R,L}\) by restriction to \(u_R^\perp\). Hence for
large \(L\) and then large records the leading line is unique.
Every unit vector scoring within \(\tau\) of the maximum satisfies
\[
           1-|\langle a,u_R\rangle|^2\le(2e_{R,L}+\tau)/c_s .     \tag{20}
\]
In particular a single asymptotically nonnegative probe selects
flatness up to phase with no scalar, boundary or spectral premise.
Conversely flatness gives a vanishing scalar by (18) and the
orthogonal decomposition, and the probe tends to zero. This
also follows for any sequence of maximizers along a diagonal
with \(e_{R,L}\to0\). The conclusion on all fixed entries and
ordinary prime motions follows as in the original metric.

## What this changes

The one-digit result rules out the [hidden conductor](twist.md)
by a uniform inequality on the actual divisor space. It also
explains the physical role of the scalar. Amplitudes confined
to the tops of many new prime axes previously accumulated
\(\sum(\log p)/p\). Their new contribution is at most
\(\sum(\log p)/p^2\), with vanishing tails. The original signed
measurement on those same amplitudes can still be different.

On the flat family the new entries have the same limits as
before, since the finite corrections in (18) are no larger than
the old ones there. The exact finite corrections change, so the
old finite numerical thresholds are not being asserted for (17).
The result concerns fixed measurements and ordinary motions.
Convergence of a growing spectral computation on arbitrary
nearly maximizing vectors would require additional error bounds.
The signed probe is tuned to the zeta sector. The spectral and
positivity conclusions for the resulting full forms remain
conditional on the corresponding zero-line inputs.
