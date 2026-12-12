# Where the positivity comes from

**Result relative to the stated inputs.** The [paper proof](proof.md) derives unrestricted positivity of the Bed 07 variation from [the earlier determinant, existence and prime estimates](inputs.md) and an estimate for quadratic twists proved there. It covers every finite list of positive scales with complex coefficients, including the zeta and nonreal character sectors. It also gives equality in [Bed 07, (21)](../07-theta-overlap/proof.md#72-a-single-sufficient-estimate-and-how-hard-it-is).

**What this buys for the programme.** The same estimates imply the Dirichlet critical-line assertion. Thus one may use them to supply the premise of [Bed 09](../09-dilation/dilation.md). The full twisted lattice enters through a scalar inequality at each cutoff. The analytic argument recovers positivity from that inequality and a family of twists. A direct construction of the scale-labelled packet vectors inside the original lifted spaces remains open.

## A short check of the implication

Here is a second way to finish the argument, using the notation of [§§2–3](proof.md#2-two-arithmetic-inputs-in-the-same-family). It exposes exactly how much information about zeros is already present before the regularized norm comparison.

Fix \(0<\kappa<1/2\) and \(Y>0\). Set
\[
 K=\{1/2+\kappa\le\Re s\le1,\ |\Im s|\le Y\},
 \qquad u_1=1/2-\kappa/4,\quad \alpha=1/2-\kappa/8 .
\]
Choose **one** pair \(T,d\) from Input II with \(\lambda=\kappa/48\) large enough that every error in (7) has modulus below \(1/2\) on the union of K and the disk \(|s-1|\le u_1\). This is possible since the worst exponent there is \(-\kappa/8\) and the family is finite for fixed Q. The identity \(L_\eta M_{\eta,T}/g_\eta=1+e_{\eta,T}\) shows that the twisted product B has no zeros on this union. The omitted Euler factors are units in \(\Re s>0\). Now use Input I for this d. The constant C in the one-sided estimate may depend on d.

Put \(r_1=u_1(1-u_1)\), \(p(r)=(1-\sqrt{1-4r})/2\). The formal identity (10) identifies the series Z with the Taylor series of
\[
 \frac{B(1)}{A(1)}\,
 \frac{A(1-p(r))}{B(1-p(r))}\exp[-k(p(r))] .
\]
This function is holomorphic on a neighbourhood of \(|r|\le r_1\) since \(|p(r)|\le u_1<\alpha\). No reciprocal of A away from 1 is needed. By the coefficient inequality (11), \(h r W(p(r))\preceq Z'(r)\), all terms on the left are nonnegative. Evaluating at \(0<r<r_1\) and using monotone convergence twice gives
\[
 \int_0^\infty e^{uv}\omega(v)\,dv <\infty\qquad (0<u<u_1).
\]
Consequently I is holomorphic for \(\Re s>1-u_1\), by \(|R(e^v)|\le C e^{-\alpha v}+\omega(v)\). This is the step that turns control near 1 into control at arbitrary heights for the selected d.

Identity (6) continues to that half-plane. Away from the zeros it reads
\[
 B'/B-A'/A=1+hsc+hs(s-1)I(s).
\]
The right side is holomorphic. At each point the residue on the left is the order of B minus the order of A, so the orders agree. Since B has no zeros on K, neither does A. The pole-removed product A contains the factor induced from the target character and is independent of d. Varying \(\kappa,Y\) and reflecting now puts all nontrivial zeros of the target on the middle line. The unconditional pairing (3) becomes a positive Gram integral. The original [§4](proof.md#4-bounding-the-reflection-defect-before-removing-the-regularization) additionally bounds the reflection error at positive regularization.

## Verification and limits

The determinant comparison in [Input I](inputs.md#i2-retaining-the-overlaps) uses the same columns and index in both bounds. I checked the stated size, rank, index, covolume, parameter and remainder inputs against the pinned source. Its [main comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L155) gives the same scalar estimate. The [existing one-sided criterion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean) also uses auxiliary twists. Bed 08 gives its own analytic deduction after the comparison.

Both [exact algebra checks](checks/algebra.out) and the [import audit](checks/imports.out) reproduced. The five input modules reach 793 of the 803 project modules, excluding the final reduction and its zero-exclusion criterion. This is substantial reuse of the upstream proof. The checks cover finite identities and source dependencies. The analytic argument is on paper and the upstream Lean project has not been independently rebuilt here.

Run from the repository root with Python 3 and SymPy. The second command downloads the pinned source archive and also accepts a local archive path.

~~~sh
python3 -B beds/08-positivity/checks/algebra.py
python3 -B beds/08-positivity/checks/imports.py
~~~
