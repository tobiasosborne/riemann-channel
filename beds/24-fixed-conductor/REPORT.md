# The ordinary conductor fixes every tied prime coefficient

Take the odd character modulo 5 with \(\chi(2)=i\) and the real
term of [Bed 09 (1)](../09-dilation/dilation.md#1-what-goes-into-a-matrix-element)
at its original speed. Use one real multiplier \(c_p\) on
\(\log p\) at every power of \(p\ne5\), and add \(b\) times the
ordinary inner product.

**Result with an interval certificate.** If the form is positive
on smooth compact log waves, then \(b\ge0\). At **exactly
\(b=0\)** one must have \(c_p=1\) for every \(p\ne5\). This
implication uses no GRH, no compactness and no hypothesis on
spectral masses. It even allows real multipliers of either sign.
GRH for the chosen character gives the usual positive compact
example by Bed 09. The proof here does not establish that existence
premise.

The [proof](theta.md) gives a weighted bound for every \(b\),
\[
 \left(\sum_{p\ne5}(1-c_p)^2 p\log^2p\,
                e^{-.76p-1.14\min(p,23)}\right)^{1/2}\le10^4 b .
\]
The weights decay rapidly, so the estimate becomes weak for large
primes when the scalar is positive. A [separate bound](first-primes.md)
gives \(|1-c_2|\le80 b\), \(|1-c_3|\le120 b\) and
\(|1-c_7|\le200 b\). For instance deleting the 2 tower costs at
least \(1/80\) in the scalar.

## How the test works

1. Multiply the squared modulus of the ordinary completion by a
   positive function of energy. The functional equation turns the
   squared modulus into a constant times the analytic square.
   The ordinary form vanishes on the resulting tests because the
   square cancels the poles of the logarithmic derivative. An
   approximation by modulated compact waves transfers positivity
   to these tests.
2. The inverse transform of the analytic square uses \(K_0\) and
   the divisor function. Complex shifts in the log variable give
   a family of moments with leading oscillations
   \(\chi(p)e^{-ipt}\). The [interpolation proof](interpolation.md)
   uses the two pairs of odd residue classes modulo 10 to control
   those oscillations. It bounds all the coupled higher powers
   and the reflected term. A finite correction handles the first
   eight primes.
3. A second finite calculation gives a positive multiplier whose
   moments vanish through 181. The first step of the interpolation
   gives a bounded right inverse on the whole sequence space with
   the stated weights. It removes the infinite residual while
   preserving positivity, then moves any chosen moment in either
   direction. This last operation forces equality at zero scalar.

In [Bed 20](../20-prime-rigidity/REPORT.md) a positive scalar permits
different coefficients even with a compact spectrum. Here the
fixed conductor rules out a strictly positive starting density
with summable prime terms, as well as a competing compact model.
In a lift argument this leaves the real-place normalization, the
character, the form of the prime terms and their ties across powers
as substantive inputs. The result does not identify those inputs
on a lift or apply directly to independent changes at different
powers. [A character and its conjugate](../28-coherent-pole/twist.md#a-zero-drift-control-on-just-the-odd-conductor-five-sector)
give a counterexample to that extension on the actual divisor
layers under the character's GRH.

The [earlier argument](rigidity.md) gives a separate proof with
no interval computation if GRH holds for this character and
\(\sum_{p\le X}|1-c_p|^2\ll X^{1-\delta}\) for some
\(\delta>0\). It also locates negative tests on compact windows.
The stronger theta proof does not depend on this argument.

## Reproduce

Run from the root with Python and python-flint 0.9.0. The optional
second script also uses NumPy and SciPy.

~~~sh
python3 -B beds/24-fixed-conductor/checks/certificate.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B beds/24-fixed-conductor/checks/quadrature.py
~~~

The [certificate](checks/certificate.py) and [saved output](checks/certificate.out)
use 256-bit ball arithmetic. They check the two matrix lower
bounds, the initial function's envelope, the tilt masses and
the constants for the infinite correction. The return operator
has norm at most 0.456 and the residual has norm below
\(2\cdot10^{-11}\). The proof explains how the finite interval
statements cover all energies and the infinite series.

The [quadrature](checks/quadrature.py) and [output](checks/quadrature.out)
are independent floating-point diagnostics of the formulas.
Direct integration on the middle line matches a complex correction
to within \(4.7\cdot10^{-15}\). Keeping only first powers raises
the discrepancy to 0.066 and conjugating the character raises it
to 3.39. This comparison checks the orientation and the ties.
It supplies no bound used in the proof.
