# Which end of a block? A test on the adjoint

The [single restriction](restriction.md#1-which-sublattice) chooses an
origin. Two natural choices pass the same compressed test, yet their
adjoints send the same packet to **orthogonal** vectors. Averaging over
all cosets of the inclusion resolves this ambiguity on the adjoint side
and still gives an exact semigroup. This is a separate control on the
index construction. It leaves [the measured variation](output.md)
unchanged.

Use the same window, unit sectors, columns \(J\), \(H=J^*J\) and
parameters as in (1)–(16). All adjoints and lengths here use the original
terminal pairing divided by the squared seed length. In particular these
are adjoints on \(V_0\), without extending the maps to all forms.

## 1. Two origins at doubling

Label a positive magnitude by \(u=Bl-c\) as in (10). It also equals
\(B(l-1)+(B-c)\). Doubling the block coordinate using the right or left
endpoint therefore samples, respectively,
\[
 (R^+w)_{a,c,l,\epsilon}=w_{2a,c,2l,\epsilon},\qquad
 (R^-w)_{a,c,l,\epsilon}=w_{2a,c,2l-1,\epsilon}.
\]
As usual an unavailable label has value zero. Thus \(R^+=\mathcal R_2\).
The sampled real arguments differ by just \(h\), so (14)–(15) apply to
both, with shifts \(c/\sqrt P\) and \((c-B)/\sqrt P\).

Let \(v_6=J_6/\sqrt{H_{66}}\) be the unit vector of the first cell, and
\(\Pi=JH^{-1}J^*\). Both sampled arguments are in the window on the
support of \(v_6\), since \(1\le u/\sqrt P<7/6\) and \(h<1/32\).
The only loss is the fraction of denominators with \(2a\nmid B\).
The two adjoints deposit the retained coefficients at even and odd
block numbers. Hence **exactly**
\[
 \|(R^\pm)^*v_6\|^2=\alpha_2,\qquad
 \langle(R^+)^*v_6,(R^-)^*v_6\rangle=0 .
 \tag{25}
\]
Their distance tends to \(\sqrt2\). For any fixed complex \(s\) put
\(R(s)=sR^++(1-s)R^-\). The squared length after projection tends to
\(\|T_2^*e_6^{\rm cell}\|^2=1/2\) by (15) and \(H\to I\), where
\(e_6^{\rm cell}\) denotes the first coordinate vector. Consequently
\[
 \lim_{x\to\infty}\|(1-\Pi)R(s)^*v_6\|^2
   =|s|^2+|1-s|^2-\tfrac12=2|s-\tfrac12|^2.                    \tag{26}
\]
Within these mixtures the requirement of no limiting adjoint leakage
on a **single** packet uniquely selects the equal average.

## 2. A compatible average at every index

The quotient \(L_{an}/L_a\) in (9) has \(n\) cosets. Average the
restrictions using all representatives in the block ending at \(nl\),
in finer generator coordinates. Explicitly put
\[
 (C_n w)_{a,c,l,\epsilon}
   =\frac{\mathbf1_{an\mid B}}{n}
       \sum_{q=0}^{n-1} w_{an,c,nl-q,\epsilon}.                 \tag{27}
\]
Keep the denominator \(n\) at the boundary, with zero extension as in
(10). The two endpoints at index 2 give exactly \(C_2=R(1/2)\).
For a fixed residue and sign, the translates in (11) now have increments
\(\epsilon[Bq-(n-1)c]/(an)\). Thus \(n\) clears the map on the integral
translate span and \(nP\) clears the same extension as in (11) on \(I\).
The selection of one consecutive set of representatives per block remains
a choice. No packet decomposition is required.

The magnitude sampled at \(x=u/\sqrt P\) is
\[
 y_{n,q}(x)=nx+((n-1)c/B-q)h,\qquad |y_{n,q}(x)-nx|\le(n-1)h .
\]
It is at least \(x\) on the window. Hence no path can leave and return,
and \(C_n=0\) for \(n\ge8\). At **7** an arrow can remain within
\(6h/7\) of the lower edge in the input variable, even though \(T_7=0\).
Composing indices \(n,m\) visits \(mn l-(m q+r)\) for
\(0\le q<n,\ 0\le r<m\). These offsets visit each integer from 0 to
\(mn-1\) exactly once. The divisibility condition is the same along
either path, so
\[
 C_1=1,\qquad C_n C_m=C_{nm}=C_m C_n,\qquad \|C_n\|\le n^{-1/2}.
 \tag{28}
\]
Indeed different rows have disjoint supports, with at most \(n\) entries
of size \(1/n\) per row. The same proof works with each residue cut
(23) because that condition depends only on the denominators and index.

**Why equal weights?** Write \(R_{n,q}\) for the single offset
in (27), without the factor \(1/n\). For any fixed \(2\le n\le6\)
and complex weights with \(\sum_q w_q=1\),
\[
 \lim_{x\to\infty}
 \left\|(1-\Pi)\left(\sum_q w_q R_{n,q}\right)^*v_6\right\|^2
 =\sum_q |w_q|^2-\frac1n
 =\sum_q|w_q-1/n|^2 .
\]
Indeed the adjoint supports are disjoint by block number modulo \(n\).
Each squared norm tends to one. The denominator survival fraction
\(\alpha_n\) tends to one, and any additional loss on cell 6 is confined
to the final strip of width \(h\) at its upper endpoint. At most two
mesh points per residue are lost there, of total squared mass at most
\(14h/H_{66}\) after averaging. Each offset has the same compressed limit
by the estimate below, and the first row of \(T_n\) has squared length
\(1/n\). This proves uniqueness among fixed normalized mixtures of these
representatives at every nontrivial index with \(T_n\ne0\).

For \(Q_n^C=J^*C_nJ\), replace the shifted second factor in (14) by
the mean of \(b_r(y_{n,q}(x_l))\). Each shift has absolute value at
most \((n-1)h\), so the same variation estimate gives
\[
 |(Q_n^C-\alpha_nT_n)_{jr}|\le42\alpha_n h .
 \tag{29}
\]
This includes index 7. Equations (15)–(16) follow with the same constants
for the averaged maps. The logarithmic derivative (17)–(18) now has one
additional possible term, \(\chi(7)(\log 7) C_7\). The cut in (23)
counts the same fraction of denominators for each offset in (27).
In (20) and (24) use \(\mathcal P\cup\{(7,1)\}\) and the averaged
mesh factors. By (29) and \(T_7=0\) the same targets follow with
\(\log 84\) in place of \(\log12\) in the error bounds.

The exact commutator with \(O\) from (17) uses just \(q=0\), but
the commutator with the frozen height still works up to a uniform error.
On an arrow of (27) the log height change differs from \(\log n\)
by \(\log(y_{n,q}(x)/(nx))\), of absolute value at most \(h/(1-h)\).
Disjoint row supports give the same operator norm bound on
\([C_n,A_Z]-(\log n)C_n\), also for each cut. Form \(\mathcal M\)
as in (17) using these maps. The commutator error for \(\mathcal M\)
has at most five nonzero summands, from \(2,3,4,6,7\), and the
Möbius inverse has at most five terms of norm at most one. Therefore
\[
 \|([\mathcal M(0),A_Z]-\mathcal M'(0))\mathcal M(0)^{-1}\|
 \le 25h/(1-h)<26h .
\]

## 3. The adjoints agree on the whole cell span in the limit

For every index, in operator norm from the 36 Euclidean coordinates
to the lifted translate span, the following bound holds.
\[
 \boxed{\quad
 \|C_n^*J-JT_n^*\|^2
       \le (1-\alpha_n)\|T_n\|_2^2+3073h .
 \quad}                                                        \tag{30}
\]
In particular the error tends to zero uniformly in \(n\). This checks
the entire output vector before projection.

To prove it, write \(D_n=J^*C_n C_n^*J\). By disjoint row supports
\(C_n C_n^*\) is diagonal with entries equal to the surviving counts
divided by \(n^2\). Hence \(D_n\) is diagonal too. For \(2\le n\le7\)
its \(j\)-th diagonal entry is
\[
 \frac{\alpha_n}{n}\frac{1}{\varphi(B)}\sum_c h\sum_l
 b_j(x_l)^2\,\frac1n\sum_{q=0}^{n-1}\mathbf1_{y_{n,q}(x_l)<7}.
\]
Here \(c,l,x_l\) are as in (14). Replacing the mean indicator by
\(\mathbf1_{nx_l<7}\) changes the inner mesh integral by at most
\(21h\). Only a strip of length at most \(2h\) can contribute, containing
at most three points of the mesh, and \(b_j^2\le7\). The rectangular
rule for the truncated square costs at most \(14h\) more.
The resulting integral divided by \(n\) equals
\((T_n T_n^*)_{jj}\). Indeed the adjoint of dilation on the window
sends \(b_j\) to \(n^{-1}b_j(\cdot/n)\) restricted to \([1,7)\),
which already lies in the cell span since the endpoints are on the
grid. These adjoint images have disjoint supports. Thus
\(\|D_n-\alpha_n T_nT_n^*\|_2\le35\alpha_n h/n\).

The squared error operator is
\[
 D_n-Q_n^C T_n^*-T_n(Q_n^C)^*+T_n H T_n^* .
\]
By (29), \(\|Q_n^C-\alpha_n T_n\|_2\le1512\alpha_n h\).
Using \(\|H-I\|_2\le14h\) and \(\|T_n\|_2\le1\), the displayed
operator differs from \((1-\alpha_n)T_nT_n^*\) by at most
\((35+2\cdot1512+14)h\). This proves (30), with the identity and the
zero cases immediate.

**The direction matters.** The forward maps still have the leakage
exhibited at the end of [the compression proof](restriction.md#3-ordinary-compression-and-its-error).
In fact \(\|(C_n-\mathcal R_n)J_j\|^2\le14h\) for each cell.
For fixed \(c,q\) in (27), the intervals between \(y_{n,0}(x_l)\)
and \(y_{n,q}(x_l)\) have length \(qh<nh\) and are disjoint as \(l\)
varies. The sum of absolute changes of \(b_j\) is at most its variation
\(2\sqrt7\), and each absolute change is at most \(\sqrt7\).
Square, sum with mesh weight \(h\) as in (14), and use convexity for
the mean over \(q\). In particular the forward discarded squared norm
at \(n=2,j=13\) still tends to \(7/26\).

This distinguishes a property of the action from a property of its
matrix elements. The equal average gives a compatible adjoint action
on these packets in the original metric. It does not construct an
isometry for the first variation, a general Hecke action, or transport
between different records.
