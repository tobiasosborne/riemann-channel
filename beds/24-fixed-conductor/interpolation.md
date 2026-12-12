# Interpolating all the tower moments

This proves the two estimates used in
[the conductor-five test, §4](theta.md#4-consequences-of-the-interpolation-estimates).
Use \(\lambda=2\pi/5\), \(\theta=1.03\), and the functions
\(S_p,J_p,U,\mathcal M\) of [equations (7)–(9)](theta.md#3-the-exact-tower-moments).
In particular
\[
 (\mathcal M U(z,u))_p=e^{\rho_p}\Re(uJ_p(z)),\qquad
 \rho_p=.38p+.57\min(p,23).
\]
We evaluate these functions on vertical segments \(z=r+it\).
The leading term of \(e^{rp}J_p(z)\) is \(\chi(p)e^{-ipt}\).
Thus ordinary integer frequencies appear in the interpolation,
even though the waves in the starting problem see \(\log p\).

## 1. Bounds for one row

The function \(R(w)=\sqrt{2w/\pi}\,e^w K_0(w)\) satisfies
\[
 R(w)=\pi^{-1/2}\int_0^\infty
        e^{-v} v^{-1/2}\left(1+\frac{v}{2w}\right)^{-1/2}dv ,
 \qquad |R(w)|\le1,\quad |R(w)-1|\le\frac1{8|w|}.                 \tag{10}
\]
For positive \(w\) substitute \(v=w(\cosh t-1)\) into the integral
for \(K_0\). Continue to \(\Re w>0\), where the factor in
parentheses has real part at least one. For the last inequality
use the derivative bound \(1/2\) along the segment from 1 to
that factor, and integrate.

For a segment \(|t|\le\beta\) require \(r>0\),
\(r^2+\beta^2<\lambda^2\) and \(\arctan(\beta/r)\le\theta\).
The reflected point \(\lambda^2/\bar z\) in (9) then has real part
at least \(r'=r\lambda^2/(r^2+\beta^2)>r\). Define
\[
 \begin{aligned}
 L_p(v)&=2\frac{1+e^{-vp}}{(1-e^{-vp})^3}-1,\\
 E_p(r,\beta)&=L_p(r)+(\lambda/r)^2 e^{-(r'-r)p}L_p(r').
 \end{aligned}
\]
Since \(D_p(1)=1\) and
\(D_p(k)\le\sum_{j\ge0} k/p^j\le2k\), the weights
\(\sqrt k D_p(k)\) are bounded by \(2k^2\) for \(k\ge2\).
Summing \(1+\sum_{k\ge2}2k^2 e^{-vp(k-1)}=L_p(v)\) gives
\[
 \begin{aligned}
 |e^{rp}J_p(r+it)|&\le E_p(r,\beta),\\
 |e^{rp}J_p(r+it)-\chi(p)e^{-ipt}|
              &\le (8rp)^{-1}+E_p(r,\beta)-1.                    \tag{11}
 \end{aligned}
\]
The second line applies (10) to the first direct term only.

For a probability distribution \(d\sigma\) on this segment and
a complex \(u\) in \(L^2(d\sigma)\), put
\[
             V_{r,\sigma}u=\int U(r+it,u(t))\,d\sigma(t).
\]
Regard the input as a real Hilbert space, with scalar product
\(\Re\int u\bar v\,d\sigma\). Then
\[
 \|V_{r,\sigma}u\|_\theta\le (2\lambda/r)\|u\|_2 .                \tag{12}
\]
Indeed \(|E_{z/\lambda}(x)|=e^{x\arg z}\). On each fixed
horizontal strip the same estimate holds up to a constant
depending on that strip, since \(\log(z/\lambda)\) stays in a
compact set. Integrating the two analytic terms describing the
real part gives an entire function satisfying (3). All applications
of (9) under this integral are justified by absolute convergence
on the compact segment and its reflection.

## 2. Interpolation at primes from 29 on

Set \(a=.38\), \(d=.57\), \(\beta=\pi/5\). Use uniform probability
measure on \([-\beta,\beta]\), and write \(V=V_{a,\sigma}\).
For the moment restrict the output to primes \(p\ge29\) and
multiply the input function by \(e^{-23d}\), so the row is
\[
                   (Hu)_p=\Re\int u(t)e^{ap}J_p(a+it)\,d\sigma(t).
\]
We prove this map has a right inverse of norm at most 3.

For the leading term of (11) the real row vectors are
\(\bar\chi(p)e^{ipt}\). In their real Gram matrix the rows with
real character and those with imaginary character are orthogonal,
since the integral of each frequency difference is real. Within
each group the signs may be absorbed into the real coefficients.
The real group uses two residue classes \(1,9\) modulo 10 and
the imaginary group uses \(3,7\).

For two classes \(j,k\) modulo 10, a sum over their frequencies
can be written \(e^{ijt}P(10t)+e^{ikt}Q(10t)\) with periodic
trigonometric polynomials \(P,Q\) of period \(2\pi\). Split the
integration interval into two halves of length \(\pi/5\). The
periodic parts agree on corresponding points. In the average of
the two squared moduli the absolute cross coefficient is bounded
by \(2|\cos((j-k)\pi/10)|\,|P|\,|Q|\). Integrating the diagonal
terms over one period gives the sum of squared coefficients.
Both groups therefore have squared norm bounds
\[
             1-\cos(\pi/5),\qquad 1+\cos(\pi/5)
\]
relative to the sum of squared coefficients. These bounds hold
for arbitrary finite subsets of the indicated classes.

For \(p\ge29\), \(E_p(a,\beta)-1\le9e^{-ap}\). Indeed
\(r'>1.11>2a\), so after division by \(e^{-ap}\) all terms
in the positive series for this difference are nonincreasing.
At 29 the bound follows by substitution. By (11) the square
root of the sum of squared row errors is at most
\[
          \frac1{8a\sqrt{28}}+
          \frac{9e^{-29a}}{\sqrt{1-e^{-2a}}}<.063 .
\]
Here we summed over all integers from 29. Cauchy–Schwarz bounds
the operator norm of the error by the same number. Thus the
adjoint \(H^*\) is bounded above and bounded below by
\(\sqrt{1-\cos(\pi/5)}-.063>1/3\). The finite estimates extend
by density. It follows that \(HH^*\) is invertible and
\(H^*(HH^*)^{-1}\) is a right inverse of norm at most 3. Denote
it by \(B\).

## 3. The first eight primes and the return to the higher ones

For a finite segment with \(m\) points we always take
\[
 t_j=\beta(2j+1-m)/(m-1),\quad z_j=r+it_j,\qquad 0\le j<m ,
\]
with uniform probability measure. The matrix \(A(r,\beta,m)\)
on a specified finite list of primes has rows
\[
     \big(\Re(e^{rp}J_p(z_j))\big)_{j<m}\ ,\quad
     \big(-\Im(e^{rp}J_p(z_j))\big)_{j<m}                          \tag{13}
\]
concatenated in that order. On a vector of real then imaginary
parts it evaluates the sum, so the operator on inputs with the
probability normalization is the matrix divided by \(m\).
Its row Gram matrix for that normalization is \(AA^t/m\).

Take \(r=.95=a+d\), \(\beta=.70\), \(m=16\) and the primes
\(2,3,7,11,13,17,19,23\). The [interval certificate](checks/certificate.py)
proves
\[
                           AA^t/16>I/12 .                           \tag{14}
\]
Write \(V'\) for the corresponding operator of (12). The low
rows of \(\mathcal M V'\) have exactly the normalization (13).
Call that map \(L\). It has a right inverse \(B'\) of norm at most
\(\sqrt{12}<3.5\).

The simultaneous function we seek has the form
\[
                    e^{-23d}V u+V'v .
\]
On the low and high sets of primes its moments are respectively
\(Cu+Lv\) and \(Hu+Dv\), where \(C,D\) in this paragraph denote
the two cross operators. By (11) their norms satisfy
\[
 \begin{aligned}
 \|C\|&\le\left(\sum_{p\le23}
         e^{-2d(23-p)} E_p(a,\pi/5)^2\right)^{1/2}<1.02,\\
 \|D\|&\le e^{-6d} E_{29}(.95,.70)/\sqrt{1-e^{-2d}}
                                                   <1.3e^{-6d}.
 \end{aligned}                                                      \tag{15}
\]
Indeed the high row \(p\) from the low segment has factor
\(e^{-d(p-23)}\). Use monotonicity of \(E_p\) and sum over
all integers from 29. The gap between 23 and 29 is useful here.

For prescribed low and high moments \(y_L,y_H\), solve
\[
         v=B'(y_L-Cu),\qquad
         u=B(y_H-DB'y_L)+BDB'Cu .
\]
The last operator has norm at most
\(3\cdot1.3e^{-6d}\cdot3.5\cdot1.02<1/2\), giving a convergent
Neumann series. For \(\|y\|_2\le1\) this gives
\[
 \|u\|_2\le6(1+1.3e^{-6d}\cdot3.5)<7,\qquad
 \|v\|_2\le3.5(1+1.02\cdot7).
\]
By (12) the resulting real linear map
\(Ty=e^{-23d}Vu+V'v\) has
\[
      \|Ty\|_\theta\le7 e^{-23d}\cdot7+3\cdot3.5(1+1.02\cdot7)
                         <90,\qquad \mathcal M Ty=y .
\]
This proves the first assertion. In particular the reflected
term of (9) was included before inversion.

## 4. An initial function with a margin of positivity

Take
\[
    G(x)=e^{-.17x}+(e^{\theta x}+e^{-\theta x})/200 .
\]
Use the 41 primes through 181, and set \(A=A(.60,.66,64)\).
Define the real vector \(q\) by
\[
 q_p=\sum_{(t,w)\in\{(-.17,1),(\theta,1/200),(-\theta,1/200)\}}
                w\Re\big(\bar\omega e^{it}e^{.60p}
                                      S_p(\lambda e^{it})\big).
\]
This is the tilt formula of [§3](theta.md#3-the-exact-tower-moments)
with the same row scaling as \(A\). Take
\[
       b=-A^t(AA^t)^{-1}q,\qquad u_j=b_j+i b_{j+64},\qquad
       F_0=G+\sum_{j=0}^{63} U(z_j,u_j).                            \tag{16}
\]
Here \(b\) is only a vector of 128 real entries. It has no role
as the additive scalar. These are exact definitions using the
full series. The [certificate](checks/certificate.out) verifies
\[
 \begin{aligned}
 AA^t/64&>I/8, & \sum_j|u_j|&<.006,\\
 P(0)&<.020, & P(3),P(-3)&<.0028,\\
 P(x)&=2\sum_j |u_j\lambda/z_j|
                          e^{x\arg z_j-\theta|x|}.
 \end{aligned}                                                      \tag{17}
\]
By (9) and the definition of \(q\), \((\mathcal M F_0)_p=0\)
**exactly** through 181, since multiplying each row by a nonzero
constant does not change the zero equations.

For every real \(x\), \(e^{-\theta|x|}|F_0-G|\le P(x)\).
Since \(|\arg z_j|<\theta\), the upper bound decreases along
both rays out of zero. For \(|x|\le3\) the normalized \(G\) is
at least \(e^{-3.6}+.005\). For \(|x|\ge3\) it is at least
\(.005\). Thus (17) proves
\[
 F_0(x)\ge.002 e^{\theta|x|},\qquad
                \|F_0-e^{-.17x}\|_\theta\le.030 .                 \tag{18}
\]
The interval computation checks only three envelope values.
The estimates on the intervening intervals and the two infinite
rays come from monotonicity.

Finally \(\lambda\cos\theta>.60\). For \(p>181\) the tilted
terms, after multiplying \(S_p\) by \(e^{.60p}\), have modulus
at most \(L_p(.60)<2\). The corresponding normalized \(J_p(z_j)\)
have modulus at most \(E_p(.60,.66)<2\) by (11). Hence
\[
 |(\mathcal M F_0)_p|\le 4 e^{23d-.22p},\qquad
 \|\mathcal M F_0\|_2\le
     \frac{4e^{23d-.22\cdot182}}{\sqrt{1-e^{-.44}}}<2\cdot10^{-11}.
                                                                    \tag{19}
\]
Equations (18)–(19) give the second assertion. The right inverse
in §3 applies to the actual infinite residual in (19).

## 5. Reproducing the finite bounds

Run [the script](checks/certificate.py) with Python and
python-flint. The [saved run](checks/certificate.out) used
version 0.9.0 with 256-bit ball arithmetic. It uses no numerical
zero list or optimization. For (14) and (17) subtract the claimed
lower bound on the identity from each row Gram matrix and
eliminate in the listed order. Every pivot interval is strictly
positive. Sylvester's criterion gives positive definiteness.
Ball linear algebra encloses the exact solution in (16), then
direct interval inequalities give the other bounds of (17).
The check that the resulting residual intervals contain zero is
a consistency check. Exact vanishing follows from invertibility
and (16).

Here are the analytic bounds used by the script when computing
entries. For \(r=.60,.95\) and \(\Re z\ge r\), truncate
\(e^{rp}S_p(z)\) at \(k=J=1+\lceil150/p\rceil\).
Using (10), the missing absolute sum is bounded by
\[
 2(J+1)^2 e^{-.60pJ}
     \sum_{j\ge0}(j+1)^2 e^{-1.2j}<10^{-32}.
\]
Indeed \(p\ge2\), \(J\le76\), and \(pJ\ge150\). The same
bound covers the sum in (6) at \(y=e^{it}\), \(t=-.17,\pm\theta\),
before its outside factor, when cut at 150. For that estimate
one can use \(2\cdot151^2 e^{-.60\cdot151}
\sum_{j\ge0}(j+1)^2 e^{-.60j}<10^{-32}\).
The script adds the respective error in both real and imaginary
coordinates before applying multipliers.

At \(|w|<32\) the script uses the library enclosure of \(K_0\)
in (10). For larger arguments expand the integrand in (10)
around \(v/(2w)=0\), keeping terms through degree 47. The terms
of \(R\) are
\[
       \frac{(-1)^j(1/2)_j^2}{j!(2w)^j}
\]
with rising factorials. The error is at most the modulus of term
48. Taylor's integral remainder on the segment from 0 to
\(v/(2w)\) gives this bound before integration with one rising
factorial, since the modulus of 1 plus a point of the segment
is at least one. The gamma integral supplies the other rising
factorial. This bound does not require the infinite asymptotic
series to converge. These enclosures and the elementary series
bounds in §§1–4 account for the infinite sums in the certificate.
