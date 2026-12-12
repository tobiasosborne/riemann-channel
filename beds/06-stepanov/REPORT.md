# Size and divisibility

The most useful distinction in the November discussion is between **taking another step** and **changing resolution**. Taking powers reveals a growing mode. A map between resolutions tells us which modes are new. Even a map that preserves the symplectic form can introduce a new mode outside the desired bound.

Start with [the question about connecting maps](discussion.md#connecting-maps) or open [Size and Divisibility](explainer/size-and-divisibility.html) locally. Figure 4 builds the auxiliary polynomial. Figure 8 compares three powers of the same graph. In Figure 9, choose the double ring of 8 and unwrap it. Figure 10 returns to arithmetic.

## Three calculations to keep

**1. One sign table supports two arguments.** At 17 the Paley table satisfies \(S^2=17I-J\). Its rank is 16 over the rationals and 9 modulo 17. The real eigenvalue bound allows four mutually adjacent points. In the finite field, a clique of size \(m\) forces \(m(m-1)\) roots with multiplicity in degree 8. This allows three, attained by \(\{0,1,2\}\). The hypothetical four-point clique requires its own polynomial. [Construction](discussion.md#paley) · [Enumeration and coefficients](checks/paley.out)

**2. The two ways of counting give different sequences.** For the three evaluation points \(0,1,3\) at 17, summing the quadratic character over monic polynomials of degrees 1, 2 and 3 gives \(6,17,0\). The first two coefficients give

\[
\det(I-uM)=1+6u+17u^2,\qquad
M=\begin{pmatrix}0&-1\\17&-6\end{pmatrix}.
\]

The sums of the signs of \(x(x-1)(x-3)\) in the three extension fields are \(6,-2,-90\). These equal **minus the traces of the powers** of \(M\). Keeping every seventeenth coefficient recovers the answers modulo 17. It loses the size information. The positive form in [the matrix calculation](checks/paleylink.out) uses the full coefficients. [Direct field counts](checks/transfer.out) · [Explanation](discussion.md#polynomial-powers)

**3. The old spectrum can be perfect and the cover can still fail.** For a regular graph of degree \(q+1\), put \(B_0=I\), \(B_1=A\), \(B_{m+1}=AB_m-qB_{m-1}\). Each \(B_m\) sums the non-backtracking walks of lengths \(m,m-2,\ldots\). The signed table \(T_m=B_m-qB_{m-2}\) for \(m\ge 2\) has eigenvalue \(z^m+(q/z)^m\) when \(\lambda=z+q/z\). This preserves the bound \(2q^{m/2}\) on modes in the band. It amplifies a mode outside the band.

Petersen makes the change of resolution look easy. Of 64 signings up to switching, 62 give new eigenvalues strictly inside the band. The two exceptions supply an extra trivial eigenvalue. The eight-sided prism gives a better test. Cross both rails at one seam of the prism to get the sixteen-sided prism. Its new sector contains \(1+2\cos(\pi/8)\approx2.8478>2\sqrt2\). The sum and difference of the sheets split the step and the symplectic form exactly in both examples. [Walk and cover checks](checks/link.out) · [Prism example](explainer/check.cjs) · [Interpretation](discussion.md#symplectic)

## What is left open

[Bed 04](../04-right-space/REPORT.md) constructs a fixed space using Weil positivity. [Bed 05](../05-two-cutoff/REPORT.md) shows that the surviving signed comparisons cannot force positivity in a single sector. Can the integral theta lifts supply maps **before the common term cancels**, with the correct pairings for independent superpositions of cutoffs in one character sector? The finite examples show why a decomposition by itself falls short.

The most concrete next test from the discussion is the [fourth moment](discussion.md#polynomial-powers) over a moving third point. The second moment follows from pairwise overlaps. Expanding the fourth introduces four-point sums, so a proposed induction needs a way to control those using lower-level information. The [observed moments](checks/moments.out) alone give no such bound.

## How to retrace the work

The [brief](BRIEF.md) is retrospective. The [long note](discussion.md) follows the dialogue of 26–30 November 2026 and includes a [correction log](discussion.md#corrections) and [list of open questions](discussion.md#questions). Its account of Alpöge’s argument takes Dirichlet GRH as the discussion’s premise. This recovery did not build the Lean development or verify the historical literature claims.

The original scratch files were temporary. Source preserved in the working session allowed us to reconstruct the scripts and the ten-figure page, including its later edits. The copies here include corrections, assertions and new cross-checks. The two symplectic scripts became one. The local page embeds its calculations and uses fallback fonts offline.

| Topic | Programs | Recorded runs |
|---|---|---|
| Cliques, overlaps, moments | [paley](checks/paley.py), [inner](checks/inner.py), [moments](checks/moments.py) | [cliques](checks/paley.out), [intersections](checks/inner.out), [moments](checks/moments.out) |
| Congruences and character sums | [transfer](checks/transfer.py), [paleylink](checks/paleylink.py), [exact](checks/exact.py) | [fields](checks/transfer.out), [step](checks/paleylink.out), [p = 5](checks/exact5.out), [p = 7](checks/exact.out) |
| Walks and covers | [spheres](checks/spheres.py), [powering](checks/powering.py), [link](checks/link.py) | [spheres](checks/spheres.out), [powers](checks/powering.out), [covers](checks/link.out) |
| [GKP](discussion.md#gkp) and [quadratic fields](discussion.md#adeles) | [symp](checks/symp.py), [gkp](checks/gkp.py), [adele](checks/adele.py) | [modes](checks/symp.out), [labels](checks/gkp.out), [field and zero scan](checks/adele.out) |
| Embedded figure calculations | [Node checks](explainer/check.cjs) | [results](explainer/check.out) |

From the repository root, with Python 3, NumPy, SymPy, mpmath and Node.js installed, run the following in a shell. The checks use assertions and leave the captured output alone.

```sh
(
  set -e
  cd beds/06-stepanov/checks
  export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
  for program in *.py
  do
    python3 -B "$program"
  done
  python3 -B exact.py 5
  node ../explainer/check.cjs
)
```

The polynomial replay checks all 63 and 215 nontrivial characters through degree six. Counts and residue identities use exact arithmetic. Fourier transforms, eigenvalue estimates and the truncated Gaussian explicit formula use floating point. The zero scan detects sign changes and makes no completeness claim. The GKP checks establish relations between displacement labels and leave phases undetermined.
