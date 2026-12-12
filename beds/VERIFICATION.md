# Reproducing the checks in Beds 19–28

All 26 programs below reproduced the tracked output byte for
byte in a fresh run on 12 December 2026. The environment used
Python 3.12.3, NumPy 1.26.4, SciPy 1.11.4, mpmath 1.2.1 and
python-flint 0.9.0. The flint package supplies Arb for Bed 24.
Floating-point output can differ with library versions and
thread settings.

With those packages available, run this Bash block from the
repository root. It writes results to a fresh temporary directory
and leaves the saved outputs alone.

~~~bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
results=$(mktemp -d)
count=0
for script in beds/{19-*,2[0-8]-*}/checks/*.py; do
    bed=$(basename "$(dirname "$(dirname "$script")")")
    out="$results/$bed-$(basename "$script" .py).out"
    python3 -B "$script" > "$out"
    diff -u "$(dirname "$script")/$(basename "$script" .py).out" "$out"
    count=$((count+1))
done
printf 'Matched %s saved outputs in %s\n' "$count" "$results"
~~~

The scripts use assertions, so leave Python optimization disabled.
The list covers the Python checks in these ten beds only.
The reports below distinguish which statements require a
certificate and which computations are exploratory.

| Bed | Programs | Scope |
|---|---:|---|
| [19](19-unmarked/REPORT.md) | 3 | Frame traces, divisor layers and scalar calibration |
| [20](20-prime-rigidity/REPORT.md) | 1 | Quadrature and prime replacement identities |
| [21](21-integer-masses/REPORT.md) | 2 | Fourier kernel and finite period candidates |
| [22](22-zero-mode/REPORT.md) | 2 | Rational Gram certificates and sampled coherent pole |
| [23](23-higher-degree/REPORT.md) | 2 | Polynomial identities and modulated prime tests |
| [24](24-fixed-conductor/REPORT.md) | 2 | Arb certificate for the interpolation bounds and separate numerical quadrature |
| [25](25-common-response/REPORT.md) | 2 | Block measurement, shift identities and short-wave scalar tests |
| [26](26-grid-code/REPORT.md) | 3 | Finite registers, resource bounds and the leading constant |
| [27](27-local-grid/REPORT.md) | 4 | Finite waveform, bands, taper and reduced-code tests |
| [28](28-coherent-pole/REPORT.md) | 5 | Integer and rational signs, direct theta wave, hidden twist and launch selection |

A matching run includes negative controls and missed practical
targets. For example the [larger base](28-coherent-pole/checks/launch.out)
misses its common finite accuracy thresholds. Several physical
tests precede digit discretization. None of the programs
evaluates a full admissible chain, builds the pinned Lean project,
or computes the infinite fixed point behind the provisional
higher-degree claim. Agreement with the saved output does not
independently verify the paper proofs.
