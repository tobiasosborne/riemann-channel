# Unordered paths beyond the separated chains

Here are two additional extensions of the
[fixed packet result](packets.md). The first uses only the basic
admissibility bounds. The second allows growing unordered diagrams
from a large class of records, including independent applications
of the pinned existence construction with fixed scale exponent.

## All three-leg paths

Take any four admissible vertices \(0,1,2,3\) with distinct
adjacent primes. There is a state error \(O_{F,W}(\sum_j P_j^{-1/5})\)
in the positive norm, on reference-unit inputs. To see the cases
beyond (4), use the edge gcds \(b_j\) there.

* If \(b_0\nmid b_1\) then \(k_2<\min(k_0,k_1)\). A smaller
  final depth is covered by (4). Otherwise if \(P_3\ge P_2\)
  propagate the prefix error of (4) with Bed 15's one-step
  positive bound and add the last state error. If \(P_3<P_2\)
  use (6), since \(L_3\le L_2\le e^{k_2}\le P_j^{.01}\) for
  every earlier vertex.
* If \(b_1\nmid b_2\) then \(k_3<\min(k_1,k_2)\). It remains
  to consider \(k_0<k_3\). All intermediate divisors equal
  the final one, and every intervening modulus preserves the
  residue for the first block. The direct profile \(F_1\) in
  (7) has variation at most \(3C\). The indirect route uses
  this profile within \(\delta_1+\delta_2\) of the terminal
  argument, or encounters a zero value outside \(W\). Apply
  (6)'s variation argument to \(F_1\) at fixed final divisor
  and residue modulo \(a_3 B_3\), with spacing at most
  \(\delta_3\). The graph error against the direct route is
  at most \(3C L_3\sqrt{2(\delta_1+\delta_2)+\delta_3}\),
  as required. Add the direct state error.

## A class of growing unordered diagrams

For some fixed \(0<\alpha<1\), suppose at every vertex
\[
                        \log P\ \ge\ \exp(\alpha k).
\]
This holds eventually in the
[construction of paths](paths.md#which-records-can-occur)
with fixed \(\varepsilon\), even allowing an arbitrary sufficiently
large integer \(x\) there. Indeed \(\log P\ge10x^\varepsilon\)
and \(k\le38\log x\). One may take \(\alpha=\varepsilon/38\).
We do not infer this extra inequality for every admissible record.

Put \(m=\min k_j\), \(D_*=\max(2,4/\alpha)\). Sort the **distinct**
depths in increasing order for analysis alone. Start a new group at
each consecutive ratio exceeding \(D_*\). Allow at most \(e^m\) vertices,
with repetitions, in **any order**, and require each group with
least depth \(b\) to have largest depth at most \(\exp(\alpha b/2)\).
For example this last condition holds eventually if there are at
most \(\alpha m/(4\log D_*)\) distinct depths in the entire word,
since \(b D_*^{\alpha m/(4\log D_*)}\le\exp(\alpha b/2)\).
It holds also for arbitrarily many well separated groups of
moderate width. All fixed lengths qualify eventually.

Uniformly on this class the endpoint graph error on ordinary unit
packets is
\[
            O_{F,W,\alpha}\big(\exp(-\tfrac1{10}e^{\alpha m})\big). \tag{27}
\]
As before, use (5)'s triangle and normalization for comparing paths.
The actual arrows are never reordered.

### Holding a prefix on its last blocks

Cut the word into consecutive pieces as follows. In the remaining
suffix find the group of its minimum depth. End the next piece at
the **last** visit to that group. Continue to exhaustion. Write
\([s_i,r_i]\) for piece \(i=1,\ldots,h\), \(s_1=0,\ r_h=n\),
and \(b_i\) for its minimum depth. Its end depth is at most
\(e^{\alpha b_i/2}\). All vertices strictly after \(r_i\) have
depth greater than \(D_* k_{r_i}\). Earlier visits to higher groups
inside the piece may be arbitrarily interlaced.

Fix the chain of divisors backwards from a final one. For each
\(i<h\), at the cut \(r_i\) take the **actual raw prefix values**
after removing the sampling mass, sign and character, so a value
is \(f(y_0)\) or zero by (2)–(3). Extend this list as a function
\(F_i(y)\) by the next step's block rule at \(r_i\), with the
offset prescribed by the final residue and with clipping to \(W\).
This uses modulus \(c_i=a_{r_i}B_{r_i}\), dividing every later
block modulus and \(a_n B_n\), since all later depths are larger.
In particular \(c_i\mid c_{i+1}\). Put \(F_0=f\) for the initial
profile in this proof only. All four BV and integral bounds on
\(F_i\) are at most
\[
 V_i=8C(1+v)^2 P_{r_i},\qquad V_0=8C(1+v)^2
 \quad\text{(use the latter for \(F_0\))}.
\]
Indeed values are bounded by \(C\) and there are at most
\(v\sqrt{P_{r_i}}+2\) blocks meeting \(W\) in any one residue.
There is no monotonicity assumption **inside** a piece.

Put \(S_i=\sum_{j=s_i}^{r_i}\delta_j\) and \(U_i=V_{i-1}\sqrt{2S_i}\).
For \(i<h\) we claim
\(\|F_i-F_{i-1}\|_2\le U_i\) on every fixed residue.
To evaluate \(F_i\), the cut at \(r_i\) selects a numerator
and the unrestricted recursion then reaches \(s_i\), moving by
at most \(S_i\) from the starting real argument at every point.
The preceding cut's offset is unchanged throughout these steps.
If all tests pass, the remaining computation evaluates \(F_{i-1}\)
at this last argument. If a test fails use the outside argument
where \(F_{i-1}=0\). Thus the variation measure of \(F_{i-1}\)
in radius \(S_i\) bounds the difference. Integrate exactly as
in (7). For the final piece apply the same reasoning directly
at the sampled points. Counting at spacing at most \(\delta_n\)
bounds the graph error from the sampling of \(F_{h-1}\) by
\[
                   L_n V_{h-1}\sqrt{2S_h+\delta_n}.
\]
This also treats \(h=1\).

For each earlier piece take \(A_i=V_i+V_{i-1}\). Its change of
profile sampled at the final record has graph norm at most
\[
 O_W\left(U_i[1+\log(A_i/U_i)+2\log B_{r_i}]+A_i P_n^{-1/5}\right).
                                                                  \tag{28}
\]
Use [Bed 15 height (4)](../15-record-transport/height.md)
with variation bound \(A_i\), common modulus \(B_{r_i}^2\) and
small parameter \((U_i/A_i)^2\le1/32\) eventually. The proof
there uses that parameter only for the squared integral bound
and the real frequency split, so it can be any such number.
This charges large variation logarithmically in the integral.
The sampling term still carries the full variation. The next
depth gap ensures that even this cost is small.

### Summing the estimates

Write \(z_i=e^{\alpha b_i}\). Then
\[
 S_i\le e^m e^{-.49 z_i},\qquad
 \log V_{i-1}\le O_{F,W}(1)+z_i^{1/4},
 \qquad U_i\le e^{-.23 z_i}
\]
eventually. The middle inequality uses
\(k_{r_{i-1}}\le b_i/D_*\) and (1).
Also \(\log A_i=O_{F,W}(\exp(\sqrt{z_i}))\) and
\(\log B_{r_i}\le20\sqrt{z_i}\). Hence the first term of
(28) is at most \(O_{F,W}(e^{-.2 z_i})\), using monotonicity
of \(u\log(1/u)\) near zero. For \(i<h\),
\(\log A_i\le O_{F,W}(1)+\exp(k_n/D_*)\), so
\(A_iP_n^{-1/5}\le\exp(-.18 e^{\alpha k_n})\) eventually.
Finally \(L_n\le\exp(\sqrt{z_h})\) absorbs the crude graph
cost of the last piece. Sum over at most \(e^m\) pieces to get
(27). This argument is needed because an earlier residue can
be lost on a downward step. The nesting in the proof is only
at the selected cuts.
