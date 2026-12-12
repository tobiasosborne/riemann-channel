# Can a finite Hamiltonian recover the zeros from arithmetic?

**Yes, conditionally, in the scalar model of [Bed 07](../07-theta-overlap/proof.md).** Assume Dirichlet GRH for one primitive character. This gives a positive metric on packets. Their scale changes are unitary in that metric. The question here is whether one can build finite Hamiltonians that recover the generator of those scale changes, using only arithmetic data to assemble the matrices.

The [derivation](dilation.md) gives a construction. Instead of differentiating sharp windows, work with the bounded Cayley transform \(C=(H-i/2)(H+i/2)^{-1}\). For a compact log profile g and \(v=(\partial_y+1/2)g\), its action is simply \(Cv=v-g\). Both sides have compact support. This makes each matrix entry accessible from a finite sum over prime powers, the real-place integral and the pole correction. Section 5.1 shows that even the original dyadic packets at rational scales suffice, with a bound on the sampling error.

The finite resolvents converge in Hilbert–Schmidt norm. On any bounded frequency window with endpoints away from the spectrum, every distinct zero ordinate is recovered and no spurious frequencies persist. Each ordinate gives one direction. The spectral weight of a known packet recovers the zero's multiplicity in the limit.

## Reproduce the experiment

From the repository root, with Python 3.10+, NumPy, SciPy and mpmath installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B beds/09-dilation/checks/verify.py
~~~

The [matrices](checks/clock.py) use the smoother compact packet of §3. Only after assembly does the [verification](checks/verify.py) scan the critical line for sign changes. The [saved output](checks/verify.out) covers ζ, the complex character modulo 5 with χ(2) = i, and the quadratic character modulo 7. Across 18 comparisons the largest absolute frequency error at 307 trial states was below 0.0026. These floating-point checks certify neither completeness nor simplicity.

## What remains

GRH supplies positivity here. [Bed 08](../08-positivity/REPORT.md) gives a separate paper argument for this premise from the upstream determinant and arithmetic inputs. The geometric question is whether the full theta lifts themselves produce these rational-scale overlaps under compatible transport. The marked oscillator coordinate and the chosen variation of its metric leave that question open.
