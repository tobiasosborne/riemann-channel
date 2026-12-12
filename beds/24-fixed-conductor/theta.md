# The conductor-five test

## Result and normalization

Take the primitive odd character \(\chi(2)=i\) modulo 5. All primes
below exclude 5. In [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
add \(b\) times the ordinary inner product and replace \(\log p\)
by \(c_p\log p\) on **every** power of \(p\). Both \(b\) and the
\(c_p\) are real. This is the form \(E_{b,c}\) of
[Bed 20](../20-prime-rigidity/counterexample.md#1-statement).

**Theorem, with an interval computation.** Positivity on smooth
compact log waves implies
\[
 b\ge0,\qquad
 \left(\sum_p (1-c_p)^2 p\log^2 p\,e^{-2\rho_p}\right)^{1/2}
                      \le 10^4 b,\qquad
 \rho_p=.38p+.57\min(p,23).                                      \tag{1}
\]
In particular at **exactly zero scalar** the only possible
coefficients are \(c_p=1\) for all \(p\). The implication needs
neither GRH, a compact resolvent, nor assumptions on the signs or
sizes of the multipliers. With GRH for this character the ordinary
choice works by Bed 09. The proof gives no existence claim without
a positivity input.

The finite part of the proof uses two real matrices, of sizes
\(8\times32\) and \(41\times128\). The
[interpolation proof](interpolation.md) specifies their entries
and the analytic tail bounds. The [certificate](checks/certificate.py)
checks the inequalities in ball arithmetic. All decimals in the
proof are exact rationals.

## 1. Positive tests outside a compact frequency window

Use \(\widehat v(x)=\int v(y)e^{ixy}\,dy\). For a real function
\(h\) put
\[
 \begin{aligned}
 g(u)&=\frac1{2\pi}\int h(x)e^{-ixu}\,dx,\\
 M_p(h)&=2\log p\,\Re\sum_{r\ge1}
              \chi(p)^r p^{-r/2}g(r\log p),\\
 A(x)&=\log(5/\pi)+\Re\psi(3/4+ix/2).
 \end{aligned}
\]
For \(h=|\widehat v|^2\) the form is
\[
      \frac1{2\pi}\int (A+b)h\,dx-\sum_p c_p M_p(h).               \tag{2}
\]
This is [Bed 20 §2](../20-prime-rigidity/counterexample.md#2-a-real-space-of-tests).
In particular the forward character in \(M_p\) has no conjugation.

First, positivity itself gives \(c_p=O_b(\sqrt p)\). Fix a real
smooth unit bump in \((0,1)\) and shrink its support to length
\(\epsilon=1/(10p)\), preserving the ordinary norm. Its diagonal
entry is \(O(1+|b|+\log p)\). Indeed no prime term contributes
and the ordinary correlation differences at distance \(t\) are
\(O(\min(1,t/\epsilon))\) in the real-place integral. Against its
translate by \(\log p\) the ordinary entry is zero. Only the
forward prime term at \(p\) occurs, since the logs of the other
positive integers are farther away than \(\epsilon\). This term is
\(-c_p\chi(p)(\log p)/\sqrt p\). The remaining real-place integral
is \(O(\epsilon)\) since it stays away from zero and uses an interval
of length \(2\epsilon\). Apply Cauchy–Schwarz in the positive
form and use translation invariance.

Consequently (2) is nonnegative whenever \(h\ge0\) is Schwartz
and \(g(u)=O(e^{-2|u|})\). To see this take a compact smooth
wave of ordinary norm one, dilate it in log position to length
of order \(N\) with the same norm, and call its squared transform
\(J_N\). The function \(h*J_N/(2\pi)\) is a positive integral
of squared transforms of modulations of this wave. It gives a
nonnegative value of (2) by integration. For fixed \(N\) the
prime sum is finite and the archimedean integral is absolutely
convergent. The inverse transform is \(g\) times the dilated
autocorrelation, bounded in modulus by \(|g|\) and converging
pointwise to \(g\). The prime sums now converge by the preceding
size bound. The archimedean integral converges by the Schwartz
approximate identity and \(A(x)=O(\log(2+|x|))\).

## 2. A family on which the ordinary form vanishes

Let
\[
 \Lambda(s)=(5/\pi)^{(s+1)/2}\Gamma((s+1)/2)L(s,\chi),\qquad
 \omega=\frac1{i\sqrt5}\sum_{j=0}^4\chi(j)e^{2\pi i j/5}.
\]
The ordinary theta transformation in
[Bed 07 §4.2](../07-theta-overlap/proof.md#42-the-zero-mode-on-this-plane)
gives entireness, \(|\omega|=1\) and
\(\Lambda(s)=\omega\overline{\Lambda(1-\bar s)}\).
Write \(\theta=1.03\). We use entire \(F\) real on the real axis
with
\[
              |F(x+iy)|\le C_R e^{\theta |x|}\quad(|y|\le R)
                                                                    \tag{3}
\]
for every fixed \(R\). Define
\[
      h_F(x)=\bar\omega\Lambda(1/2+ix)^2 F(x)
             =|\Lambda(1/2+ix)|^2 F(x)\quad (x\in\mathbb R).
\]
The first expression defines the entire extension. It decays
exponentially in each fixed horizontal strip since
\(\theta<\pi/2\). Indeed on \(\Re s\ge1/2\) in a bounded strip
partial summation with bounded character sums gives a polynomial
bound on \(L\), and Stirling's bound supplies the exponential.
Reflect for the other half. Cauchy's estimates give rapid decay
of derivatives. Horizontal contour shifts give \(g_F(u)=
O_R(e^{-R|u|})\) for every fixed \(R\).

For all these \(F\), regardless of sign,
\[
                    \frac1{2\pi}\int A h_F\,dx=\sum_p M_p(h_F).
                                                                    \tag{4}
\]
Here is a direct proof that avoids any assumption on zero locations.
With \(D=\Lambda'/\Lambda\), integrate
\(D(s)h_F((s-1/2)/i)\) up the line \(\Re s=2\) with measure
\(ds/(2\pi i)\). The product is entire since it contains
\(\bar\omega\Lambda'\Lambda\). Move to \(\Re s=1/2\), using the
same strip bounds. There \(D\) is purely imaginary wherever
defined by the functional equation. Thus twice the real part of
the integral is zero. On the original line expand
\[
 D(s)=\tfrac12\log(5/\pi)+\tfrac12\psi((s+1)/2)
             -\sum_{p,r\ge1}(\log p)\chi(p)^r p^{-rs}.
\]
Move the archimedean terms and each individual Dirichlet integral
to the middle line. Absolute convergence on the initial line
justifies the expansion. Taking twice the real part gives (4).
In particular off-line zeros present no residue problem.

By (2)–(4) every such \(F\ge0\) on the real axis must satisfy
\[
     b\,g_F(0)+\sum_p (1-c_p)M_p(h_F)\ge0 .                         \tag{5}
\]
The goal is to set all the tower moments to zero, then move them
in either direction while keeping \(F\) positive.

## 3. The exact tower moments

Put \(\lambda=2\pi/5\), \(C=4\sqrt{\pi/(2\lambda)}\) and
\[
 K_0(w)=\int_0^\infty e^{-w\cosh t}\,dt,\qquad
 R(w)=\sqrt{2w/\pi}\,e^w K_0(w)\quad(\Re w>0)
\]
with the principal square root. Let \(d(n)\) count divisors.
For \(F=1\), Mellin inversion gives
\[
 g_1(\log y)=4\bar\omega y^{3/2}\sum_{n\ge1}
                  \chi(n)n d(n)K_0(\lambda n y)
    =C\bar\omega y\sum_{n\ge1}\chi(n)\sqrt n\,d(n)
                  e^{-\lambda n y}R(\lambda n y).                  \tag{6}
\]
For real \(y>0\), start with the integral of
\(\bar\omega\Lambda(s)^2 y^{1/2-s}\) on the middle line.
Shift to 2 and expand \(L(s,\chi)^2\). The kernel identity is
\[
 \frac{1}{2\pi i}\int_{(c)}\Gamma(w)^2 X^{-w}\,dw=2 K_0(2\sqrt X)
                  \quad (c,X>0).
\]
Indeed the Mellin convolution of two decaying exponentials
is \(\int_0^\infty e^{-v-X/v}dv/v\), and \(v=\sqrt X e^t\)
evaluates it. The substitution \(w=(s+1)/2\) gives (6).
Analytic continuation gives (6) on \(\Re y>0\), using the
principal logarithm. Both sides are holomorphic there, by
the strip of convergence in \(\log y\) and the exponential
decay in \(n\) locally on that half-plane.

For \(v\) with positive real part write \(E_v(x)=e^{-ix\log v}\).
Multiplication by \(E_v\) replaces \(y\) in (6) by \(vy\).
Before taking the real part in \(M_p\), the resulting complex
sum divided by \(C\sqrt p\) is
\[
 \bar\omega v\, S_p(\lambda v),\qquad
 S_p(z)=\chi(p)\sum_{k\ge1}\chi(k)\sqrt k\,D_p(k)
                       e^{-kpz}R(kpz),\qquad
 D_p(k)=\sum_{j\ge0,\ p^j\mid k} d(k/p^j).                         \tag{7}
\]
More explicitly the complex sum is
\(\sum_{r\ge1}\chi(p)^r p^{-r/2}g_1(\log(p^r v))\).
Group \(k=np^{r-1}\) in (6). The factor \(\sqrt{k}\) and
the single sum \(D_p(k)\) account for **all** the higher powers.
The sums converge absolutely and locally uniformly for \(\Re v>0\).

Define a real linear map
\[
     (\mathcal M F)_p=\frac{e^{\rho_p}M_p(h_F)}
                                   {2C\sqrt p\log p}.             \tag{8}
\]
For the real tilt \(e^{t x}=E_{e^{it}}(x)\) with \(|t|\le\theta\),
(8) equals \(e^{\rho_p}\Re(\bar\omega e^{it} S_p(\lambda e^{it}))\).
For corrections, set \(v=z/\lambda\) and take
\[
   U(z,u)(x)=2\Re\left(\frac{\omega u}{v}E_v(x)\right)
                      \quad(x\in\mathbb R),\qquad u\in\mathbb C .
\]
The entire extension adds the analytic reflection of the displayed
complex term. In particular \(\overline{E_v(x)}=E_{1/\bar v}(x)\)
on the real line. Hence
\[
 \begin{aligned}
 (\mathcal M U(z,u))_p &= e^{\rho_p}\Re\big(u\,J_p(z)\big),\\
 J_p(z) &= S_p(z)+\omega^2(\lambda/z)^2
                  \overline{S_p(\lambda^2/\bar z)} .                \tag{9}
 \end{aligned}
\]
Both the reflected term and the orientation of the character
will matter below.

## 4. Consequences of the interpolation estimates

The [interpolation argument](interpolation.md) proves the following
two statements. Use \(\|F\|_\theta=\sup_{x\in\mathbb R}
e^{-\theta|x|}|F(x)|\).

* There is a real linear map \(T\) from the real \(\ell^2\) of
  primes other than 5 into functions satisfying (3), with
  \(\mathcal M T y=y\) and \(\|Ty\|_\theta\le90\|y\|_2\).
* A specified \(F_0\) satisfying (3) obeys
  \(F_0(x)\ge .002 e^{\theta|x|}\),
  \(\|F_0-e^{-.17x}\|_\theta\le .030\) and
  \(\|\mathcal M F_0\|_2<2\cdot10^{-11}\).

Thus \(F_*=F_0-T\mathcal M F_0\) has all its tower moments
zero and is strictly positive on the real axis. Apply (5) to
it. Since \(g_{F_*}(0)>0\), this proves \(b\ge0\).

For any real \(y\) of norm at most one take
\[
                   F=F_*+2\cdot10^{-5}Ty .
\]
It remains strictly positive since
\(90(2\cdot10^{-11}+2\cdot10^{-5})<.002\), and
\(\|F-e^{-.17x}\|_\theta<.032\). The
[certificate](checks/certificate.py) also checks by (6) that
\[
     g_1(-.17i)<1.2,\qquad g_1(i\theta)+g_1(-i\theta)<13 .
\]
The signs here follow from \(e^{t x}=E_{e^{it}}(x)\).
Consequently \(0<g_F(0)<1.2+.032\cdot13<1.7\).
Equations (5) and (8) now give
\[
  2C\cdot 2\cdot10^{-5}\!
     \sum_p(c_p-1)\sqrt p\log p\,e^{-\rho_p} y_p\le 1.7 b .
\]
Taking the supremum even just over finitely supported \(y\)
proves (1). In particular the zero-scalar conclusion only needs
the two choices of sign on each coordinate. This proof determines
every multiplier and imposes no assumption on a candidate spectrum.
