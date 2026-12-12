# Sign of the first variation

We use the [packet and dilation theorem](theorem.md), including its
notation for the actual form \(Q\), the integral \(K\) and its divisor
subsets. Only §1 uses a zero-line hypothesis.

## 1. Strict positivity of the target on fixed spans

Assume Dirichlet GRH for this primitive character. By
[Bed 07 (12)](../07-theta-overlap/proof.md#43-the-corrected-kernel),
in log coordinates \(u(y)=e^{y/2}f(e^y)\),
\[
 G(f,f)=\sum_{\gamma}m_\gamma|\widehat u(\gamma)|^2,\qquad
 \widehat u(t)=\int u(y)e^{ity}\,dy .
\]
This covers the compact piecewise smooth BV functions of the theorem.
Here is a strictness argument that does not require simple zeros.

For a fixed smooth compact log profile \(\psi\), modulate it by
\(e^{-iTy}\). Its arithmetic squared length is
\(\|\psi\|_2^2\log T+O_\psi(1)\) as \(T\to+\infty\). Indeed in
[Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
the nonzero prime terms have bounded total magnitude on this fixed
support, even for large supports. Near lag zero the kernel is
\(1/(2s)+O(1)\), and the correlation of the unmodulated function is
\(\|\psi\|_2^2+O_\psi(s)\). This leaves
\(\|\psi\|_2^2\int_0^1(1-\cos(Ts))\,ds/s\) up to bounded terms.
The integral is \(\log T+O(1)\) by integration by parts above \(1/T\).

For any \(\delta>0\), dilate a nonzero smooth bump in the log variable
until \(\|\psi'\|_2<\delta\|\psi\|_2\). Apply the estimate to \(\psi\)
and to \(\psi'\), modulating **after** differentiation. The second
zero sum has the extra factor \((\gamma-T)^2\). Hence for every
sufficiently large \(T\) some ordinate satisfies \(|\gamma-T|<\delta\).
Disjoint such intervals show that the number of distinct ordinates up
to \(T\), divided by \(T\), tends to infinity, since \(\delta\) is
arbitrary. The Fourier transform of any nonzero compact log profile
is entire of exponential type, with at most \(O_u(T)\) zeros in a disk
of radius \(T\) by Jensen's formula (center at a nonzero value and
double the radius). It cannot vanish on this set. This proves strict
positivity on independent packets.

Thus on any fixed finite space with \(G_S=G\), the relative and
positivity conclusions of the theorem apply eventually. This use of
GRH is confined to the general sign. It supplies neither the finite
action nor the convergence estimates.

## 2. Two complete cell families without GRH

On \([1,7)\) use the ordinary orthonormal basis
\[
 b_{N,j}=\sqrt{j(j+1)/N}\;y^{-1}\mathbf1_{[j/N,(j+1)/N)},\qquad
 N\le j<7N.
\]
Use \(N=6\) for the benchmark and \(N=8\) for prediction, with no
change of prescription. The following **open intervals** are proved
by [the rational certificate](checks/certificate.py) with
[saved output](checks/certificate.out). The minimum for \(k=28\)
is a conditional evaluation if the exponent occurs. The bounds for
all \(k\) include real sampling.

| Quantity | 36 cells | 48 cells |
|---|---:|---:|
| \(\lambda_{\min}(G)\) | (0.0093574243, 0.0093574244) | (0.0057720513, 0.0057720514) |
| \(\lambda_{\min}(J^*DJ)\) at \(k=28\) | (0.0487823880, 0.0487823882) | (0.0450776738, 0.0450776740) |
| \((k+1)\eta\), all \(k\ge28\) | (128.86, 129.46) | (207.46, 208.49) |
| \(\lim (k+1)\eta\) | (128.8680, 128.8681) | (207.4691, 207.4692) |
| \(\eta<1\) exactly for | \(k\ge128\) | \(k\ge207\) |

In fact, for either basis and every record,
\[
 .08 I < (k+1)(J^*DJ-G)<2.70 I .                                \tag{10}
\]
In particular the candidate is positive even where the relative error
exceeds one. Add these two scalar bounds divided by \(k+1\) to the
reference minimum for an enclosure at any other \(k\).
The certificate also gives \(-6I<R<6I\), so \(H_F<12\) on both cell
spaces. For the theorem's absolute estimates \(C=64\) works by
Cauchy–Schwarz, using \({\rm Var}(b_{N,j})=2\sqrt{N(j+1)/j}\).
These are ordinary bounds on **all** superpositions.

### What the certificate proves

For \(m=p^d\), put \(E_m=(\log p)(\chi(m)T_m+\overline{\chi(m)}T_m^*)\)
with \(T_m\) as in [Bed 10 §2](../10-lift-tests/bounds.md#2-a-finite-cell-calculation).
Write \(c_p=\log p/(p-1)\) and \(r=(k+1)/(4k+1)\).
Equation (7) of the theorem gives \(G=R-E_2-E_3-E_4\) and
\[
 \begin{split}
 (k+1)(J^*DJ-G)&=D(r)+Y,\\
 D(r)&=\left(\sum_{p=3,7,11,9239}c_p\right)I
          +\tfrac32 E_3 + r(c_2 I+2 E_2+3 E_4),\qquad
 \|Y\|<10^{-12}.
 \end{split}
\]
For \(Y\) the program bounds the omitted powers using
\(\|T_m\|\le1,\ \ell_2\ge113,\ \ell_p\ge29\) otherwise. They cost
less than half the allowance. The rest covers
\((k+1)64^2 E\) by the record inequalities. Both errors tend to zero.
Since \(1/4\le r\le29/113\), testing both endpoints proves (10) and the
relative upper bounds by affinity. For a lower bound \(z\) on
\((k+1)\eta\), one and the **same** vector gives a negative value on
\(zG-D(r)+10^{-12}I\) at both endpoints. For the thresholds the upper
tests are repeated on \([1/4,(k_0+1)/(4k_0+1)]\) with upper bounds
128.998 and 207.7 respectively, \(k_0=128,207\).
The limits use \(D(1/4)\) directly.

All matrix entries can be enclosed with rational arithmetic. After
dividing the cell vectors by \(\sqrt{j(j+1)}\), identity becomes
\({\rm diag}(1/(j(j+1)))\), and a forward entry is \(1/(l(l+1))\)
when \(\lfloor l/m\rfloor=j\), zero otherwise. For \(R\) take the
four interval differences in [Bed 13 (4)](../13-index-response/output.md#sampling-and-background),
using [Bed 12 (7)](../12-three-scale/entries.md#4-real-integral-including-the-overlap)
for each interval. The code uses the log and Machin intervals of Bed 10
and the Euler constant bounds of [Bed 11 §6](../11-doubling/REPORT.md#6-checks-and-scope).
Endpoints round outward in units \(10^{-23}\). Complex forms become
real symmetric forms on doubled coordinates. For a positive test,
floating point only proposes integer columns \(V\). If the interval
matrix has midpoint \(M\) and entrywise radius \(B'\), check with
integers that \(V^t M V\) has strictly positive diagonal dominance
even after the row sums of \(|V|^t B' |V|\) are charged. This also
proves \(V\) has full rank. Negative directions are checked by the
analogous scalar inequality. There is no numerical hypothesis on a
computed eigenvalue.

### Explicit isometry bounds on fitting inputs

Take all fitting input cells at \(N=6\) on \([1,7)\) or \(N=2\)
on \([1,12)\) for \(n=2,3,6\). They have dimensions \(15,8,1\)
and \(10,6,2\), respectively. The certificate checks \(G>.06 I\)
on the largest input space in each case. Both are contained in the
36-cell benchmark, since the second subdivides exactly by three and
stops at 6. Hence (10) gives the same lower bound for the measured
input, and \(C=128\) covers these inputs and the intended dilates.

In the sharper estimate of [theorem §3](theorem.md#3-action-on-every-label-and-proof-of-45)
we can use only shifts below 6, the maximum input support ratio.
At a side shortened by one, the diagonal factor changes by at most
\(c_p/(\ell_p(\ell_p-1))\), and \(\tau_{p,j}\) by at most
\((j+1/(p-1))/(\ell_p(\ell_p-1))\). Indeed the former is a mean
of a decreasing geometric sequence times \(\log p\), and the latter
a mean of an increasing sequence starting with \(j\) zeros followed by
\(1-p^{-1},1-p^{-2},\ldots\). Their explicit geometric tails reduce
the differences from those of the corresponding rational terms.
Use \(\alpha_n\le(\ell_p-1)/\ell_p\) at each shortened side. Thus
\[
 |\delta_n-\rho_n|\le
 \frac{4.74\,\mathbf1_{2\mid n}/(4k+1)^2+
       2.46\,\mathbf1_{3\mid n}/(k+1)^2+e+\epsilon_1}{.06}.
\]
The two constants round up \((1+4/\sqrt2+6/2)\log2\)
and \((1/2+3/\sqrt3)\log3\). Consequently
\(\delta_2<.016,\ \delta_3<.084,\ \delta_6<.099\)
throughout the record range. Each actual image has positive form,
including on the three-scale doubling input below.

## 3. Joint positivity on the benchmark, including unprojected images

Let \(F_n\) be the subspace of the **output** cells supported in
\([n,7)\), so \(\dim F_n=42-6n\). Allow \(h_n\in F_n\) and form
\[
 A_n h_n=S_n J U_n^{-1}h_n,\qquad 1\le n\le6 .
\]
This includes every fitting image of a benchmark input, and even allows
preimages whose boundaries fall between the original cells. In this
section \(A_n\) is a column map, separate from the height \(A\).
We prove that \(Q\) is positive definite on the joint span of these
**126** columns at every admissible record. Thus (5) really bounds
squared lengths and mixed products there.

Use the following invertible triangular changes of columns. A larger
output space in any row is restricted to that row's \(F_n\).
The mask describes the integral comparison of the new column before
multiplication by its indicated factor. Set \(s=\sqrt{k+1}\).

| \(n\) | Combination | Fixed coordinates of mask | Factor |
|---:|---|---|---:|
| 1 | \(A_1\) | none | 1 |
| 2 | \(A_1-A_2\) | \(i_2=0\) | \(s\) |
| 3 | \(A_1-A_3\) | \(i_3=0\) | \(s\) |
| 4 | \(A_2-A_4\) | \(i_2=1\) | \(s\) |
| 5 | \(A_1-A_5\) | \(i_5=0\) | \(s\) |
| 6 | \(A_1-A_2-A_3+A_6\) | \(i_2=i_3=0\) | \(s^2\) |

Indeed (8) of the theorem keeps \(n\mid a\) in each \(A_n\) up to
its mesh error. The last row isolates a corner of fraction
\(1/(\ell_2\ell_3)\). Discarding that corner would not check the
cancellations one can make with complex superpositions.
For unit \(h_n\) and their individual preimages \(C=128\) suffices,
since rescaling back multiplies variation by at most \(\sqrt6\).
The proof of (8) applies to each of these inputs separately.

Put \(t=1/s\in(0,3/16]\), \(d(t)=4-3t^2\), so
\(\ell_2=d(t)/t^2\) and every other \(\ell_p=1/t^2\).
Multiply the changed Gram by \(d(t)\) for the **sign test only**.
Here is the explicit polynomial used in [the joint certificate](checks/joint.py).

* For masks fixing sets \(I,T\) of primes, write \(U=I\cup T\).
  In a forward shift at \(p\) by \(j\), a shared fixed coordinate
  must agree after the shift, and a fixed end must be at least \(j\).
  Otherwise the coefficient is zero. Use zero shift for the diagonal.
  For compatible assignments the starting mass with all fixed
  coordinates imposed, including the two row factors and \(d(t)\), is
  \[
       m(t)= t^{|I\triangle T|}d(t)^{\mathbf1_{2\notin U}} .
  \]
  This follows by counting one choice for each coordinate of \(U\).
* Use \(m(t)R\) for the same-index background. For each free \(p\ne5\)
  add \(m(t)c_p/\ell_p\) on the ordinary diagonal, dropping exponentially
  small terms. For a forward shift at a **free** \(p\), multiply the
  directed term of \(G\) by
  \(m(t)(1-(j+1/(p-1))/\ell_p)\). At a **fixed** \(p\) keep just
  \(m(t)\) on that edge and drop the tiny same-index correction there.
  These rules are (7) with the geometric tails removed. For backward
  edges interchange the masks and take adjoints.
* Every coefficient is polynomial of degree at most six. For a free 2
  the denominator \(d(t)\) cancels. If 2 is fixed the symmetric
  difference has size at most three. Otherwise it has size at most two.
  The neglected factors before \(m(t)\) are bounded by
  \(p^{j-112}\) at 2 or \(p^{j-29}\) elsewhere, with \(j=0\) on the
  diagonal. Indeed the only fixed 2 levels are 0 and 1 and every
  other fixed level is zero. The [saved check](checks/joint.out)
  sums the bounds with \(m(t)\le4,\ \|T_m\|\le1\) and six blocks
  per row, obtaining a joint operator error below \(10^{-10}\).

For sampling and mesh errors each block before row factors costs
at most \(16e\) by (8), (2) and (7), with \(C=128\).
After all factors the norm error is at most \(384(k+1)^2e<10^{-10}\).
For the polynomial matrix in \(z=t/(3/16)\), express each monomial
\(t^a\) in the Bernstein basis \(\binom6j z^j(1-z)^{6-j}\) with
coefficients \((3/16)^a\binom ja/\binom6a\), zero for \(j<a\), by
the binomial theorem. All seven coefficient matrices exceed \(0.01 I\)
in ordinary cell coordinates. The certificate uses the rational
intervals of §2. For each matrix after subtracting the threshold in
the rescaled coordinates, it proposes a rational \(L\) and verifies
strict positive diagonal dominance of the interval remainder after
subtracting \(LL^t\) by exact integer products. Since the Bernstein
weights are nonnegative and sum to one, the measured Gram after the
displayed changes and multiplication by \(d(t)\) exceeds \(0.009 I\).
This gives strict positivity **before** changing columns as well.
No claim of a uniform lower bound in the original, nearly dependent
joint coordinates is intended.

### The common two-cell test at resolution 12

The same certificate checks a second joint space. For indices
\(n=1,2,3,6\) keep the rows of the table with those indices and use
all output cells on the union of \([b,7b/6)\) for
\(b\in\{1,2,3,6\}\) divisible by \(n\), now at resolution 12.
These are nested where the row operations require it. The counts
are \(24,16,18,12\), hence 70 columns. The same \(C=128\) works
since each row uses at most 24 cells of supremum at most \(\sqrt{13}\),
with variation at most \(2\sqrt{13}\) per cell before scaling back.
The same seven inequalities and error bounds apply. This includes
both source cells \(j=12,13\), their intended dilates, the actual
images and both products to index 6.

There is a simple formula for the four scores on these common inputs.
Let \(\lambda_*\in(2.1035109996,2.1035109997)\) be the smaller
reference eigenvalue, certified in [the fitting checks](checks/certificate.out).
Define \(c_O=M^{-1}\sum_{i\in O_n} c_i\) using (7).
On this input space and each of its individual dilates the support
ratio is \(7/6\). Thus every shift in (7) vanishes and \(R=G\).
In particular \(K_{O_n,O_n}=K_{O_n,\mathrm{all}}=\rho_n G+c_O I\)
there. The same expression is the difference of the full and retained
self-pairings. For the [Bed 10 scores](../10-lift-tests/REPORT.md#4b-does-the-geometric-dilation-preserve-the-arithmetic-metric),
with reference-unit inputs, it follows that
\[
 \begin{aligned}
 \left|{\rm action}^2-\rho_n/\lambda_*\right|
    &\le(2\rho_n C^2h+b^2)/\lambda_*,\\
 \left|{\rm score}-(\rho_n+c_O/\lambda_*)\right|
    &\le(e+\epsilon_1)/\lambda_*,
    \qquad {\rm score}\in\{{\rm isometry,residual,mixed}\}.
 \end{aligned}
\]
The second line compares norms of forms. The mixed and isometry
differences have the opposite sign from the residual before taking
norms. Equality of the leading scores does not require the two paths
to coincide with the intended vector at finite level.

## 4. A negative residual on a supported window

Take \(W=[1,12)\), \(X_{a,b}(y)=y^{-1}\mathbf1_{[a,b)}(y)\) and
\[
 f=X_{1,6}+i X_{3,6},\qquad \|f\|_2=1 .
\]
Both \(f\) and \(U_2f\) are ordinary reciprocal packets in this window.
The missing mask at doubling fixes \(i_2=0\). Its self-pairing in
(7), multiplied by \(\ell_2\), has **no edges at 2**, including its
square. The only possible shift left on the packet support is 3.
Here \(B_3(f,f)=(1+i)/6\), \(\chi(3)=-i\). With real interval
background \(Q_0(a,b)=R(X_{a,b},X_{a,b})\) we obtain
\[
 \begin{split}
 L_*&=Q_0(1,6)+Q_0(3,6)-(\log3)/3
              \in(-.131730,-.131729),\\
 G(f,f)&=L_*+(\log2)/2\in(.214844,.214845),\\
 \ell_2 Q(r_2 f,r_2 f)&=L_*+
   (\log2)2^{-\ell_2}
    +\sum_{p=3,7,11,9239} c_p(1-p^{-\ell_p})/\ell_p
    +(1-\tau_{3,1})(\log3)/3+\theta,\quad |\theta|\le\ell_2 e .
 \end{split}
\]
For the middle line use \(\Im B_2=1/6,\ \Re B_4=1/12\).
The two open intervals are in [the certificate](checks/certificate.out).
The last expression is below \(-.043\) for every \(k\ge28\), since
\(\sum_{p\ne5,\ p\in S} c_p<2,\ 1-\tau_{3,1}\le1.5/(k+1)\)
and the sampling and mesh term is negligible (take \(C=128\)).
Meanwhile \(Q(JU_2 f,JU_2 f)>0\) and \(Q(V_2 f,V_2 f)>0\).
Indeed on this support ratio 6, \(a_k<.18\) even replacing
\(\ell_2\) by \(\ell_2-1\), by substituting the three shifts in
the theorem. The retained integral for the image is \(\alpha_2\)
times that shortened-box integral by shifting the 2-coordinate up
one. The mesh allowance is less than \(10^{-10}\).

Thus the two vectors \(JU_2 f,S_2Jf\) themselves span an indefinite
space. This refutes a universal joint metric interpretation even at
a window requiring no missing prime. The negative squared **form**
tends to zero. The norm conclusions (4) and (6) remain valid there.

**Already on Bed 12's triple.** Take instead
\[
 g=X_{1,2}+(1+i/2)X_{2,4}+i X_{3,6}
   =f_1+(1+i/2)f_2/\sqrt2+i f_3/\sqrt3 .
\]
Then \(\|g\|_2^2=17/16,\ \Im B_3(g,g)=5/24\).
The same certificate gives \(G(g,g)\in(.298630,.298631)\)
and \(R(g,g)-5(\log3)/12\in(-.105706,-.105705)\).
The upper correction to this latter number for
\(\ell_2 Q(r_2g,r_2g)\) is at most
\[
 (17/16)\left[(\log2)2^{-\ell_2}+1.12/(k+1)+\ell_2 e\right]
        +\frac{5\log3}{12}\frac{1.5}{k+1}<.065 .
\]
Here the sum of the \(c_p\) away from 2 and 5 is below 1.12.
So the actual residual is strictly negative on a superposition of
the original three scales, although both the intended and actual
doubled triples separately have positive Gram matrices.
