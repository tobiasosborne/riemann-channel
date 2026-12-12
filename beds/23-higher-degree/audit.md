# What has actually been checked?

These are work notes for a referee. The high-degree arguments
are proposed mathematics. No human expert report, independent
formal proof or numerical solution of the infinite fixed point
is available. A separate AI review attempted to break the original
equal-mass construction, its residue calculation and the basic
higher-degree deduction. It identified no fatal error. Its
suggestions included the even symmetry and the boundary test
written up here. A second AI review checked the polynomial
variant separately, including the nonlinear tails and the
applicability of the cited axioms. It found no fatal gap and
recommended making the modulation and strip estimates explicit.
Those details are now in [§2](polynomials.md#2-a-real-signed-replacement).

The second review also suggested recovering a continuous
weighted Fourier bound from the sampled first coefficients
and detecting the designated prime in a logarithmic derivative.
The [new calculation](pairwise.md) pursues this idea through
the endpoint. The uniform exponential moments and two-sided
rates in that calculation have not received a separate review.

## Dependency and error checks

| Step | Necessary check | Where the estimate comes from |
|---|---|---|
| Poisson summation in the cumulative density | The inverse-composed test is Schwartz. Move contours before expanding the test into Fourier waves. | [Bed 20 (11)](../20-prime-rigidity/equal-masses.md#2-analytic-quadrature) uses a positive lower bound for the real part throughout the strip. The zero harmonic cancels the continuous integral. |
| Differentiating a moving grid | A frequency derivative costs a factor comparable to the height. A change of phase also costs the size of the integrated density change. | In (12) the worst bound is an integral of a constant times \(K|k|Y^{2-2\pi K c_0 d |k|}\log^2Y\). It is exponentially small for large \(K\). The factor \(e^{du}\) is absorbed by \(e^{-au}\). |
| Prime averaging | The error must hold for arbitrarily large modulation, with the log of its size. | [Bed 20 (13)](../20-prime-rigidity/equal-masses.md#3-a-uniform-estimate-for-the-four-prime-phases) scales the bump **after** combining the modulation with the zero ordinate. The pole main term is divided by four for the original construction. The all-prime variant uses the full pole main term. |
| Whole towers | Inversion must recover every power with the prescribed coefficient. | [Bed 20 (15)–(16)](../20-prime-rigidity/equal-masses.md#4-correcting-a-fourier-error-with-tied-prime-coefficients) first truncates the \(u\) integral. The reference averages cancel. A compact Fourier test sees a finite prime sum. The unsplit residual admits a polynomial bound for passage to the limit. |
| Contraction | The nonsmooth positive and negative parts cannot be differentiated in a Lipschitz estimate for differences. | [Bed 20 (17)](../20-prime-rigidity/equal-masses.md#5-the-strip-estimate-and-the-fixed-point) integrates by parts only in the linear \(1-D\) term. The other term uses the minimum in (13) with split at \(4\log(1+\log Y)\). |
| Residues | The Poisson test is neither smooth at zero nor compact. | [Bed 20 (18)](../20-prime-rigidity/residues.md) cuts off and mollifies. The cusp gives a bounded measure in the second derivative. Quadratic decay suffices for the spectral sum. |
| Continuation | A logarithmic derivative with nonintegral residues does not automatically give a single-valued function. | [The product proof](implication.md#checking-the-axioms) multiplies the whole identity by \(K\), including the real-place term. Each new residue is one. Reflection of the product leaves the possible imaginary linear exponential unchanged. |
| Polynomial factors | Changing one pair of unit parameters changes every power. Even at zero trace the multiples of \(K\) survive. | [Polynomial variant (15)–(17)](polynomials.md#3-account-for-all-remaining-powers) charges both effects. The baseline costs \(O(2^{-K(1/2-a)})\), the changes use a summable majorant with exponent \(-3/2+3a\). |
| Twists | A standard nonlinear twist has a compulsory pole and can refute an overly small coefficient bound. | [The boundary test](abscissa.md) gives matching upper and lower bounds. For the polynomial variant the local terms at degree \(K\) need [a separate endpoint argument](polynomials.md#4-completion-and-convergence-tests). |

In the original construction \(P_\nu(u,0)\) counts the normalized
weight of primes in one residue class. Bounding it at zero does
not by itself give cancellation at other frequencies. The
unit-interval count for zeros at height \(x\) enters before
taking the minimum with that trivial bound. The distinction
matters for the estimate uniform on the infinite strip.

## Two attempted contradictions

1. **Strong multiplicity one.** The weighted comparison in
   [Farmer, Pitale, Ryan and Schmidt, (2.20) and Theorem 2.3](https://arxiv.org/pdf/1305.3972#page=11)
   requires control of a series with summand
   \(p |A_p|^2(\log p)p^{-\sigma}\) for \(\sigma>1\), where
   \(A_p\) is the **difference** of prime coefficients. For a
   single proposed example the analogous series against zero
   already diverges at \(\sigma=1+1/K\). The estimate
   \(a_p=O_K(p^{-1/2+\varepsilon})\) does not give the needed
   comparison between two members. The [pairwise calculation](pairwise.md)
   goes further. It predicts divergence for every distinct pair
   at \(\sigma=1+1/K\), which is already inside the region of
   convergence required in (2.20).
2. **An automatic twist theorem.** The ordinary character twist
   of the first example cannot be holomorphic at the absolute
   convergence boundary. This rules out an argument relying on
   such extra twist axioms. The polynomial variant does not use
   the same prime phase and has no corresponding absolute-value
   twist assertion.

A future review should check the uniform analytic estimates with
the actual test conventions, the use of vertical contour shifts
for the full family of densities, and whether an applicable
rigidity theorem rules out the polynomial family. Both claimed
constructions would have large consequences. Agreement of the
finite checks is insufficient evidence for the existence assertion.

## Direct prime check from the second review

[The modulation diagnostic](checks/modulation.py) compares
actual first-prime sums to both poles, the digamma kernel, the
zero sum and the removed higher powers of zeta. The
[saved check](checks/modulation.out) covers 12 configurations,
including negative modulation and both signs of the imaginary
part. At the larger cutoff its maximum absolute discrepancy
is below \(4.6\cdot10^{-9}\). This is a finite numerical check.
The computed zeros are absent from the construction and there
is no certified tail estimate in the diagnostic.
