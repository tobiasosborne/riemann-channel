# The packet and dilation theorem

All statements refer to a single record at a time. The limit increases
the record parameter at **fixed** functions, supports and indices.
The sign results and numerical certificates are in [signs](signs.md).

## 1. Data and theorem

Take the hypotheses on records, existence and the good-column orbit of
[Bed 11 §1](../11-doubling/REPORT.md#1-prescription-before-comparison)
and [its geometric proof](../11-doubling/geometry.md), including the
declarations there at upstream `72fead102f663d5c7a407964a13dc0cf9d977207`.
In particular we use injectivity, the simultaneous integral seed, the
level action through the chain, primitive radical vanishing, (G1)–(G5)
and the size bounds of [§4](../11-doubling/REPORT.md#4-error-sign-and-doubling).
We use the paper arguments in those notes, without rebuilding Lean.
Write
\[
 \begin{split}
 k&=\mathtt{towerExp}+6,\quad B=(18480\cdot9239)^k,\quad
 S=\{2,3,5,7,11,9239\},\\
 m_p&=v_p(B),\quad \ell_p=m_p+1,\quad M=\prod_{p\in S}\ell_p,
 \quad \mu=\varphi(B)/B,\quad P=\mathtt{levelPrime}\ 0,\\
 h&=B/\sqrt P,\qquad L=1+\log P,\qquad
 E=10^4B^3 h L^2 .
 \end{split}
\]
Here \(x\ge e,\ k\ge28,\ 11\log_2 x+6\le k\le32\log x+6\),
\(B^2\mid P-1,\ B\le x^{760},\ P\ge x^{10^{13}}\).
In particular \(E\le x^{-10^{12}}\). The same last bound holds for
\(100LE\) and \((\log P)\sqrt h\), using \(L^3\le P^{1/8}\) in this range.

Fix a window \(W=[u,v)\subset(0,\infty)\), \(0<u<v<\infty\),
and a finite-dimensional space \(F\) of compactly supported piecewise
smooth packets of bounded variation there, including any desired
comparison packets and intended dilates. Use right-continuous
representatives extended by zero. Write \(U_n\) here for
\(U_{\log n} f(y)=n^{-1/2}f(y/n)\). Take any fixed positive integer
indices and inputs \(f\) with both \(f,U_n f\in F\), allowing different
input spans at different indices. It suffices that the supports fit,
including equality at an endpoint. One can always enlarge \(F\) by a
fixed finite list. Use \(\|\cdot\|_2\) on functions for \(L^2(dy)\).
Take \(C\ge1\) bounding
\[
 \|f\|_\infty,\quad {\rm Var}(f),\quad\|f\|_1,\quad\|yf\|_1
\]
on its unit ball. The Euclidean length of the list of individual bounds
on an orthonormal basis suffices for each bound. Assume \(h\le1/32\),
\(v<1/(2h),\ u/B\ge1/P,\ 2C^2h\le3\), automatic eventually. For the benchmarks
below these hold on every record.

Use \(\chi(2)=i\) modulo 5. Take any successful seed and rows, and
any one fixed auxiliary twist. In the original terminal pairing divided
by the squared lifted seed length write \(e_t=\Theta_\xi X(t)v_{\rm seed}\),
an orthonormal family. The letter \(J\) denotes exactly Bed 11 (1)
after lifting,
\[
 Jf=\frac{P^{-1/4}}{\sqrt{2M\mu}}
 \sum_{a\mid B}\sum_{0<|r|<P/2,\ (r,B)=1}
 \chi(r)\operatorname{sgn}(r) f(|r|/\sqrt P)e_{r/a}.
 \tag{1}
\]
Here \(r/a\) is in the field. For \(t=d/B,\ |d|<P/2\), the log of
\(\sqrt P\) times the order of the nearest \(B^2\)-th root times the
circular distance in cycles from the \(Z(1/B)\)-eigenvalue is
\[
 A(t)=\log\frac{|d|}{B\sqrt P}+\log\frac B{\gcd(d,B^2)}
 \quad(d\ne0),\qquad A(0)=0.
\]
Write \(\mathcal R\) for the rotation of the four rows. With \(A_Z\)
the corresponding height multiplier, the derivative of the pairing
after \(e^{zA_Z/2}\mathcal R e^{zA_Z/2}\) at zero is \(Q(w,w')=
\langle w,Dw'\rangle_0\), where
\[
 D=A_Z+\mathcal R^* A_Z\mathcal R,\qquad
 Q(w,w')=\langle w,Aw'\rangle+\langle \mathcal Fw,A\mathcal Fw'\rangle,
 \quad \mathcal F_{st}=P^{-1/2}e^{2\pi i st/P}
 \tag{2}
\]
on translate coefficients, antilinear on the left. We use \(\|\cdot\|_0\)
for the unvaried norm. By (G4) the frequency identity also holds with
\(A^2\) for the squared norm of \(A_Z\mathcal Rw\), even with
multiplicity. We keep the original scalar. In particular
\(\|D\|\le\log P\) since \(1\le |d|/\gcd(d,B^2)<P\).
In fact \(D\) preserves the span of **all** \(P\) translates.
The multiplier \(A_Z\) is a linear combination of \(Z(s)\), and
\(\mathcal R^*Z(s)\mathcal R=X(s)\) by (G2). Thus even for the
second moment of \(D\) one may compute on the full \(P\)-array.
There is no reason to truncate the result to the marked window.

Use \(V_0\) with all independent labels
\((a,c,l,\epsilon)\), \(a\mid B,\ 0<c<B,\ (c,B)=1,\ l\ge1,\ \epsilon=\pm1\),
\(r=\epsilon(Bl-c)\), \(|r|/\sqrt P\in W\). The centered numerator
\(d=Br/a\) determines \(a\) by \(\gcd(d,B)=B/a\), so there are no
collisions. All adjoints in the action are taken on this \(V_0\) in
the original pairing. With zero extension use exactly
[Bed 13 (27)](../13-index-response/origins.md#2-a-compatible-average-at-every-index),
\[
 (C_n w)_{a,c,l,\epsilon}
   =\frac{\mathbf1_{an\mid B}}{n}
       \sum_{q=0}^{n-1} w_{an,c,nl-q,\epsilon},
 \qquad S_n=\sqrt n\, C_n^*,\qquad V_n f=S_nJf,\quad
 r_n f=V_n f-JU_n f .
 \tag{3}
\]
No conductor weight, angular cut or cell projection occurs in (3).
The action is fixed on the whole marked window before choosing \(F\).

**Theorem.** Let \(R=A_\infty+(\log5)\langle\, ,\,\rangle_2\) be
the real place with odd parity and the conductor as in
[Bed 07 (8), (10)](../07-theta-overlap/proof.md#41-the-real-place-and-the-limit).
There is no pole. Put
\[
 \begin{split}
 B_j(f,g)&=\int_0^\infty\overline{f(y)}g(jy)\,dy,\qquad
 \mathcal P=\{(p,d):p\in S\setminus\{5\},\ d\ge1,\ p^d<v/u\},\\
 G_S&=R-\sum_{\mathcal P}\log p\,
      (\chi(p^d)B_{p^d}+\overline{\chi(p^d)}B_{p^d}^*),\\
 \epsilon_1&=C^2 E,\quad \epsilon_2=100L\epsilon_1,\quad
 Z=\sqrt{1+2C^2h},\quad b=C\sqrt h,\quad
 e=\epsilon_1+(\log P)b(2Z+b),\\
 \rho_n&=1-\alpha_n,\qquad
 \alpha_n=M^{-1}\#\{a\mid B:n\mid a\}
       =\prod_{p\mid n}(1-v_p(n)/\ell_p)_+ ,
 \end{split}
\]
where \(\ell_p=1\) off \(S\). Define the constants
\[
 \begin{split}
 H_F&=\|R|_F\|_{\rm op}+\sum_{p\in S\setminus\{5\}}\frac{\log p}p
       +2\sum_{\mathcal P}\frac{\log p}{p^{d/2}},\\
 a_k&=c_B+2\sum_{\mathcal P}\frac{\log p}{p^{d/2}}(1-\tau_{p,d}),\\
 c_B&=\sum_{p\in S\setminus\{5\}}
       \frac{\log p\,(1-p^{-\ell_p})}{(p-1)\ell_p},\qquad
 \tau_{p,d}=1-\frac{d+(1-p^{d-\ell_p})/(p-1)}{\ell_p}
             \quad(d<\ell_p),
 \end{split}
\]
and \(\tau_{p,d}=0\) otherwise. All following inequalities hold on
the **entire complex** ordinary unit balls in the indicated spaces.

* **Packets.** \(|Q(Jf,Jg)-G_S(f,g)|\le a_k+\epsilon_1\).
  The full finite integral is (7) below. For \(v/u\le13\),
  \(G_S=\mathcal E_\chi=G\), the Bed 10 target. More generally the
  exact condition on a given space is vanishing of the omitted sum.
* **Action.** \(S_n S_m=S_{nm}=S_m S_n,\ \|S_n\|_0\le1\), and
  \[
   \left|\|r_nf\|_0^2-\rho_n\|f\|_2^2\right|
        \le 2\rho_n C^2h+b^2 .
   \tag{4}
  \]
* **Forms.** For \(j=1\) take \(V_1=J\). We have
  \[
  \begin{aligned}
   |Q(V_nf,V_ng)-Q(Jf,Jg)|&\le \rho_n H_F+e+\epsilon_1,\\
   |Q(V_nf,V_jg)-Q(JU_nf,JU_jg)|
      &\le(\rho_n+\rho_j)H_F+e+\epsilon_1,\\
   |Q(r_nf,V_jg)|,\quad |Q(r_nf,JU_jg)|,\quad
   |Q(r_nf,r_jg)| &\le \rho_n H_F+e .
  \end{aligned}                                                    \tag{5}
  \]
  In the last bound with two residuals one may use
  \(\min(\rho_n,\rho_j)\). With the intended dilate in the second
  slot the comparison also covers any \(Jg\) in \(JF\).
* **A norm even for indefinite \(D\).** With \(K_F\) explicit in §4,
  \[
   \|Dr_nf\|_0\le K_F\sqrt{\rho_n}+\sqrt{\epsilon_2}
                          +b\log P,\qquad
   \||D|^{1/2}r_nf\|_0^2\le\|r_nf\|_0\,\|Dr_nf\|_0 .
   \tag{6}
  \]
  This controls the positive and negative spectral parts separately,
  and the first inequality tests against *all* original unit vectors
  in the lifted space. Neither bound uses a new adjoint for (3).

For indices supported on \(S\), \(\rho_n\le\sum_{p\mid n}v_p(n)/\ell_p\).
Thus the action error and both norms in (6) tend to zero at
\(O_F(k^{-1/2})\) for fixed indices, the forms at \(O_F(k^{-1})\).
The constants in the displayed inequalities include the mesh losses.
Every integer \(n\) fitting nonzero supports when \(v/u\le13\) is
supported on \(S\), including 5.

**Relative statements.** Use an ordinary orthonormal basis of the
actual packet span. If \(G=G_S\) and \(\lambda=\lambda_{\min}(G)>0\)
there, then \(\lambda_{\min}(J^*DJ)\ge\lambda-a_k-\epsilon_1\)
and Bed 10's score satisfies
\[
 \eta=\|G^{-1/2}(J^*DJ-G)G^{-1/2}\|_{\rm op}
        \le (a_k+\epsilon_1)/\lambda .
\]
The general strict sign under Dirichlet GRH and sharper unconditional
finite certificates are [proved separately](signs.md).
For unit reference superpositions divide vector bounds by
\(\sqrt\lambda\) and form or squared bounds by \(\lambda\).
For two input spaces use the geometric mean of their lower bounds.
In particular, with \(\lambda\) now on the fitting source space, the
four [Bed 10 scores](../10-lift-tests/REPORT.md#4b-does-the-geometric-dilation-preserve-the-arithmetic-metric)
are bounded in order by
\[
 \sqrt{\frac{\rho_n Z^2+b^2}{\lambda}},\qquad
 \frac{\rho_n H_F+e+\epsilon_1}{\lambda},\qquad
 \frac{\rho_n H_F+e}{\lambda},\qquad
 \frac{\rho_n H_F+e}{\lambda}.
\]
If \(\lambda_R>0\) is a lower bound for \(J^*DJ\) on the input,
the relative isometry defect in that **measured** input form is
\[
 \sup_{f,g\ne0}
 \frac{|Q(V_nf,V_ng)-Q(Jf,Jg)|}
 {\sqrt{Q(Jf,Jf)Q(Jg,Jg)}}
 \le\frac{\rho_n H_F+e+\epsilon_1}{\lambda_R}.
\]
A bound below one implies positivity on the image. More directly
\(Q(V_n\cdot,V_n\cdot)\ge(\lambda-a_k-\rho_n H_F-e)I\)
by the same integral comparison. None of these positivity implications
alone gives a metric on the **joint** span.

## 2. Restricting the divisor sum in the proof

For any subset \(I\) of divisor indices, let \(J_I\) keep those
summands of (1) with the **original** normalization. Use tuples
\(i=(v_p(a))_{p\in S}\) in the box \(0\le i_p<\ell_p\). Write
\(\langle w_i\rangle=M^{-1}\sum_i w_i\). For two such masks let
\(s_i=\mathbf1_I(i),\ t_i=\mathbf1_T(i)\). In forward sums an
out-of-box term is omitted. Put
\[
 c_i=\sum_{p\in S\setminus\{5\}}\log p\,p^{i_p-\ell_p},
 \qquad
 t_{I,T}(p,d)=
  \left\langle s_i t_{i+d\mathbf e_p}(1-p^{i_p+d-\ell_p})\right\rangle .
\]
Then \(|Q(J_I f,J_Tg)-K_{I,T}(f,g)|\le\epsilon_1\) with
\[
 \begin{split}
 K_{I,T}={}&\langle s_it_i\rangle R
       +\langle s_it_i c_i\rangle\langle\, ,\,\rangle_2\\
   &-\sum_{\mathcal P}\log p\,
    \left[\chi(p^d)t_{I,T}(p,d)B_{p^d}
          +\overline{\chi(p^d)}t_{T,I}(p,d)B_{p^d}^*\right].
 \end{split}                                                     \tag{7}
\]
Write \(K\) for the full-box case. For that case the coefficient
averages are exactly \(1,c_B,\tau_{p,d}\) above by geometric summation.
Since \(\|B_j\|\le j^{-1/2}\), this proves the packet bound.

Here are details on uniformity in (7). In [Bed 11 (5)](../11-doubling/REPORT.md#2-passing-from-the-measured-pairing-to-an-integral)
delete just the unwanted divisors. With the odd extension
\(f^-(y)=\operatorname{sgn}(y) f(|y|)/\sqrt2\), the real function on
each residue coset of \(B^2\) is zero or a phase times
\(f^-(ay)/\sqrt{M\mu}\), supported in \(u/B\le |y|\le v\).
Only one divisor is possible by the valuations. After division by \(C\)
its supremum is at most 1, variation, absolute integral and absolute
first moment at most \(\sqrt2\), since \(M\mu\ge1\). These suffice
for [Bed 11 (S3)](../11-doubling/sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient)
with the actual finite order \(\beta^\circ\). Indeed the first moment
gives the derivative bound in (S5), the support lies within the real
cutoff, and \(|\log|y|+\beta^\circ|\le2L\) on the support with variation
at most \(12L\) including the endpoint jumps. This proves the claimed
sampling cost, uniformly in the subset. The frequency pairing is over
all \(P\) labels, with the exact real and residue phases of (S4).

In the comparison integral the normalized summand at \(a\), apart
from \(1/\sqrt M\), is
\[
 \chi(a/5^{i_5})\sqrt a\, f^-(ay)
             \prod_{p\in S}e_{p,i_p}(x_p),
 \qquad e_{p,j}(x)=
 \frac{p^{-j/2}}{\sqrt{1-1/p}}\,
 \mathbf1_{\mathbb Z_p^\times}(p^j x)\chi_p(p^jx),
\]
with only \(\chi_5\) nontrivial. The factors at each prime are
orthonormal. The real log sum is invariant under common normalized
dilation, and at 5 the two logs give \(\log5\) times identity.
By [Bed 13 (5)](../13-index-response/output.md#a-count-from-the-finite-fourier-transform)
at \(p\ne5\) the same-index value is \((\log p)p^{i_p-\ell_p}\),
and the only other pairs differ at a single \(p\), giving for the
increase \(d\) the value
\(-(\log p)p^{-d/2}(1-p^{i_p+d-\ell_p})\).
The real overlap gives \(p^{d/2}B_{p^d}\), and the ratio of phases
is \(\chi(p^d)\). Keeping the restrictions on both indices proves
(7), including the **reversed masks** on the backward edge.
In particular no averaging of \(\chi\) with its conjugate has been made.

Two consequences of (7) will be useful.

1. If either mask has fraction at most \(r\), then
   \(\|K_{I,T}\|\le r H_F\). Each directed shift is injective and
   the finite factors are bounded by one.
2. Restricting the two slots from the full box to fractions
   \(1-r,1-s\) changes \(K\) by at most \((r+s)H_F\).
   For the **same upward closed** retained mask in both slots the
   cost is only \(rH_F\). An upward edge is lost exactly when its
   lower end is missing.

## 3. Action on every label and proof of (4)–(5)

The cosets of \(L_a=(B/a)\mathbb Z\subset L_{an}\) give (3) on
the translation parameters within each signed unit sector. With
\(y_l=(Bl-c)/\sqrt P\), an arrow from the coarse label to offset
\(q\) has fine magnitude
\[
 y_{nl-q}=ny_l+((n-1)c/B-q)h .
\]
It is nondecreasing along a path since \(l\ge1\) and \(nl-q\ge l\).
Distinct coarse rows have disjoint fine supports. In a product the
offsets \(mq+r\), \(0\le q<n,\ 0\le r<m\), exhaust one whole block.
No intermediate magnitude can leave and return, and divisibility at
the end suffices. This proves the semigroup and contraction statements
directly, including truncation at both ends.

Put \(I_n=\{i:n\mid a\}\), \(O_n=I_n^c\) in the divisor box.
At a fine label with denominator divisible by \(n\), there is exactly
one possible parent with block number \(\lceil l'/n\rceil\).
The character is unchanged since \(c,\epsilon\) are the same.
Thus, **before taking any pairing**,
\[
 V_nf=J_{I_n}U_nf+d_nf,\qquad
 r_nf=-J_{O_n}U_nf+d_nf,\qquad
 \|d_nf\|_0\le C\sqrt{\alpha_n h}.
 \tag{8}
\]
In fact the only difference on \(I_n\) is the replacement of
\(f(y_{nl-q}/n)\) by \(f(y_l)\) with common factor \(n^{-1/2}\).
These arguments differ by less than \(h\) and for fixed \(c,q\)
the intervals between them are disjoint as \(l\) varies. Zero extension
handles a missing parent. The sum of squared differences over \(l\)
is at most \({\rm Var}(f)^2\). The squared normalization in (1)
after the two signs is \(h/(M\varphi(B))\). Sum over the
\(\alpha_n M\) retained denominators, \(\varphi(B)\) residues and
the \(n\) offsets with squared factor \(1/n\), proving (8).

For any subset \(I\),
\(\|J_I f\|_0^2=(|I|/M)\|Jf\|_0^2\) exactly. The rectangular rule
on each \(c\) gives \(|\|Jf\|_0^2-\|f\|_2^2|\le2C^2h\) since
\({\rm Var}(|f|^2)\le2C^2\). The two terms in the residual in (8)
have disjoint labels. This proves (4). In particular the leading
squared loss is \(\rho_n\) for ordinary unit inputs.

In a slot of (5) the vectors before the mesh error have norm at
most \(Z\), so the entire mesh cost is at most
\((\log P)b(2Z+b)\). Apply (7) to the remaining pair, using the
two counting estimates. For the first line compare with the full
integral on the **original inputs** since \(K(U_nf,U_ng)=K(f,g)\)
by simultaneous dilation of every term. This proves (5). In
particular the sampling cost is used once per compared pairing,
irrespective of how many divisors have been removed.

**Sharper isometry estimate.** Suppose \(n\mid B\). Write \(K(\ell)\)
for the full integral with the indicated side lengths, \(c(\ell)=c_B\)
and \(\ell'_p=\ell_p-v_p(n)\). Relabel the retained indices by
\(i_p\mapsto i_p-v_p(n)\). The exponent \(i_p+d-\ell_p\) in (7)
is unchanged when both the index and side are shifted. Consequently
\[
 K_{I_n,I_n}(U_nf,U_ng)=\alpha_n K(\ell')(f,g).
\]
If \(\delta_n\) is the relative isometry defect in §1, then
\[
 |\delta_n-\rho_n|
 \le\frac{\alpha_n\big(|c(\ell')-c(\ell)|
 +2\sum_{\mathcal P}(\log p)p^{-d/2}
       |\tau_{p,d}(\ell')-\tau_{p,d}(\ell)|\big)
           +e+\alpha_n\epsilon_1}{\lambda_R} .
\]
Indeed subtract \(\alpha_n Q(J\cdot,J\cdot)\) first, then use the
reverse triangle inequality in the positive input form.
For the reference-unit isometry score the same estimate holds with
\(\lambda\) in the denominator and an additional
\(\rho_n(a_k+\epsilon_1)\) in the numerator, by replacing
\(\rho_n Q(J\cdot,J\cdot)\) by \(\rho_n G\).
For fixed \(n\) and \(G=G_S>0\) both bounds are \(O_F(k^{-2})\)
since the reciprocal side lengths change by \(O_n(k^{-2})\)
and the power tails decay exponentially. In particular the leading
defect comes from the actual loss of divisor layers.

## 4. Controlling the derivative in the original norm

A crude estimate by \((\log P)\|r_nf\|_0\) would fail. We bound
the **second moment of the angular height** on a divisor subset of
fraction \(r\). Set
\[
 c_W=\max(|\log u|,|\log v|),\quad
 b_5=1,\quad b_p=p^{-1/2}+(1-1/p)\frac{p^{-1/2}}{(1-p^{-1/2})^2}
       \quad(p\ne5),\qquad
 K_F=2c_W+4C+\sum_{p\in S} b_p\log p .
\]
On position labels \(A=\log(|r'|/\sqrt P)\) for numerator \(r'\).
Thus \(\|A_Z J_I f\|_0\le c_W Z\sqrt r\) with \(Z\le2\).

For frequency, use the same sampling argument as in §2 with the
weight **squared**. The error on the squared norm is at most
\(\epsilon_2\). For clarity, divide inputs by \(C\), put \(H=1/(2h)\),
and fix one residue before its factor \(1/B\). In the notation of
[the sampling proof](../11-doubling/sampling.md#2-a-sampling-lemma-with-a-growing-residue-quotient)
the transform comparison costs at most \(960 B^2hL^3\)
by (S5) and the sample bound \(4L^2\) for the squared weight.
On \(h\le|t|<H\) the squared weight including the four endpoint
jumps has variation at most \(24L^2\) by differentiating. Multiply
by \(|w|^2\), bounded by \(16B^2\) with integrated absolute derivative
at most \(2048B^2L\). The rectangular error is at most
\(9000 B^2hL^3\). On \(|t|<h\) bound the weight in absolute value
before squaring by \(2L+|\log(|t|/h)|\), and use at most three samples,
with height zero at zero. For \(|t|\ge H\) use \(2L+\log(|t|/H)\)
and \(|w|\le B/|t|\). These last two regions together cost less than
\(1000 B^2hL^2\), using \(\int_0^1\log^2 s\,ds=2\).
Summing and multiplying back by \(C^2\) gives the stated allowance.

In the resulting integral, write \(t\) for real frequency, \(x_p\)
for finite frequency. On the transform of divisor \(a\), split the
**same** multiplier as
\[
 \log|t/a|-\sum_{p\in S}(\log p)
              \big(\min(v_p(x_p),m_p)-i_p\big).
 \tag{9}
\]
Indeed \(\sum i_p\log p=\log a\). This is an identity on each
summand before adding the transformed functions. For the real term,
the finite factors for different divisors are orthogonal. Rescaling
\(t/a\) leaves the norm of \((\log|t|)\widehat{f^-}(t)\), at most
\(4C\) by \(|\widehat{f^-}(t)|\le C\min(\sqrt2,1/|t|)\) from
variation and absolute integral. This costs \(4C\sqrt r\).

At a prime, group the summands by the displacement
\(s=v_p(x_p)-i_p\), using the actual valuation before truncation.
At fixed \(s\) distinct \(i_p\)'s have disjoint frequency shells.
Differences in other indices still give orthogonality there.
The magnitude of the parenthesis in (9) is at most \(|s|\).
At 5 only \(s=-1\) occurs. Elsewhere the local Fourier formula in
[Bed 12 §3](../12-three-scale/entries.md#3-finite-coordinates-and-the-order-correction)
gives shell norms \(p^{-1/2}\) at \(-1\) and
\((1-1/p)p^{-s/2}\) at \(s\ge0\), zero elsewhere. Hence the triangle
inequality over \(s\) costs at most \(b_p\sqrt r\) before the logarithm.
This argument keeps the interference between divisors under control
even on the deepest coset. The sum of the bounds in (9), the
square root of the sampling error and the position estimate give
\(\|DJ_I f\|_0\le K_F\sqrt r+\sqrt{\epsilon_2}\) by (2).
Apply (8), using the crude operator bound only for \(d_n\).
The spectral theorem and Cauchy–Schwarz give the second inequality
of (6). In particular even the squared norm for \(1+|D|\) tends
to zero on the residual. This is a bound on the frozen measurement,
without changing its sign convention or redefining the variation.

## 5. Geometry, cost and support

The four rows, lift and weights are as in (G1)–(G5). The index is in
the translation lattice **before** reduction, of local index
\(p^{v_p(n)}\). For an arrow \(t\to t'\) in the adjoint, use
\(X(t'-t)E_t\), with \(E_t=P^{-1}\sum_s e^{-2\pi ist/P}Z(s)\).
The shift is constant within each offset and sign as in
[Bed 13 (11), (27)](../13-index-response/origins.md#2-a-compatible-average-at-every-index).
These are actual operations by level translations and selection on
the lifted labels. The sum has coefficient \(1/\sqrt n\) per arrow.
The incidence after multiplying \(S_n\) by \(\sqrt n\) preserves the
algebraic integer translate module. On the extension just displayed,
\(P\sqrt n\) suffices on the full simultaneous intersection by (G1).
Thus the scalar clearing valuations in rational normalization are
\(v_p(n)/2\) on the marked module and at most
\(v_p(n)/2+\mathbf1_{p=P}\) on this extension, with log costs per
scalar equal to these valuations times \(\log p\). An integer \(n\)
also clears the former. Direct products use the product index by (3)
on \(V_0\). For separate extensions pay one \(P\) per step.
No saturation, group of index \(n\) after reduction, or global
semigroup assertion on the simultaneous module is required.

For normalized reciprocal cells at resolution \(N\) the common
multiplier removed from (1) is \(P^{1/4}/(C_P\sqrt{2NM\mu})\)
where \(C_P=\operatorname{lcm}(1,\ldots,(P-1)/2)\). The remaining
coefficients are \(\chi(r)\sqrt{j(j+1)}\,C_P/r\) on the supports.
For the dilates the extra factor is \(\sqrt n\) on the scaled
intervals. These representatives are integral, in addition to
the seed clearing of [Bed 11 geometry §1](../11-doubling/geometry.md#1-the-module-on-which-to-operate).
The same construction works for the half-open reciprocal intervals
with algebraic amplitudes after clearing those amplitudes. General
complex superpositions and BV samples are measurements in the
complex span. There is no small-height claim for \(C_P\), and the
derivative is Archimedean only.

For a fixed record family, powers of primes outside \(S\) never occur
in (7). With \(v/u>13\) choose a short interval \(I\) and \(13I\)
inside \(W\), narrow enough that no other integer relates them.
The mixed entry on a nonzero reciprocal packet \(f\) there and
\(U_{13}f\) misses \(-\chi(13)\log(13)\|f\|_2^2/\sqrt{13}\).
Also \(S_{13}=0\) identically while \(\|JU_{13}f\|_0\to\|f\|_2\).
The same action obstruction holds for any index with an absent prime.
For supported indices (4)–(6) still compare the actual forms on wider
windows, but their limiting form is \(G_S\). On such windows no
general identification with \(G\) follows. No variation of the record
parameters supplying \(S\) is assumed. The estimates concern fixed
spans. Refining cells can increase \(C\) and decrease \(\lambda\)
independently of \(k\).
