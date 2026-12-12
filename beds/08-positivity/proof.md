# Positivity from the determinant slack and a theta mollifier

**Theorem.** Take the earlier lattice, existence and fixed-modulus arithmetic theorems specified in [Inputs I.1](inputs.md) at the [pinned revision](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md). For every primitive Dirichlet character \(\chi\) of conductor \(q\), including \(q=1\), the limiting variation in [Bed 07, (7)–(13)](../07-theta-overlap/proof.md) satisfies
\[
 \boxed{\quad
 \mathcal E_\chi(f,g)
 =\lim_{\epsilon\downarrow0}\int_{0<\Re s<1}
          \overline{H_f(s)}H_g(s)
          \frac{\epsilon^2 |F_\chi'(s)|^2}
               {\pi(|F_\chi(s)|^2+\epsilon^2)^2}\,d^2s .
 \quad}                                                     \tag{1}
\]
Here \(f,g\) may be any compactly supported piecewise smooth tests away from zero with finitely many pieces and bounded variation, \(H_f(s)=\int_0^\infty f(x)x^{s-1}dx\), and \(F_\chi\) is the pole-removed completed theta transform below. In particular **(21) of Bed 07 holds with equality** and the full mixed dyadic matrix is positive semidefinite. There is no bound on the number, coefficients or relative sizes of the packets.

This is a paper deduction from the upstream results, including the substantial lower bound for the full twisted lattice. I have not independently verified those theorems in Lean. The [import audit](checks/imports.out) checks the source dependencies. The argument does not invoke the final Dirichlet theorem, its one-sided zero-exclusion criterion, a theorem selecting twists by their zeros, or a representation on critical-line ordinates.

**How the sign enters.** Keep both nonnegative slacks in the determinant comparison, including the Gram–Schmidt loss [in (I.3)](inputs.md). They give a nonnegative function of log cutoff. Its ordinary moments exist. In the coordinate \(r=s(1-s)\) they enter an exponential with **nonnegative Taylor coefficients**. A finite Taylor estimate against a product of theta mollifiers bounds their exponential moments. This compares two sums of positive integrals in the smooth projective metric on each compact to the right of the middle line. The small mollifier error can then be absorbed, bounding the reflection defect by two explicit errors that vanish with the regularization. The signed comparison of abstract kernels in Bed 05 has neither the product identity nor the theta approximation needed for this step.

## 1. The positive measure and the sign to prove

Write \(s=\sigma+it\), \(j=(1-\chi(-1))/2\), \(b=\mathbf1_{q=1}\). Put
\[
 F_\chi(s)=[s(s-1)]^b (q/\pi)^{(s+j)/2}\Gamma((s+j)/2)L(s,\chi),
 \qquad \iota s=1-\bar s .
\]
Equivalently use the two convergent theta integrals over \([1,\infty)\) and the two explicit constant terms of Bed 07 §4.2, followed by the same pole removal. Poisson summation gives an entire function with \(F_\chi(s)=\epsilon_\chi F_{\bar\chi}(1-s)\), \(|\epsilon_\chi|=1\). Hence \(|F_\chi(\iota s)|=|F_\chi(s)|\) **in the same sector**, also for complex \(\chi\).

For any nonidentically zero holomorphic \(D\) on a connected open set define
\[
 d\nu_{D,\epsilon}
   =\frac{\epsilon^2|D'|^2}{\pi(|D|^2+\epsilon^2)^2}d^2s,\qquad
 \nu_D=\frac{1}{2\pi}\Delta\log |D|
     =\frac1\pi\partial_{\bar s}(D'/D)
 \quad\text{in distributions}.
\]
The following facts are local.
\[
 \nu_{D,\epsilon}\longrightarrow\nu_D\ge0,\qquad
 \nu_{DE}=\nu_D+\nu_E,\qquad D\nu_D=0 .                         \tag{2}
\]
Indeed the regularized measure is \((4\pi)^{-1}\Delta\log(|D|^2+\epsilon^2)\). The logarithms converge in local \(L^1\) by local factorization at a vanishing point. There the logarithmic derivative is locally integrable, since its singular part is a constant times \(1/(s-s_0)\). Equivalently \(\bar D D'/(|D|^2+\epsilon^2)\to D'/D\) in local \(L^1\) by domination. This proves the differential identities and convergence against smooth tests, then against compactly supported continuous tests by positivity. Products add by the log identity. Finally \(D\partial_{\bar s}(D'/D)=\partial_{\bar s}D'=0\). A holomorphic factor with holomorphic inverse contributes zero curvature.

Set \(\nu_\chi=\nu_{F_\chi}\). It is reflection invariant. We use the unconditional pairing in Bed 07 (20),
\[
 \begin{split}
 \mathcal E_\chi(f,g)&=\int \overline{H_f(\iota s)}H_g(s)\,d\nu_\chi(s),\\
 \mathcal B_\chi(f,f)-\mathcal E_\chi(f,f)
   &=\tfrac12\int |H_f(s)-H_f(\iota s)|^2\,d\nu_\chi(s),
 \qquad \mathcal B_\chi(f,g)=\int\overline{H_f}H_g\,d\nu_\chi .
 \end{split}                                                     \tag{3}
\]
For a verification directly by integration by parts from the arithmetic form, including the Poisson term and the uniform tails, see §5. In particular \(\nu_\chi\) is carried by \(0<\sigma<1\) using only ordinary nonvanishing at \(\sigma\ge1\) and reflection, and \(\mathcal B_\chi\) is the limit on the right of (1). The sign issue is precisely the **upper** estimate on this positive norm.

## 2. Two arithmetic inputs in the same family

Take \(Q=18480q,\ h=\varphi(Q)\). Work with all characters \(\psi\bmod Q\), retaining their conductors separately. Let \(d\) be prime in the class \(Q/2-1\bmod Q\), and \(\xi_d=(\cdot/d)\). Put
\[
 E_\psi(s)=(s-1)^{\mathbf1_{\psi\ {\rm principal}}}L(s,\psi),\qquad
 A(s)=\prod_{\psi\bmod Q} E_\psi(s),\qquad
 B(s)=\prod_{\psi\bmod Q} L(s,\psi\xi_d).
\]
Here \(A\) is independent of \(d\). In \(B\) take the characters modulo \(Qd\). They are all nonprincipal. On \(\sigma>0\),
\[
 \nu_A=\sum_{\psi\bmod Q}\nu_{\psi^*},\qquad
 \nu_B=\sum_{\psi\bmod Q}\nu_{L(\cdot,\eta_\psi)},\qquad
 \eta_\psi=\psi^*\xi_d .                                         \tag{4}
\]
Indeed the missing Euler factors are holomorphic units there, as are the gamma and conductor factors. For the principal inducer the remaining completion factor also contains \(s\), a unit there. Thus \(\nu_\chi\le\nu_A\) on this half-plane since \(\chi\) induces a character modulo \(Q\). In particular this inequality holds for the entire measure of a single nonreal character. No conjugate averaging of its test function has been made.

**Input I.** Fix \(0<\alpha<1/2\) and use [Inputs I.1–I.3](inputs.md). In the notation there \(R=R_Q,\ c=c_Q\). For each \(d\) there is a \(C=C(Q,d,\alpha)>0\) such that
\[
 \begin{split}
 R(y)&=\sum_{n\le y,\ n\equiv1\bmod Q}
       \Lambda(n)(1-\xi_d(n))(1/n-1/y)-h^{-1}\log y-c,\\
 \omega(v)&=C e^{-\alpha v}-R(e^v)\ge0,\qquad
 a_k=\frac1{k!}\int_0^\infty v^k\omega(v)\,dv<\infty .
 \end{split}                                                     \tag{5}
\]
Let \(I(s)=\int_0^\infty e^{(1-s)v}R(e^v)\,dv\), initially for \(\sigma>1\). The directly transformed prime sum (I.4) reads
\[
 A B'-A'B=\{1+hsc+hs(s-1)I(s)\}AB.                              \tag{6}
\]
The primes \(p\mid Q\) do not appear in the residue class sum. The prime \(d\) is retained with \(1-\xi_d(d^k)=1\).

**Input II.** For every \(0<\lambda<1\), [Inputs II.1–II.3](inputs.md) give arbitrarily large \(T\) and such primes \(d\) with \(Qd\le T^2\). For each \(\eta=\eta_\psi\) of parity \(j_\eta\), write \(g_\eta(s)=\tfrac12\pi^{-(s+j_\eta)/2}\Gamma((s+j_\eta)/2)\). The explicit truncated Mellin integral \(M_{\eta,T}\) of the Gaussian theta sum with coefficients \(\mu(n)\eta(n)\) satisfies
\[
 e_{\eta,T}(s)=L(s,\eta)M_{\eta,T}(s)/g_\eta(s)-1,\qquad
 |e_{\eta,T}(s)|\ll_{\mathcal K} T^{2\lambda-\frac23(\sigma-1/2)}
                  \quad(s\in\mathcal K)                            \tag{7}
\]
simultaneously for all \(\psi\), on each compact \(\mathcal K\) in \(1/2\le\sigma\le2\). This estimate uses a mean square over Jacobi symbols and interpolation of theta integrals. The compact restriction in (7) pays for division by \(g_\eta^2\).

We choose \(d,T\) by II and only then apply I. The parameter \(T\) here measures auxiliary conductors. It does not bound the support of \(f\).

## 3. Exponential moments from finite Taylor estimates

Fix \(0<\kappa<1/2\). Use
\[
 u_0=1/2-\kappa/2,\qquad u_1=1/2-\kappa/4,\qquad
 \alpha=1/2-\kappa/8,\qquad \lambda=\kappa/48 .
\]
In particular \(0<u_0<u_1<\alpha<1/2\). For all sufficiently large selected pairs \(T,d\) we claim
\[
          \int_0^\infty e^{uv}\omega(v)\,dv<\infty
                         \qquad(0\le u<u_0).                       \tag{8}
\]
The bound can depend arbitrarily on \(d\). We prove this by a finite coefficient inequality. The estimate needs only the value of \(1/A\) at \(1\).

### 3.1 Where positivity is used

Use the formal series \(W(u)=\sum_{k\ge0}a_k u^k\). At first it denotes only the jets at \(u=0\) from \(u<0\) of the transform of \(\omega\). These jets exist by all the moments in (5), by dominated convergence at each finite order. With \(s=1-u\) one has, as jets,
\[
 I(1-u)=C/(\alpha-u)-W(u).
\]
Since \(A(1)B(1)\ne0\) by ordinary Dirichlet nonvanishing at \(1\), the formal logarithmic derivative of the quotient at this point is defined. By (6),
\[
 \frac{d}{du}\log\frac{A(1-u)}{B(1-u)}
  =K(u)+h\,u(1-u)W(u),\qquad
 K(u)=1+h(1-u)c-\frac{h\,u(1-u)C}{\alpha-u}.                      \tag{9}
\]
There are two signs to keep here. Differentiating with respect to \(u\) gives \(B'/B-A'/A\), and \(s(s-1)=-u(1-u)\) reverses the minus in front of \(W\).

The factor \(u(1-u)\) has a negative coefficient. Make it the new variable
\[
 r=u(1-u),\qquad u=p(r)=\frac{1-\sqrt{1-4r}}2,\qquad
 r_i=u_i(1-u_i)\quad(i=0,1).
\]
Then \(p=r+p^2\) has nonnegative coefficients, \(p'(0)=1\) and \(0<r_0<r_1<1/4\). Write \(k(u)=\int_0^u K(v)\,dv\), holomorphic for \(|u|<\alpha\). Integrating (9) formally with \(s=1-p(r)\) gives
\[
 \begin{split}
 Z(r)&=\exp\left(h\int_0^r t\,p'(t)\,W(p(t))\,dt\right),\\
 B(s)Z(r)&=\frac{B(1)}{A(1)} A(s)\exp[-k(p(r))].
 \end{split}                                                     \tag{10}
\]
Every coefficient of \(Z\) is nonnegative, with constant term \(1\). If \(\preceq\) denotes coefficientwise inequality of real formal series, then
\[
              h r W(p(r))\ \preceq\ Z'(r)
              =h r p'(r)W(p(r))Z(r).                              \tag{11}
\]
No convergence of \(Z\) or \(W\) has been used.

### 3.2 A finite bound uniform in the degree

Factor \(L(s,\psi\xi_d)=C_\psi(s)L(s,\eta_\psi)\), where
\[
 C_\psi(s)=\prod_{\substack{\ell\mid Q\ {\rm prime}\\
                       \ell\nmid\operatorname{cond}(\psi^*)}}
                 (1-\eta_\psi(\ell)\ell^{-s}).
\]
Set
\[
 V(s)=\prod_{\psi\bmod Q}
       \frac{M_{\eta_\psi,T}(s)}{g_{\eta_\psi}(s) C_\psi(s)} .
\]
It is holomorphic on \(\sigma>0\). On \(|r|\le r_1\) we have \(|p(r)|\le u_1\), so \(s=1-p(r)\) ranges over a fixed compact with \(\sigma\ge1/2+\kappa/4\) and \(\sigma<2\). By (7),
\[
 \sup_{|r|\le r_1}|1-B(s)V(s)|
 =\sup_{|r|\le r_1}\left|1-\prod_\psi(1+e_{\eta_\psi,T}(s))\right|
       \ll_{Q,\kappa} T^{-\kappa/8}.                              \tag{12}
\]
The exponent is \(2\lambda-\kappa/6=-\kappa/8\), and the number of factors is fixed.

For a series \(D=\sum D_i r^i\) let \(\|D\|_N=\sum_{i=0}^N |D_i|r_0^i\). These finite norms on jets are submultiplicative by convolution. For holomorphic functions on a neighborhood of \(|r|\le r_1\) they are bounded by \(\sup_{|r|\le r_1}|D|/(1-r_0/r_1)\) by Cauchy's estimate. Consequently
\(\|1-BV\|_N\le1/2\) for **every** \(N\) when the selected \(T\) is large enough. This choice is independent of \(C\) in (5).

Multiplying (10) by \(V\) and writing \(P=(B(1)/A(1))A(s)V(s)e^{-k(p(r))}\) yields
\[
 \|Z\|_N\le\|P\|_N+\|1-BV\|_N\|Z\|_N
 \quad\Longrightarrow\quad
 \|Z\|_N\le\frac{2\sup_{|r|\le r_1}|P|}{1-r_0/r_1}.                 \tag{13}
\]
The right hand side is finite for this \(d,T,C\), since \(u_1<\alpha\). We require no uniform bound on it as \(T\) increases.

Thus \(Z'\) converges at every real \(0<r<r_0\). By (11) and nonnegative summation, \(W(p(r))<\infty\) there. Indeed the series obtained by composition can be summed in either order by Tonelli. The map \(p\) takes this interval onto \((0,u_0)\), and a second application of Tonelli to (5) gives \(W(u)=\int e^{uv}\omega(v)\,dv\) there. This proves (8). This last inference is why positive Taylor coefficients matter even after the absolute norm estimate (13).

## 4. Bounding the reflection defect before removing the regularization

By (8) and (5), \(I(s)\) now converges absolutely and defines a holomorphic function on
\[
                 \Omega_\kappa=\{\sigma>1/2+\kappa/2\}.
\]
Indeed \(|R(e^v)|\le C e^{-\alpha v}+\omega(v)\), and a slightly larger exponent \(u<u_0\) gives domination on each compact, also after differentiation. Both sides of the **cross-multiplied** relation (6) are holomorphic there, so they agree by the identity theorem. Consequently the locally integrable functions satisfy
\[
 \frac{B'}B-\frac{A'}A=1+hsc+hs(s-1)I(s)
                         \quad\text{a.e. on }\Omega_\kappa .
\]
Division here is only off the discrete exceptional set of two nonidentically zero functions. By the holomorphic unit factors in (4), the difference
\[
 \sum_\psi L_{\eta_\psi}'/L_{\eta_\psi}
     -\sum_\psi F_{\psi^*}'/F_{\psi^*},\qquad L_\eta=L(\cdot,\eta),
\]
therefore agrees almost everywhere with a holomorphic function on \(\Omega_\kappa\). We will integrate this relation against a derivative of a test function. In particular we need no pointwise estimate on either of these logarithmic derivatives near a singularity.

### 4.1 Comparing ordinary positive integrals

Let \(D_f(s)=H_f(s)-H_f(\iota s)\). Fix \(0\le\phi\in C_c^\infty(\Omega_\kappa\cap\{\sigma<2\})\), put \(a=\phi |D_f|^2\), \(K=\operatorname{supp}\phi\), and define
\[
 X_\epsilon^2=\sum_\psi\int a\,d\nu_{F_{\psi^*},\epsilon},
 \qquad
 Y_\epsilon^2=\sum_\psi\int a\,d\nu_{L_{\eta_\psi},\epsilon}.
\]
All summands have the sign of a squared norm. Take \(X_\epsilon,Y_\epsilon\ge0\). For the list \(\mathcal D\) of functions \(D\) in these two sums, with repetitions, set
\[
 R_\epsilon=\frac{\|\partial_{\bar s} a\|_\infty}{\pi}
   \sum_{D\in\mathcal D}\int_K
   \left|\frac{D'}D\right|\frac{\epsilon^2}{|D|^2+\epsilon^2}\,d^2s.
\]
Then for every \(\epsilon>0\),
\[
                |X_\epsilon^2-Y_\epsilon^2|\le R_\epsilon,
       \qquad R_\epsilon\longrightarrow0\quad(\epsilon\downarrow0).
                                                                    \tag{14}
\]
Indeed by integration by parts
\[
 \int a\,d\nu_{D,\epsilon}
   =-\frac1\pi\int (\partial_{\bar s}a)
             \frac{\bar D D'}{|D|^2+\epsilon^2}\,d^2s .
\]
Replacing the fraction by \(D'/D\) costs at most its term in \(R_\epsilon\). After replacement the difference vanishes because \(\partial_{\bar s}a\) integrates to zero against a holomorphic function. The error tends to zero by the local \(L^1\) observation of §1 and dominated convergence, for each fixed selected \(T,d\). In the limit (14) expresses equality of the two total curvatures on the region. There is no estimate on the sign of a difference of abstract packet kernels here.

### 4.2 Absorbing the mollifier error

By (7), with \(K\) fixed, we can and do choose a pair \(T,d\) large enough for (13) and
\[
  \rho=\max_\psi\sup_K |e_{\eta_\psi,T}|\le\tfrac12 .
\]
Indeed \(2\lambda-\tfrac23(\sigma-1/2)\le\kappa/24-\kappa/3<0\) on this compact. Fix the pair before sending \(\epsilon\) to zero. Write \(m_\eta=M_{\eta,T}/g_\eta\). In the direct sum of the spaces \(L^2(a\,d\nu_{L_\eta,\epsilon})\), indexed by \(\psi\), the vector of ones has norm \(Y_\epsilon\). Use \(1=L_\eta m_\eta-e_{\eta,T}\) componentwise and the triangle inequality. This gives
\[
 Y_\epsilon\le Z_\epsilon+\rho Y_\epsilon,\qquad
 Z_\epsilon^2=\sum_{\psi\bmod Q}\int_K
   a\,|m_\eta|^2\frac{|L_\eta'|^2}{\pi}
         \frac{\epsilon^2|L_\eta|^2}{(|L_\eta|^2+\epsilon^2)^2}\,d^2s,
 \qquad \eta=\eta_\psi .
\]
The last fraction is at most \(1/4\) and tends to zero **at every point**, including wherever \(L_\eta=0\). All other factors are bounded on \(K\) for the fixed pair. Thus \(Z_\epsilon\to0\) by ordinary area integration. We have proved the following estimate directly in the projective metric of Bed 07 (19),
\[
 \boxed{\quad
 \int \phi |H_f-H_f\circ\iota|^2\,d\nu_{F_\chi,\epsilon}
 \le X_\epsilon^2
 \le R_\epsilon+4 Z_\epsilon^2 \longrightarrow 0 .
 \quad}                                                          \tag{15}
\]
The first inequality keeps just the summand corresponding to the character induced from \(\chi\) modulo \(Q\). It uses positivity of the individual smooth metrics. In particular we never distribute a signed upper bound among its character summands.

### 4.3 The upper estimate on the whole strip

For \(Y\ge2\) take such a cutoff \(\phi\) equal to one on \(1/2+\kappa\le\sigma\le1,\ |t|\le Y\). Choose \(T,d\) for its support as above. Write \(\mathcal S=\{0<\sigma<1\}\). Then for every \(\epsilon>0\),
\[
 \frac12\int_{\mathcal S}|D_f|^2\,d\nu_{F_\chi,\epsilon}
 \le R_\epsilon+4Z_\epsilon^2+
     C_{q,f}\left(\kappa^2+\frac{\log(2+Y)}{Y}\right).               \tag{15a}
\]
Indeed reflection invariance holds for every \(\epsilon\), so half the integral is the right-half integral. On the strip, integrating \(H_f'\) along the horizontal segment between the two arguments gives
\(|D_f(s)|\ll_f|\sigma-1/2|/(1+|t|)\) by §5.1. The uniform mass estimate there costs \(O_q(\log(2+|t|))\) per unit height. This bounds the middle band and the high tail by the two displayed terms, with constants independent of the auxiliary family. On the remaining compact use (15).

First send \(\epsilon\downarrow0\) with \(\kappa,Y,\phi,T,d\) fixed. Then let \(\kappa\downarrow0\) and \(Y\to\infty\). The excess in (3) is zero, proving (1) including all mixed entries by polarization.

The strength of this argument is worth making explicit. The same local estimate works for any smooth weight in place of \(D_f\). It would imply concentration of the limiting curvature on the middle line. Also, a sufficiently small mollifier error on a particular compact implies nonvanishing of the auxiliary twists there. Both conclusions follow from the estimates above. Neither a location theorem for the family nor an expansion in ordinates was used to prove (15).

## 5. Verification of the pairing and its tails

This section justifies (3) and identifies the form in (1) with the limiting norm variation independently of any sign argument. It can also be replaced by Bed 07 §§3–4 and 7.1. We give a version without a zero sum.

### 5.1 Local size and convergence on the strip

By bounded variation in log coordinates, uniformly on \(-1\le\sigma\le2\),
\[
 H_f(s),H_f'(s)=O_f((1+|t|)^{-1}).
\]
Indeed differentiation inserts a bounded log factor on the support, and integration by parts against \(e^{itv}\), \(v=\log x\), gives the estimate. The same applies to \(g\). Put \(F=F_\chi\) and \(U_\epsilon=\frac12\log(|F|^2+\epsilon^2)\), with \(U_0=\log|F|\).

On the disk of radius 5 about \(s_y=2+iy\), for \(|y|\ge 10\),
\[
 \sup |F|\le e^{-\pi |y|/4}(2+|y|)^{O_q(1)},\qquad
 |F(s_y)|\ge e^{-\pi |y|/4}(2+|y|)^{-O_q(1)} .                      \tag{16}
\]
Use [Stirling's formula](https://dlmf.nist.gov/5.11), the Euler product at 2, and polynomial growth on the fixed strip. For the latter, partial summation for a nonprincipal character with bounded partial sums gives \(O_q(1+|s|)\) for its \(L\)-function on \(\sigma\ge1/2\). For zeta use \(\lfloor x\rfloor=x-\{x\}\) in partial summation and remove the pole. Reflect the remaining half by Poisson. On bounded heights use compactness and the nonvanishing at \(s_y\).

For every \(\epsilon\ge0\), the difference \(\sup_{D_5}U_\epsilon-U_\epsilon(s_y)\) is at most \(O_q(\log(2+|y|))\), since adding \(\epsilon^2\) cannot increase the ratio of the two squared sizes. Integrating the circle-mean derivative \(\nu_{F,\epsilon}(D_r(s_y))/r\) from \(4\) to \(5\) bounds the mass of \(D_4(s_y)\) by this difference divided by \(\log(5/4)\). Here \(\nu_{F,0}\) means \(\nu_F\), and the bound at zero follows also by local convergence using open disks. Each disk of radius 4 covers \([-1,2]\) in real part and a unit interval centered at \(y\) in height. On those boxes,
\[
 \nu_{F,\epsilon}(\text{box})\ll_q\log(2+|y|),\qquad
 \int_{\text{box}} |U_0|\,d^2s\ll_q 1+|y| .
\]
For the latter bound, use the submean inequality on \(D_4\) to integrate \(\sup_{D_5}U_0-U_0\) and apply (16). The local singularities are integrable.

The first estimate times \(O_{f,g}((1+|t|)^{-2})\) gives summable tails uniformly in \(\epsilon\). The Euler product and reflection exclude mass of \(\nu_F\) outside the closed strip. At \(s=1\) use [ordinary Dirichlet nonvanishing](https://dlmf.nist.gov/25.15.E9) and pole removal. At \(1+it\), \(t\ne0\), use
\[
 |\zeta(\sigma)|^3 |L(\sigma+it,\chi)|^4
                     |L(\sigma+2it,\chi^2)|\ge1 \qquad(\sigma>1).
\]
This follows termwise in the Euler logarithms by \(3+4\cos x+\cos(2x)=2(1+\cos x)^2\ge0\), with just the positive zeta term at ramified primes. A zero of the middle factor would give \(O(\sigma-1)\) on the left as \(\sigma\downarrow1\). Thus neither strip edge carries mass, by reflection. Local weak convergence in (2) therefore passes to both products in (3) over the open strip.

### 5.2 The arithmetic form by Green's identity

Write \(h_{f,g}(s)=\overline{H_f(1-\bar s)}H_g(s)\), abbreviated to \(h_0(s)\) here. It is entire and \(h_0,h_0'=O_{f,g}((1+|t|)^{-2})\) on the fixed strip. Green's identity gives
\[
 \int h_0\,d\nu_F=
 \left(\int_{\Re s=2}-\int_{\Re s=-1}\right)
                 h_0(s)\frac{F'(s)}{F(s)}\frac{ds}{2\pi i},
                                                                      \tag{17}
\]
both vertical lines oriented upward. To check the horizontal limits, take a smooth cutoff \(\tau(t/Y)\) equal to 1 for \(|t|\le Y\), zero for \(|t|\ge2Y\). Apply Green's identity to \(h_0\tau\) and \(U_0\) on \([-1,2]\) in real part, using the regularizations first. The interior error from \(\Delta(h_0\tau)\) is \(O(Y^{-3})\) pointwise on the transition bands before multiplication by \(U_0\), hence \(O_q(Y^{-1})\) after integration, with test dependence understood. On a vertical edge the integrand up to orientation is
\(\tau(h_0\partial_\sigma U_0-U_0\partial_\sigma h_0)\). Use \(\partial_\sigma h_0=-i\partial_t h_0\) and integrate by parts in \(t\). This gives \(h_0\tau(\partial_\sigma-i\partial_t)U_0=h_0\tau F'/F\) under the integral with a cutoff derivative error \(O_{q,f,g}(Y^{-1})\), since \(U_0=O_q(1+|t|)\) on these edges by (16) and reflection. There \(F'/F=O_q(\log(2+|t|))\) by the Euler series, gamma asymptotics and reflection. This proves (17).

Reflect the left edge by \(s\mapsto1-s\) using \(F_{\bar\chi}\). The two right-edge integrands now have test factors \(h_0(s),h_0(1-s)\) and characters \(\chi,\bar\chi\) respectively, with a plus sign. On that edge,
\[
 \frac{F_\chi'}{F_\chi}
  =b\left(\frac1s+\frac1{s-1}\right)
    +\tfrac12\log(q/\pi)+\tfrac12\Psi((s+j)/2)
    -\sum_{n\ge2}\chi(n)\Lambda(n)n^{-s},
 \qquad \Psi=\Gamma'/\Gamma .
\]
The two rational terms together contribute \(b(h_0(0)+h_0(1))\), by their residues in (17). This is exactly the Poisson pairing
\[
 b(\overline{H_f(0)}H_g(1)+\overline{H_f(1)}H_g(0)).
\]
For the conductor and gamma terms move the separate integrals to \(\sigma=1/2\), using holomorphy there and the decay of \(h_0\). After changing \(t\) to \(-t\) in the reflected term their sum is
\[
 \int_{\mathbb R}\overline{H_f(1/2+it)}H_g(1/2+it)
 \left[\log(q/\pi)+\Re\Psi((1+2j)/4+it/2)\right]\frac{dt}{2\pi}.
\]
This is the real conductor operator of Bed 07 (10) plus \(\log q\,\langle f,g\rangle\).

The Dirichlet series may be integrated termwise on \(\sigma=2\). Move each term separately to \(1/2\). Mellin Plancherel and \(H_{g(n\cdot)}(s)=n^{-s}H_g(s)\) give the total
\[
 -\sum_{n\ge2}\Lambda(n)
    \left[\chi(n) B_n(f,g)+\overline{\chi(n)B_n(g,f)}\right],
 \qquad B_n(f,g)=\int_0^\infty\bar f(x)g(nx)\,dx .
\]
In the second slot of this sum \(t\mapsto-t\) conjugates the dilation multiplier. The phase on the forward overlap is \(\chi(n)\). These three displays give precisely the fixed-support limit of Bed 07 (8). This proves the first line of (3). The second follows by expanding the square and using the isometric involution \(H\mapsto H\circ\iota\) on \(L^2(\nu_\chi)\).

## 6. The packets and the order of limits

For \(f_r(x)=\sqrt r\,\mathbf1_{[r,2r)}(x)/x\),
\[
 H_{f_r}(s)=r^{s-1/2}H(s),\qquad H(s)=\frac{1-2^{s-1}}{1-s}.
\]
At \(r=1\) every prime overlap vanishes, \(H(0)=1/2,\ H(1)=\log 2\), and \(\|f_1\|_2^2=1/2\). Thus (1) gives **exactly** the bound (21) in Bed 07 with right side
\[
 d_\chi=\tfrac12(\log(q/\pi)+\Psi((1+2j)/4))
   +\int_0^\infty \frac{e^{-(j+1/2)t}}{1-e^{-2t}}
       \big[1-2(e^{-t/2}-\tfrac12e^{t/2})_+\big]\,dt+b\log2 .
\]
For arbitrary finite data the positive Gram is
\[
 \sum_{i,k}\bar z_i z_k D_\chi(\log(r_k/r_i))
      =\int \left|H(s)\sum_i z_i r_i^{s-1/2}\right|^2\,d\nu_\chi(s)\ge0 .
\]
The left identification is Bed 07 (13), or the first line of (3) applied to the translates. This proof includes real scales directly. For a common compact range of positive scales the Mellin products are uniformly \(O((1+|t|)^{-2})\), so the same identity also passes from rational scales by dominated convergence.

Only \(n<2\max r_i/\min r_i\) can have nonzero overlap. The prime set exhausts these finitely many prime powers and the box factors tend to one **after the list is fixed**. Nothing in the proof gives a common finite averaging length for varying support. The positive realization is the limiting projective theta metric of Bed 07 §7. The upstream columns enter through their covolume and simultaneous index. There is no claim of an isometry between their Petersson spaces at different cutoffs.

[The two inputs and their proofs](inputs.md) · [Import graph check](checks/imports.py) · [Exact algebra checks](checks/algebra.py) · [Results](checks/algebra.out)
