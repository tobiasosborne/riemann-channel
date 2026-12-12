# The finite rotation and the logarithmic quadrature

This lemma quantifies the passage from the actual order-\(P\) transform [(G5)](geometry.md#3-rotation-and-mixed-entries) to an integral. It works for any integer \(B\) divisible by 5 with \(B^2\mid P-1\), and the estimates need \(h=B/\sqrt P\le1/16\). The application takes \(B=q_2\) of the record.

## 1. Two sizes from the same label

Write \(e(t)=\exp(2\pi i t)\), \(\delta=1/(B\sqrt P)\), \(h=B^2\delta\), \(H=1/(2h)\), \(L=1+\log P\). Both the position and frequency labels in \(\mathbb F_P\) are written \(j/B\), with \(|j|<P/2\) and division in the field. Abbreviate \([j]=j\bmod B^2\). The real and residue labels are \(j\delta,[j]\). In each residue class the real spacing is \(h\). For \(\lambda\in\mathbb Z/B^2\) put
\[
 \beta_\lambda=\lim_{n\to\infty}
 \frac{1}{B^{n-2}}\!
 \sum_{\substack{c\bmod B^n\\ c\equiv\lambda\bmod B^2}}
       \log\frac{B}{\gcd(c,B^n)} .
 \tag{S1}
\]
For the comparison use the height \(A(j/B)=\log|j\delta|+\beta_{[j]}\) for \(j\ne0\), and \(A(0)=0\). The actual finite prescription replaces \(\beta_\lambda\) by \(\beta^\circ_\lambda=\log(B/\gcd(\lambda,B^2))\), the \(n=2\) term, throughout. The lemma below applies to either choice. The last section interprets the conditional means, and the [main proof](REPORT.md#finite-places) calculates the correction from the finite orders.

To verify the limit, let \(S=\{p:p\mid B\}\), \(m_p=v_p(B)\). In the coset
\[
 \lambda/B+B\prod_{p\in S}\mathbb Z_p
   \quad\text{inside}\quad B^{-1}\prod_{p\in S}\mathbb Z_p ,
\]
\(\beta_\lambda\) is the mean of \(\sum_{p\in S}\log|x_p|_p\) with normalized uniform measure on this coset. Indeed (S1) truncates each valuation of the numerator at \(n m_p\). Its mean tends to \(v_p(\lambda)\) if the residue is nonzero modulo \(p^{2m_p}\), and to \(2m_p+1/(p-1)\) otherwise, by the geometric tail \(\sum_{i\ge1}p^{-i}\). This also gives \(|\beta_\lambda|\le2\log B\) and a finite evaluation algorithm. The coset itself has measure \(1/B\) for the Haar measures giving \(\mathbb Z_p\) mass 1.

## 2. A sampling lemma with a growing residue quotient

For each of two inputs take functions \(g_\lambda(t)\) on \(\mathbb R\) supported in \(1/B\le|t|\le4\) satisfying
\[
  \sup|g_\lambda|\le1,\qquad \|g_\lambda\|_1\le4,\qquad
  {\rm Var}(g_\lambda)\le4 .
\]
Here variation includes jumps and uses the actual sampled representative. Use a prime on a letter for the second input. Define
\[
 \begin{split}
 u_{j/B}&=P^{-1/4}g_{[j]}(j\delta),\\
 w_\mu(t)&=B^{-1}\sum_{\lambda\bmod B^2} e(-\lambda\mu/B^2)
                  \int_{\mathbb R}g_\lambda(x)e(xt)\,dx,\\
 Q(g,g')&=B^{-1}\sum_{\lambda\bmod B^2}
   \int_{\mathbb R}(\log|t|+\beta_\lambda)
       (\overline{g_\lambda(t)}g'_\lambda(t)+
        \overline{w_\lambda(t)}w'_\lambda(t))\,dt .
 \end{split}                                                    \tag{S2}
\]
The prime on \(g'\) or \(w'\) never denotes differentiation.

**Lemma.** Use the same residue weights in \(Q\) and \(Q_P\). For the right side \(Q_P(u,u')\) of (G5),
\[
             |Q_P(u,u')-Q(g,g')|
      \ \le\ 10^4 B^3 h L^2 .                                      \tag{S3}
\]

The proof only uses the bound \(2\log B\) on the absolute residue weights, valid for either version.

**Exact splitting.** The congruence gives
\(B^{-2}\equiv(1-P)/B^2\pmod P\), where the right side is an integer. In the actual group pairing this says
\[
 \zeta^{(j/B)(k/B)}=e(j\delta\, k\delta)\,e(-jk/B^2).
 \tag{S4}
\]
The two factors force the real spacing once the same coordinate system is used on both sides. Let \(\widetilde w\) denote \(w\) with each integral replaced by
\[
 h\sum_{j\equiv\lambda\bmod B^2}g_\lambda(j\delta)e(j\delta t).
\]
We may sum over all integers since \(H\ge8\) and the input vanishes outside \([-4,4]\). Thus
\[
 (Fu)_{k/B}=P^{-1/4}\widetilde w_{[k]}(k\delta).
\]
In particular each term of (G5) uses exactly the measure \(h/B=P^{-1/2}\), with neither an extra covolume nor an extra phase.

**Fourier estimates.** On any translate of the mesh of width \(h\), the rectangular sum for a function of bounded variation has error at most \(h\) times its variation. This follows by integrating the oscillation on each mesh interval. The same proof bounds the \(L^1\) distance to the function that holds each sample constant in the centered cell. The integral transform of \(g_\lambda\) has modulus at most \(\min(4,1/|t|)\), by integration by parts. Its sampled transform has modulus at most \(\min(8,1/|t|)\) for \(|t|\le H\). For the second bound use summation by parts to get \(4h/|1-e(ht)|\) and \(|\sin(\pi ht)|\ge2h|t|\) in this range.

The transform of the centered step function is the sampled transform times \(\sin(\pi ht)/(\pi ht)\). Consequently the difference between the sampled and integral transforms is at most
\[
 4h+\frac{(\pi ht)^2}{6|t|}\le5h
\]
with the continuous interpretation at zero. After summing the residue phases,
\[
 |w_\mu(t)|\le B\min(4,1/|t|),\quad
 |\widetilde w_\mu(t)|\le B\min(8,1/|t|),\quad
 |\widetilde w_\mu(t)-w_\mu(t)|\le5Bh.                              \tag{S5}
\]
The first bound holds on the whole line. Also \(|\partial_t w_\mu(t)|\le128B\) by the support and \(L^1\) bounds.

**Logarithmic sums.** Here are details of the constants, for one residue and before multiplying by \(1/B\). Write \(a(t)=\log|t|+\beta_\mu\). At all nonzero samples in \((-H,H)\) we have \(|a|\le2L\), since \(\delta\ge1/P\) and \(B^2<P\). Give the zero sample weight 0.

* On the position side the rectangular error is at most \(32 h L\). The product has variation at most 8, the weight has magnitude at most \(2L\) on the support, and its total variation on the two support intervals, including the jumps to zero at their ends, is at most \(12L\).
* On the Fourier side replacing the two sampled transforms by the integral transforms costs at most \(480 B^2 h L^2\). By (S5) the product error is at most \(60 B^2 h\min(1,1/|t|)\). The mesh sum with factor \(h\) of this last minimum is bounded by \(2h+2(1+\log H)\le4L\), by monotonicity on each half-line.
* Put \(b(t)=\overline{w_\mu(t)}w'_\mu(t)\). On \(h\le |t|<H\) the weight is bounded by \(2L\), the product by \(16B^2\), and \(\int_{-H}^H |\partial_t b|\le 512B^2(4+\log H)\le2048 B^2 L\). The interior variation of the weight is \(2\log(H/h)\). Including four endpoint jumps, the variation of the truncated product \(ab\) is at most \(4300 B^2 L^2\). This gives a rectangular error at most \(4300 B^2 h L^2\).
* For \(|t|<h\), at most three samples and the integral together cost at most \(160 B^2 h L\), using \(\int_0^h|\log t|\,dt=h(1-\log h)\). The missing integral at \(|t|\ge H\) costs at most \(2B^2(\log H+1+2\log B)/H\le8 B^2 h L\) by (S5).

Sum over the \(B^2\) residues and divide by \(B\). This proves (S3).

## 3. Interpretation of the comparison integral

Regard \(g_\lambda(t)\) as the value at real coordinate \(t\) on the coset of §1 and extend by zero off the indicated finite balls. With additive characters whose product on rational arguments of denominator dividing \(B^2\) at the finite places of \(S\) is \(e(-x)\), its joint additive Fourier transform has values \(w_\mu(t)\). Concretely, at \(p\) use \(e(-\{x\}_p)\) where the fractional part is the negative-power part of the base-\(p\) expansion. For such rational arguments the sum of these fractional parts differs from the argument by an integer. On a coset at frequency \(\mu/B\) the phase is constant, giving the finite sum in (S2). Off the frequency balls, translation by an element of \(B\prod\mathbb Z_p\) with nontrivial phase forces the transform to vanish. These facts apply in both directions. Therefore (S1) integrates the finite log size **exactly** on position and on Fourier cosets. The only approximation in (S3) is the real sampling and its cutoff, including the treatment of the origin.
