# The integer mass test

**Result.** In the explicit-formula model on compact log waves,
integer spectral weights in the ordinary packet normalization
force a primitive Dirichlet sector. No zero list is prescribed.
No functional equation is assumed for the candidate. The
[modulo-5 proof](converse.md) allows a changing price even at
each separate prime power. The [classification](classification.md)
removes all first-prime phases as assumptions and handles both
parities and the two possible pole conventions.

The hypotheses are important. Take the real-place term at fixed
logarithmic speed, allow an arbitrary scalar, and allow complex
coefficients \(b_{p,r}\) at \(\log p^r\) of size at most
\(C p^{r\theta}\), \(\theta<1/2\), in the normalization of
[(1)](converse.md#the-claim). Assume positivity and a generator
with compact resolvent for translation. For each distinct energy
\(\gamma\) measure
\[
       m_\gamma=\frac{\|P_\gamma u\|^2}
                      {|\int u(y)e^{i\gamma y}\,dy|^2}
\]
on any test with nonzero denominator. The quotient is independent
of the probe. Require these numbers to be **integers**.

Then the effective conductor \(Q\) is an integer and the coefficients
are \(\xi(p)^r\) for one primitive character \(\xi\) of conductor
\(Q\) and matching parity. The two pole terms are present exactly
for conductor one. The spectrum consists of the ordinates of that
sector and the weights are the orders. In particular with the
first-prime rays of the order-four character \(\chi(2)=i\)
modulo 5, even the unknown scalar is forced to vanish. If the
conductor has already been fixed at 5, a single value at 2 fixes
the odd character.

This direction requires no GRH input. It would imply the zero
line for the identified sector from the hypotheses. Existence
of a positive compact model with this normalization remains a
substantive input. Under the corresponding GRH the usual
arithmetic examples meet the hypotheses by Bed 09. Integrality
of a finite lattice alone does not establish the integer test.

## Mechanism

1. A Poisson kernel measures the real part of a logarithmic
   derivative in a right half-plane. Its residues are exactly the
   normalized packet masses. The integer condition makes the
   continued completion single-valued.
2. Reflection of the product and Mellin inversion give an ordinary
   theta transformation. Its odd or even point masses have Fourier
   support on the same lattice. This forces an integer period.
3. Coprime multiplicativity on the units gives a character.
   The remaining local series are rational because their
   coefficients are eventually periodic. Reflection and the
   strict growth bound remove the exceptional factors.

In the more restrictive model with a common nonnegative multiplier
on all powers at each prime, every false periodic candidate fails
the very first Fourier coefficient by at least
\(1-1/\sqrt2=0.2928932188\ldots\). This is a [sharp finite
test after periodicity](converse.md#a-quantitative-obstruction-for-one-price-per-prime).
It gives no universal rounding tolerance for approximately
integer weights.

## Reproduce

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B beds/21-integer-masses/checks/kernel.py
python3 -B beds/21-integer-masses/checks/periods.py
~~~

The [kernel check](checks/kernel.out) compares quadrature and the
prime expansion with independent differentiation of the completed
Dirichlet function. The [period check](checks/periods.out) tries
1,528 period and deleted-prime pairs through \(Q=2000\) and
verifies the theta reflection sign. Neither program checks the
infinite hypotheses numerically.

[Bed 20](../20-prime-rigidity/REPORT.md) is the complementary
test with the integer condition removed. Multiplying an entire
experiment by an integer to make its fractional masses integral
also changes its real-place speed, so it leaves the degree-one
hypotheses used here.
