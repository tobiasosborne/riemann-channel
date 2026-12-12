# Which states are squeezed?

Here is the interface between the physical isometry and the
lift. Use the cofinal records, a fixed primitive character and the
terminal motion and measurement of
[Bed 18 (13)–(19)](../18-rational-clock/spectrum.md#two-successive-outputs).
For a general conductor use the extension and the extra window
condition of [Bed 22](../22-zero-mode/operator.md#controlling-unprojected-motion).
Use the flat encoding. The [trace version](../19-unmarked/geometry.md)
has the same finite entries. The geometric inputs are the pinned
ones there. We assume GRH for this sector to identify the limiting
positive space and its spectrum.

## An arbitrary compact input

Let \(D_R\) be the entire derivative in the measurement, \(X,Y\)
the input and moved columns, \(G_R=X^*D_R X\) and
\(K_R=X^*D_R Y\). Write \(Q_R\) for the polar unitary of
\(G_R^{-1/2}K_RG_R^{-1/2}\). On the orthogonal complement of
its fixed vectors take \(H_R=\frac i2(I+Q_R)(I-Q_R)^{-1}\).
Write \(P_R\) for projection onto that complement. Use symbols
\(f\) for fixed compact piecewise smooth BV packets, in physical
position as in Bed 18. Prepare finite logical amplitudes
\[
  z_R(f)=P_R G_R^{-1/2}X^*D_R J_R f,\qquad
  v_R(f)=z_R(f)/\|z_R(f)\| .                                     \tag{11}
\]
Here \(J_R f\) is the lift encoding. Take nonzero packets in the
limiting norm. They fit and (11) is defined eventually. This is
a measured projection onto a launch mesh. No spectral location,
arithmetic reference matrix or value of a prime coefficient is
needed in (11). The inverse square root is only taken on the
positive measured input Gram that passed the mesh test. There is
no square root of the full signed variation.

For precision we show convergence of (11), since resolvent
convergence alone is not a statement about one particular
preparation. Keep \(F,G,A_0,W_R\) and the embedding \(F W_R^*\)
of Bed 18. For the limiting launch family \(v_j\) let
\(b_f=(E(v_j,f))_j=G^{1/2}F^*f\). The entry estimate (15) there
with the second column replaced by \(J_R f\) gives
\[
       \|X^*D_RJ_Rf-b_f\|\le (\log k)^{-1/2+o(1)} .               \tag{12}
\]
Indeed the error in the first slot pairs in ordinary norm against
the graph bound on the fixed second slot. On the intended pair
the sampling estimate and missing-layer errors have the same
\(e^{O(n)}\) costs as in (15). A fixed piecewise smooth packet
uses the BV bounds, with no derivative of its jumps required.
The number of entries \(2n^2+1\) is \((\log k)^{o(1)}\).
The inverse square root costs at most \((\log k)^{1/8}\).

Before deleting fixed phases, the exact comparison vector maps to
\[
 F W_R^*G_R^{-1/2} b_f=F A_0^{-1/2}F^*f ,
\]
using \(G_R^{1/2}G^{-1/2}=W_R A_0^{1/2}\).
This tends to \(f\) by Bed 18 (18) and density of the meshes.
The projection onto the embedded finite-energy coordinates
converges strongly to identity by (19) there, first on bounded
spectral windows with regular endpoints and then by exhaustion.
Thus deletion of exact fixed phases also costs \(o_f(1)\).
The embedded \(z_R(f)\) tends in norm to \(f\). The same proof
applies simultaneously and linearly to a finite family, before
the normalization in (11).

## Uniform time comparison

Let \(I_R\) be the isometric embedding on the finite energies,
\(f^\circ=f/\sqrt{E(f,f)}\), and define comparison errors
\[
 a_R(f)=\|I_Rv_R(f)-f^\circ\|,\qquad
 b_R(f,T)=\sup_{|t|\le T}\|
   (I_R e^{itH_R}I_R^*-U_t)f^\circ\|.
\]
Both go to zero at fixed \(T\), the second by the bounded-window
spectral argument of Bed 18 (19). These errors are for analysis,
not inputs to the encoding. Insert \(H=H_R\) into
[the physical construction](realization.md) and write
\(\psi_f=Vv_R(f)\). On the full time interval,
\[
 \left|\langle\psi_f,\mathsf U_t\psi_g\rangle
   -\frac{E(f,U_t g)}{\sqrt{E(f,f)E(g,g)}}\right|
 \le \Delta+a_R(f)+a_R(g)+b_R(g,T).                              \tag{13}
\]
Apply (9) first, then replace the two normalized logical vectors
in the embedding by \(f^\circ,g^\circ\) at unit operator cost.
On a fixed independent trial family these estimates extend
uniformly over normalized linear combinations by the positive
minimum eigenvalue of its limiting Gram.

One schedule is to take \(T=A=n\) at the passing mesh of Bed 18,
\(\epsilon=1/n\) for \(n\ge2\), and require \(m\) divisible by
\(2n!\) in the resource rule. This uses only the measured matrix
size and norm and the mesh index. It gives (13) tending to zero
on every **fixed** time interval and all the fixed rational
stabilizers in (1). The physical estimates are uniform on the
larger interval as well, but no convergence rate for the logical
error on growing time intervals is asserted.

**Scope of the encoding.** The range of \(V\) is the code whose
leakage we bound. It contains all finite clock coordinates,
including ones outside a chosen test family. There is no claim
that the span of three test packets alone is invariant. The
digit unitary is independent of the character and the clock.
The prepared states depend on both. This realizes the clock in
a physical representation once its measured finite Hamiltonian
is given. It does not derive that matrix from the grid constraints.
