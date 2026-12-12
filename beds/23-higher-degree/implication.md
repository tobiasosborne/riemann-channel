# If the equal-mass construction holds, what follows at higher degree?

**Research status.** This is a proposed conditional consequence of
[Bed 20 (10)](../20-prime-rigidity/equal-masses.md), with that
construction the primary point to audit. It has unusually strong
implications. The derivation below is intended for independent
specialist checking. Neither an outside referee nor a formal
proof assistant has verified the argument. There is no assertion
of priority. The argument does not concern the existence of an
extra automorphic representation on the theta lifts.

## Statement with its quantifiers

Assume RH for zeta and GRH for the three nonprincipal Dirichlet
characters modulo 5 in the prime-averaging step of Bed 20.
Assume its analytic quadrature, replacement and fixed point
argument, reviewed separately [here](audit.md). Take any
\(b>-A(0)=0.62115285\ldots\), where
\(A(x)=\log(5/\pi)+\Re\psi(3/4+ix/2)\). Fix any finite
prime cutoff \(P\) and \(0<\varepsilon\le .01\).
For every sufficiently large **integer** \(K\), the construction
then gives an ordinary Dirichlet series \(F\) with the following
properties.

* \(F\) satisfies the five Selberg-class axioms, with degree \(K\)
  and conductor \((5e^b)^K\).
* \(F\) is entire. The completed function has only simple zeros,
  all on the middle line. The example obtained by the symmetric
  iteration has real coefficients and sign \(-1\).
* Its coefficients satisfy \(|a_n|\le1,\ a_1=1\),
  \(a_p=0\) through \(P\), and
  \(\sum_p |a_p|^2/p<\infty\).
* The abscissa of absolute convergence is exactly
  \(1/2+1/(2K)\). This last assertion has a separate
  [upper and lower bound argument](abscissa.md).

The threshold may depend on **all three** fixed parameters.
The assertion is not for any prescribed small degree. For
\(b=\log(5/2)\) the conductor would be \((25/2)^K\), manifestly
nonintegral. For \(b=\log 2\) it would be the integer \(10^K\)
but would still have the convergent prime square sum.

## The exact input needed from the counterexample

Put \(Q=5e^b,\ \chi(2)=i\) modulo 5. The spectral identity in
Bed 20 gives nonnegative \(c_p\) with
\[
 c_p=0\ (p\le P),\qquad c_p\le C e^{-cK}p^{-1/2+\varepsilon}.
\]
Take \(c_5=0\). There is a locally finite two-sided sequence
of distinct ordinates \(t_j\), including \(t_0=0\), of counting
function \(O_K(T\log(2+T))\) for \(T\ge1\). For all compact smooth
waves the form (1) of [Bed 21](../21-integer-masses/converse.md)
with \(b_{p,r}=c_p\chi(p)^r\) has spectral measure
\(K^{-1}\sum_j\delta_{t_j}\). **Only this identity, count and
bound** are needed below for the five axioms. The supplementary
statements on symmetry and convergence use the specific iteration.

In \(\Re s>1\) set
\[
  u_p=Kc_p,\qquad
  F(s)=\exp\left(\sum_{p,r\ge1}
             \frac{u_p\chi(p)^r}{r p^{rs}}\right),\qquad
  \Phi(s)=(Q/\pi)^{Ks/2}\Gamma((s+1)/2)^K F(s).                \tag{1}
\]
The exponential defines a branch without reference to zeros.
For sufficiently large \(K\), \(0\le u_p\le1\) simultaneously
for all \(p\). This comparison uses the independence of the
constants \(c,C\) from \(K,p\).

## Checking the axioms

Use [Kaczorowski and Perelli, Annals of Mathematics 173,
pp. 1397–1398](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p04-p.pdf#page=1)
for the definition, degree and conductor. We check membership of
the **Dirichlet series \(F\)**. The entire completion \(\Phi\)
is used in its functional equation.

**I, IV and V.** The log series converges absolutely for
\(\Re s>1\). Its coefficients vanish off prime powers and
are bounded by \(1/r\) at \(p^r\). Exponentiation gives
multiplicative coefficients with
\[
 a_{p^r}=\chi(p)^r\frac{u_p(u_p+1)\cdots(u_p+r-1)}{r!},
 \qquad |a_{p^r}|\le u_p\le1\quad(r\ge1).                      \tag{2}
\]
Indeed each factor following the first is at most one after
division by its corresponding factorial term. Thus \(|a_n|\le1\)
on all integers. Both the Dirichlet and logarithmic series
converge absolutely in the required region, with the Ramanujan
bound and an Euler-product exponent zero. This argument uses
the logarithmic Euler axiom. Fractional exponents of local factors
are allowed in that definition. A demand for inverse polynomial
local factors would be stronger.

**II and III.** For \(s=1/2+x+iy,\ x>1/2\), the Poisson test in
[Bed 20 (18)](../20-prime-rigidity/residues.md) or
[Bed 21 (6)](../21-integer-masses/converse.md#2-a-logarithmic-derivative-including-its-constant)
gives after multiplication by \(K\)
\[
 \Re\frac{\Phi'}{\Phi}(s)=
                \sum_j\frac{x}{x^2+(y-t_j)^2}.               \tag{3}
\]
In particular the real-place term is now multiplied by \(K\)
too. There is no appeal to the degree-one classification for
this new gamma factor.

Write \(z=s-1/2\). The entire product
\[
     Z(z)=z\prod_{j\ne0}(1-z/(it_j))\exp(z/(it_j))
\]
converges locally uniformly by the counting estimate. For
\(R=2+|z|\) the logarithm of its maximum modulus is
\(O_K(R\log^2 R)\), by splitting at \(2R\) as in Bed 21 (7).
Its logarithmic derivative has the real part (3).
The difference of the holomorphic derivatives of the logarithms
is a purely imaginary constant on the right half-plane. Therefore
\[
                   \Phi(s)=D e^{i\beta z} Z(z)
                    \quad(D\ne0,\ \beta\in\mathbb R).          \tag{4}
\]
This gives a single-valued entire continuation of finite order,
with all the stated zeros. No analytic continuation of **any
single fractional Euler factor** has been used. Division by
the gamma and exponential factors gives an entire finite-order
\(F\), since the reciprocal gamma function is entire of order one.
Termwise \(\overline{Z(-\bar z)}=-Z(z)\). Consequently
\(\Phi(s)=\omega\overline{\Phi(1-\bar s)}\) with
\(\omega=-D/\overline D\) of modulus one. Its parameters in the
cited definition are \(Q_{\rm S}=(Q/\pi)^{K/2}\),
\(K\) pairs \(\lambda_j=\mu_j=1/2\), and internal shift zero.
The degree and conductor are
\[
 d_F=2\sum\lambda_j=K,\qquad
 q_F=(2\pi)^K Q_{\rm S}^2\prod_j\lambda_j^{2\lambda_j}=Q^K .   \tag{5}
\]
There is no factor of \(K\) in the energy coordinate change
and no \(K\)-th root is taken in the conductor formula.

**Real symmetry of this iteration.** Start the contraction in Bed
20 at its even real \(w_0\). If \(w\) is even then its integral
\(F_w\) is odd. Substitution \(z\mapsto-z,\ k\mapsto-k\)
on the shifted contours of its (11) gives
\(Q_w(-u)=Q_w(u)\). Together with conjugate symmetry this makes
\(Q_w(u)\) real for real \(u\). Its splitting into four nonnegative
parts uses only \(\nu=\pm1\), hence \(c_p=0\) for
\(p\equiv2,3\pmod5\). The residual in (15) there is even on
the real line because the remaining oscillatory coefficients
are real. The next density is even as well, and the property
passes to the limit. Thus \(t_{-j}=-t_j\), all the \(a_n\)
are real, and the simple central zero in (4) forces sign \(-1\)
by differentiating the functional equation at the center.

## Why this merits scrutiny

The expectation \(q_F\in\mathbb N\) for the Selberg class is
stated in [Kaczorowski, Perelli and Radziejewski, introduction](https://www.impan.pl/shop/en/publication/transaction/download/product/114902#page=1).
The first choice of \(b\) above would contradict it. Also
\[
           \sum_p\frac{|a_p|^2}{p}
               \le C^2 K^2 e^{-2cK}\sum_p p^{-2+2\varepsilon}
               <\infty .                                      \tag{6}
\]
This conflicts with the **positive** prime mean-square coefficient
in [Wong, Conjecture 1.1 and (1.2)](https://www-math.nsysu.edu.tw/~pjwong/stuff/SOC.pdf#page=2)
for a nonconstant member. If formulated only for primitive
members, the full orthonormality conjecture still conflicts
with (6). Use existence of finite primitive factorizations
[Conrey and Ghosh, Corollary 3.3](https://arxiv.org/pdf/math/9204217#page=10).
At primes the product coefficients add, so primitive normalization
and pairwise orthogonality give the sum of the **squares** of
the multiplicities as coefficient of \(\log\log X\), strictly
positive. No primitivity assertion about \(F\) is needed. A
regularity statement allowing coefficient zero alone would
not be contradicted by (6).

No implication about genuine automorphic \(L\)-functions follows
from meeting these five axioms. The construction provides no
functional equations of twists as extra axioms. In particular
one must not impose the expected analytic behavior of the
Dirichlet twist by \(\bar\chi\) covertly in checking (1).
The original lift experiment, the degree-one converse and this
high-degree conditional construction are logically separate.
