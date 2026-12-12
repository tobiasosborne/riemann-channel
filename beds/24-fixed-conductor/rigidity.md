# Removing ordinary zeros from a positive test

## Statement

Take the odd character modulo 5 with \(\chi(2)=i\). Use the
[log waves of Bed 09](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
and [Bed 20's notation](../20-prime-rigidity/counterexample.md#2-a-real-space-of-tests)
for the form \(E_{b,c}\). In particular
\[
 A(x)=\log(5/\pi)+\Re\psi(3/4+ix/2),\qquad
 \widehat v(x)=\int v(y)e^{ixy}\,dy .
\]
There is one real multiplier \(c_p\) on all powers of \(p\ne5\).

**Theorem.** Assume GRH for this one ordinary character. Suppose
\(E_{0,c}\) is nonnegative on smooth compact waves. If for some
\(\delta>0\)
\[
               \sum_{p\le X,\ p\ne5}|1-c_p|^2
                     \ll X^{1-\delta},                             \tag{1}
\]
then \(c_p=1\) for every \(p\ne5\). In particular this covers a deviation
\(O(p^{-\alpha})\) for any \(\alpha>0\), and bounded deviations supported
on \(O(X^{1-\delta})\) primes through \(X\). Neither compact resolvent,
integrality, a sign constraint on \(c_p\), nor a uniform upper bound
is needed.

We prove the stronger assertion that a nonzero deviation in (1)
produces a **negative** test. It can be taken to be the squared
modulus of the transform of a wave on an interval of length at most
\(a\log T\), for all sufficiently large \(T\), whenever
\[
                         1<a<1/(1-\delta).                         \tag{2}
\]
We may decrease \(\delta\) so that \(0<\delta<1\). The lower endpoint
in (2) comes from the number of ordinary zeros. The upper endpoint
comes from separating the prime power frequencies on an interval of
length \(T\).

## 1. What a finite frequency window measures

Write \(\nu=\sum_\gamma m_\gamma\delta_\gamma\) for the ordinary
zero measure. Here \(m_\gamma\) is the order, and GRH is used in
[Bed 09 (4)](../09-dilation/dilation.md#2-where-the-assumption-enters).
For a prime power \(n=p^r\), put
\[
 a_n=(1-c_p)\chi(p)^r\frac{\log p}{\sqrt n},\qquad
 F_N(x)=2\Re\sum_{n\le N}a_n e^{-ix\log n},
\]
with zero coefficients at powers of 5 and elsewhere. For
\(h=|\widehat v|^2\) and a wave supported on an interval of length
at most \(\log N\),
\[
             2\pi E_{0,c}(v,v)
            =2\pi\int h\,d\nu+\int h(x)F_N(x)\,dx .               \tag{3}
\]
Indeed the inverse transform of \(h\) vanishes outside that length.
The forward coefficient in the second integral has the character
\(\chi(p)^r\), by the sign convention in Bed 20. Both sides can also
be summed or integrated over families of such squared transforms.
All families used below have finitely many components and a bounded
parameter interval for each fixed \(T\).

For dyadic \(M\ge2\), (1) gives
\[
         \sum_{M\le n<2M}|a_n|^2\ll M^{-\delta}\log^3(2M).
                                                                    \tag{4}
\]
For each exponent \(r\) apply (1) through \((2M)^{1/r}\), bound
\((\log p)^2/n\) by \(\log^2(2M)/M\) and sum over \(O(\log(2M))\)
exponents. In particular \(B^2=2\sum_n|a_n|^2\) is finite.

For every interval \(I\) of length \(T\ge1\) and every subset of
a dyadic block,
\[
  \frac1T\int_I\left|\sum_{n\in S}a_n e^{-ix\log n}\right|^2dx
             \ll (1+M/T)\sum_{n\in S}|a_n|^2 .                    \tag{5}
\]
To see this, majorize the interval by a constant times
\((\sin((x-x_I)/L)/((x-x_I)/L))^2\), where \(x_I\) is its center
and \(L=10(T+M)\). Its Fourier support lies in \([-2/L,2/L]\).
Distinct frequencies in the block differ by at least \(1/(2M)\),
so only diagonal terms survive integration, at cost \(O(L)\).

Take \(N=T^a\), using the integer part in the sum. By (4), (5)
and the triangle inequality in \(L^2\),
\[
 \lim_{m\to\infty}\limsup_{T\to\infty}
 \sup_{|I|=T}
 \left(\frac1T\int_I|F_{T^a}-F_m|^2\right)^{1/2}=0 .              \tag{6}
\]
Indeed the dyadic costs are bounded by a constant times
\[
 (\log(2M))^{3/2}
 \left(M^{-\delta/2}+T^{-1/2}M^{(1-\delta)/2}\right).
\]
The first series has a vanishing tail, and the second sum through
\(T^a\) is \(O((\log T)^{3/2}T^{(a(1-\delta)-1)/2})=o(1)\).
These bounds also give a uniform bound on the normalized \(L^2\)
norms of \(F_{T^a}\) over all such intervals.

## 2. A region where a fixed partial sum is negative

Let \(\mathbb E\) denote the mean over \([0,T]\) as \(T\to\infty\)
of a continuous function of finitely many prime phases
\(e^{-ix\log p}\). This equals the uniform torus mean. Indeed a
nonconstant monomial has nonzero frequency by unique factorization,
and trigonometric polynomials approximate continuous functions
uniformly. The same mean holds with respect to the ordinary zeros
in the following normalization,
\[
        \frac{2\pi}{T\log T}\int_{[0,T]} W\,d\nu
                          \longrightarrow \mathbb E W .             \tag{7}
\]
Here is a short proof from the same explicit formula. Smooth the
interval indicator by convolution with a nonnegative Schwartz
kernel of integral one and smooth compact inverse transform. Its
difference from the indicator is bounded by
\(C_j(1+\operatorname{dist}(x,\{0,T\}))^{-j}\). This costs
\(O(\log(2+T))\) in the zero integral by the ordinary unit interval
count \(\nu([x,x+1])\ll\log(2+|x|)\). For a fixed monomial multiply
the smoothed indicator by \(e^{i\lambda x}\). The Fourier support
stays in a fixed bounded interval, so all prime terms together
cost \(O_\lambda(T)\). The archimedean integral with \(A(x)\)
equals \(T\log T+O(T)\) at zero frequency and \(O_\lambda(T)\)
otherwise, by \(A(x)=\log(2+|x|)+O(1)\) and integration by parts.
The formula for this test follows by integrating modulated
squared transforms and polarizing, choosing the kernel itself as
a normalized squared transform. This proves (7) for monomials
and then for continuous functions by uniform approximation.
It also proves (7) for regions with boundary of torus measure
zero by continuous upper and lower bounds.

Suppose \(d=|a_{n_0}|>0\). For each \(m\ge n_0\) write \(P=F_m\).
The coefficient at \(n_0\) gives \(\mathbb E |P|\ge d\), while
\(\mathbb E P=0\) and \(\mathbb E P^2\le B^2\). Thus
\(\mathbb E P_-\ge d/2\), where \(P_-=\max(-P,0)\). Put
\(s=d/4\). Cauchy–Schwarz gives
\[
       q=\Pr(P\le-s)\ge q_0=\frac{d^2}{16 B^2}>0 .               \tag{8}
\]
Level sets of \(P\) have measure zero. A nonzero trigonometric
polynomial has zero set of measure zero by induction on the
number of variables, applying the one variable root bound to
the sections where some coefficient is nonzero. Apply this to
\(P\) minus each level.

## 3. A nonnegative polynomial vanishing at selected zeros

Choose \(1<l<a\). With \(m\) fixed, take \(0<\eta<s/2\) small
enough that
\[
      q'=\Pr(P\le-s+\eta)\le (1+(l-1)/2)q .
\]
Select all distinct ordinary ordinates in \([0,T]\) where
\(P\le-s+\eta\). By (7) their number \(J\) satisfies
\[
               J\le(q'+o(1))T\log T/(2\pi) .
\]
Counting with orders on the right is harmless. Set
\(D=\lfloor lT\log T/(2\pi)\rfloor\). In the space of
trigonometric polynomials spanned by \(e^{2\pi i kx/T}\),
\(0\le k<D\), use the norm from \(dx/T\) on \([0,T]\).
Imposing vanishing at all selected ordinates costs at most
\(J\) dimensions. For an orthonormal basis \((u_j)\) of the
remaining space let
\[
                     R(x)=D^{-1}\sum_j |u_j(x)|^2 .
\]
Completing the basis gives \(0\le R\le1\) everywhere. Moreover
\[
                  \frac1T\int_0^T(1-R)\,dx\le J/D .                \tag{9}
\]
This estimate has no separation or conditioning hypothesis on
the zeros.

Write \(S=\{x\in[0,T]\mid P(x)\le-s\}\). Its length is
\((q+o(1))T\). Hence
\[
       \frac1T\int_S R\,dx
       \ge q-q'/l-o(1)\ge q_0(l-1)/(2l)-o(1).                    \tag{10}
\]
The important count is local to the negative region. Imposing
every ordinary zero in the full interval could lose the whole
region in (9).

## 4. A compact wave detects the deficit

Choose \(K\ge0\) Schwartz of integral one, a squared transform
of a smooth wave supported on an interval of length one. Set
\[
   H=(a-l)\log T,\qquad K_H(x)=H K(Hx),\qquad
   W={\bf1}_S*K_H,\qquad h=WR .
\]
Then \(0\le W\le1\). The test \(h\) is an integral over \(y\in S\)
of a finite sum of squared transforms, with factors
\(K_H(x-y)|u_j(x)|^2/D\). Multiplying by \(u_j\) translates the
underlying smooth wave by shifts from 0 to \(2\pi(D-1)/T\). Thus
every component is supported on an interval of length at most
\(a\log T\), as required in (3).

For fixed \(m\) one has
\[
             \|W-{\bf1}_S\|_1=o(T),\qquad
                       \int h\,d\nu=o(T).                          \tag{11}
\]
For the first estimate, a translation by at most \(H^{-1/2}\)
can change membership only near the endpoints or within
\(\|P'\|_\infty H^{-1/2}\) of the level \(-s\). The latter set
has relative length tending to zero by the torus mean and the
zero measure of the level set. The longer translations cost at
most \(2T\int_{|v|>\sqrt H} K(v)\,dv\).

For the second estimate, selected zeros contribute nothing.
Every other zero in \([0,T]\) is at distance at least
\(\eta/\|P'\|_\infty\) from \(S\), so \(W\ll_{m,j}H^{-j}\)
there for every \(j\). Sum using the ordinary zero count. Outside
\([0,T]\) the bound
\(W(x)\ll_j(1+H\operatorname{dist}(x,[0,T]))^{-j}\) and the
unit interval count give \(O(\log(2+T))\). This proves (11).

Finally \(\|h\|_2\le\sqrt T\), since \(0\le h\le W\le1\) and
\(\int W=|S|\). On \([0,T]\), (10) and (11) give
\[
       \frac1T\int_0^T hP\,dx\le -s q_0(l-1)/(2l)+o(1).            \tag{12}
\]
Choose \(m\) large enough in (6) to make the normalized
Cauchy–Schwarz cost of replacing \(P\) by \(F_{T^a}\) less than
\(s q_0(l-1)/(4l)\) for all sufficiently large \(T\).
The choices of \(q',\eta,S,R,W\) above are then made for this
fixed \(m\). Outside \([0,T]\) the integral of \(h|F_{T^a}|\)
is \(o(T)\). On the two adjacent intervals of length \(T\)
use Cauchy–Schwarz, (6) with its uniform bound, and
\(\int_{\mathbb R\setminus[0,T]}W^2=O(1/H)\). On each further
interval at distance \(kT\), \(k\ge1\), use the same uniform
bound and \(W\ll(1+HkT)^{-2}\), then sum.

The right side of (3) integrated over the components of \(h\)
is now strictly negative by (11)–(12). At least one compact
wave gives a negative form value. This contradiction proves the
theorem.

## Where the conductor enters

The difference in (3) has mean zero because the additive scalar
is zero. With scalar \(b\) the polynomial is \(b+F_N\). The
same argument only requires that the limiting mean-square
function be negative on a region of positive torus measure.
A nonzero scalar can remove that premise. No assumption on the
mass or count of the *candidate* spectrum entered the proof.
