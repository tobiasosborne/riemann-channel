# From integer packet masses to a unique Euler response

## The claim

Use log position, \(U_t v(y)=v(y-t)\),
\(\widehat v(\gamma)=\int v(y)e^{i\gamma y}dy\), antilinear first
slot, and \(R(t)=\langle u,U_t v\rangle_2\). The functions \(u,v\)
are smooth of compact support. Fix the odd real-place response
and its speed as in [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element).
Allow an arbitrary real scalar shift, written as \(\log(Q/5)\)
with **any real \(Q>0\)**. Here \(Q\) is a candidate conductor,
unrelated to the base of a lift record. Allow complex numbers
\(b_{p,r}\) at prime powers. Put
\[
\begin{split}
 E(u,U_t v)={}&[\log(Q/\pi)+\psi(3/4)]R(t)\\
 &+\int_0^\infty \frac{e^{-3x/2}}{1-e^{-2x}}
            [2R(t)-R(t+x)-R(t-x)]\,dx\\
 &-\sum_{p,\ r\ge1}\frac{\log p}{p^{r/2}}
   [b_{p,r} R(t-r\log p)+\overline{b_{p,r}}R(t+r\log p)] .
                                                               \tag{1}
\end{split}
\]
Here \(\psi=\Gamma'/\Gamma\). The sum is locally finite in \(t\).
Fix the sector \(\chi(2)=i\) modulo 5. Assume

* \(|b_{p,r}|\le C p^{r\theta}\) with a single \(0\le\theta<1/2\).
* \(b_{p,1}=c_p\chi(p)\) with real \(c_p\ge0\), including
  \(b_{5,1}=0\). There is **no** common-multiplier requirement
  on the higher powers, even at 5.
* \(E\) is positive semidefinite and translations on its completion
  after quotient have a generator with compact resolvent.
* At each energy the squared mass of a packet divided by
  \(|\widehat u(\gamma)|^2\), for one test with nonzero denominator,
  is an integer. The ratio is independent of the test as proved
  below. It need not equal the rank of the eigenspace.

**Theorem.** These conditions force
\[
             Q=5,\qquad b_{p,r}=\chi(p)^r
                     \quad\text{for all }p,r.                 \tag{2}
\]
The energies are exactly the ordinates of the nontrivial zeros in
this sector, all on the middle line, with the integer masses equal
to their orders. This implication does not assume GRH. Existence
of such a metric is a substantive hypothesis. Conversely, under
GRH for this character, the form in (2) has all these properties
by Bed 09. The theorem is a uniqueness result conditional on
physical and arithmetic hypotheses, not a proof of existence from
the unmarked symmetries.

The proof below supplies the converse argument. In particular it
derives a Dirichlet series, its continuation and its symmetry from
(1) and the packet masses. No functional equation is assumed for
the candidate. We use the ordinary theta functional equation for
the **known** character only in the final comparison.

## 1. Scalar spectrum and a local mass bound

Translations are strongly continuous on tests by (1), hence
on the completion by isometry and density. For each eigenvalue
\(\gamma\) let \(P_\gamma\) be its projection. Convolution on
tests satisfies
\[
 P_\gamma[u*v]=\widehat u(\gamma)P_\gamma[v]
              =\widehat v(\gamma)P_\gamma[u] .
\]
Indeed \(u*v=\int u(t)U_t v\,dt\), also in the completion by
continuity on every fixed compact test space, directly from (1).
Choose a test with nonzero transform at \(\gamma\). The image of
the test space under \(P_\gamma\) is a line, so the whole
eigenspace has dimension one. There is a fixed vector \(d_\gamma\)
with \(P_\gamma[u]=\widehat u(\gamma)d_\gamma\). Consequently
\[
 E(u,U_t v)=\sum_\gamma m_\gamma
        \overline{\widehat u(\gamma)}\widehat v(\gamma)e^{it\gamma},
              \qquad m_\gamma=\|d_\gamma\|^2>0.                \tag{3}
\]
Compact resolvent gives completeness. In particular the integrality
condition refers to the normalization of the spectral measure.
Simple spectrum by itself imposes no such condition.

For any real \(T\),
\[
             \sum_{|\gamma-T|\le1}m_\gamma=O(\log(2+|T|)).
                                                               \tag{4}
\]
Choose a nonnegative smooth bump supported in a sufficiently short
interval about zero, so its transform is bounded away from zero
on \([-1,1]\) and its support has length less than \(\log 2\).
Multiply it by \(e^{-iTy}\). Its prime terms vanish at lag zero.
In the real integral bound each first difference near zero by
\(O(\min(1,(1+|T|)x))\), and use exponential decay at infinity.
Apply (3). No asymptotic information about a candidate zero set
enters this estimate.

## 2. A logarithmic derivative, including its constant

On the open half-plane \(\Re s>1+\theta\) form
\[
 L_b(s)=\exp\left(\sum_{p,r\ge1}
                 \frac{b_{p,r}}{r p^{rs}}\right)
        =\sum_{n\ge1}a_n n^{-s},\qquad
 \Lambda_b(s)=(Q/\pi)^{(s+1)/2}\Gamma((s+1)/2)L_b(s).
                                                               \tag{5}
\]
Absolute convergence, also for the series of absolute majorants
after exponentiation, follows by comparison with the Euler product
of \(\zeta(\Re s-\theta)^C\). In particular \(a_1=1\),
\(a_p=b_{p,1}\), and \(a_n\) are multiplicative on coprime
integers. On this half-plane \(L_b\) is nonzero.

We claim for \(s=1/2+x+iy,\ x>1/2+\theta\), that
\[
       2\Re\frac{\Lambda_b'}{\Lambda_b}(s)
          =\sum_\gamma m_\gamma\frac{2x}{x^2+(y-\gamma)^2}.
                                                               \tag{6}
\]
To see this first replace \(R\) on the right of (1) by the unit
point mass at 0 in the sense of distributions in \(t\).
Use \(u=v\) a shrinking nonnegative smooth mollifier of integral
one. Its autocorrelation is an approximate identity, and
\(|\widehat u|\le1\). Against any smooth compact test \(h\) the
left side tends by (3)–(4) to
\(\sum_\gamma m_\gamma\int h(t)e^{it\gamma}\,dt\).
On the right use local finiteness of the primes and the uniform
\(O_h(x)\) bound on the translated test differences at small \(x\).
Thus the right hand side acts by replacing \(R(t)\) with \(h(0)\),
\(R(t-a)\) with \(h(a)\) and \(R(t+a)\) with \(h(-a)\).

Now test with \(h(t)=e^{-x|t|-iyt}\). Here are details at the cusp
and at infinity. Cut off smoothly at distance \(N\), with cutoff
one on \([-N,N]\), zero outside \([-N-1,N+1]\), uniform first
two derivative bounds, and convolve with an even positive
unit mollifier of width \(1/N\). The resulting functions have
uniform Lipschitz bound and are \(O_x(e^{-x|t|})\). Their second
distributional derivatives have uniformly bounded total variation
before smoothing, since the jump of \(h'\) at zero is finite.
After smoothing this gives Fourier decay \(O_{x,y}((1+|\gamma|)^{-2})\)
uniformly. Pass to the limit by (4), the Lipschitz bound at zero
and absolute convergence of the prime tail. The transform is
\(2x/(x^2+(y-\gamma)^2)\). The real integral uses
\[
 \psi(3/4+z/2)-\psi(3/4)
    =2\int_0^\infty\frac{e^{-3t/2}}{1-e^{-2t}}(1-e^{-zt})\,dt ,
 \qquad z=x+iy ,
\]
by expanding the geometric denominator and the digamma difference.
The prime contribution is \(2\Re(L_b'/L_b)(s)\) with the forward
coefficient \(b_{p,r}\). This proves (6), including the scalar.

## 3. Integer residues produce a single-valued entire completion

Put \(z=s-1/2\) and take \(m_0=0\) in the absence of energy zero.
By integrality the following is an entire product:
\[
 F(z)=z^{m_0}\prod_{\gamma\ne0}
       \left[(1-z/(i\gamma))\exp(z/(i\gamma))\right]^{m_\gamma}.
                                                               \tag{7}
\]
Equation (4) gives locally uniform convergence and
\(\log^+|F(z)|=O((2+|z|)\log^2(2+|z|))\). Indeed for
\(R=2+|z|\), beyond \(2R\) sum \(O(R^2 m_\gamma/\gamma^2)\).
Inside use \(O(R m_\gamma/|\gamma|)\) for each nonzero energy
and the finite central term. Its log derivative has real part
equal to half the right side of (6), since the genus-one
compensators are purely imaginary. The holomorphic difference
of log derivatives on the right half-plane is therefore a
pure imaginary constant. Integration gives
\[
                \Lambda_b(s)=D e^{i\beta z}F(z)
             \quad(D\ne0,\ \beta\in\mathbb R).                \tag{8}
\]
This continues the completion to the plane. Since
\(\overline{F(-\bar z)}=(-1)^{m_0} F(z)\), the exponential in
(8) respects reflection and
\[
 \Lambda_b(s)=\omega\,\overline{\Lambda_b(1-\bar s)},
 \qquad |\omega|=1 .                                          \tag{9}
\]
Every zero of the completion is accounted for. The integer
condition is used essentially in (7). A real residue in (6)
alone can instead give monodromy about \(i\gamma\).

## 4. The conductor has to be a period

In any fixed vertical strip the completion decays faster than
every inverse power of \(|\Im s|\). On a line \(\sigma>1+\theta\)
this follows from (5) and Stirling's bound. Use (9) on its
reflection. Between those lines apply the maximum principle to
\(s^j\Lambda_b(s)\exp(\epsilon(s-1/2)^2)\) for each integer
\(j\ge0\). The horizontal ends vanish by (7)–(8), and letting
\(\epsilon\downarrow0\) gives the bound throughout. Enlarge the
two lines as needed.

For \(y>0\) let
\(T_a(y)=\sum_{n\ge1}n a_n e^{-\pi n^2 y/Q}\).
In the initial half-plane the Mellin transform at \(w\) equals
\(\Lambda_b(2w-1)\) by (5). Mellin inversion, shifting the
vertical line using entireness and the preceding bounds, and (9)
give
\[
                T_a(y)=\omega y^{-3/2}T_{\bar a}(1/y).         \tag{10}
\]
Indeed the reflected variable is \(3/2-w\), and conjugating
the coefficients gives the second theta sum. There are no
residue terms.

Define the odd tempered distribution
\[
 S_a=\sum_{n\ne0}\operatorname{sgn}(n)a_{|n|}
               \delta_{n/\sqrt Q}.
\]
The Dirichlet series bound gives at most polynomial growth of the
coefficients. In the convention \(\mathscr F f(t)=
\int f(x)e^{-2\pi ixt}\,dx\), (10) is equivalent to
\[
                  \mathscr F S_a=-i\omega S_{\bar a}.           \tag{11}
\]
For \(f_y(x)=xe^{-\pi yx^2}\), one has
\(\mathscr F f_y=-i y^{-3/2}f_{1/y}\) and
\(S_a(f_y)=2 T_a(y)/\sqrt Q\), proving equality on these tests.
Differentiating in \(y\) at one gives every odd monomial times
the Gaussian. Even monomials vanish by parity. If the difference
is \(D_0\), the entire function
\(D_0(e^{-\pi x^2}e^{zx})\) has all Taylor coefficients zero
by these identities. Restrict to imaginary \(z\) and use Fourier
uniqueness for the Gaussian-weighted distribution, whose transform
is the indicated smooth function. Thus \(D_0\) vanishes on all
compact tests. This proves (11) without a converse theorem for
Dirichlet series as an extra assumption.

The Fourier support in (11) consists of masses on
\(\mathbb Z/\sqrt Q\), so translation of \(S_a\) by \(\sqrt Q\)
fixes it. Indeed the corresponding exponential equals one on
each mass, with no derivatives of point masses. The nonzero
atom at \(1/\sqrt Q\) is taken to one at \((1+Q)/\sqrt Q\).
Consequently **\(Q\) is a positive integer**. The odd extension
of the sequence \(a_n\), with value 0 at the origin, is periodic
modulo \(Q\).

## 5. Local factors and the last possible ambiguity

On the units modulo \(Q\) the sequence is a multiplicative
character. For any two unit classes take a positive representative
of the first, then use CRT to choose a positive representative
of the second avoiding its prime divisors. Coprime multiplicativity
and periodicity give the homomorphism, with \(a_1=1\).
In particular its values have modulus one. Since \(a_5=0\)
we have \(5\mid Q\), and for \(p\nmid Q\) the prescribed ray
\(a_p=c_p\chi(p)\) forces \(a_p=\chi(p)\). Prime factorization
and the group law now give \(a_n=\chi(n)\) on **all** units.

For each of the finitely many \(p\mid Q\), the series
\[
 H_p(X)=\sum_{r\ge0}a_{p^r}X^r,\qquad
 R_p(X)=(1-\chi(p)X)H_p(X)
\]
are rational since powers of \(p\) modulo \(Q\) are eventually
periodic. In \(|X|<p^{-\theta}\) we have
\(H_p(X)=\exp(\sum_{r\ge1}b_{p,r}X^r/r)\), by equality near zero
and continuation. Thus \(R_p(0)=1\) and \(R_p\) has neither zero
nor pole in that disk. Compare to the ordinary completed
\(\Lambda_\chi(s)=(5/\pi)^{(s+1)/2}\Gamma((s+1)/2)L(s,\chi)\)
of [Bed 07 §4.2](../07-theta-overlap/proof.md#42-the-zero-mode-on-this-plane).
As meromorphic functions,
\[
 \frac{\Lambda_b(s)}{\Lambda_\chi(s)}
       =(Q/5)^{(s+1)/2}\prod_{p\mid Q}R_p(p^{-s}).              \tag{12}
\]
The right side is holomorphic and nonzero for \(\Re s>\theta\).
The left side obeys the conjugate reflection (9) with the quotient
of the two unit root numbers, by the usual Poisson identity for
the known primitive character. Thus (12) is also holomorphic and
nonzero for \(\Re s<1-\theta\). The overlap of the two regions is
where the strict exponent bound matters.

If some reduced \(R_p\) had a nonzero finite zero or pole, its
preimages under \(p^{-s}\) would form an infinite vertical
progression of step \(2\pi/\log p\). Each progression from a
different prime meets this one at most once, since two intersections
would give equal positive powers of distinct primes. Only finitely
many other progressions occur. Hence cancellation at every point
is impossible. A rational function with \(R_p(0)=1\) and no finite
zeros or poles is identically one. This proves \(R_p=1\) for
all \(p\mid Q\). The remaining positive exponential in (12)
can satisfy reflection in modulus only if \(Q=5\). Finally,
taking formal logarithms at zero of every local series forces
\(b_{p,r}=\chi(p)^r\), including all the missing powers at 5.
Equations (7)–(8) identify the zeros and their orders. This
proves (2).

## What was selected

The integer test is invariant under rephasing the launch and can
be made on a single cyclic probe with known transform. Its unit
is fixed by the speed of the real-place term in (1). Rescaling
the entire experiment without fixing that speed changes the unit.
No energy list, candidate value of the conductor or higher-power
phase is supplied by the integer condition. The odd real kernel,
prime-power support, first-prime rays and subcritical growth
are genuine hypotheses. A general invariant tensor observable
need not satisfy them. Even when they hold, the finite module
being integral does not prove that the *limiting normalized packet
masses* are integers.

## A quantitative obstruction for one price per prime

In the narrower model \(b_{p,r}=c_p\chi(p)^r,\ c_p\ge0\),
there is an elementary diagnostic after periodicity. At
\(p\ne5\) the coefficients at prime powers are
\[
 a_{p^r}=\chi(p)^r c_p(c_p+1)\cdots(c_p+r-1)/r! .
\]
For \(c_p>0\) the absolute values are strictly monotone unless
\(c_p=1\), by their successive ratios. The periodic sequence
takes finitely many values. Thus \(c_p=0\) or 1. Only primes
dividing \(Q\) can be deleted. Write \(D\) for the squarefree
product of the deleted primes other than 5. The period table is
\(a_j=\chi(j){\bf1}_{(j,D)=1}\), with \(5D\mid Q\).
Equation (11) would require the first coefficient of its unitary
discrete Fourier transform to have magnitude one. This follows
by Fourier transforming the comb one residue class at a time,
since the spacing of repetitions is \(\sqrt Q\).

For \(Q>5D\) the first coefficient is zero by repetition. For
\(Q=5D\) the CRT factors the sum into a primitive Gauss sum of
magnitude \(\sqrt5\) and a product over the primes of \(D\)
of complete nonzero residue sums at unit frequencies, each
equal to \(-1\). Its normalized magnitude is \(1/\sqrt D\).
Thus every false candidate misses this single Fourier test by
at least \(1-1/\sqrt2=0.2928932188\ldots\). Equality occurs at
\(Q=10,D=2\). This gap applies **after** exact periodicity in
the tied model. It is not a tolerance on noisy spectral residues.
