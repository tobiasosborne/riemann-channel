# A finite Fourier transform through the entire chain

This is the geometric part of the doubling construction. All the vectors below are in the domain of the chain on good forms. They are combinations of the translates of **one and the same ramified source form**. The transform will be a single element of the finite level group, acting by an integral right translation on the terminal automorphic forms. There is no auxiliary Hilbert space in the construction.

References in this section are to the public `grh/src` tree at [revision 72fead102f663d5c7a407964a13dc0cf9d977207](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). I use the indicated declarations as hypotheses. This is a paper argument and I did not rebuild the Lean project.

## 1. The module on which to operate

Use a record with row rank \(r_0\ge4\), weight \(b>2\) and odd level prime \(P=\texttt{levelPrime 0}\). Write
\[
 G=\texttt{chosenGL}=\prod_w {\rm GL}_{r_0}(k_w),\qquad
 V=\texttt{targetForms},\qquad h_\xi(u,v)=
 \langle\Theta_\xi u,\Theta_\xi v\rangle_{\rm last}.
\]
The product runs over the chosen places above both level primes. At a place above \(P\) the residue field [has cardinality \(P\)](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L426-L442). The action \(\rho\) is the restriction of `principalRep` to the image of the central projection \(e_0\). Here \(\xi\) ranges over `MFoldTwist`, including 1, and the Hermitian form is antilinear on the left. Put
\[
 I=\bigcap_{\iota}\{y\in V:\ \Theta_\xi y\text{ is integral at }\iota
       \text{ whenever } (\ell,\operatorname{normQ}(\xi))=1\},
 \qquad \iota\mid\ell .
\]
These are the [domain and level action](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L278-L300), the [central projection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L336-L399) and the [twisted lattice, including injectivity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L45-L116). In particular all \(h_\xi\) are positive definite.

**Transport.** Every \(g\in G\) preserves \(I\) and every \(h_\xi\). Indeed
\[
 (\Theta_\xi\rho(g)y)(u)=(\Theta_\xi y)(u k_{\xi,g}),
 \qquad k_{\xi,g}=\texttt{firstBlockLift}(\xi,g).
 \tag{G1}
\]
This is [`lowerChain_principalRep`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L401-L451). The element is in the standard compact, with reduction \({\rm diag}(g,1)\) at the chosen places and 1 at the twist places. It normalizes the last level and preserves its character by [the definition of the level and character](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L315-L375). Right multiplication thus permutes the classes in the last norm. The pointwise Hermitian products descend to the classes and stabilizers are trivial. This proves isometry, also by polarization. At every \(\iota\), the gauge of a value at \(u\) equals its gauge at \(u k_{\xi,g}\) by [`weylGauge_mul_of_mem_integralAbove`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L128-L161). Apply this at every argument, then use the inverse action. See also the [same gauge step for the good projection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L490-L517). Thus every sum of group operators with algebraic integer coefficients maps \(I\) into \(I\).

All these actions keep the fixed parameter `paramW` on the domain and `columnsY`, `lastEntry D.m` at the endpoint. They use the original kernels on every edge. Variation of a Fock monomial degree would require a separate admissibility argument. The order labels here will be characters of a one-parameter unipotent subgroup.

**Seed.** Choose any nonzero column \(y_0=\texttt{normalizedPoincare}(1,\phi)\) with \(\phi\) in the integral spanning set of [`span_short_integralRamified_eq_top`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L242-L258). Such a column exists by [`enough_forms`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L443-L453), since \((1-4/b^2)\dim V>0\), and [`coe_normalizedPoincare`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L183-L210) identifies all the translates with \(\rho(g)y_0\).

A common integer makes this column integral. In the [singleton index argument](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L338-L368) one can take
\(e_\ell=(\dim\texttt{SourceForm})\,\texttt{divisibilityError}(\ell)\),
[zero outside finitely many primes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L41-L56).
By [the meaning of index](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L144-L164) at each \(\iota\mid\ell\) a scalar of valuation at most \(e_\ell\) takes \(y_0\) into the local intersection. So does \(\ell^{\lceil e_\ell\rceil}\) by the module property. Use \(y=(\prod_\ell\ell^{\lceil e_\ell\rceil})y_0\in I\). Equivalently take the least positive integer that works. Write \(U=\operatorname{span}_{\mathbb C}\rho(G)y\).

## 2. A forced nontrivial action

One must prove that a suitable group acts nontrivially on these particular columns. A large ambient matrix group alone would not ensure this.

Decompose \(e_0\) into its good tuple idempotents and take any tuple \(c\) with \(e_c y\ne0\). The [definition of good tuples](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L139-L155) and [the two-prime condition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L358-L379) give some \(w\mid P\) with \(c_w\) [primitive, in particular irreducible](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L51-L56). Take the unipotent radical \(N\) of the stabilizer of the first coordinate line in this factor. Then
\[
 e_c\sum_{n\in N}n=0
\]
in the group algebra by [`sum_coeff_tupleIdem_radicalHom`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/TraceFormula/CuspidalType.lean#L211-L232). Indeed each coefficient is a coset sum, and summing over matrices in that lemma repeats each radical element equally often. If \(N\) acted trivially on \(U\), applying this identity to \(y\) would give \(|N| e_c y=0\).

Consequently the elementary transvection \(1+E_{14}\) acts nontrivially on \(U\). Otherwise the kernel on \(U\), normal in \(G\), would contain all its conjugates, including \(1+uE_{1j}\) for \(j\ne1\) and every nonzero \(u\in k_w\), which generate \(N\). We may now work in the **prime subfield** of \(k_w\). The tuple argument proves existence only. There is no need to divide by a group order at any finite place.

## 3. Rotation and mixed entries

In four rows of this factor, extended by the identity elsewhere, put
\[
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 H(u,c)=\begin{pmatrix}1&u^tJ/2&c\\0&I_2&u\\0&0&1\end{pmatrix},
 \qquad u\in\mathbb F_P^2,\ c\in\mathbb F_P.
\]
Write group elements also for their operators. Use
\[
 X(t)=H((t,0)^t,0),\quad Z(s)=H((0,s)^t,0),\quad C(c)=H(0,c),
 \quad W={\rm diag}(1,J,1),\quad D(a)={\rm diag}(1,a,a^{-1},1).
\]
Multiplication adds the central term \(u^tJu'/2\). In particular
\[
 Z(s)X(t)=C(st)X(t)Z(s),\qquad
 WX(t)W^{-1}=Z(t),\quad WZ(s)W^{-1}=X(-s),\quad
 D(a)X(t)D(a)^{-1}=X(at).
 \tag{G2}
\]
These are all operations in (G1).

Set \(\zeta=\exp(2\pi i/P)\). There is a nonzero \(v\in I\cap U\) with
\[
 C(c)v=\zeta^c v,\qquad Z(s)v=v.
\]
In fact \(C(1)\) acts nontrivially by §2. Its order divides \(P\), and diagonal conjugations scaling the first row give every nontrivial eigencharacter, including the displayed one. On that central eigenspace any \(Z\)-character can be shifted to zero by \(X\), using (G2). Thus for some \(g\in G\)
\[
 v=\sum_{c,s\in\mathbb F_P}\zeta^{-c} C(c)Z(s)\rho(g)y\ne0 .
 \tag{G3}
\]
The operator is \(P^2\) times the joint projector and the translates span \(U\). The sum preserves integrality even above \(P\). One can simply try the chosen places and translates until (G3) is nonzero. Any successful choices give the same normalized answers.

Let \(E_k=P^{-1}\sum_s\zeta^{-ks}Z(s)\). These are mutually orthogonal projections for every \(h_\xi\). Write
\[
 L(u)=\sum_{t\in\mathbb F_P} u_t X(t)v,\qquad
 (Fu)_k=P^{-1/2}\sum_{t\in\mathbb F_P}\zeta^{kt}u_t .
\]
The summands of \(L\) lie in distinct \(E_t\) and have basis norm \(\|v\|_\xi\). Moreover
\[
 E_k W L(u)=\sqrt P\,(Fu)_k E_k Wv,\qquad
 \|E_k Wv\|_\xi^2=\|v\|_\xi^2/P .                       \tag{G4}
\]
The first identity uses \(WX(t)=Z(t)W\). For the second, \(Wv\) is fixed by all \(X\), which transitively permute the \(Z\)-eigenspaces on this central character. Sum the equal squared norms. This avoids any multiplicity-one assumption, including the assumption that \(Wv\) belongs to the span of the \(X(t)v\).

For any real height \(A(k)\) set \(A_Z=\sum_k A(k)E_k\). On the actual terminal image transport \(A_Z,W\) by (G1). Give this image the varying norm obtained by applying
\[
                  e^{zA_Z/2} W e^{zA_Z/2}
\]
before its usual norm, with \(z\) real. This defines a positive Hermitian metric for every \(z\) and specializes to the initial metric at zero. Only the Archimedean **metric** varies. The finite modules and the vectors to be measured are held fixed. No exponentials or normalized spectral projectors have to act on an integral lattice. By (G4) the derivative of the polarized pairing on \(\Theta_\xi L(u),\Theta_\xi L(u')\), divided by \(h_\xi(v,v)\), is exactly
\[
 \boxed{\displaystyle
   \sum_k A(k)\left(\overline{u_k}u'_k+
                  \overline{(Fu)_k}(Fu')_k\right).}                  \tag{G5}
\]
Thus a single right translation performs the mixing of the lifted columns. This is a formula for the measured variation, without prescribing a Fourier matrix as an operator on a separately chosen orthonormal frame. Positivity of this derivative on a proposed packet span still needs proof.
