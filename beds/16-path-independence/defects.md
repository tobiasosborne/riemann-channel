# Which vectors distinguish paths?

Use [paths (1)–(3)](paths.md). We give three tests. The first
distinguishes finite real meshes even with identical divisor
assignments. The second detects different assignments on a
normalized Bed 14 defect. The third gives unbounded norms on
a genuine increasing sequence.

## Literal failure even on the first packet

Let \(R,A,R'\) be strictly increasing in depth with each next
prime at least the sixteenth power of the preceding one.
Use \(W=[1,12)\). At final divisor 1 all parent divisors are 1.
Choose an interior source block boundary \(y_*=bB_R/\sqrt{P_R}\)
in \((1.3,1.7)\). It is strictly inside an \(A\)-block by
irrationality of the prime square-root ratio. Its distance to
either end is \(\gg 1/(P_R P_A)\) by the square comparison of
[walks](walks.md#reduction-at-the-successive-minima).
Fix a unit residue, say \(1\bmod B_A\). The selected \(A\)-sample
in this block is strictly to one side of \(y_*\). Take an
\(R'\)-sample in that residue in the middle third of the part
on the other side. This exists since \(B_A/\sqrt{P_{R'}}\)
is smaller than one third of the distance bound. All tests are
strictly interior. The direct and indirect source numerators
have identical residue modulo \(B_R\) in adjacent blocks, so
differ by \(B_R\). The corresponding values of \(f_1\) differ
strictly, with common character and total mass factor. Thus
even on this fixed packet the identity of operators is false
at finite records. With a further intermediate \(\mathsf B\)
between \(A\) and \(R'\) and the same prime separations, the
route through \(\mathsf B\) agrees with the direct route on
this row since \(\delta_{\mathsf B}\ll 1/(P_R P_A)\).
The same construction works for divisible sides. It is
compatible with both [packets (5)](packets.md) and
[stability (11)](stability.md).

## The six transported vectors on long paths

Keep the three benchmark inputs and put \(d_j=4k_j+1\),
\(d=d_0\), \(U=U_2\). At the source let
\[
 X=S_{2,0}J_0,\qquad Y=J_0 U,\qquad Z=\sqrt d\,(Y-X).
\]
Here \(S_{2,0}\) is the original unweighted adjoint in Bed 14 (3).
For a forward path define the set of bottom preimages on the
target 2-axis by
\[
 E_0=\{0\},\qquad
 E_{j+1}=\{0\le i<d_{j+1}:i\bmod d_j\in E_j\}.                   \tag{18}
\]
Use all other exponents freely, and let \(E=E_n\).
In the conclusions about six-vector limits take \(k_{j+1}\ge k_j^2\),
\(P_{j+1}\ge P_j^{16}\). For every length, in full graph norm
on the ordinary input unit ball,
\[
 T_\pi X=J_{n,E^c}U+O_F(P_0^{-1/5}),\qquad
 T_\pi Z=\sqrt d\,J_{n,E}U+O_F(\sqrt d\,P_0^{-1/5}).               \tag{19}
\]
For \(Y\) use (4) with \(Uf\). The source \(X\) is the masked
\(J_{0,i_2>0}U\) up to the Bed 14 mesh error. More directly, in
[packets (7)](packets.md#proof-with-nested-block-moduli), the
first profile on \(E^c\) for \(X\) is exactly the function
\(G_c\) of [Bed 15's individual label proof](../15-record-transport/theorem.md#proof-on-individual-labels).
It includes both window tests and the original block-pair
offset. The first difference from \(Uf\) has bounded variation
\(O(C)\) and squared integral \(O(C^2\delta_0)\), as proved there.
Its modulus divides \(B_0^2\). Subsequent steps act on that
first profile by (7), keeping variation \(O(C)\), since the
new argument lists are nondecreasing. Thus (8) applies with
a fixed enlargement of its constant. This proves (19). In fact
(19) only needs nondecreasing depths and the stated prime growth.

For the faster depth growth put
\(s_j=d|E_j|/d_j\) and let \(r_j(h)\) count pairs in \(E_j\)
of distance \(h=1,2\), with the same factor \(d/d_j\).
Complete and partial copies give
\[
 |s_{j+1}-s_j|\le(d_j/d_{j+1})s_j,\qquad
 r_{j+1}(h)\le(1+d_j/d_{j+1})r_j(h)+hd/d_j .
\]
There are at most \(h\) crossing starts per join, at most
\(d_{j+1}/d_j\) joins. Importantly \(r_1(h)=0\), since the first
copy pattern has spacing \(d\). Sum from \(j=1\) for the second
recursion. The bounds on the growth give uniformly in the length
\[
 s_n=1+O(1/k_0),\qquad r_n(h)=O(1/k_0).
\]
For \(n\ge1\) the extra normalized 2-diagonal weight is at most
\((\log 2)d/d_n\) by geometric summation. The other prime sides
are full. Thus [Bed 14 (7)](../14-dilation-metric/theorem.md#2-restricting-the-divisor-sum-in-the-proof)
on (19) gives the following limits in ordinary input coordinates:
\[
 \begin{array}{c|c|c}
   &\text{ordinary Gram}&\text{signed Gram}\\ \hline
 (T_\pi X,T_\pi Z)& I\oplus I+o(1)&
               G\oplus G_{\ne2}+o(1)
 \end{array}
 \qquad
 G_{\ne2}=R-(\log3)(\chi(3)B_3+\overline{\chi(3)}B_3^*).
                                                                  \tag{20}
\]
Here \(I\) means the ordinary \(L^2\) Gram in each block. More
precisely the errors are \(O_F(k_0^{-1})\) in each diagonal block
and \(O_F(k_0^{-1/2})\) overall. Indeed the complement mask loses
\(O(1/d)\) of the box and mixed entries cost \(O(\sqrt d/d)\)
by counting endpoints in the smaller mask. In the normalized
bottom block only shifts at 2 could distinguish (18) from a
single isolated layer on this support ratio 6, and their normalized
weights are bounded by \(r_n(1),r_n(2)\). The corrections at the
other primes cost \(O_F(1/k_n)\). The sampling errors are negligible
even multiplied by \(d\), by (1),(19). The initial case \(n=0\)
is [Bed 14 defects](../14-dilation-metric/defects.md#1-six-vectors-with-one-negative-direction).

Consequently the six actual columns \(T_\pi X,T_\pi Y\) have
inertia \((5,1)\) eventually, uniformly over these paths. The
minimum variation per squared terminal length tends to a number in
\((-0.1366953963,-0.1366953962)\) by that same certificate.
The span has a negative direction despite agreement of fixed
packets. Even on this growing class of products the signed and
ordinary forms on the six source columns are preserved to
\(O_F(k_0^{-1/2})\) per unit source terminal norm by (20)
and its positive definite ordinary limit. This statement concerns
pairings within a single copy of the span.

## A separated diamond with nonvanishing path error

Choose the depth parameter \(t\) of \(R\) as in [paths](paths.md).
The 2-side \(d=88t+25\) is coprime to 88. Choose \(A,\mathsf B,R'\)
in turn with both strong growth inequalities and
\[
          d_A\equiv1\pmod d,\qquad
          d_{\mathsf B}\equiv0\pmod d,\qquad d'=d_{R'} .
\]
Each congruence is a single progression on the next parameter
\(t_{\rm next}\), realizable by the pinned construction.
These are real record changes. The two routes can carry \(2,3\)
and \(3,2\) subdivisions as in [paths](paths.md#the-2-3-and-6-comparison).
The direct mask \(E_*\) selects \(i=0\bmod d\), and \(E_{\mathsf B}=E_*\).
For \(E_A\) write \(i=q d_A+r,\ 0\le r<d_A\).
It selects \(r=0\bmod d\). For any \(|h|\le2\), the joint
condition \(i\in E_A,\ i+h\in E_*\) requires \(q=-h\bmod d\).
Hence the number of such pairs times \(d/d'\) is bounded by
\[
 \frac d{d'}\left(\frac{d'}{d_A d}+1\right)
                    \left(\frac{d_A}d+1\right)=o(1).             \tag{21}
\]
The cross Gram of \(T_{\pi_A} Z,T_{\pi_*} Z\) tends to zero
both ordinarily and for the signed measurement. Indeed all terms
of Bed 14 (7) require one of these five joint conditions.
The same is true with \(\pi_{\mathsf B}\) in place of \(\pi_*\).
Combining (19)–(21), for either \(\rho=\pi_*,\pi_{\mathsf B}\),
\[
 \begin{split}
 \|(T_{\pi_A}-T_\rho)Z f\|_0&\ \longrightarrow\sqrt2\,\|f\|_2,\\
 Q_{R'}((T_{\pi_A}-T_\rho)Z f,(T_{\pi_A}-T_\rho)Z f)
            &\ \longrightarrow 2G_{\ne2}(f,f).
 \end{split}                                                     \tag{22}
\]
In contrast \(T_{\pi_{\mathsf B}}Z-T_{\pi_*}Z=o(1)\) in graph
norm by (19). The normalized difference in (22) itself therefore
sees the negative direction. For instance
\(g=f_1+(1+i/2)f_2/\sqrt2+i f_3/\sqrt3\) has
\(-.105706<G_{\ne2}(g,g)<-.105705\). The limiting signed value
on the difference is twice this. The terminal norm of the
**unscaled** route difference on \(X f\) is asymptotic to
\(\sqrt{2/d}\,\|f\|_2\) for nonzero \(f\), and the difference
on \(Yf\) has the much smaller packet bound (5).

For ordinary unit \(f\), \(\limsup\|Zf\|_+\le11\) by the normalized
bottom estimate of Bed 14 §4 with \(K_F<120\) and its negligible
mesh term. Thus on the full marked inputs
\[
       \liminf\|T_{\pi_A}-T_\rho\|_{+\to+}
                           \ge\sqrt2/11>1/8 .                    \tag{23}
\]
The source test here is a normalized difference of genuine and
intended images. Equivalently, two different copies of the negative
block become mutually orthogonal in the terminal pairing. None
of this requires a new choice of metric.

There is also a dichotomy for **any** two-step versus direct
comparison with the strong growth inequalities. If both source
side lengths divide the corresponding intermediate ones, (11)
gives \(O_W(P_0^{-2})\) operator error. If a length \(l\) fails
to divide \(l_A\), use \(p=2\) or \(3\) for that side and
\(w=\sqrt l\,J_{0,i_p=0}f\) on an ordinary unit benchmark packet.
In (21) with \(h=0\) the condition on \(q\) now has period
\(l/\gcd(l,l_A)\ge3\), since the source lengths are odd.
The intersection after normalization by \(l/l'\) is at most
\(1/3+o(1)\) by the same count, and each individual mass tends to
one. The ordinary difference is at least \(\sqrt{4/3}-o(1)\)
by masked (8). Again \(\limsup\|w\|_+\le11\), so the lower
limit of the operator error on such triples exceeds \(1/10\).
This dichotomy concerns exponent copies in the specified regime,
without assuming any particular alignment on a generic sequence.

## Unbounded products even with increasing primes and depths

Use the construction in [paths](paths.md#which-records-can-occur)
with \(\varepsilon=1/200\) and consecutive parameters
\(t_j=t_0+500j\). The quantities \(x_j^\varepsilon\) grow by a
factor \(32\), hence \(P_{j+1}\ge P_j^{16}\) eventually. Here
\(d_j=d+jD_*\), \(D_*=44000\), and take \(d>D_*\).
At each new step the \(D_*\) new exponents reduce to
\(0,\ldots,D_*-1\) and stay there through every earlier reduction.
Thus \(|E_n|=n+1\) exactly. With \(n=d\), (19) gives
\[
     \|T_\pi Zf\|_0^2=(1+o(1))\,\frac{d(n+1)}{d+nD_*}
                         \longrightarrow\infty
\]
for ordinary unit \(f\) as \(t_0\to\infty\). The source positive
norm stays bounded. The direct map stays bounded by Bed 15
stability, so even the path **difference** is unbounded on this
test. These are intervals of a single cofinal increasing chain
if the starting parameter is taken along the same progression.
Conversely all fixed packet path scores on it satisfy (9).
Reverse steps can already diverge on the normalized difference
in one leg by [Bed 15 defects](../15-record-transport/defects.md#reverse-direction).
