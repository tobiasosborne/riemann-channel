# The first three coefficients when the scalar is small

Under [the hypotheses of the conductor-five test](theta.md#result-and-normalization)
one has
\[
              |1-c_2|\le80 b,\qquad
              |1-c_3|\le120 b,\qquad
              |1-c_7|\le200 b.
\]
These bounds strengthen (1) at the indicated primes. They do
not impose any individual bound on the other multipliers.

## Proof

Use [the initial interpolation in (16)](interpolation.md#4-an-initial-function-with-a-margin-of-positivity)
and fix one pair \((p,\delta)\) from
\((2,.017),(3,.011),(7,.026)\). Keep the scalar \(b\) of the
form fixed. Perturb the **vector** in (16) by adding or subtracting
\[
                     \delta A^t(AA^t)^{-1}e_p ,
\]
where \(e_p\) denotes the row coordinate for \(p\). Denote the
complex entries of this change by \(v_j\) in the convention of
(16). Write \(F_+,F_-\) for the corresponding functions before
removing the infinite tail. Their normalized moments through
181, using \(.60p\) in place of \(\rho_p\) in (8), are exactly
\(\pm\delta e_p\).

The [certificate](checks/certificate.py) checks
\(\sum_j (|u_j|+|v_j|)<.04\). It also gives a uniform lower
bound for both functions as follows. On the ray \(x=\sigma t\),
\(\sigma=\pm1\), \(t\ge0\), the normalized correction to \(G\)
has absolute value at most
\[
      P_\sigma(t)=2\sum_j(|u_j|+|v_j|)|\lambda/z_j|
                                 e^{(\sigma\arg z_j-\theta)t}.
\]
This decreases along each ray. On each interval
\([r,r+.1]\) for \(r=0,.1,\ldots,9.9\), both normalized functions
are bounded below by
\[
             .005+e^{(-.17\sigma-\theta)(r+.1)}-P_\sigma(r).
\]
For \(t\ge10\) use \(.005-P_\sigma(10)\). Each lower bound
exceeds .001 by the interval calculation. The check covers
the closed intervals and the infinite rays.

Let \(Q\) keep just the rows beyond 181 and set
\[
                    \widetilde F_\pm=F_\pm-TQ\mathcal M F_\pm .
\]
The tail estimate (19) still holds since \(2(1.01+.04)<4\).
The change in normalized sup norm is less than
\(90\cdot2\cdot10^{-11}\), so both functions remain positive.
They average to \(F_*\) from [§4 of the proof](theta.md#4-consequences-of-the-interpolation-estimates)
by linearity. Therefore each has mass at most
\(2g_{F_*}(0)<3.4\). The two tests in (5) now give
\[
          |1-c_p|\,2C\sqrt p\log p\,e^{-.60p}\delta\le3.4 b .
\]
Substitution yields the three bounds. They are conservative.
The matrix and the proof of the right inverse are shared with
the all-prime result.
