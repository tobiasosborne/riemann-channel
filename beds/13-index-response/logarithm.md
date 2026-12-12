# From the restrictions to the same directed response

We first use the [unweighted maps (10)](restriction.md#1-which-sublattice)
unchanged. This gives the logarithmic response with the divisor boundary
but without the extra angular cutoff. We then retain the frequency
layers counted in [the variation (5)](output.md#a-count-from-the-finite-fourier-transform)
to compare even at finite \(k\).

## 1. Character and index

The inclusion \(A_a\subset A_{an}\) sends generator coordinates on
the quotient modulo 5 to their multiples by \(n\). On the function
\(\chi\) on this quotient, extended by zero at 0, the pullback is
\(\chi(n)\chi\). This is the character line selected **before** the
envelope in (1). For \(5\nmid n\) one can implement its pullback by
the inverse of the block permutation of [Bed 11, §1](../11-doubling/REPORT.md#1-prescription-before-comparison)
for any unit modulo \(B\) lifting \(n\bmod 5\). For \(5\mid n\) the
pullback on this line is zero. It would be wrong to extend by zero on
nonunits modulo \(B\) for this step, since it would kill 2 and 3.

Thus we use the scalar action of the inclusion on the fixed conductor
line together with restriction of the block translation variables.
These are separate operations. In (10) the offset \(c\) stays fixed,
so no character phase is already included. The pullback on the
conductor line is not a permutation of the *enveloped* coefficients.
In particular (15) gives a nonzero restriction at 5 even though its
character-weighted action vanishes.

On \(V_0\) form the sum over indices, with no supplied log coefficients,
\[
 \mathcal M(z)=\sum_{n\ge1} n^z\chi(n)\mathcal R_n,\qquad
 \mathcal D=\mathcal M'(0)\mathcal M(0)^{-1}.
 \tag{17}
\]
The sum terminates at 6. The weight \(n^z\) uses the index in (9).
Indeed with \(O\) diagonal at label \((a,c,l,\epsilon)\) of value
\(\log(Bl/\sqrt P)\), one has \(\mathcal M'(0)=[\mathcal M(0),O]\)
by (10). This is a log index since \([L_a:lL_a]=l\).
In particular the derivative can be taken from a commutator. For
\(\mathcal M=\mathcal M(0)\), (12) gives
\[
 \mathcal M^{-1}=\sum_n \mu_{\rm Mob}(n)\chi(n)\mathcal R_n,\qquad
 \mathcal D=\sum_{n\ge2}\chi(n)\Lambda(n)\mathcal R_n.           \tag{18}
\]
For the first identity multiply out using inclusion-exclusion. For
the second, right multiplication by \(\mathcal M\) sums
\(\sum_{d\mid n}\Lambda(d)=\log n\), obtained by counting the positive
powers of each prime dividing \(n\). In particular at 4 the log is
\(\log4-\log2=\log2\), at 6 it is \(\log6-\log2-\log3=0\).
Both ordered factorizations are needed at 6, where \(\chi(6)=1\).
These cancellations hold on \(V_0\) itself.

**The frozen height.** At the very labels in (10), (2) uses
\(A(t)=\log(u/\sqrt P)\) since \(\gcd(Bu/a,B^2)=B/a\).
Consequently \(0\le O-A_Z=\log(1+c/u)\le h\) on \(V_0\).
One may use the actual unmodified position height instead of the
log index in the commutator, with
\[
 \|[\mathcal M,A_Z]\mathcal M^{-1}-\mathcal D\|
 \le 2\|\mathcal M\|\|\mathcal M^{-1}\|h\le40h .                \tag{19}
\]
Here the norm is the original terminal operator norm on \(V_0\).
The sums for \(\mathcal M\) and its inverse have at most 5 and 4
nonzero terms respectively of norm at most one. \(O\) is only a way
to evaluate the index derivative. It never replaces \(A_Z\) in the
metric family.

## 2. What compression does

The ordinary matrix of the compressed log derivative is
\(D_0=H^{-1}J^*\mathcal D J\). For comparison with the *form* (2)
use \(D_{\rm ind}=HD_0=J^*\mathcal D J\). Write
\(\mathcal P=\{(2,1),(3,1),(2,2)\}\), the surviving indices in (18).
By (14)–(15),
\[
 \begin{split}
 D_{\rm ind}&=\sum_{(p,d)\in\mathcal P}
     \chi(p^d)(\log p)\alpha_{p^d} F_{p^d},\\
 \left|\left(D_{\rm ind}-\sum_{(p,d)\in\mathcal P}
     \chi(p^d)(\log p)\alpha_{p^d}T_{p^d}\right)_{jr}\right|
   &\le42 h\log12 .                                            \tag{20}
 \end{split}
\]
Thus the maximum error of the **index** prediction on the same 20
scaled probes differs from \((\log3)/(k+1)\) by at most
\(42\sqrt{41}\,h\log12\). The leading loss at 3 exceeds
\(2\log2/(4k+1)\). This result uses no Fourier comparison. In (7)
the coefficients instead use \(\tau_{p,d}\). The precise difference
of the two pre-sampling factors is positive,
\[
   \alpha_{p^d}-\tau_{p,d}
      =\frac{1-p^{d-\ell_p}}{(p-1)\ell_p}.
 \tag{21}
\]
In particular these two procedures agree in the limit but need not
give the same finite answer.

There is a further distinction if one **first compresses** all the
maps and only then takes the logarithmic derivative. Define \(D_1\)
by (17) on the cells with \(\widetilde T_n\) in place of
\(\mathcal R_n\). For \(n>1\), (14) is supported on \(r\ge nj\),
so a word with product at least 7 vanishes. Expanding the inverse
of identity plus the strictly upper sum therefore gives exactly
\[
 D_1-D_0=-\chi(4)(\log2)\mathcal E_{22}
    -\chi(6)\big((\log2)\mathcal E_{23}+(\log3)\mathcal E_{32}\big).
 \tag{22}
\]
By (16) its Euclidean operator norm is at most
\((\log2)/(2\ell_2^2)+(\log12)(3\delta+\delta^2)\).
Equation (18) is an exact log identity before compression.

## 3. Accounting for the angular cutoff by restrictions

The finite correction (21) has an interpretation using the **same**
index restrictions with a cutoff on the available steps. In (5) an
elementary change to denominator \(ap\) ends at \(b=v_p(ap)\).
The nested frequency balls surviving orthogonality have indices
\(s=b,\ldots,m_p\). Relative to \(b\), their weights are precisely the
fractions of residues of valuation \(s-b\) in \(\mathbb Z/B\),
\((1-1/p)p^{-(s-b)}\). This count is exact since \(b\ge1\).
For a longer jump to \(ap^d\), (5) uses the same range starting at
the **final** valuation \(b=v_p(ap^d)\).

Accordingly, for each \(w\bmod B\) keep an elementary \(p\)-step of
(10) only if its ending valuation plus \(v_p(w)\) is at most \(m_p\).
Use \(v_p(0)=+\infty\), or truncate the valuation at \(m_p\) with the
same effect. This is a flag of sublattices read by divisibility on the
residue quotient already in the level data. The quotient is available
by rounding the eigenangles of \(Z((1-P)/B)\) as in Bed 11. The
average below is just a finite count, with no auxiliary state.
For a general index keep all its successive steps. Explicitly
\[
 (\mathcal R_n^{[w]}v')_{a,c,l,\epsilon}
   =\left(\prod_{p\mid n}
      \mathbf1_{v_p(an)+v_p(w)\le m_p}\right)
               (\mathcal R_n v')_{a,c,l,\epsilon}.               \tag{23}
\]
Equivalently keep an arrow precisely when
\(\gcd(n,anw/\gcd(B,anw))=1\). Indeed a prime dividing \(n\)
divides this quotient exactly for an excess valuation. This test
uses only integers from the inclusion and the residue, without a
list of primes.
The empty product is 1. The original maps are the \(w=1\) case.
Only moving primes are tested, just as a log in one variable uses
the identity in the others. At each moving prime the last step has
the strongest inequality, independent of order. Thus (12) holds for
each \(w\), with the same implementation (11) omitting some pairs.
This proves (18)–(19) separately for each \(w\). Denote the resulting
log derivatives by \(\mathcal D^{[w]}\).

Take the mean **after** the logarithmic derivative. At a surviving
prime power \(p^d\) with final valuation \(b\), the retained fraction
is \(\sum_{t=0}^{m_p-b}(1-1/p)p^{-t}=1-p^{b-\ell_p}\), exactly (5).
Summing over \(a\) therefore gives (6) without assigning any local log
coefficients to the maps. Hence
\[
 \begin{split}
 D_{\rm cut}
    &=B^{-1}\sum_{w\bmod B} J^*\mathcal D^{[w]}J
      =\sum_{(p,d)\in\mathcal P}
         \chi(p^d)(\log p)\tau_{p,d} F_{p^d},\\
 \boxed{\quad |(D_{\rm cut}-D_{\rm out})_{jr}|
           \le42h\log12+E .\quad}                               \tag{24}
 \end{split}
\]
This follows from (7) and (15), and uses no inversion of the measured
Gram. Over the 20 scaled entries multiply the bound by \(\sqrt{41}\).
Using the commutators with \(A_Z\) instead costs at most an additional
\(40h(1+14h)\) before scaling by (19) and \(\|J\|^2\le1+14h\).
The averaging is in a complex measurement. If applied as a rational
average of integral operators the extra scalar denominator would
divide \(B\). As with (2), logarithms are Archimedean only.

The flags in (23) express a count from the rotation integral. They are
an additional comparison, not a claim that the raw derivative (17)
has those flags automatically. Neither (20) nor (24) changes the
encoding, heights, scalar normalization or action of \(W\).
