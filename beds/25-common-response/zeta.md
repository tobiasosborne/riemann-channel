# The principal sector forces every contractive response

## The test

Take smooth compact log waves, with ordinary correlation
\(R(t)=\int\bar u(y)v(y-t)\,dy\). Use
[Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
at conductor one, **including both pole terms with coefficient
one**. Add \(bR(t)\) with any real \(b\). Replace the forward
coefficient \(1\) at \(n=p^r\) by any \(C_n\) in the complex
closed unit disk, the reverse by \(\bar C_n\). No relation
between powers or between primes is required. Write \(E_C\)
for this form and \(E_1\) for the unshifted standard form.

**Theorem.** Positivity of \(E_C\) on these waves implies RH
for zeta, and
\[
 b\ \ge\ \sum_p\max_{|z|=1}
   \left(-2\Re\sum_{r\ge1}\frac{(1-C_{p^r})\log p}{p^{r/2}}z^r\right)
 \ \ge\ \sum_p\sup_{r\ge1}
                   \frac{|1-C_{p^r}|\log p}{p^{r/2}}.              \tag{5}
\]
Conversely RH and the first inequality are sufficient. In particular
either **zero scalar** or **pure point translation spectrum**,
in addition to positivity, forces
\[
                   C_{p^r}=1\quad\text{for all }p,r,\qquad b=0 .  \tag{6}
\]
This covers compact resolvent and needs neither integer masses
nor a condition at energy zero. A single measured deficit
\(|1-C_{13}|\ge\epsilon\) already costs
\(b\ge\epsilon\log(13)/\sqrt{13}\). Several different primes
charge this budget additively.

This is a converse. Existence of a positive form meeting the
premises is at least as hard as RH for zeta. Nothing here proves
that positivity from a lattice.

## The missing estimate comes from bounded motion

Put \(d_n=1-\Re C_n\ge0\), and \(\Lambda(n)=\log p\) on prime
powers, zero elsewhere. We show
\[
 \sum_{n\le X}\frac{\Lambda(n)}{\sqrt n}d_n\ll 1+\log X,\qquad
 \sum_{M\le n<2M}\frac{\Lambda(n)^2}{n}|1-C_n|^2
             \ll M^{-1/2}\log^2(2M).                             \tag{7}
\]
The first estimate is the important one. The second follows
from \(|1-C|^2\le2(1-\Re C)\) in the closed disk. In particular
it gives [the mean square hypothesis (1)](torus.md) without
any estimate supplied on the coefficients.

Choose \(u=v\) real, nonnegative, smooth, nonzero and supported
in an interval of length \(L<\log 2\). Its ordinary correlation
\(R\) is real, even and nonnegative. Put
\[
 H(z)=\int_{\mathbb R}e^{-zt}R(t)\,dt,\qquad
 H_+(z)=\int_0^\infty e^{-zt}R(t)\,dt .
\]
Both functions are entire, and \(H\) is strictly positive on
the real axis. On \(t\ge0\) each forward prime peak lies wholly
inside the half-line, each reverse peak outside it. Thus with
\(\mathcal A(z)\) the one-sided Laplace transform of the
unshifted real-place correlation, the Laplace transform of
\(\Re E_C(u,U_tu)\) for \(\Re z>1/2\) is
\[
 \begin{split}
 \mathcal B_C(z)={}&\mathcal A(z)+bH_+(z)
   +H(1/2)\left(\frac1{z-1/2}+\frac1{z+1/2}\right)\\
  &+H(z)\frac{\zeta'}{\zeta}(1/2+z)+H(z)D(z),\\
 D(z)={}&\sum_n d_n\frac{\Lambda(n)}{\sqrt n}e^{-z\log n}.
                                                                    \tag{8}
 \end{split}
\]
Here the real part was taken **before** the Laplace transform.
The two pole terms are the convolution of \(R\) with
\(e^{t/2}+e^{-t/2}\), and evenness gives the same \(H(1/2)\)
in each direction. The standard prime sum has a minus sign,
hence the plus logarithmic derivative. The deficit enters with
a plus sign. All series converge absolutely in the indicated
initial half-plane. The real-place kernel outside the compact
profile decays as \(O_u(e^{-t/2})\), as in
[Bed 22 (8)](../22-zero-mode/necessity.md#detect-a-growing-mode-by-a-one-sided-integral),
so \(\mathcal A\) is holomorphic for \(\Re z>-1/2\).

Positivity and stationarity give
\(|E_C(u,U_tu)|\le E_C(u,u)\). Hence \(\mathcal B_C\) is
holomorphic on \(\Re z>0\) and
\(|\mathcal B_C(x)|\le E_C(u,u)/x\) on the positive real axis.
The apparent pole at \(z=1/2\) on the right cancels exactly,
since \(\zeta'/\zeta\) has residue \(-1\) at 1. Zeta has no
real zeros on \([1/2,1)\) by the alternating series for
\((1-2^{1-s})\zeta(s)\), or above 1 by the Euler product.
Thus solving (8) for \(D\) continues it along the entire
positive real axis, holomorphically near each point, and
\(D(x)=O_u(1+1/x)\) as \(x\downarrow0\).

For completeness the nonnegative series for \(D\) itself
converges throughout \(\Re z>0\). Otherwise its abscissa
\(\sigma_c\) would be positive and the continuation just
obtained holomorphic on a disk of radius \(r>0\) at
\(\sigma_c\). Expand at \(\sigma_c+r/4\) towards the left
through distance \(r/2\). Termwise differentiation is valid
at the center. All the terms of this leftward Taylor expansion
are nonnegative. Summing them in the other order gives convergence
of the original series at \(\sigma_c-r/4\), a contradiction.
Now set \(x=1/\log X\) for \(X\ge2\). Each exponential with
\(n\le X\) is at least \(e^{-1}\), proving (7).

## Why the reference zero line is available

Equation (8) is now a meromorphic identity on \(\Re z>0\),
with all terms other than the displayed pole pair and the zeta
logarithmic derivative holomorphic there. For any proposed zero
\(s_0\) with \(\Re s_0>1/2\), repeat (8) with a sufficiently
short nonnegative bump. At \(z_0=s_0-1/2\) one has
\(|H(z_0)-H(0)|\le H(0)\sup_{|t|\le L}|e^{-z_0t}-1|<H(0)\)
for such a bump. Its factor cannot hide the pole at \(z_0\).
The series \(D\) is independent of the bump. This rules out
every such zero. The ordinary zeta functional equation gives
the other half of RH. This step precedes any use of the reference
as a positive discrete spectrum.

Apply [the independent-phase bound](torus.md) with (7). It gives
(5), absolute convergence of the difference including higher
powers, and (6) in the pure point case. At \(b=0\) the last
sum in (5) already forces every coefficient. Conversely if RH
and the first inequality in (5) hold, each local series is
absolutely convergent, and the bound on each Fourier coefficient
by the negative minimum gives summability of the first two
harmonics over primes. Boundedness handles all others. Thus the
continuous change of spectral density is nonnegative, proving
sufficiency even without first assuming (7).

## Where it applies

* One sector at conductor one suffices if the same multiplier
  \(C_{p^r}\) is used on \(\chi(p^r)\) in every sector. The
  response at primes dividing a particular conductor is tested
  in zeta like every other prime. Each remaining sector with
  the correct coefficients must still eliminate any private
  scalar, for example by [recurrence](../19-unmarked/packets.md#the-scalar-is-observable-from-recurrences)
  under the corresponding zero-line assumption.
* The argument also covers bounded responses satisfying
  \(|1-C|^2\le A(1-\Re C)\) with one finite \(A>0\).
  The disk supplies \(A=2\). Arbitrary signed changes are
  outside this proof. A change at finitely many coefficients
  outside the disk is harmless. Omit those terms in the
  nonnegative series in (8) and retain their entire Laplace
  terms separately.
* The full pole coefficient is essential in (8). Replacing it by
  \(\kappa<1\) leaves a potential pole of \(D\) at \(1/2\).
  Nor can a single odd-character experiment replace this test.
  Its phase rotates the prime deficits and the nonnegative
  Dirichlet series argument then fails.
