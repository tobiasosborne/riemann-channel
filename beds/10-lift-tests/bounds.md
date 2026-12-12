# Calculations behind the ladder

[Back to the seven tests](REPORT.md). These are reference results and necessary tests for candidate constructions.

## 1. Doubling and the grid obstruction

For the order-four character modulo 5 with \(\chi(2)=i\), let \(d=\mathcal E(f_1,f_1)\) and \(z=\mathcal E(f_1,f_2)\). The dyadic packets of [Bed 07, §6](../07-theta-overlap/proof.md#6-the-ratio-3-for-all-primitive-characters) give
\[
 d=\tfrac12\left(\log\frac{320}{27\pi}-\gamma_{\rm E}\right),\qquad
 z=-\frac{\log(5^5/3^6)}{4\sqrt2}
     -i\frac{\log(8/3)}{6\sqrt2}.
\]
The diagonal is (18a) there. For the other entry put \(L=\log 2\). The ordinary autocorrelation is \(A(t)=(e^{-|t|/2}-e^{|t|/2}/2)_+\), so \(A(L)=0\). In [Bed 09, (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element) the forward prime terms at 2 and 3 have ordinary factors \(1/(2\sqrt2)\) and \(1/(6\sqrt2)\) after division by the prime square roots. The backward terms vanish. This gives the imaginary part. For the real part split the integral at L and put \(u=e^{-t}\) on the second half. Then
\[
 -\sqrt2\,\Re z
 =\int_0^L\frac{dt}{e^t+1}
  +\int_{1/4}^{1/2}\frac{2u-1/2}{1-u^2}\,du
 =\log(4/3)+\log(5/4)-\tfrac14\log(9/5).
\]
Thus the normalized magnitude \(c=|z|/d\) lies strictly between 0.75165 and 0.75166. The [rational certificate](checks/grid_bound.py) bounds the logarithms by their atanh expansions, uses Machin's identity for \(\pi\), and brackets Euler's constant by
\[
 H_n-\log n-1/(2n)<\gamma_{\rm E}<H_n-\log n-1/(2(n+1)).
\]
For the latter, integrate \((j+1-x)/(x(j+1))\) on \([j,j+1]\). The integral lies between \(1/(2(j+1)^2)\) and \(1/(2j(j+1))\). Sum from n to infinity and bound the lower sum by an integral. This two-packet comparison needs no assumption about zeros.

**Primitive grid.** Work in the usual real \(L^2\) metric with
\[
 (T\psi)(x)=\psi(x-1),\quad (Z\psi)(x)=e^{2\pi i x}\psi(x),\quad
 (S\psi)(x)=2^{-1/2}\psi(x/2).
\]
These units describe the rectangular grid with one unit of symplectic area in cycles. Put \(v\) of norm one, \(w=Sv\). Suppose v is approximately stabilized by T and Z up to phases. Absorb those phases in \(A=e^{-i\theta}T\) and \(B=e^{-i\varphi}SZS^*\). Since \(SZS^*\) multiplies by \(e^{\pi i x}\), \(AB=-BA\). Let
\(\delta_A=\|Av-v\|\), \(\delta_B=\|Bw-w\|=\|e^{-i\varphi}Zv-v\|\).
Then
\[
 |\langle w,Aw\rangle|\le\delta_B,\qquad
 2|\langle v,w\rangle|\le \delta_A+\sqrt{2+2\delta_B}.
\]
Indeed replacing w by Bw in both slots of the first scalar reverses its sign and changes it by at most \(2\delta_B\). For the second, replace \(2w\) by \(w+Aw\) inside the pairing with v at cost at most \(\|v-A^*v\|=\delta_A\), and use the first estimate.

As both residuals go to zero the upper bound tends to \(1/\sqrt2\). At the exact arithmetic target the larger residual must exceed 0.0524. If the overlap is measured to absolute tolerance e, replace c by \(c-e\) when testing the inequality. The proof also covers spectators whenever the two relevant full operators still anticommute. It does not exclude other lattice areas, different stabilizer directions, joint adelic constraints with a compensating commutator, or a derived pairing. In particular no obstruction to the abstract construction of Bed 09 follows.

## 2. A finite cell calculation

Use the ordinary \(L^2(dx)\)-orthonormal cells
\[
 b_{N,j}(x)=\sqrt{j(j+1)/N}\;x^{-1}\mathbf1_{[j/N,(j+1)/N)}(x),
 \qquad j=J,\ldots,K-1,\quad J\ge1 .
\]
These are normalized versions of the cells in [Bed 07, (3)](../07-theta-overlap/proof.md#2-order-packets-and-connecting-maps). Let \(T_n\) be the matrix of \(f(x)\mapsto f(nx)\) compressed in this ordinary metric. Direct integration yields
\[
 (T_n)_{jk}=\mathbf1_{\lfloor k/n\rfloor=j}
                 \sqrt{\frac{j(j+1)}{k(k+1)}}.
\]
Indeed the shrunk kth cell lies in just one jth cell up to endpoints. In the product the square roots telescope and nested floors give \(T_aT_b=T_{ab}\). An intermediate index below J cannot return, and all indices decrease or stay fixed. Thus \(T_1=I\), the \(T_n\) for \(n>1\) are strictly upper triangular, and \(T_n=0\) for \(n>(K-1)/J\).

Define finite matrices
\[
 M(z)=\sum_{n\ge1}\chi(n)n^zT_n,\qquad D=M'(0)M(0)^{-1}.
\]
Multiplying by \(M(0)\) on the right and using \(\sum_{a\mid n}\Lambda(a)=\log n\) proves
\[
 D=\sum_{n\ge2}\chi(n)\Lambda(n)T_n,\qquad
 G=A_\infty+\log q\, I+P-D-D^* .
\]
Here \(A_\infty\) and P are the real-place and pole terms of Bed 07. This is an exact finite compression of the prime term, including all the subcells with \(nj\le k<n(j+1)\). It differs from retaining only \(k=nj\) in the order restriction of Bed 07 §3.2. The generating function is a proposed test for index operations in the lift. The finite identity alone cannot explain why the lift would implement it.

For \(J=6,K=42,j=6\) the ranges \([6n,7n)\) are disjoint for \(n=2,\ldots,6\), and there are no other possible sources there. Multiplication by \(\sqrt{k(k+1)/42}\) gives the coefficients in [test 3](REPORT.md#3-does-the-geometry-separate-prime-powers-from-composites). The sign in the total Gram is negative.

**Independent real-place calculation.** By common dilation set \(N=1\) when forming entries and put \(\delta=(1-\chi(-1))/2\). In addition to the diagonal constant \(\Psi((1+2\delta)/4)-\log\pi\), compute the translation integral of Bed 09 (1). For \(j<k\) the ordinary overlap vanishes at lag zero. With \(t=\log(y/x)>0\) the one remaining shifted overlap contributes
\[
 -\sqrt{j(j+1)k(k+1)}
   \int_j^{j+1}\int_k^{k+1}
       \frac{x^{\delta-1}y^{-\delta}}{y^2-x^2}\,dy\,dx .
\]
In odd parity integrate x first, in even parity y first. The remaining endpoint logarithm is integrable even for adjacent cells. On the diagonal the ordinary autocorrelation for \(t\ge0\) is
\(((j+1)e^{-t/2}-je^{t/2})_+\). For conductor one the extra term P is \(uv^*+vu^*\) with \(u_j=1/\sqrt{j(j+1)}\), \(v_j=\sqrt{j(j+1)}\log(1+1/j)\).

**Refinement.** For subdivision by a positive integer a use
\[
 (R_a)_{kj}=\mathbf1_{\lfloor k/a\rfloor=j}
                 \sqrt{\frac{a j(j+1)}{k(k+1)}}
\]
on the correspondingly enlarged range of indices. These coefficients express the same function in the finer basis. Thus \(R_b R_a=R_{ab}\) with compatible domains, \(R_a^*R_a=I\), and \(R_a^*G_{aN}R_a=G_N\). On \([1,6)\) the expansion of \(f_r\) for \(r=1,2,3\) has coefficients \(\sqrt{Nr/(j(j+1))}\) for \(Nr\le j<2Nr\), zero elsewhere. The [numerical tests](checks/targets.py) compare the resulting three-packet Gram with the direct packet formula and check subdivisions.

## 3. From Gram error to energy error

This estimates the additional error of replacing the arithmetic metric on a **fixed** trial space. Finite mesh error relative to the infinite operator is separate. Use the exact compact profiles v and \(Cv=v-g\) from [Bed 09](../09-dilation/dilation.md#3-a-compact-way-to-apply-the-cayley-transform). Suppose the candidate metric has relative error at most \(\eta<1\) on the span of both families. Work on the actual span, removing any redundant columns. If the reference has null relations the candidate has to respect them as well.

Let F be the reference orthonormal trial columns and \(B=F^*CF\). In these coordinates the candidate trial Gram is \(I+D_0\) and the cross matrix is \(B+\Delta\), with \(\|D_0\|,\|\Delta\|\le\eta\). This follows by representing the form difference on the joint span by an operator of norm at most \(\eta\) and using that F and CF are isometries. Put \(X=(I+D_0)^{-1/2}\). Then
\[
 \|\widetilde B-B\|=\|X(B+\Delta)X-B\|
 \le h=\frac{2\eta}{1-\eta}.
\]
Indeed \(\|X\|\le(1-\eta)^{-1/2}\), \(\|X-I\|\le(1-\eta)^{-1/2}-1\), and \(\|B\|\le1\). If the candidate action introduces an additional cross-matrix error \(\xi\) in the same reference coordinates, replace h by \((2\eta+\xi)/(1-\eta)\).

Suppose \(s=\sigma_{\min}(B)>h\). For unitary polar factors Q and \(\widetilde Q\),
\[
 \|\widetilde Q-Q\|\le\frac{2h}{2s-h}.
\]
To see this write \(B=QP,\ \widetilde B=\widetilde Q\widetilde P\), and \(Y=I-Q^*\widetilde Q\). Then
\[
 PY+Y\widetilde P=Q^*(B-\widetilde B)-(B-\widetilde B)^*\widetilde Q .
\]
Integrate the right side between \(e^{-tP}\) and \(e^{-t\widetilde P}\) for \(0\le t<\infty\). The norm bound follows from the minimum eigenvalues s and at least \(s-h\).

For normal matrices each spectral point is within the norm error of the other spectrum, by the resolvent bound. To count modes separately use disjoint spectral contours with clearance larger than the error, so the ranks agree by continuation. For a matched pair x and y both in \([-T,T]\), the Cayley symbol \(c(x)=(x-i/2)/(x+i/2)\) satisfies
\[
 |x-y|=|c(x)-c(y)|\sqrt{(x^2+1/4)(y^2+1/4)}
 \le (T^2+1/4)\frac{2h}{2s-h}.
\]
For \(s\ge0.99,\ \eta\le10^{-5},\ \xi=0,\ T=15\), the last bound is below 0.00456. This budget does not estimate a geometric error that has yet to be measured. Errors only on the three initial packets cannot be substituted for an error on the joint span.
