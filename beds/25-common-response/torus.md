# A scalar can only pay for an absolutely summable change

Here is a strengthening of [Bed 24's negative-wave argument](../24-fixed-conductor/rigidity.md).
The scalar is arbitrary. Different powers of the same prime may
change independently, with either complex phase. A positive offset
can hide errors from individual short waves. We show that its
total budget on a fixed harmonic, summed over **all** primes, is
finite.

## Hypotheses and result

Use [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
for a primitive Dirichlet character \(\chi\), including zeta with
both pole terms. Assume the zero line for this **reference**
function. In [the conductor-one application](zeta.md) this
premise is derived before invoking this result. Allow the following
changes in the candidate.

* Add \(b\in\mathbb R\) times the ordinary inner product.
* Replace \(\chi(p^r)\) by bounded complex \(C_{p,r}\), with
  the conjugate replacement in the reverse direction.

For \(n=p^r\) put \(a_n=(\chi(n)-C_{p,r})(\log p)/\sqrt n\),
zero elsewhere. Suppose for some \(\delta>0\)
\[
                 \sum_{M\le n<2M}|a_n|^2\ll M^{-\delta}
                         \qquad (M\ge2).                         \tag{1}
\]
Logarithmic factors can be absorbed by decreasing \(\delta\).
Positivity on all smooth compact waves implies
\[
 b\ \ge\ \sum_p\max_{|z|=1}
                \left(-2\Re\sum_{r\ge1}a_{p^r}z^r\right)
       \ \ge\ \sum_p\sup_{r\ge1}|a_{p^r}| .                       \tag{2}
\]
Consequently \(\sum_n|a_n|<\infty\). Under (1) the first inequality
of (2) is also sufficient for positivity. If, in addition, the
candidate has pure point translation spectrum, then
\(b=0\) and \(C_{p,r}=\chi(p^r)\) for every \(p,r\).

## From wave positivity to a nonnegative function on the torus

On the product of the prime circles with independent uniform
phases \(z_p\), define
\[
 P_m=b+2\Re\sum_{p^r\le m}a_{p^r} z_p^r,\qquad P=\lim_m P_m
                            \quad\text{in } L^2.
\]
Orthogonality and (1) give this limit. Evaluation of a finite
polynomial at \(z_p=e^{-ix\log p}\) is denoted by \(P_m(x)\).
No evaluation of the infinite \(L^2\) function on that trajectory
is required. Let \(\nu\) be the zero measure with orders of the
reference function. For every smooth log wave \(v\) supported
on an interval of length at most \(\log N\),
\[
  2\pi E_{\rm cand}(v,v)=
           2\pi\int |\widehat v|^2d\nu+
                     \int |\widehat v(x)|^2P_N(x)\,dx .           \tag{3}
\]
This follows by Fourier inversion. Both pole terms cancel between
the two forms in the zeta case.

We prove \(P\ge0\) almost everywhere. We include the details of
the passage because positivity of the original form by itself
does not allow discarding the zero measure in (3).

Fix \(0<\delta<1\) as in (1), reducing it if necessary, and
\(1<l<A<1/(1-\delta)\). Put \(N=T^A\), truncating at the integer
part where needed. For every interval \(I\) of length \(T\),
the mean square of any subsum of a dyadic block of the complex
exponential series on \(I\) is
\(\ll (1+M/T)\sum_{M\le n<2M}|a_n|^2\). Indeed, majorize the
interval by a constant times a squared sinc of width \(10(T+M)\).
Only the diagonal survives by the separation \(1/(2M)\) of the
logarithms. The dyadic bounds on the root mean square sum to
\[
 \sum_{M\ \mathrm{dyadic},\ m/2<M\le N}
    O(M^{-\delta/2}+T^{-1/2}M^{(1-\delta)/2})
       = O(m^{-\delta/2})+o(1).
\]
Thus
\[
 \lim_{m\to\infty}\limsup_{T\to\infty}\ 
 \sup_{|I|=T} T^{-1/2}\|P_N-P_m\|_{L^2(I)}=0 .                   \tag{4}
\]
The full \(P_N\) also has uniformly bounded root mean square.

For fixed finite coordinates the time average on \([0,T]\) and
the ordinate average \(2\pi\nu|_{[0,T]}/(T\log T)\) both converge
weakly on the torus to uniform measure. For the first use unique
factorization on each monomial. For the second use
[Bed 24 (7)](../24-fixed-conductor/rigidity.md#2-a-region-where-a-fixed-partial-sum-is-negative).
For clarity, smoothing the interval indicator by a fixed
nonnegative Schwartz kernel of integral one and smooth compact
Fourier support costs \(O(\log(2+T))\) by the unit-interval
zero count. Multiply the smoothed function by a fixed monomial.
Its inverse transform is supported on a fixed compact set and
is \(O(T)\). The explicit formula costs \(O(T)\) for all prime
terms together and also for the two pole terms at conductor one.
The archimedean density is \((\log(2+|x|)+O(1))/(2\pi)\) in
either parity. Its main integral is \(T\log T/(2\pi)+O(T)\)
on the constant monomial and \(O(T)\) otherwise by integration
by parts. Uniform approximation gives the assertion.

If \(P\) has a negative part of positive measure, there are
\(s>0\) and \(q_0>0\) so for all sufficiently large fixed \(m\),
\(q=\Pr(P_m\le-s)\ge q_0\) by \(L^2\) convergence. If all
\(a_n=0\), take a short wave, translate its Fourier modulation
through a region between reference ordinates, and concentrate
there by widening its log support. A negative scalar fails (3)
in the limit. Equivalently the construction below works with
\(S=[0,T]\) and all internal zeros selected when \(P=b<0\).
Otherwise take \(m\) beyond a nonzero coefficient. Nonconstant
finite trigonometric polynomials have null level sets by slicing
and the polynomial root bound. Choose \(\eta>0\) so
\(q'=\Pr(P_m\le-s+\eta)\le (1+(l-1)/2)q\).

Let \(S=\{x\in[0,T]:P_m(x)\le-s\}\). Select the ordinates in
\([0,T]\) with \(P_m(x)\le-s+\eta\). There are at most
\((q'+o(1))T\log T/(2\pi)\) distinct selections. In the space
spanned by \(e^{2\pi ikx/T}\) for \(0\le k<D=\lfloor lT\log T/(2\pi)\rfloor\)
impose vanishing there. With an orthonormal basis \(u_j\) of
the kernel for \(dx/T\) put \(R=D^{-1}\sum_j|u_j|^2\).
Then \(0\le R\le1\) by completing the basis, and the total lost
dimension implies
\[
 T^{-1}\int_S R\ge q-q'/l-o(1)\ge q_0(l-1)/(2l)-o(1).
\]
Smooth \({\bf1}_S\) by convolution with \(H K(Hx)\), where
\(H=(A-l)\log T\) and \(K\) of integral one is the squared
transform of a smooth wave supported on a unit interval.
Call the result \(W\). The nonnegative test \(h=WR\) is a
positive mixture of squared transforms in (3), since multiplication
by \(u_j\) extends the support length by at most \(2\pi(D-1)/T\).

For fixed \(m\), \(\|W-{\bf1}_S\|_1=o(T)\) by the null level
set and concentration at shifts \(<H^{-1/2}\). Unselected
internal zeros are a fixed positive distance from \(S\) because
\(P_m'\) is bounded. Their integral costs \(o(T)\) by arbitrary
Schwartz decay in \(H\). External zeros cost \(O(\log(2+T))\)
by the unit-interval count and the tail bound
\(W\ll_j(1+H\operatorname{dist}(x,[0,T]))^{-j}\). Thus
\(\int h\,d\nu=o(T)\). The integral of \(hP_m\) on \([0,T]\)
is at most \(-Ts q_0(l-1)/(2l)+o(T)\). Choose \(m\) large
enough in (4) that the substitution of \(P_N\) here costs less
than half the leading saving by Cauchy–Schwarz. This choice uses
only \(s,q_0,l\) and (4), before fixing \(\eta\) and taking \(T\)
large. Outside \([0,T]\) the integral of \(h|P_N|\) is \(o(T)\)
by the uniform mean square and the same tail bound on successive
intervals of length \(T\). This contradicts (3) and proves the
required positivity on the torus.

## Independent prime coordinates force absolute convergence

Condition \(P\) on any **finite** set of prime coordinates.
The result is the continuous function
\(b+\sum_{p\ \mathrm{selected}} f_p(z_p)\) with
\(f_p(z)=2\Re\sum_r a_{p^r}z^r\), since each individual series
converges absolutely and all other coordinates have mean zero.
It is nonnegative everywhere by full support. Choose all the
minimizers independently. This gives
\(b\ge\sum_{p\ \mathrm{selected}} b_p\) with \(b_p=-\min f_p\ge0\).
The nonnegative function \(b_p+f_p\) has mean \(b_p\), hence
every nonconstant Fourier coefficient has modulus at most \(b_p\).
This proves (2) by increasing the finite set.

In particular the first and second powers have absolutely summable
coefficients. The remaining powers cost at most a constant times
\(\sum_p(\log p)p^{-3/2}/(1-p^{-1/2})<\infty\) by boundedness.
Now \(P_\infty(x)=b+\sum_p f_p(e^{-ix\log p})\) converges uniformly.
The first inequality of (2) makes it nonnegative, giving sufficiency
directly in (3). The difference from the reference spectral
measure is exactly \(P_\infty(x)dx/(2\pi)\).

Finally, if both translation spectra are pure point, every mixed
correlation difference is an absolutely convergent exponential
series. Fourier inversion and integrability of the product of
the two transformed tests show this difference tends to zero
at large times. Averaging against each frequency forces every
coefficient to vanish. Consequently \(P_\infty=0\) by ordinary
Fourier uniqueness applied to the correlation of one nonzero
wave, whose transform has isolated zeros. Taking time means with
each prime-power exponential now forces \(b=a_n=0\) for all
\(n\). This last step needs no bound on the number of candidate
energies.
