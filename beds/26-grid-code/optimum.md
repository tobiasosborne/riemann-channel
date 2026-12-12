# The sharp leading exponential cost with one translation constraint

Fix a nonzero finite-dimensional Hermitian clock \(H\) (the zero
matrix on a nonzero space works too), a horizon \(T>0\), and a
displacement bound \(A\ge1\). Use ordinary physical state norm.
Allow isometries \(V\) into one oscillator and \(D\) digit levels,
a product evolution \(S_t\otimes U^{\rm dig}_t\) with the literal
real squeeze of [equation (2)](realization.md#physical-operations),
and paired displacement constraints as in (1) on an even grid
\(m\), \(D=m^2\). The grid may be required to include any fixed
finite set of rational steps. Require
\[
 \sup_{|t|\le T}\|(S_t\otimes U^{\rm dig}_t)V-Ve^{itH}\|
 \le\epsilon,\qquad
 \max_{|a|,|b|\le A}\{\|(\mathsf T_a-I)V\|,\|(\mathsf Z_b-I)V\|\}
 \le\epsilon,                                                     \tag{15}
\]
where the maximum uses all grid steps in the range. Let \(E\)
be the worst mean real excitation **plus one half** on unit
encoded inputs throughout the time interval. For the infimum
over such schemes we obtain
\[
 \boxed{\quad
  \lim_{\epsilon\downarrow0}\epsilon\log\inf E
   =\lim_{\epsilon\downarrow0}\epsilon\log\inf(E+D)
   =2\pi T .\quad}                                               \tag{16}
\]
The logarithm is natural. The second cost counts oscillator
excitation and register **levels**. It does not count circuit
size, bit complexity of a coupling or preparation energy. The
clock is fixed for this asymptotic. The result is a statement
about uniform state-norm simulation of a finite clock. The
weaker scalar matrix-element problem on a short list of
packets may have a different price.

## Lower bound from log position

Pick any normalized eigenvector and let \(\psi\) be its encoded
state. Only the time \(T\) and the unit translation in (15) are
needed. The digit operations here can be arbitrary unitaries.
Write \(a_j\) for the norm of \(\psi\) on
\([j-1/2,j+1/2)\) in real position, including all digits.
The reverse triangle inequality on each interval gives
\[
 \sum_j(a_j-a_{j-1})^2\le\epsilon^2,\qquad
 a_0^2\le\sum_{j\le0}|a_j-a_{j-1}|(a_j+a_{j-1})\le2\epsilon .
\]
The estimate is phase independent. Define the nonnegative unit
function
\[
 f(s)=e^{s/2}
       \big(\|\psi(e^s)\|_{\rm dig}^2+\|\psi(-e^s)\|_{\rm dig}^2\big)^{1/2}.
\]
Time \(T\) translates this magnitude by \(T\) in \(s\).
The eigenvector changes only by a phase under the target motion,
so \(\|f(\cdot-T)-f\|_2\le\epsilon\). In addition
\[
 \int_{-\infty}^{-\log2} f^2\le2\epsilon,\qquad
 \int e^{2s} f(s)^2ds\le E/\pi .
\]

Let \(s_0=-\log2\), \(L_0=\epsilon^{-3/4}\).
Take a cutoff \(\phi\) that is zero below \(s_0-L_0\),
linear up to one at \(s_0\) and constant one thereafter. Then
\[
 \|(\phi f)(\cdot-T)-\phi f\|
 \le\epsilon+\frac{T}{L_0}\sqrt{2\epsilon}
 =\epsilon+o(\epsilon).
\]
Indeed in the commutator use
\((\phi(s-T)-\phi(s))f(s-T)\), which can only involve
\(s-T<s_0\). A sharp cutoff at the lower end would cost too
much. Now cut off sharply above
\(s_1=\tfrac12\log(E/\pi)+2\log(1/\epsilon)\).
This removes norm at most \(\epsilon^2\), adding at most
\(2\epsilon^2\) to the translation error. The resulting \(g\)
has norm \(1-o(1)\), and a support interval of length
\[
           W=\tfrac12\log E+o(1/\epsilon).
\]
The additive error here is uniform over schemes.

For a function supported on an interval of length \(W\), write
\(s=x+jT\), \(0\le x<T\). Each sequence at fixed \(x\) has at
most \(n=\lfloor W/T\rfloor+1\) consecutive available sites.
The interval difference operator with zero boundaries has least
squared singular value \(4\sin^2(\pi/(2(n+1)))\), by the sine
vectors on the \(n\) sites. Integrating their bound gives
\[
  \epsilon+o(\epsilon)\ \ge\ \|g(\cdot-T)-g\|
           \ \ge\ 2\sin\left(\frac{\pi}{2(n+1)}\right)\|g\| .
\]
Thus \(n\to\infty\), \(\liminf\epsilon W\ge\pi T\) and
\(\liminf\epsilon\log E\ge 2\pi T\). The estimate is independent
of both digit and logical dimension.

## Upper bound for the real excitation

Use (3) with \(w(s)=\sqrt2\sin(\pi s)\) on the unit interval,
zero outside. Only its first weak derivative is needed in
(4)–(5), so \(C_w=\pi\) is admissible. For instance one can
justify the estimates by approximation in \(H^1_0(0,1)\).
Keep a fixed smooth unit strip bump of compact support. Set
\[
 L=\frac{\pi T}{\epsilon(1-\sqrt\epsilon)},\qquad
 R=\epsilon^{-2},\qquad
 \lambda=\epsilon^2 e^{-L}/R .
\]
For \(H,d,T,A\) fixed, both displacement errors before
discretization are \(O(\epsilon^2)\). The continuous motion
error is at most \(\epsilon(1-\sqrt\epsilon)\). The energy
bound (10) has logarithm at most \(2L+O(\log(1/\epsilon))\)
if \(\rho=o(1)\). Taking the grid sufficiently fine in (8)
proves the upper bound for \(E\) alone. The following improvement
also controls the level count.

## Increasing the order of the digit derivative

For each **fixed** integer \(r\ge1\), replace \(D_h\) in (2) by
\[
 D_{h,r}=h^{-1}\sum_{l=-r}^r c_l \mathcal S_l,\qquad
 (\mathcal S_l v)_j=v_{j+l},\quad
 \sum_l c_l l^k={\bf1}_{k=1}\quad(0\le k\le 2r).
\]
The coefficients exist uniquely by interpolation on distinct
integer nodes. Symmetry gives \(c_{-l}=-c_l\), so the new
\(G_{m,r}=-(YD_{h,r}+D_{h,r}Y)/2\) is still skew-adjoint,
with a continuous unitary group. All coefficients are independent
of \(H\). Increase the margin in (6) to \((r+2)h\) in place
of \(3h\). Put \(B_j=\|g_{\rm strip}^{(j)}\|_2(e^T d/(R\lambda))^j\)
for any derivative order, using the fixed smooth strip bump.

On the occupied functions the analogue of (8) costs at most
\[
  C_r\big[(Y_*+(r+1)h)h^{2r} B_{2r+1}
                   +h B_1+h^{2r}B_{2r}\big].                    \tag{17}
\]
Indeed the shifts commute with cell integration away from wrap.
Taylor's formula in \(L^2\) for each translation through
degree \(2r\) gives the derivative error at cost
\(h^{2r}\|f^{(2r+1)}\|\sum_l |c_l||l|^{2r+1}/(2r+1)!\).
The commutator is \(\sum l c_l\mathcal S_l\) on the relevant
sites. Its constant term is identity and moments of orders
1 through \(2r-1\) vanish. The same Taylor bound through
degree \(2r-1\) gives the last term of (17). The cell centering
error is unchanged. The unitary integration argument of (9)
still applies.

Choose the least permitted multiple of the fixed denominators
and 2 at least
\[
                \epsilon^{-10}\exp((1+1/r)L)
\]
for \(m\). The increased margin holds eventually. Since
\(Y_*=O(\epsilon^{-2} e^L)\) and
\(B_j=O_j(\epsilon^{-2j}e^{jL})\), the first term of (17)
is \(O_r(\epsilon^{16r-4})\). The other two terms and
\(\rho\) are \(o(\epsilon^2)\). Thus (15) holds for all
sufficiently small \(\epsilon\). The same leading rate allows
the grid to contain a growing set of rationals whenever the log
of the required common multiple is \(o(1/\epsilon)\).
We have
\[
 \limsup_{\epsilon\downarrow0}\epsilon\log\inf(E+D)
                       \le 2\pi T(1+1/r).
\]
This holds for every fixed \(r\). Taking the infimum of these
upper bounds proves (16). No uniform Taylor constant as
\(r\to\infty\) is needed.

For the original horizon \(T=\log3\), the constant in (16)
is \(6.90278\ldots\). This leading asymptotic is not a
finite-tolerance estimate. The explicit estimates (7)–(10)
remain available at a specified tolerance.
