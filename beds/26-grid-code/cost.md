# Why approximating the clock costs excitation

The exponential growth in the resource bound of
[the construction](realization.md#energy-and-an-explicit-choice-of-resources)
has a necessary component. The following lower bound allows any
digit space and any digit unitary. It only requires a literal real
squeeze as a tensor factor. The relevant approximation is in
state norm on a clock eigenstate.

Let \(\psi\) be a unit vector of finite oscillator excitation,
with arbitrary spectator space. Suppose for some \(t>0\),
unitary \(D\) and \(|z|=1\),
\[
         \|(S_t\otimes D)\psi-z\psi\|\le\delta,\qquad
                                  0<\delta<1/2 .
\]
Then with the oscillator units of (10),
\[
       \langle N\rangle_\psi+\tfrac12
             \ \ge\ \frac{\exp(t\lfloor1/(2\delta)\rfloor)}
                              {20\sqrt{10}} .                    \tag{14}
\]
In particular a uniform intertwining estimate on a nonzero
finite-dimensional unitary clock always has this cost, by
choosing any eigenvector. The argument does not require the
stabilizer assumptions.

Put \(n=\lfloor1/(2\delta)\rfloor\). By telescoping, \(n\)
applications differ from the original ray in norm by at most
\(1/2\). Initially the interval \(|x|\le r=\sqrt{10}\|x\psi\|\)
has probability at least \(9/10\). After the applications the
probability of that interval is at least
\((\sqrt{9/10}-1/2)^2>1/5\) by the triangle inequality on the
projected states. Since the digit part is unitary, this equals
the initial probability of \(|x|\le r e^{-nt}\).

For a vector-valued wave of unit norm,
\(\sup_x\|\psi(x)\|^2\le2\|\psi'\|_2\), by integrating the
derivative of its squared norm and using Cauchy–Schwarz. The
smaller interval therefore has probability at most
\(4r e^{-nt}\|\psi'\|_2\). Combining the bounds and using
\[
 \pi\|x\psi\|^2+\|\psi'\|^2/(4\pi)
                      \ge\|x\psi\|\|\psi'\|
\]
proves (14). This does not give the same cost for a requirement
on only a few scalar matrix elements.

There is also a simple digit cost for the **exact** commutator
in (1). If real displacement steps \(1/q\) in each direction
are compensated on the entire tensor product by two finite
digit unitaries, the digit commutator is \(e^{2\pi i/q^2}I\).
Its determinant is one, forcing the digit dimension to be a
multiple of \(q^2\). The register in (1) attains that count
for its full step \(1/m\). Approximate compensation on just
the code does not imply this divisibility.
