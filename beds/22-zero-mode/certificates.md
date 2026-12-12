# Fixed-window certificates for conductors 1 and 7

Use the original base \(18480\cdot9239\) with exponents
\(4k,k,k,k,k,k\) at \(2,3,5,7,11,9239\) and \(k\ge28\).
The sectors are zeta and the quadratic character modulo 7.
All scales in \([1,7)\) fit the regulator and the original base
contains every prime needed in this window. These **finite sign
and relative-error certificates use no GRH input**. They use the
pinned geometric hypotheses as in Bed 14.

Use the 36 reciprocal cells at \(N=6\) and test the same rule
on 48 cells at \(N=8\). The orthonormal cells are
\[
 b_j(x)=\sqrt{j(j+1)/N}\,x^{-1}{\bf1}_{[j/N,(j+1)/N)}(x),
 \qquad N\le j<7N .
\]
Let \(G\) be the complete reference, \(\widetilde G\) the
measured matrix and \(\eta=\|G^{-1/2}(\widetilde G-G)G^{-1/2}\|\).
[The rational verification](checks/certificate.py) gives the
following strict intervals. The last column is an iff condition
on the depth of any applicable record, with no assertion of
existence at each small integer.

| Conductor | Cells | Minimum of \(G\) | Range of \((k+1)\eta\) | \(\eta<1\) |
|---|---:|---|---|---|
| 1 | 36 | (0.0032866411, 0.0032866412) | (752, 756.51) | \(k\ge752\) |
| 1 | 48 | (0.0021298352, 0.0021298353) | (1123, 1129.38) | \(k\ge1123\) |
| 7 | 36 | (0.0120940943, 0.0120940944) | (94, 95.36) | \(k\ge94\) |
| 7 | 48 | (0.0086880787, 0.0086880788) | (131, 133.02) | \(k\ge131\) |

In all four cases
\((k+1)(\widetilde G-G)>-G/10\). The measured Gram is therefore
positive even below the relative-error threshold. Both bare
zeta reference matrices have a certified negative direction
before the new term is included. The [saved output](checks/certificate.out)
also gives the minimum of the measured matrix conditional on
\(k=28\).

## Exact matrices

To keep rational multipliers, remove the factor
\(\sqrt{j(j+1)}\) from each cell. Common dilation reduces the
calculation to \(x^{-1}{\bf1}_{[j,j+1)}\). The ordinary matrix
is now \(W_{jj}=1/(j(j+1))\). In this basis the conductor-one
pole matrix has entries
\[
  W_{jj}\log(1+1/l)+W_{ll}\log(1+1/j)
\]
in positions \(j,l\), by the two actual integrals in (3)–(4)
of [the operator proof](operator.md).

For an interval \([j,l)\) with \(j<l\), set \(a=1/j,b=1/l\)
and \(h_0(x)=x\log x,\ h_0(0)=0\). The squared real plus
conductor contribution for the reciprocal profile is
\[
 \begin{split}
 C_q(a-b)+h_0(a)-h_0(b)-h_0(a-b)
 +(-1)^{\delta+1}\left[
     (h_0(2a)+h_0(2b))/2-h_0(a+b)\right],\\
 C_q=\log(q/(2\pi))-\gamma_{\rm E}.
 \end{split}
\]
For odd parity this is the interval calculation of
[Bed 12](../12-three-scale/entries.md). For even parity only
the opposite-sign integral changes sign in
[Bed 11 (8)](../11-doubling/REPORT.md#real-place), since the
two real halves now have equal signs. In reciprocal variables
this integral including its factor \(1/2\) is
\(\tfrac12\int_b^a\int_b^a (x+y)^{-1}dx\,dy\), equal to
the bracket. This gives the indicated sign. Take zero for a
coincident endpoint. The half mixed difference of interval
squares gives all polarized entries. At \(m=p^r<7\) the
forward prime matrix is \(\chi(m)\log(p)W_{ll}\) in row
\(\lfloor l/m\rfloor\) and column \(l\) when the row is in
the range. Add its transpose for \(E_m\) and subtract from
the background to form \(G\).

## Entire admissible depth range

Put \(J_p=(\log p)/(p-1)W\) for \(p\ne q\) and \(J_q=0\)
when the conductor is 7. By (5) with
\(r=(k+1)/(4k+1)\), up to a Hermitian error bounded between
\(\pm10^{-12}W\),
\[
 \begin{split}
 (k+1)(\widetilde G-G)&=D(r)=rA+B,\\
 A&=J_2+2E_2+3E_4,\\
 B&=J_3+J_5+J_7+J_{11}+J_{9239}+\tfrac32E_3+\tfrac54E_5.
 \end{split}
\]
Indeed the dropped geometric tails are bounded in ordinary
coordinates by
\[
 \sum_p\frac{\log p}{p-1}
      \left(p^{-\ell_p}+2\sum_{d\ge1,\ p^d<7}p^{d-\ell_p}\right)
   <\tfrac12\,10^{-12}
\]
by the code at \(k=28\), decreasing thereafter. The sampling
allowance absorbs the pole evaluation too. On the ordinary unit
ball both resolutions have four profile bounds \(\le64\) by
[Bed 14](../14-dilation-metric/signs.md#2-two-complete-cell-families-without-grh).
Hence \(|H_f(a)|\le64\) for \(a=0,1\),
\({\rm Var}(x^{-1}f)\le128\) on this support with zero extension,
and the error in the cross term is at most \(10^5h\) by (4).
The remaining cost \((k+1)(64^2 E_{\rm samp}+10^5h)\)
is below the other half by [Bed 17 (2)](../17-prime-completeness/records.md).

The interval code imports the rational logarithms, Euler constant
enclosure and congruence tests of [Bed 14](../14-dilation-metric/checks/certificate.py).
For a proposed threshold \(t\), check the global upper relative
bound and lower form bound at both endpoints of \([1/4,29/113]\).
A common integer witness makes \(tG-D(r)+10^{-12}W\) negative
on that vector at both endpoints. For \(k\ge t\), test
\((t+1)G-D(r)-10^{-12}W>0\) at \(1/4,(t+1)/(4t+1)\).
Affinity proves all intermediate inequalities. These are precisely
the two sides of the claimed iff, including \(k=t-1\).
Floating point proposes test vectors and checks agreement with
the separate quadrature and incidence calculation in Bed 10.
All signs use integer congruences with interval radii included.
