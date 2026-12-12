# One vacuum operation gives the zeta pole and predicts conductor 7

**Tests 4c and 4d.** The same prescription gives the full limiting
Gram for every fixed primitive character on complete windows,
including zeta. It produces the two Poisson terms by applying
an extra operation on actual lifted translates. The operator is
built without branching on the character. It is an extension of
the frozen finite Bed 11 derivative. Its extra entries vanish on
every old fixed nonprincipal family.

Take the constant translation mode on the finite lift. It reads
the ordinary integral of a packet in the trivial sector. Apply
the inverse angular weight before projecting and it reads the
integral against \(dx/x\). Pairing those two readings supplies
the pole correction. In a nontrivial character sector, the unit
residues cancel both readings. [The finite construction](operator.md)
proves the exact identity, sampling bounds, and a full-array
norm bound using an expanding window selected from the record.

**Why this correction?** The uncorrected zeta correlation has
a forward growing component and its reflected partner. The
[one-sided Laplace test](necessity.md) forces two different
eigenvalues, \(1/2\) and \(-1/2\), for the translation action on
any stationary finite-rank correction making motion bounded.
The unique possible correction of minimum rank two is exactly
the two crossed moments, with coefficient one. This necessity
does not assume RH. It is a statement about the limiting form.
The finite implementation and regulator remain choices.

## Feedback

On \([1,7)\) the same rule was used on 36 cells and on 48 cells
at the second resolution. The [rational certificates](certificates.md)
prove that all four measured matrices are positive throughout
the applicable range. The first integer depths for relative
Gram error below one are 752 and 1123 for zeta, 94 and 131 for
the quadratic character modulo 7. Both bare zeta comparison
matrices have a negative direction. These finite conclusions
use the indicated geometric inputs without GRH.

[Two synthetic levels](checks/zero_mode.out) evaluate the
rank-one factors of the extra operation and differentiate the
finite metric. At \(B=35,\ P=122507351\), the zeta diagonal
is 0.69300771 against \(\log 2\). The largest additional entry
on the three packets is below \(1.7\,10^{-8}\) in each of the
modulo-5 and modulo-7 sectors. These runs test the correction
in isolation. They do not execute the full admissible chain.

Under GRH for the sector, the [Bed 18 cyclic spectral theorem](../18-rational-clock/spectrum.md)
extends to this metric on cofinal records, with the extra
window check in [the operator proof](operator.md#controlling-unprojected-motion).
This remains a paper proof using Bed 11's pinned declarations.
Lean was not rebuilt. No canonical endomorphism of the whole
unmarked automorphic module or physical grid code is asserted.

## Reproduce

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/22-zero-mode/checks/certificate.py
python3 -B beds/22-zero-mode/checks/zero_mode.py
~~~
