# Why bounded motion requires both terms, with coefficient one

Take the conductor-one **uncorrected** limiting form \(E_0\)
in [equation (5)](operator.md#the-rest-of-the-metric) with all
primes, all \(\tau_{p,r}=1\), no \(d_p\) errors and without
\(L_1^*L_0+L_0^*L_1\). This is the even real kernel minus the
ordinary prime-power sum. It is defined on smooth compact log
profiles. We derive the boundary coefficient from its response
at long times. We need only the Euler series in \(\Re s>1\)
and the elementary residue of \(\zeta\) at 1 for the necessity.

**Theorem.** Suppose a continuous Hermitian finite-rank form
\(B\) makes \(E_0+B\) stationary under simultaneous log
translation and every mixed correlation bounded in time.
Then \(B\) has rank at least two. The unique possible rank-two
correction is
\[
        B(f,g)=\overline{H_f(0)}H_g(1)
                         +\overline{H_f(1)}H_g(0).             \tag{7}
\]
Stationarity and positivity imply the boundedness premise by
Cauchy–Schwarz. Conversely, under RH for zeta this correction
works by Bed 09. The proof of necessity uses no spectral list,
zero-line assumption or prime number theorem.

## Detect a growing mode by a one-sided integral

Let \(u,v\) be the log profiles of \(f,g\) and
\(R(s)=\int\bar u(y)v(y-s)\,dy\). It has compact support.
The real-place contribution to \(E_0(f,U_tg)\) decays as
\(O_{f,g}(e^{-|t|/2})\) for large \(|t|\). In the integral of
Bed 09 (1) only one shifted peak of fixed width remains near
\(|t|\), where the even kernel has that bound. At large positive
time the sole remaining prime term is
\[
            -\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
                              R(t-\log n).
\]
Here \(\Lambda(n)\) is the von Mangoldt function. The whole
correlation is \(O_{f,g}((1+|t|)e^{|t|/2})\) by even the
trivial sum over integers within the support interval. For real
\(s>1/2\) take the integral on \(t\ge0\) against \(e^{-st}\).
Extending the shifted peaks to the whole line adds only finitely
many bounded-interval terms. By absolute convergence the result is
\[
 \int_0^\infty e^{-st} E_0(f,U_tg)\,dt
   = \frac{\zeta'}{\zeta}(s+1/2)\int_{\mathbb R}e^{-sx}R(x)\,dx
       + O_{f,g}(1)                                            \tag{8}
\]
as \(s\downarrow1/2\). The error also includes the backward
primes, of which only finitely many contribute on the half-line.
The sign follows from the **negative** prime term. The ordinary
integral at \(s=1/2\) is
\[
 \int\bar u(y)e^{-y/2}dy\int v(z)e^{z/2}dz
              =\overline{H_f(0)}H_g(1).
\]
The real limit \((s-1/2)\zeta'(s+1/2)/\zeta(s+1/2)\to-1\)
follows for example by subtracting \(\int_1^\infty x^{-z}\,dx\)
from the series for \(\zeta(z)\). The difference and its derivative
are bounded near 1 by summation of the cell errors.
A bounded correlation has zero residue at \(s=1/2\). Hence
\[
 \begin{split}
 \lim_{s\downarrow1/2}(s-1/2)\int_0^\infty
          e^{-st}B(f,U_tg)\,dt&=\overline{H_f(0)}H_g(1),\\
 \lim_{s\downarrow1/2}(s-1/2)\int_0^\infty
          e^{-st}B(f,U_{-t}g)\,dt&=\overline{H_f(1)}H_g(0).
                                                               \tag{9}
 \end{split}
\]
The second equality also follows by Hermitian symmetry and
stationarity. The original form \(E_0\) is already stationary,
so the correction is stationary separately.

## Rank and uniqueness

The quotient of the tests by the radical of \(B\) has dimension
\({\rm rank}\,B\) and carries the induced nondegenerate Hermitian
form, possibly indefinite. Translations preserve the radical and
give an invertible continuous matrix group \(T_t=e^{tA}\) on this
quotient. Indeed choose a basis represented by tests and use the
invertible form matrix to read coordinates of every translated
basis vector from its pairings. These pairings are smooth by
continuity on the test space. Differentiating the group law
gives the exponential. The growth estimate preceding (8) and the
bounded total correlations give the same growth estimate for
every entry of \(T_t\), in both directions.

The two Laplace transforms in (9) are therefore pairings against
\((sI-A)^{-1}\) and \((sI+A)^{-1}\), respectively. Both
residues are nonzero as forms, since \(H(0),H(1)\) are nonzero.
Thus \(A\) has both eigenvalues \(1/2,-1/2\). In dimension two
they are simple and the two corresponding spectral projections
sum to the identity. Adding (9) then evaluates \(B\) itself
and gives (7). The two moment functionals are independent,
as can be seen by translating any positive bump. Their pairing
in (7) has rank two and one sign of each kind.

This also gives a quantitative veto on a wrong coefficient
\(\kappa\). The residue of the forward correlation of
\(E_0+\kappa B\) is
\((\kappa-1)\overline{H_f(0)}H_g(1)\).
For \(f=g=x^{-1}{\bf1}_{[1,2)}\) its magnitude is
\(|\kappa-1|\log(2)/2\). Equation (8) applies directly to this
BV profile because the peak is compact and Lipschitz.
Even a tiny fixed scalar error in that coefficient prevents
bounded motion. A scalar times the ordinary inner product adds
only a compactly supported correlation and cannot repair it.

The theorem concerns a stationary finite-rank correction of
the **limiting** bare metric. It does not assert uniqueness of
its finite realization. The group projection and inverse
height in (2) realize precisely this minimal correction, while
the nonprincipal sectors annihilate it in the limit by their
unit characters.
