# Forward arrows on actual translates

Use the order \(Q\mid Q',\ k'>k,\ P'>P\) of
[records](records.md), and exactly the [markings](packets.md)
there and here. All arrows are prescribed before choosing any
packet family. In particular a path has to act on arbitrary
vectors handed on by the preceding leg.

## The map

For every marked target label \((a',m',\epsilon)\), take one
possible source parent
\[
 \begin{split}
 a&=\prod_{p\in S}p^{v_p(a')\bmod\ell_p},\qquad d_*=aB,\qquad
 c=(-m')\bmod d_* \quad (0<c<d_*),\\
 y'&=m'/\sqrt{P'},\qquad
 m=d_*\left\lceil y'\sqrt P/d_*\right\rceil-c .
 \end{split}                                                     \tag{8}
\]
Use the same sign. The row is zero if \(m/\sqrt P\notin W\).
The remaining rows of \(N_{R'R}\) have a single 1 at the parent.
Equivalently each source translate is sent to the sum of all its
children. Use
\[
        T_{R'R}=\sigma_{R'R} N_{R'R},\qquad
        \sigma_{R'R}=(P/P')^{1/4}\sqrt{\frac{M\mu}{M'\mu'}} .
 \tag{9}
\]
This is the forward [Bed 15 correspondence](../15-record-transport/geometry.md#incidence)
with the ratio of the two label amplitudes in (4). Since
\(a\mid a'\) and \(B\mid B'\), \(d_*\mid a' B'\); new exponent
axes reduce modulo 1. Every new unit is a unit at the old primes,
and \(m\equiv m'\pmod{d_*}\), in particular modulo 5.
The parent magnitude is positive and displaced by at most
\(d_*/\sqrt P\le\delta\). There is no inverse rule asserted for
dropping primes. An old unit need not be a new unit.

On the lifted translate span the arrow \(t\to t'\) of the incidence is
\[
 X'(t')\,\eta\, X(-t)E_t,\qquad
 E_t=P^{-1}\sum_{s\in\mathbb F_P} e^{-2\pi ist/P} Z(s),
 \qquad \eta(e_0)=e'_0 .                                         \tag{10}
\]
Here \(\eta\) is the linear map of the pointed seed lines.
On this span \(X(-t)E_t\) lands on that line by (G2)–(G4).
All group operations are actual translations through the lifts by
(G1). No assumption is made that the same expression lands there
on a larger multiplicity space. In rational parameter lattices
one repeats the old divisor chains, retaining at each source
denominator the full finite information \(m\bmod aB\) of
\((B/a)m\bmod B^2\). The source step in the parameter is
\((aB)/a=B\). Compare the numerator blocks in the self-dual
real units of the two levels and take the same offset inside
the selected source block. The pointer, coordinates and choice
of how to repeat chains are part of the rule. No character
value or packet coordinate solve enters (8)–(10).

Keep the same marking on entry to and exit from any one vertex.
Changing the successful place, seed, rows or twist at the same
\(B,P\) gives the isometry of pointed arrays \(e_t\mapsto\tilde e_t\)
in the normalized pairing. It intertwines the full derivatives
by (G5), hence their absolute values. It conjugates (8)–(10)
and the index actions, so at intermediate vertices it cancels
exactly. Changing the level prime, field or data can change the
arrays. Their limiting comparison uses the estimates below.
There is no preferred map on unmarked forms.

## What happens to density

The numerator class \(m\bmod aB\) lifts uniformly among units
modulo \(a'B'\). The fraction of representatives retained in
a long progression of step \(aB\) at the target is
\(\prod_{p\in S'\setminus S}(1-1/p)=\mu'/\mu\) by CRT.
More precisely a real block of (8) gives a progression of
length \(\sqrt{P'/P}\) in units of this step, up to clipping.
Inclusion-exclusion over the new primes bounds its number of unit
points above by \(\sqrt{P'/P}\,\mu'/\mu+2^{|S'\setminus S|}\).
Indeed each divisor condition gives a single residue along the
progression, with rounding error at most one. Since columns have
disjoint supports, counting exponent preimages too gives
\[
 \|T_{R'R}\|_{0\to0}^2\le
 \left(1+2^{|S'\setminus S|}\frac{\mu}{\mu'}\sqrt{P/P'}\right)
 \prod_{p\in S}\frac{\ell_p\lceil\ell'_p/\ell_p\rceil}{\ell'_p}.
 \tag{11}
\]
The factors for the new axes cancel exactly. On
\(P'\ge P^{16},\,k'\ge k^2\) the first excess is at most
\((B')^2\sqrt{P/P'}\le (P')^{-.46}\), by (2). The product
is bounded by \(\exp(2|S|/k)\), since \(\ell_p/\ell'_p\le2/k\).
As \(|S|\le 2\log_2 k\), products of **ordinary** norm bounds
are uniformly bounded on these chains and tend to one as upper
bounds on tails. This calculation alone says nothing about
products in \(1+|D|\).

On pure transport paths the scalars telescope to \(\sigma_{R_n R_0}\).
This matters also for the wrong choice. Omitting \(\mu,\mu'\)
in (9) multiplies the output of **every** route by
\(\sqrt{\mu_n/\mu_0}\), independent of its length. For the
genuine first 13 extension the factor is
\(\sqrt{(12/13)(1-1/d_A)}\). For the genuine diamond it is
\(\sqrt{(192/221)\prod_{p=d_A,d_C,d_H}(1-1/p)}\).
Even if all routes agree on a unit packet in the limit, the
ordinary error against the true target then tends to the positive
amplitude loss for these fixed parameters.

## Products, including genuine index actions

Allow transport legs and also steps \(S_n\) at one record.
Label all vertices \(0,\ldots,l\), duplicating a record for
an action. Write \(n_j=1\) on transfer legs, \(n_j=n\) on
an action step, \(N_*=\prod_{j<l}n_j\). Identity steps can be
removed. Require a fixed \(N_*\), \(f,U_{N_*}f\) fitting, and
that every index used is supported where it is performed.
Intermediate intended dilates then fit by monotonicity of scale.
Starting at a final label work **backwards**. On a transfer use
(8). On an action require \(n_j\mid a_{j+1}\) and put
\[
 a_j=a_{j+1}/n_j,\quad l'=\lceil m_{j+1}/B_j\rceil,\quad
 m_j=m_{j+1}-B_j(l'-\lceil l'/n_j\rceil).
 \tag{12}
\]
Test \(W\) at every vertex, killing any failed row. These are
exactly the parent functions of the product, since a surviving
child has only one parent on each leg. Thus with one 1 in every
live row of \(N_\pi\) the **actual** product is
\[
           T_\pi=\frac{\sigma_{R_l R_0}}{\sqrt{N_*}}N_\pi .
 \tag{13}
\]
In particular even a step taken after a change of support acts
on the entire incoming array.

Write \(I_\pi\) for the subset of final divisors that pass all
the divisibility tests, before real window tests. Its missing
fraction \(r_\pi\) is zero on pure transports. For actions one
always has
\[
 r_\pi\le \sum_{j\ {\rm action}}\ \sum_{p\mid n_j}
   \frac{v_p(n_j)}{\ell_{p,j}}
   \prod_{\substack{i>j\\ i\ {\rm transfer}}}
               (1+\ell_{p,i}/\ell_{p,i+1}).
 \tag{14}
\]
In fact choose a final exponent uniformly on one axis. Follow
it back, discarding failing labels without renormalizing.
Subtracting an action exponent cannot increase the maximum
atom. A transfer multiplies that maximum by at most
\(\lceil\ell_{p,i+1}/\ell_{p,i}\rceil\) by counting preimages.
Multiplying the relative bounds gives (14) by a union bound.
One may replace each factor by the corresponding exact ceiling
ratio from (11), equal to 1 on divisible sides. For a single
action and transfer the product is at most 2. On the faster
chains above it is bounded independently of length, hence
\(r_\pi=O(\Omega(N_*)/k_0)\).

In particular for \(T S_n J\) the retained test is \(n\mid a\)
after (8), and for \(S'_n T J\) it is \(n\mid a'\). The first
implies the second. For \(n=p\in S\) the exact discrepancy
fraction is \(\lfloor(\ell'_p-1)/\ell_p\rfloor/\ell'_p\).
On longer paths one must use the repeated remainders. Failure
of \(n\) to be supported at the source gives \(S_n=0\) there.
Commutation across the step **introducing** such an \(n\)
would contradict the target action on nonzero fitting packets.
