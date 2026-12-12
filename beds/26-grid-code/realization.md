# A finite digit register following a real squeeze

This addresses [test 7](../10-lift-tests/REPORT.md#7-can-a-finite-energy-grid-code-realize-it)
for joint rational displacement constraints. The theorem below
works for **any** finite Hermitian \(d\)-by-\(d\) matrix \(H\).
[The input rule](clock.md) uses the measured lift and its actual
geometric motions to supply the matrix and launch amplitudes.
No copy of \(H\) acts in the physical evolution, and there is no
additional logical register in the output.

## Physical operations

The physical space is \(L^2(\mathbb R_x)\otimes\mathbb C^{m^2}\),
where \(m\) is even. Digit positions are \(y_j=j/m\),
\(-m^2/2\le j<m^2/2\), with cyclic indexing. Put \(h=1/m\).
For \(a,b\in h\mathbb Z\) set
\[
  (\mathsf T_a v)(x,j)=v(x-a,j-ma),\qquad
  (\mathsf Z_b v)(x,j)=e^{2\pi i b(x-y_j)}v(x,j).                 \tag{1}
\]
The real commutator is \(e^{-2\pi i ab}\), the digit commutator
its inverse. Wrapping changes \(b y_j\) by an integer. The
full operators commute exactly for the entire indicated grid.
For any finite set of rational displacements take \(m\) a
multiple of their denominators. Every fixed rational pair is
eventually included on a divisibility sequence. We test
invariance on bounded displacements, with increasing bounds
allowed in the schedule below.

The physical evolution, chosen independently of \(H\), is
\[
 \mathsf U_t=S_t\otimes e^{tG_m},\qquad
 (S_t f)(x)=e^{-t/2}f(e^{-t}x),\qquad
 G_m=-\tfrac12(YD_h+D_hY),\quad
 (D_h v)_j=(v_{j+1}-v_{j-1})/(2h),                               \tag{2}
\]
where \(Y=\operatorname{diag}(y_j)\). Since \(D_h\) is
skew-adjoint this is an exact continuous unitary group at each
finite size. The digit generator has norm at most \(m^2/2\)
and couples only cyclic neighbors. It approximates squeezing
on the occupied digit states. We assert no exact continuous
automorphism of a finite Pauli group.

## An intermediate isometry with two real variables

Choose smooth real unit bumps \(w,g\) supported in \((0,1)\).
Use \(C_w=\|w'\|_2,\ C_j=\|g^{(j)}\|_2\) for \(j=1,2,3\).
A fixed sufficiently smooth compact spline also works. Let
\(R,L\ge1,\ 0<\lambda\le1\). On \(x>0\) put
\[
 s=\log x,\quad u=(y-x)/x,\quad
 w_L(s)=L^{-1/2}w((s-\log R)/L),\qquad
 g_j(u)=\sqrt{d/\lambda}\,g(du/\lambda-j),\quad 0\le j<d.
\]
Write \(J\) for the map from \(\mathbb C^d\) to \(L^2(dx\,dy)\)
\[
       (Jv)(x,y)=x^{-1} w_L(s)\sum_{j=0}^{d-1}
                           (e^{-isH}v)_j g_j(u) ,                 \tag{3}
\]
zero for \(x\le0\). Since \(dx\,dy=x^2ds\,du\) and the \(g_j\)
are orthonormal, this is an isometry. The coordinates live in
disjoint thin strips of the ratio \(u\). Along the diagonal the
center position is large and slowly varying. Across it the two
positions are close, including at the largest occupied scale.

Let \(S_t^{(2)}=S_t\otimes S_t\) on the two real variables. It
shifts \(s\) by \(t\), leaves \(u\) unchanged, and cancels the
prefactor exactly. Thus
\[
     \|S_t^{(2)}J-Je^{itH}\|
       =\|w_L(\cdot-t)-w_L\|_2\le C_w |t|/L .                    \tag{4}
\]
The sign in (3) matters. The entire logical motion in (4) comes
from the shift of the prepared state. Translation of both real
variables by \(a\) has error at most \(|a|D\) on \(J\), where
\[
 D=\frac{1+C_w/L+\|H\|+dC_1}{R}.
\]
Indeed \(\partial_x+\partial_y=x^{-1}(\partial_s-u\partial_u)\)
on functions of \(s,u\). Differentiate the prefactor too, and
use \(0\le u\le\lambda\) on every strip. Multiplication by
\(e^{2\pi i b(x-y)}\) costs at most \(2\pi|b|\lambda R e^L\).
The separate estimates, for unit inputs, are
\[
 \begin{split}
 \|\partial_y^j Jv\|_2&\le C_j(d/(R\lambda))^j,\quad j=1,2,3,\\
 \|\partial_x Jv\|_2&\le D+C_1d/(R\lambda),\qquad
 \|x Jv\|_2\le R e^L .                                          \tag{5}
 \end{split}
\]
All bounds use the norm of the **whole** vector of strip
coefficients. The dimension introduces no extra factor from
adding the strips.

## Compression to finite digits

Fix a time horizon \(T>0\) and a displacement bound \(A\ge1\)
for \(|a|,|b|\). Put
\[
   Y_*=(1+\lambda)R e^{L+T},\qquad
   B_j=C_j(e^T d/(R\lambda))^j,\qquad
   Y_*+A+3h<m/2 .                                               \tag{6}
\]
Project the \(y\)-variable to normalized cell integrals
\((P f)_j=h^{-1/2}\int_{y_j-h/2}^{y_j+h/2}f(y)\,dy\)
on the listed digits. Use \(P\) also for \(I\otimes P\).
By (6) there are no boundary or wrap errors on \(S_t^{(2)}J\)
for \(|t|\le T\), including neighboring cells and the translations
in (1). Set
\[
 \rho=h B_1<1,\quad \epsilon_0=1-\sqrt{1-\rho^2},\qquad
 W=PJ,\qquad V=W(W^*W)^{-1/2}.
\]
On each cell the squared error from its average is at most
\(h^2\) times the integral of the squared derivative. This follows
by integrating differences and Cauchy–Schwarz. Thus
\((1-\rho^2)I\le W^*W\le I\), so \(V\) is an exact isometry
with \(\|V-W\|\le\epsilon_0\). This last small normalization
uses only the prepared wave functions.

The cell map commutes with the paired translations on these
supports. The phase at the cell center differs from the phase
within by at most \(\pi |b|h\). We obtain
\[
 \begin{split}
 \|(\mathsf T_a-I)V\|&\le |a|D+2\epsilon_0,\\
 \|(\mathsf Z_b-I)V\|&\le 2\pi|b|\lambda R e^L+
                                  \pi|b|h+2\epsilon_0 .           \tag{7}
 \end{split}
\]
The sum bounds a joint product residual. These estimates concern
ordinary normalized states, without a change of physical norm.

## Time error and leakage

The real digit generator is \(G=-y\partial_y-1/2\). For any
occupied smooth \(f\) with the margin in (6),
\[
 \|(G_mP-PG)f\|\le
  (Y_*+2h)h^2\|f'''\|/6+h\|f'\|/2+h^2\|f''\|/4 .                \tag{8}
\]
To see this, write \(G_m=-YD_h-[D_h,Y]/2\). On these supports
the commutator is the average of the two neighboring shifts.
Its difference from identity has norm on \(P f\) at most
\(h^2\|f''\|/2\) by the integral second difference. The centered
derivative commutes with the cell integral and differs from the
exact derivative by at most \(h^2\|f'''\|/6\) in \(L^2\).
The factor \(Y\) on the difference costs \(Y_*+2h\).
Replacing \(y\) by the cell center beside the first derivative
costs \(h\|f'\|/2\). All three arguments extend to an additional
Hilbert-valued variable.

On \(S_t^{(2)}J\) the derivatives in (8) are bounded by \(B_j\).
Let \(D_{\rm err}\) denote the numerical right side of
(8) with these bounds.
Integrate the derivative of
\(\mathsf U_{t-s}P S_s^{(2)}J\) between zero and \(t\).
The first-coordinate generator cancels, leaving (8) in the
second coordinate. Unitarity gives a cost at most
\(|t|D_{\rm err}\), in either time direction. With (4) this proves
\[
 \boxed{\quad
 \sup_{|t|\le T}\|\mathsf U_t V-Ve^{itH}\|
       \le \Delta:=2\epsilon_0+T(C_w/L+D_{\rm err}) .\quad}      \tag{9}
\]
This is an operator norm bound on the entire encoded space.
It bounds both leakage \(\|(I-VV^*)\mathsf U_tV\|\) and
the error of every matrix element on ordinary unit vectors.
Residuals in (7) on evolved states increase by at most \(2\Delta\).

At doubling, on each encoded input,
\(\mathsf U_{\log 2}\mathsf Z_1\mathsf U_{-\log 2}\) and
\(\mathsf Z_{1/2}\) differ by at most the sum of their two
stabilizer bounds plus \(2\Delta\), for \(T\ge\log 2\).
Exactly on the full physical space, \(\mathsf T_1\) and
\(\mathsf Z_{1/2}\) commute. Their real factors anticommute,
and so do their digit factors. The extra digit operation is
essential to the cancellation in [the primitive-grid test](../10-lift-tests/bounds.md#1-doubling-and-the-grid-obstruction).

## Energy and an explicit choice of resources

In cycles take \(p_x=-i\partial_x/(2\pi)\), so the real oscillator
number is \(N=\pi(x^2+p_x^2)-1/2\). On each unit vector, uniformly
for \(|t|\le T\),
\[
 \langle N\rangle_{\mathsf U_t Vv}+\tfrac12
 \le\frac{\pi e^{2T}}{1-\rho^2}
       \left[(R e^L)^2+
         \frac{(D+C_1 d/(R\lambda))^2}{4\pi^2}\right].             \tag{10}
\]
This follows from (5), the inverse square root norm and the exact
real squeeze. The finite register uses \(m^2\) levels. If its
levels are counted by the integers from zero, its mean level is
at most \(m^2-1\). No fixed-energy limit is asserted.

For example, for \(0<\epsilon<1\) take
\[
 \begin{split}
 L&=1+4TC_w/\epsilon,\quad
 R=1+4A(1+C_w+\|H\|+d C_1)/\epsilon,\\
 \lambda&=\epsilon/(8\pi A R e^L),\\
 M_*&=1+2(Y_*+A+3)+
     8(1+T)\{1+\pi A+B_1+B_2+(Y_*+2)B_3\}/\epsilon .
 \end{split}
\]
Choose the smallest multiple of 2 and the requested denominators
at least \(M_*\) for \(m\). Then (6) holds, \(\rho\le\epsilon/8\)
and \(\epsilon_0\le\rho^2\). Using \(h^2\le h\) in (8) gives
\(TD_{\rm err}\le\epsilon/8\). The two residuals in (7) and
(9) are each below \(\epsilon\). This is an upper bound with
exponential cost in \(T/\epsilon\), before any growth of the
logical matrix. The energy obstruction in [the lower bound](cost.md)
explains part of that cost.

The states need not be Gaussian. They use continuous state
preparation (3), a finite number of cell integrals and a finite
unitary group. The result gives no efficient preparation circuit
or recovery from physical noise.
