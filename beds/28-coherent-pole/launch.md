# A fixed mixed measurement selects a launch for the growing clock

The sign question asks what an admissible positive response
**must** do. If a variational choice of launch is allowed, a
shorter calculation suffices to select a line, with a much
faster error bound. Here we retain the **unmodified** height,
all divisor coordinates and the original coherent pole variation
of Bed 22. We use its pinned geometric and existence inputs.
The extra rule is to maximize one mixed reading in the zeta
sector, then use that same divisor vector for every character.

## Two disjoint input profiles

In ordinary log coordinates take the real unit profiles
\[
           f=2{\bf1}_{[0,1/4)},\qquad h=2{\bf1}_{[1/4,1/2)} .
\]
For each denominator prepare the unit-coordinate launch of
[Bed 25](../25-common-response/layers.md#make-the-pole-measurement-insensitive-to-layer-phases),
but use the original coherent \(B_0\) instead of \(B_{\rm lay}\).
Let \(J_f,J_h\) have those launches as columns. Form
\[
         M_R=\tfrac12(J_f^*D_{\rm new}J_h+J_h^*D_{\rm new}J_f).
\]
Here \(D_{\rm new}\) is the derivative operator of Bed 22 (2),
with the original terminal normalization. Take a unit top
eigenvector \(a_R\) in the ordinary **coefficient** norm. It is
unique up to phase eventually. No reference entries or frequency
list enter the rule.

The total log width is below \(\log2\), so no prime powers meet
the pair. Their ordinary inner product vanishes, so the scalar
defect, however large, also drops out. Write \(u_R\) for the unit
flat vector. The real part of the archimedean measurement is a
scalar matrix. The two vacuum moments add a rank-one term.
In operator norm we obtain
\[
 M_R=cI+\beta u_Ru_R^*+O(P^{-1/5}),\qquad
 \beta=\iint 2\cosh((y-z)/2)f(y)h(z)\,dy\,dz\ge1/2 .             \tag{21}
\]
Indeed use the uniform fixed-profile expansion of
[the coherent measurement](geometry.md#what-the-two-tests-read)
on a common arbitrary divisor unit vector. The sampling error
is \(O(P^{-1/5})\) from Bed 19 (13). The two vacuum integrals
have error \(O(B/\sqrt P)\) by Bed 22 (4), absorbed here.
Taking the supremum of the absolute real quadratic-form error
gives the operator bound without a factor for the number of
divisors. Both step profiles are in the BV class used there.
The scalar \(c\) need never be evaluated.

The limiting top gap is \(\beta\). Project the eigenvalue
equation onto \(u_R^\perp\). There the leading part of (21)
is \(cI\), and the top eigenvalue exceeds \(c+\beta/2\)
eventually. Thus
\[
       \min_{|\omega|=1}\|a_R-\omega u_R\|=O(P^{-1/5}).          \tag{22}
\]
More generally an added measurement error of operator norm
\(\xi=o(1)\) costs \(O(\xi)\) in (22) by the same argument.
The theorem below uses the exact maximizing rule. The gap comes
from the chosen coherent vacuum term. Removing that term leaves
only a scalar to leading order, with no such gap. The calculation
explains what this variation selects and does not derive the
variation from the unmodified terminal metric.

## Transfer to the spectral schedule

Use the selected amplitudes at each record in
[Bed 18 (13)–(19)](../18-rational-clock/spectrum.md#two-successive-outputs),
including [the regulator of Bed 22](../22-zero-mode/operator.md#controlling-unprojected-motion).
For any fixed primitive sector under its GRH the zero-extended
resolvents still converge in Hilbert–Schmidt norm. The bounded
interval projection ranks and the packet masses have the
same limits. In particular selection in zeta uses no zeta RH
when identifying a nonprincipal sector under its own GRH.

Here is the quantitative justification. Absorb the common phase
in comparing the two launches, which changes neither measured
matrix. Orthogonality of denominators gives the initial terminal
error as the distance in (22) times the ordinary one-layer sampled
norm of the launch. The latter is \(O(1)\) for the fixed launch
in (13). Translated target profiles in the schedule cost at most
\(e^{O(n)}\) by the ordinary sampling estimates. The actual
arrows and their adjoints are terminal contractions. Each of the
two difference trials therefore changes in terminal norm by
\[
                 O(P^{-1/5}/t)=O(k^{1/8}P^{-1/5}).
\]
On the full translate space \(\|D_{\rm new}\|\le\log P+4H_R\)
by the original height and Bed 22 (6), and \(H_R\ll\log P\)
eventually. Even the crude \(O(1/t)\) bound on the unperturbed
trial norms gives a signed entry change at most
\[
                  O((\log P)\,k^{1/4}P^{-1/5}).
\]
The trial error in the positive norm of \(1+|D_{\rm new}|\)
is \(O(\sqrt{\log P}\, k^{1/8}P^{-1/5})\).
Both costs stay smaller than every inverse power of \(k\)
after any factor \(e^{O(n)}\) on
\(n\le\sqrt{\log\log k}\), by the
[record bounds](../17-prime-completeness/records.md#uniform-size-estimates-after-existence).
Thus the uniform entry accuracy, full-vector errors, eventual
passage at each fixed mesh and the measured conditioning cutoff
of Bed 18 all survive. The chosen mesh may differ from the
original one. Apply the comparison on the mesh actually chosen.
The proof of spectral convergence then applies verbatim. This
argument avoids any propagation assumption for arbitrary marked
states from one record to another.

## A one-wave comparison with the changed metric

For the one-digit height of [equation (17)](refinement.md#the-finite-prescription)
one can also take the **diagonal** reading on \((f+h)/\sqrt2\).
Now the ordinary norm is one and the pole coefficient is at
least 1 by the same integral calculation. The limiting matrix
calculation has the extra positive diagonal of (18), bounded by
\(13/20\). Hence the top gap is at least \(7/20-o(1)\) by
restriction to \(u_R^\perp\). Its action on the flat vector
has norm \(O(\sqrt{(1+\log k)/k})\), since the diagonal mean
there is \(O((1+\log k)/k)\) and its norm is bounded. Projecting
the eigenvalue equation again gives convergence of the top
line to the flat one at that slower rate. This comparison alone
is not the perturbation bound (22).

## Finite levels

[The check](checks/launch.py) uses the whole cyclic Fourier
kernel at six synthetic levels. The extra term is evaluated
from the two actual finite moments. At the two initial levels
a direct Fourier rotation of a complex superposition independently
checks the compression and the pole coefficients. On each base
the same numerical targets were a mixed gap above 0.4, distance
to flat below 0.08, one-digit gap above 0.35 and corresponding
distance below 0.25.

| Base | Largest tested level | Mixed gap | Distance to flat | One-digit gap | Distance to flat |
|---|---:|---:|---:|---:|---:|
| 6 | 1,500,157 | 0.50948 | 0.00585 | 0.96220 | 0.06223 |
| 30 | 1,502,101 | 0.38691 | 0.31122 | 1.01844 | 0.83001 |

The second base **missed** the targets. These are small fixed
bases with no cofinal depth growth. They illustrate the scale of
sampling effects and do not test an admissible chain. In
particular at a fixed base the one-digit diagonal need not
disappear even as the level grows. See the [complete output](checks/launch.out).
