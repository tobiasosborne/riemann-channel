# What does a Hecke walk measure?

## Summary for a physicist

**0.1 PROVED (§§1–6).** For a finite cutoff \(x\), watch an observable that acquires the phase \(n^{-i\tau}=\exp(-i\tau\log n)\) when a jump multiplies a size coordinate by \(n\). Write its generator eigenvalue as \(S-R\), with \(R\) the total jump rate. Its decay rate is \(R-\Re S\). In the commutative example, a zero of multiplicity \(m\) on the sampling line contributes \(+m\log x+O(1)\) to decay above background. Its width in frequency is of order \(1/\log x\). The finite-cutoff observable is smooth even at the zero. For the Riemann zeta function there is also a known, often larger, frequency-dependent background from its pole. Moving the sampling line a fixed distance to the right makes the zero signal saturate. The Dirichlet zero-location theorem in this note is the premise stipulated in the brief, including the conductor-one case.

**0.2 PROVED (§§7–13).** Choosing a neighbour uniformly divides each adjacency eigenvalue by the degree. If the local parameters come in blocks of length \(t\) in rank \(n\), the leading phase of such a block has weight \(p^{-(n-t)/2}\) at prime \(p\). The argument of the *full* sector \(L\)-function is always shifted by \((n-1)/2\). These statements describe different coefficients. In rank two a tempered sector (both local parameters have modulus one) therefore reaches real part \(1/2\) with rates proportional to \(\log p\), without a factor \(1/p\). The total clock rate is then asymptotic to \(x/2\).

**0.3 PROVED (§§10–14).** A jump uniformly distributed over a sphere and a jump encoding the logarithmic derivative at a prime power generally give different operators. The latter can have negative entries on the tree. On the actual two-state space at discriminant 11 **all** the normalized power operators are stochastic. This gives an exact positive-rate realization of the good-prime arithmetic sum. Quantum jump operators can fail to commute while leaving all the arithmetic decay rates on a classical subspace.

**0.4 CONDITIONAL (§§5,12–13).** For the modular form at level 11, the statement that all its nontrivial zeros give isolated logarithmic peaks on the same critical line uses the open Riemann hypothesis for its \(L\)-function. The construction and its finite-cutoff identities require no such hypothesis.

**0.5 CHECKED (§15).** Direct sums through \(10^6\), independent computation of zeros, reconstruction of small Brandt matrices by lattice enumeration, and matrix tests reproduce the signs, the two different shifts and the quantum embedding. They establish no zero-location theorem.

## 1. The clock and its observables (A1)

**1.1 PROVED.** Fix a modulus \(q\) and the finite group \(G\) of invertible residues modulo \(q\) (the trivial group for \(q=1\)). A character \(\chi\) is a homomorphism from this group to unit complex numbers, extended periodically and by zero on nonunits. Primitive means it does not come from a smaller modulus. Write \(s=\sigma+i\tau\) for the real weight and frequency. Put \(W_x(y)=(1-y/x)_+\), where the subscript means maximum with zero. The von Mangoldt weight \(\Lambda(p^k)=\log p\) for prime \(p\), integer \(k\ge1\), is zero elsewhere. For \(x\ge2\) and **any real** \(\sigma\), use \(r_n=\Lambda(n)n^{-\sigma}W_x(n)\) for \(n\) coprime to \(q\). On bounded observables \(f(g,u)\), \(u>0\), let \(U_nf(g,u)=f(gn,nu)\). The backward generator, total clock rate and eigenvalue are
\[
 A=\sum_n r_n(U_n-I),\qquad R_q=\sum_n r_n,\qquad
 A[\chi(g)u^{-i\tau}]=(S_\chi(s;x)-R_q)\chi(g)u^{-i\tau},
 \quad S_\chi=\sum_n\Lambda(n)\chi(n)n^{-s}W_x(n).
\]
Indeed substitution gives the multiplier term by term. Every rate is nonnegative and there are finitely many. If \(R_q>0\), \(P=\sum r_nU_n/R_q\) is a Markov transition, and
\(e^{tA}=e^{-tR_q}\sum_{j\ge0}(tR_q)^jP^j/j!\) preserves positivity and constants. If \(R_q=0\) the evolution is the identity. Thus no explosion occurs. The positive decay \(D=R_q-\Re S_\chi\) lies between 0 and \(2R_q\). On the infinite dilation space these are bounded characters, or generalized Fourier modes in \(L^2(du/u)\).

**1.2 PROVED.** On the Hilbert space of square-integrable functions for counting measure on \(G\) and \(du/u\), translate kets by \((g,u)\mapsto(gn,nu)\) with the unitary \(V_n\). This preserves the measure and has an inverse. The state generator \(\sum r_n(V_n\rho V_n^\dagger-\rho)\) is in Gorini–Kossakowski–Lindblad–Sudarshan (GKLS) form, with jump operators \(\sqrt{r_n}V_n\). Its adjoint acts on multiplication by \(f\) as multiplication by \(Af\), by conjugation. A finite realization of a *chosen* frequency uses the group register and a qubit with jump unitary \(|g\rangle\mapsto|gn\rangle\) tensored with \({\rm diag}(1,n^{-i\tau})\). The observable \({\rm diag}(\chi(g))\otimes|0\rangle\langle1|\) has the same eigenvalue, by direct conjugation.

## 2. Analytic inputs and smoothing (A2)

**2.1 STANDARD.** The function \(L(z,\chi)=\sum_{n\ge1}\chi(n)n^{-z}\), initially for \(\Re z>1\), continues to all complex \(z\). The primitive principal case is \(\zeta\), with a simple pole at 1. Put \(a=(1-\chi(-1))/2\), a parity equal to 0 or 1. The completed function includes \((q/\pi)^{(z+a)/2}\Gamma((z+a)/2)\), with \(\Gamma\) Euler's gamma function. Its reflection equation pairs a zero \(\rho\) with \(1-\bar\rho\) of the same \(L\). The nontrivial zeros are in \(0<\Re\rho<1\). The other zeros, called trivial, are simple and occur at \(-a-2j\), \(j=0,1,\ldots\), omitting 0 for \(\zeta\). Write \(\mathcal T\) for this list. In a unit interval about height \(T\) there are \(O(\log(q(2+|T|)))\) nontrivial zeros counted with multiplicity. In a fixed vertical strip, horizontal lines going to each infinity can be chosen with logarithmic derivative \(O(\log^2(q(2+|T|)))\) away from trivial zeros. To the left of \(-1\), away from fixed small circles around trivial zeros, the bound is \(O(\log(q(2+|z|)))\). Here \(O(B)\) means modulus at most a constant times \(B\) in the specified limit. References opened: H. Davenport, *Multiplicative Number Theory*, 2nd ed. (1980), §§10,12,15–19, especially §16 (3)–(4) and §19 (4) and its contour estimates. [Davenport](https://djvu.online/file/Rh8B8jEVpxFgk) · [NIST DLMF §25.15](https://dlmf.nist.gov/25.15)

**2.2 PROVED.** Set \(F(z)=-L'(z,\chi)/L(z,\chi)\), \(b=1\) for \(\zeta\) and \(b=0\) otherwise, and \(K(w)=x^w/[w(w+1)]\). At noncolliding arguments the exact identity is
\[
 \boxed{\quad S_\chi(s;x)=F(s)-x^{-1}F(s-1)+bK(1-s)
       -\sum_\rho m_\rho K(\rho-s)-\sum_{\nu\in\mathcal T}K(\nu-s).\quad}       \tag{1}
\]
Here \(\rho\) runs over distinct nontrivial zeros and \(m_\rho\) is their multiplicity. Both sums converge absolutely, locally uniformly away from their displayed singularities. In particular (1) works throughout \(1/2\le\Re s\le1\), using §3 at collisions. The same contour argument works for other fixed \(s\).

*Proof.* Geometric expansion of the prime factors of \(L\), followed by logarithmic differentiation in \(\Re z>1\), gives \(F(z)=\sum \Lambda(n)\chi(n)n^{-z}\). Integrate \(F(s+w)K(w)\,dw/(2\pi i)\) upwards on \(\Re w=c>\max(0,1-\Re s)\). For each Dirichlet term the integral of \((x/n)^w/[w(w+1)]\) is \(1-n/x\) for \(n<x\) by closing to the left, and zero for \(n>x\) by closing to the right. Continuity gives zero at equality. Absolute convergence allows interchange. Now move the original line to the left. The kernel poles 0 and \(-1\) contribute \(F(s)\) and \(-F(s-1)/x\). A zero of order \(m\) gives residue \(-m\) in \(F\), a pole of order one gives \(+1\). This gives the remaining signs of (1). For a fixed left line take horizontal sides from §2.1, translated by \(-\Im s\). Their integrals tend to zero by the quadratic denominator. Choose successive left lines \(\Re w=-M\) half a unit or more from the trivial-zero abscissas of \(F(s+w)\). Their integrals are \(O_s(x^{-M}\log(q(M+2))/M)\) by the left bound and integration in height. Finally the unit-interval count gives a summable tail \(O_{s,x}(\sum_{j>T}\log(qj)/j^2)\). The trivial tail decays geometrically.

## 3. Coincident residues and the seed bound (A2–A3)

**3.1 PROVED.** Write \(F(z)=c/(z-v)+h_v+O(z-v)\) near one of its poles \(v\). The constant \(h_v\) is its finite part. At \(s=v\) replace \(F(s)+cK(v-s)\) in (1) by
\[
                         h_v+c(\log x-1).
\]
At \(s=v+1\) replace \(-F(s-1)/x+cK(v-s)\) by
\[
                        [-h_v-c(1+\log x)]/x .
\]
Keep **every other term** of (1) evaluated at \(s\), applying both replacements if needed. These rules follow by expanding \(K(w)=1/w+\log x-1+O(w)\) at zero and \(K(-1+w)=x^{-1}[-1/w-1-\log x+O(w)]\). In particular, at a zero \(\rho\) the exact finite value is
\[
 h_\rho-m_\rho(\log x-1)-F(\rho-1)/x+bK(1-\rho)
 -\sum_{\rho'\ne\rho}m_{\rho'}K(\rho'-\rho)-\sum_{\nu\in\mathcal T}K(\nu-\rho).
\]
If \(L(z)=(z-\rho)^m g(z)\), \(g(\rho)\ne0\), then \(h_\rho=-g'(\rho)/g(\rho)\). For a simple zero it is \(-L''(\rho)/(2L'(\rho))\). The principal pole at \(s=1\) contributes \(\log x-1-\gamma_E\), with \(\gamma_E\) Euler's constant. The even nonprincipal case at \(s=1\) has a collision with its trivial zero at 0.

**3.2 PROVED.** For the odd quadratic character of modulus 7, at \(s=1\) the zero sum in (1) has denominators \(\rho(\rho-1)\). Its modulus times \(\sqrt x\) is at most \(B=\sum_\rho m_\rho/(1/4+(\Im\rho)^2)\) by Dirichlet GRH as stipulated. The exact expression also contains \(-F(0)/x\) and the trivial-zero sum. Thus the triangle bound for the **full** discrepancy is \(B+O(x^{-1/2})\) after scaling. The claimed sharp finite-\(x\) inequality with \(B\) alone does not follow from the seed argument. The seed's other column includes the powers of 7 and is the \(q=1\) clock rate. To get the \(q=7\) rate subtract \(\sum_{7^k\le x}(\log7)(7^{-k}-1/x)\) at \(\sigma=1\).

**3.3 STANDARD.** For a real nonprincipal primitive character the above zero mass under the Dirichlet premise is \(\log(q/\pi)+\psi((1+a)/2)-2F(1)\), where \(\psi=\Gamma'/\Gamma\). For \(\zeta\) it is \(2+\gamma_E-\log(4\pi)\). In the logarithmic derivative of the completed entire function's factorization over its zeros, subtract its value at 0 from the value at 1. Each zero then contributes \(1/[\rho(1-\rho)]\), and reflection doubles the value at 1. For \(\zeta\), the factors \(z(z-1)\) cancel the two completion poles and account for the different constant. See Davenport (1980), §12 (8),(17), with the reflection equations of §10. [Logarithmic derivatives in Davenport](https://djvu.online/file/Rh8B8jEVpxFgk)

## 4. Resolving a zero (A3)

**4.1 PROVED.** Around a fixed zero \(\rho=1/2+i\gamma\), put \(d=s-\rho\), \(H=\log x\). Remove the principal pole background \(bK(1-s)\) in a neighbourhood of \(\rho\). For \(\Re d\ge0\) and small \(|d|\), the sum of the two singular pieces is exactly
\[
 -m\,\frac{1-e^{-Hd}}d + \frac{m e^{-Hd}}{1-d}.
\]
Indeed \(F(s)=-m/d+\) a holomorphic term and the zero residue is \(m e^{-Hd}/[d(1-d)]\). The analytic term, the last displayed fraction and the sum over the other zeros are uniformly bounded on a small closed right half-disk about \(\rho\), by §2.1, separation from all other zeros and the stipulated Dirichlet GRH. The trivial and second-kernel residues are bounded there as well, with any collision evaluated jointly. Consequently at \(\tau=\gamma+y/H,\ \sigma=1/2\), relative to the background \(R_q-\Re[bK(1-s)]\),
\[
                 D-\{R_q-\Re[bK(1-s)]\}
                   = mH\,\frac{\sin y}{y}+O(1).                       \tag{2}
\]
The fraction is 1 at zero. The first zeros of the leading profile are at offsets \(\pm\pi/H\). This is a peak in decay and a dip in \(\Re S\). The exact local maximum at finite \(x\) need not lie precisely at \(\gamma\). For \(\zeta\) the removed background can have size \(\sqrt x\) even at fixed nonzero frequency. A raw height scan need not show the peak at all.

**4.2 PROVED.** For fixed \(\eta=\sigma-1/2>0\), the zero terms away from collisions are \(O_s(x^{-\eta})\), by the same sum and \(\Re\rho=1/2\). The kernel term at \(-1\) is \(O_s(1/x)\), or \(O_s((1+\log x)/x)\) at a collision. After removing the known pole contribution the signal thus tends to \(F(s)\) at ordinary points. At \(s=1\) for \(\zeta\) use §3.1, or use the entire background in §5. For small fixed \(\eta\), the saturated excess decay from a nearby isolated zero has the local term \(m\eta/(\eta^2+(\tau-\gamma)^2)\), with a bounded smooth background, by taking the real part of \(m/d\). Its natural width is \(\eta\). A uniform description through the crossover is the real part of \(m(1-e^{-Hd})/d\), up to bounded terms. No universal Lorentzian fit at a large fixed \(\eta\) or among overlapping zeros follows.

## 5. Conversely, what would force the zero line? (A4)

**5.1 PROVED.** Define the entire-in-\(s\) pole model \(P(s,x)=b\int_1^x t^{-s}(1-t/x)\,dt\), and \(U=S_\chi-P\). For a fixed primitive character the following are equivalent, even if one sets aside the stipulated Dirichlet GRH.

1. All nontrivial zeros have real part \(1/2\).
2. For every fixed real frequency \(\tau\), \(U(1/2+i\tau,x)=O_{\chi,\tau}(1+\log x)\) as \(x\to\infty\).
3. At **one** fixed real frequency \(\tau_0\), \(U(1/2+i\tau_0,x)=O_{\chi,\tau_0,\epsilon}(x^\epsilon)\) for every \(\epsilon>0\).

Indeed \(P=b[K(1-s)-1/(1-s)+1/(x(2-s))]\), with continuous limits. Thus (1) of this list implies (2) by (1) of §2 and §3.1 at a zero. Clearly (2) implies (3). Put \(s_0=1/2+i\tau_0\). Initially for \(\Re w>1/2\), integrate term by term to get
\[
 \int_1^\infty U(s_0,x)x^{-w}\,\frac{dx}{x}
   =\frac{F(s_0+w)-b/(s_0+w-1)}{w(w+1)} .
\]
For each jump this uses \(\int_n^\infty(1-n/x)x^{-w}dx/x=n^{-w}/[w(w+1)]\). The continuous integral gives the same transform integrated against \(t^{-s_0}\,dt\). By (3) the left side is holomorphic on \(\Re w>0\) by locally uniform absolute convergence. Multiplication by \(w(w+1)\) therefore excludes all poles of \(F\) to the right of \(1/2\) except the subtracted principal pole. Reflection from §2.1 excludes zeros to the left inside the critical strip. This proves (1). Observing finitely many peaks, or bounded decay at one finite cutoff, is insufficient for this criterion.

**5.2 PROVED.** At any one fixed \(s_1\) with \(1/2<\sigma_1=\Re s_1\le1\), the following is also equivalent to the same zero-line assertion: there exists a constant \(C\) such that \(U(s_1,x)=C+O_\epsilon(x^{1/2-\sigma_1+\epsilon})\) for every \(\epsilon>0\). Under GRH use (1) and §3.1. The constant is the value of \(F(s)-b/(s-1)\) at \(s_1\), interpreted by continuation at the principal pole. Conversely the Mellin transform of \(U-C\) is holomorphic on \(\Re w>1/2-\sigma_1\) by the asserted error. Adding back \(C/w\) and multiplying by \(w(w+1)\) cancels this apparent pole at zero. The same continuation and reflection argument as in §5.1 proves the converse. Mere saturation without a quantitative error at a single point to the right tests a smaller half-plane.

## 6. Dirichlet numerical evidence (A5)

**6.1 CHECKED.** The script [dirichlet.py](checks/dirichlet.py) sieves prime powers independently of the zero calculation. It scans real completed critical-line values in steps of 0.2 to height 400 using Euler–Maclaurin summation of the progression sums, then refines sign changes. It tests the real characters of conductors 1, 7 and 5 (the last exercises the even-character collision), nonintegral cutoffs as small as 3.5, \(x=10^6\), complex \(s\), \(s=1\), and the first zero for conductors 1 and 7. It tests the first three peaks for both, subtracting the zeta pole. The log lists individual errors, budgets, centres, wing values and off-line limits. [Captured calculations](checks/dirichlet.out) · [Original seed calculation with clock and bound clarified](checks/seed_walk.out)

**6.2 PROVED.** The numerical budget can allow for missed sign changes. On the stipulated line, let \(B_*\) be the mass of §3.3 minus the weights of all roots actually found with both signs. For these real characters there is no central root (also evaluated numerically). Every remaining pair must have \(|\gamma|\ge G=(2/B_*-1/4)^{1/2}\). Hence for \(G>|\tau|\), its contribution to the absolute tail in (1), summed over missing roots, is at most
\[
 x^{1/2-\sigma}\, B_*\,\frac{1+1/(4G^2)}{(1-|\tau|/G)^2}.
\]
This follows by bounding each denominator below by \((|\gamma|-|\tau|)^2\). This does not require that the scan found every zero up to 400. The sign brackets, ordinates and special-function evaluations are floating-point calculations, not interval certificates. The script pads the remaining mass by \(2\cdot10^{-11}\) and the result by \(3\cdot10^{-10}\) for numerical error. It sums 48 trivial zeros, whose tail at \(x\ge3.5\) is far smaller than this allowance by geometric summation.

## 7. Local and global Hecke conventions (B1)

**7.1 PROVED.** At one prime, let \(F_{\rm loc}\) be a field with a discrete valuation (an integer measuring divisibility), complete for the associated distance. Its integers \(O\) have nonnegative valuation, \(\varpi\) has valuation one, and \(O/\varpi O\) is a finite field of size \(Q\). A lattice \(M\) is an \(O\)-span of a basis of \(F_{\rm loc}^n\). The operator \(T\) sums over sublattices of index \(Q\). Their images in \(M/\varpi M\) are exactly the hyperplanes, since the quotient is one-dimensional over the residue field. Two nonzero linear functionals define the same hyperplane exactly when proportional. Hence the out-degree is \(d_n(Q)=(Q^n-1)/(Q-1)\). On actual lattices this is a directed step. In rank two, identify lattices differing by a scalar. Reversal is now possible because \(M\supset M'\supset\varpi M\). The resulting graph is a tree: relative to a root lattice choose a representative with elementary divisors \((1,\varpi^j)\), meaning a basis in which its generators are \(e_1,\varpi^j e_2\). For \(j>0\) exactly one of the \(Q+1\) lines in its reduction gives an index-\(Q\) sublattice contained in \(\varpi M_{\rm root}\). After rescaling, this has distance parameter \(j-1\); the others have \(j+1\) by their index and primitive first coordinate. At the root they all have parameter 1. This unique predecessor gives connectedness and excludes cycles. Finite graph quotients of the tree occur in the LPS construction.

**7.2 STANDARD.** In the unramified sector (one containing a vector invariant under integral changes of basis), normalized Satake parameters \(\alpha_1,\ldots,\alpha_n\) encode the action of all the local Hecke operators, which are invariant sums over lattice modifications. The index-\(Q\) operator has eigenvalue \(Q^{(n-1)/2}\sum_j\alpha_j\). The associated prime factor of the standard \(L\)-function is \(\prod_j(1-\alpha_j Q^{-z})^{-1}\). A single trace need not determine all \(n\) parameters. The convention takes the step and its unramified character in the same direction throughout. Reference: L. Clozel, M. Harris and R. Taylor, *Automorphy for some \(\ell\)-adic lifts of automorphic mod \(\ell\) Galois representations* (2008), Lemma 3.1.1, with \(j=1\). [Satake eigenvalue and its normalization](https://pmihes.centre-mersenne.org/item/10.1007/s10240-008-0016-1.pdf)

**7.3 STANDARD.** For the rational definite quaternion algebra (a four-dimensional algebra, division at the real place), fix a maximal order, an integral subring maximal among full lattices that are rings. Its **right ideal classes** identify invertible right ideals differing by left multiplication by an invertible algebra element. This finite set \(X\) is generally different from the set of conjugacy classes of maximal orders. For a prime \(p\) away from the discriminant (the product of finite division primes), count subideals of index \(p^2\) by destination class. Our Brandt matrix \(A_p(i,j)\) counts jumps **from \(i\) to \(j\)** and has row sum \(p+1\). Neighbours may repeat. The matrices commute and are self-adjoint for weights proportional to inverse stabilizer sizes (numbers of units fixing ideal representatives). They have simultaneous eigenvectors. The constant eigenvector has eigenvalue \(p+1\). The Jacquet–Langlands correspondence identifies the remaining good-prime systems, at maximal level over \(\mathbb Q\), with weight-two cusp newforms of level the discriminant. These are holomorphic functions with a transformation law of weight two, vanishing at the cusps, whose eigenvalues first occur at this level. For a normalized newform its \(p\)-th Fourier coefficient \(a_p\) is this adjacency eigenvalue. Thus \(\alpha+\beta=a_p/\sqrt p,\ \alpha\beta=1\) in the trivial-central-character case here. The Ramanujan bound \(|\alpha|=|\beta|=1\) for these forms is a theorem, separate from the open hypothesis about their global zeros. References: J. Voight, *Quaternion Algebras* (2021), §§41.1, 41.4–41.6; H. Iwaniec, W. Luo and P. Sarnak, *Low lying zeros of families of L-functions* (2000), §3, (3.1)–(3.7). [Brandt matrices and transfer](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_41) · [Normalized local factors](https://web.williams.edu/Mathematics/sjmiller/public_html/ntprob19/handouts/Lfns/IwaniecLuoSarnak_LowLyiingZerosOfFamiliesOfLFns.pdf)

## 8. Blocks and sampling lines (B2–B3)

**8.1 PROVED.** Divide \(T\) by \(d_n(Q)\) to get a stochastic matrix. For blocks \(i\) of length \(t_i\) with phase \(|\beta_i|=1\), the parameters in that block are \(\beta_i Q^{(t_i-1)/2-j}\), \(0\le j<t_i\), with \(\sum_i t_i=n\). Its eigenvalue, after summing finite geometric series, is
\[
 \mu=\sum_i \beta_i Q^{-(n-t_i)/2}\frac{1-Q^{-t_i}}{1-Q^{-n}} .        \tag{3}
\]
In particular \(|\mu|=O_n(Q^{-(n-t_*)/2})\) with \(t_*=\max_i t_i\). After rescaling by \(Q^{(n-t_*)/2}\) the result is \(\sum_{t_i=t_*}\beta_i+O_n(Q^{-1/2})\), uniformly even if the phases depend on \(Q\). There is an asymptotic in modulus with leading coefficient 1 for a unique longest block. Tied phases can cancel exactly. A single length-\(n\) block gives exactly \(\beta\).

**8.2 PROVED.** From now on \(p\) ranges over good rational primes unless specified. Write
\[
 h=(n-1)/2,\quad z=s+h,\quad c_p=(1+p^{-1}+\dots+p^{1-n})^{-1},
 \quad b_{p,k}=\sum_j\alpha_j(p)^k,\quad d=\sigma+(n-t_*)/2.
\]
Use a uniform upper bound \(t_*\) if the longest length varies across primes. Let \(V(z,x)=\sum_{p,k\ge1}\log p\,b_{p,k}p^{-kz}W_x(p^k)\), the full smoothed good-prime logarithmic derivative. For the prime-only walk \(S_{\rm pr}=\sum_p\log p\,\mu_p p^{-s}W_x(p)\), exactly
\[
 S_{\rm pr}=V(z,x)
  -\sum_{p,k\ge2}\log p\,b_{p,k}p^{-kz}W_x(p^k)
  +\sum_p\log p\,(c_p-1)b_{p,1}p^{-z}W_x(p).                         \tag{4}
\]
In sums such as \(\sum_{p,k\ge2}\), \(p\) runs over primes and the restriction \(k\ge2\) applies to the exponent. Equation (4) follows by inserting \(\mu_p=c_p p^{-h}b_{p,1}\). Its decay is \(\sum_p\log p\,p^{-\sigma}W_x(p)-\Re S_{\rm pr}\). \(V\) is the convolution with \(K\) of \(-L_{\rm good}'/L_{\rm good}\) by the proof of §2.2. It is not the unsmoothed value at finite cutoff. A full \(L\) may also have different factors at the finitely many bad primes. Subtract their own logarithmic derivatives or their smoothed series when using it.

For convergence, \(|c_p-1|\ll_n 1/p\) and \(|b_{p,k}p^{-kz}|\le n p^{-kd}\), where \(\ll\) denotes an upper bound up to a constant. Thus the degree correction is absolutely convergent for \(d>0\), powers \(k\ge2\) for \(d>1/2\), and powers \(k\ge3\) for \(d>1/3\). These estimates include unweighted infinite sums, so dominated convergence removes the taper there. For \(d>1\), the untapered full log derivative itself converges absolutely. At \(d=1/2\) squares need separate analysis. The strict thresholds are guarantees, not necessary criteria for a particular phase system. For example, positive aligned leading blocks give divergence of the absolute prime series at \(d=1\) and of the square series at \(d=1/2\). Untapering just the corrections does not justify untapering \(V\) at or near zeros.

**8.3 PROVED.** If the object of interest is the leading *phase* of each block, (3) samples it at \(s+(n-t_i)/2\), with per-prime multiplicative factor \((1-p^{-t_i})/(1-p^{-n})\). The error from replacing this factor by 1 is absolutely summable if \(\sigma+(n-t_i)/2+t_i>1\) (identically zero for \(t_i=n\)). Dropping shorter blocks is only absolutely justified by size if each discarded effective abscissa exceeds 1. A single block-phase Euler product \(\prod_p(1-\beta_i(p)p^{-u})^{-1}\) is meaningful on \(\Re u>1\) for consistently indexed phases; their local shapes alone give no analytic continuation or canonical global factorization. Alternatively the exact prime-only quantity without taper is the negative logarithmic derivative of \(\exp(\sum_p\mu_p p^{-s})\) in its absolute half-plane, by termwise differentiation. At \(\sigma=1\) only length \(n\) gives a leading phase at 1. This agrees with the **prime part** of the commutative character walk when the phases come from that character. Exact agreement requires its prime-power jumps and compatible bad primes. A one-dimensional representation (all neighbours act by a common phase) should be distinguished from an eigenspace that happens to have dimension one.

## 9. Which operator at a prime power? (B4)

**9.1 PROVED.** Fix a good prime \(p\) in rank two and work modulo lattice scaling, so \(\alpha\beta=1\). Write \(A=A_p\), and let \(H_0=I,\ H_1=A,\ H_k=AH_{k-1}-pH_{k-2}\). Set \(h_k=\sum_{j=0}^k\alpha^{k-j}\beta^j\), \(h_{-1}=0\). On the sector \(H_k\) has eigenvalue \(p^{k/2}h_k\), by the recurrence for the geometric sum. This is the usual \(T_{p^k}\) counting all index-\(p^k\) sublattices (including scalar multiples). To see the recurrence, extend a chain by one index-\(p\) step. A terminal quotient of cyclic type has one possible intermediate hyperplane. A quotient with two nonzero invariant factors has \(p+1\) hyperplanes and its sublattice is contained in \(pM\). The \(p\) extra choices are counted by \(pH_{k-2}\) after removing that scalar factor.

The sphere operator \(A_k\) counts endpoints of length \(k\) paths without immediate reversal, including multiplicities after projection to \(X\). On the tree these have distance \(k\). A cyclic quotient gives exactly one such path, and the noncyclic sublattices are precisely those contained in \(pM\). Thus \(A_1=A,\ A_k=H_k-H_{k-2}\) for \(k\ge2\). Its row sum is \(d_k=(p+1)p^{k-1}\), by counting path choices. In contrast the **power sum** operator is
\[
 C_0=2I,\quad C_1=A,\quad C_k=AC_{k-1}-pC_{k-2}=H_k-pH_{k-2}
       = A_k-(p-1)H_{k-2}\quad (k\ge2).
\]
Its eigenvalue is \(p^{k/2}b_{p,k}\), since \(b_{p,k}=\alpha^k+\beta^k=h_k-h_{k-2}\). Its constant eigenvalue is \(p^k+1\), obtained using \(\{\alpha,\beta\}=\{\sqrt p,1/\sqrt p\}\). The square is \(A^2-2pI\), with diagonal \(1-p<0\) on the tree. A nonnegative combination of vertex transitions cannot supply this whole kernel there. With dilation, a negative diagonal coefficient multiplying \(p^{-2i\tau}\) cannot be absorbed in the frequency-independent escape rate. On a finite quotient, identifications of endpoints can restore positivity (§13). With the central scaling step retained before quotienting, insert its operator \(Z\) in every lag-two term: \(pZH_{k-2}\) in the Hecke and power recurrences and \(ZH_{k-2}\) in the sphere subtraction. Its eigenvalue is \(\alpha\beta\), so \(b_{p,k}=h_k-\alpha\beta h_{k-2}\). This follows from the same intermediate-lattice count.

**9.2 PROVED.** At clock rate \(\log p\,p^{-k\sigma}W_x(p^k)\) jump to a uniform point of sphere \(k\) and dilate by \(p^k\). With \(z=s+1/2\) its arithmetic sum has coefficients
\[
 c_{p,k}^{\rm sph}=(h_k-p^{-1}h_{k-2})/(1+p^{-1})
 \quad\text{multiplying }\log p\,p^{-kz}W_x(p^k),\quad k\ge1 .
\]
This is \(A_k/d_k\) by §9.1. The leading sequence is the complete symmetric polynomial \(h_k\), the coefficient of \(v^k\) in \([(1-\alpha v)(1-\beta v)]^{-1}\); the log derivative uses \(b_{p,k}\). An exact local product for the spherical walk is obtained with factors \(\exp(\sum_{k\ge1}c_{p,k}^{\rm sph}v^k/k)\), \(v=p^{-z}\), by differentiating where absolutely convergent and then applying the taper. Multiplying each rate by \(1+1/p\) removes the displayed denominator. The same adjustment for prime-only jumps removes their degree correction.

## 10. What directed edges encode (B4)

**10.1 PROVED.** On a finite undirected \((p+1)\)-regular graph, take both orientations of each edge, paired by a fixed-point-free reversal \(J\). Let \(B_{ef}=1\) if the head of edge \(e\) is the tail of edge \(f\) and \(f\ne\bar e\), zero otherwise. The non-backtracking (Hashimoto) transition is \(B/p\). The Ihara zeta function of this **one graph** is the product of \((1-u^\ell)^{-1}\) over primitive cyclic paths of length \(\ell\), excluding immediate reversals also at the join, identifying cyclic rotations, keeping orientation, and omitting repetitions. If there are \(v\) vertices and \(e\) unoriented edges, then
\[
 Z_G(u)^{-1}=\det(I-uB)=(1-u^2)^{e-v}\det(I-uA+p u^2I).
\]
For the first equality take logarithms: \({\rm tr}(B^k)\) counts length-\(k\) cyclic paths with marked start, giving \(\sum_{k\ge1}{\rm tr}(B^k)u^k/k\) on both sides for small \(u\). For the second write \(S,T\) for edge-by-vertex matrices indicating tail and head respectively. Then \(B=TS^\top-J,\ JT=S,\ S^\top T=A,\ S^\top S=(p+1)I\). Factor out \(I+uJ\), whose determinant is \((1-u^2)^e\) and inverse \((I-uJ)/(1-u^2)\). The identity \(\det(I-UV)=\det(I-VU)\) reduces the rest to the displayed vertex determinant divided by \((1-u^2)^v\).

Thus an adjacency eigenvalue \(\sqrt p(\alpha+\beta)\) supplies edge roots \(\sqrt p\,\alpha,\sqrt p\,\beta\), counting algebraic multiplicity, plus the extra \(\pm1\) factors of the determinant. A trace over the two roots yields a power sum; an individual edge branch carries only one root. Projecting an open edge path with uniform first step onto vertices gives \(A_k/d_k\), as direct enumeration of paths shows. Neither the graph zeta nor a trace is a common Markov eigenvector for the arithmetic product across all primes. For a Brandt quotient with stabilizers, edge counts carry multiplicity and the raw row matrix can be asymmetric. The ordinary unweighted edge determinant above requires an actual graph with the specified reversal, for example a free finite quotient. The local sphere and power recurrences still descend from the tree. See also D. Foata and D. Zeilberger, *A combinatorial proof of Bass's evaluations of the Ihara–Selberg zeta function for graphs* (1999), §§6–8. [Graph determinant](https://arxiv.org/pdf/math/9806037)

## 11. Prime squares on the critical line (B4–B5)

**11.1 PROVED.** Take a rank-two tempered sector with \(\alpha\beta=1\), set \(z=1/2+i\tau\) (thus \(\sigma=0\)), and put
\[
 E(x,\tau)=\sum_p(\log p)p^{-1-2i\tau}W_x(p^2).
\]
Then \(S_{\rm sph}-V=E+O(1)\), uniformly in \(\tau\). Indeed at \(k=2\), \(h_2=b_{p,2}+1\), and §9.2 differs from \(b_{p,2}\) by \(1+O(1/p)\). At \(k=1\) the degree error is absolutely summable. At \(k\ge3\) use \(|h_k|\le k+1,\ |b_{p,k}|\le2\) in an absolutely summable geometric majorant. For the prime-only walk (4) gives instead
\[
 S_{\rm pr}-V=-\sum_p b_{p,2}\,(\log p)p^{-1-2i\tau}W_x(p^2)+O(1).
                                                                    \tag{5}
\]
Temperedness bounds the coefficient but does not specify its prime average.

**11.2 STANDARD.** The prime number theorem with classical remainder gives \(\sum_{p\le Y}\log p=Y+O(Y e^{-c\sqrt{\log Y}})\), for some \(c>0\). For a fixed holomorphic, non-CM, trivial-character newform of squarefree level the same type of remainder with zero main term holds for \(\sum_{p\le Y}h_2(p)\log p\). Non-CM excludes forms induced from characters of imaginary quadratic fields. The second assertion follows for fixed \(m=2\) from the estimate for the polynomial \(U_m(\cos\theta)\), with \(\alpha=e^{i\theta}\), since \(U_2=\alpha^2+1+\beta^2\). It applies at level 11. Neither input requires RH for a modular \(L\)-function. References: Davenport (1980), §§17–18; J. Thorner, *Effective forms of the Sato–Tate conjecture* (2020 preprint), Proposition 2.1 and (2.2). [Prime number theorem](https://djvu.online/file/Rh8B8jEVpxFgk) · [Prime sums for symmetric powers](https://arxiv.org/pdf/2002.10450) · [Level-11 form properties](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/11/2/a/a/)

**11.3 PROVED.** For such a form (5) gives \(S_{\rm pr}-V=E+O(1)\) uniformly on compact frequency intervals, because \(b_{p,2}=h_2(p)-1\). In particular the omitted square sum **inside \(V\)** is \(-\tfrac12\log x+O(1)\) at zero frequency. To see the size for the tapered walk, replace the prime counting measure weighted by \(\log p\) by \(dt\) using §11.2. Partial summation against \(t^{-1-2i\tau}(1-t^2/x)\) has bounded error: the boundary is bounded, and the derivative costs \(O((1+|\tau|)/t^2+1/x)\) for \(1\le t\le\sqrt x\), integrable against the stated remainder with uniform bound. The zero-main-term estimate for \(h_2\) gives the same bounded error. Thus
\[
 E(x,\tau)=\int_1^{\sqrt x}t^{-1-2i\tau}(1-t^2/x)\,dt+O(1)
          =\frac{1-e^{-i\tau\log x}}{2i\tau}+O(1).
\]
Interpret \(\tau=0\) by continuity. The term from \(-t^2/x\) is bounded. At a fixed nonzero frequency the whole square correction is bounded, uniformly on intervals separated from zero. This is not absolute convergence: for this form the signed square sum itself diverges at \(\tau=0\), so its absolute majorant diverges at every frequency. The oscillating endpoint need not have a limit. At \(\tau=y/\log x\), \(\Re E=\tfrac12\log x\,\sin(y)/y+O(1)\). For a central zero of order \(m\), its own contribution and this square correction together give coefficient \(m-1/2\) in the prime-only excess *decay*. The exact power-sum walk gives \(m\) from that zero. Under the individual modular RH of §12.2 these are the leading coefficients of the total excess. In particular a form with no central zero then has a central dip for the prime-only walk. For other local determinants the missing \(h_2-b_{p,2}=\alpha\beta\) is a phase. A pole or other mean in the corresponding square sums must be determined for the particular global sector; a universal \(-1\) mean does not follow from (3).

## 12. Positive rates, background size and RH (B5)

**12.1 PROVED.** For a tempered rank-\(n\) sector the prime walk reaches \(z=1/2+i\tau\) at \(\sigma=(2-n)/2\), or equivalently with rates \(\log p\,p^{(n-2)/2}W_x(p)/c_p\) if one wants the exact prime coefficient of \(V\). All are nonnegative and finite at finite \(x\). For \(n\ge2\) the unadjusted and adjusted total rates are both asymptotic to
\[
              \frac{x^{1-\sigma}}{(1-\sigma)(2-\sigma)} .
\]
Indeed partial summation using the prime number theorem gives the leading integral \(\int_1^x t^{-\sigma}(1-t/x)\,dt\), and \(1/c_p=1+O_n(1/p)\) does not change its leading term. Thus rank two costs \(x/2\) to leading order. At the original \(\sigma=1\), \(z=1+(n-1)/2>1\) for \(n\ge2\): the centred tempered signal is absolutely bounded, and the prime clock itself is \(\log x+O(1)\) by the same prime estimate. More generally, the elementary inequality \(D\le2R\) excludes an unbounded logarithmic peak with a uniformly bounded clock. At critical weighting the logarithmic contrast divided by the total rate tends to zero for these walks.

**12.2 CONDITIONAL.** Assume RH for the *individual* cuspidal modular \(L(z)\), in the normalization of §7.3. This is open, including for level 11. For the full log derivative a zero of order \(m\) contributes (2) to \(R-\Re V\) relative to \(R\). To justify the transfer of the proof, the completed weight-two function is an entire function of order one with gamma factor proportional to \((\sqrt N/(2\pi))^z\Gamma(z+1/2)\), where \(N\) is the level. Its nontrivial zeros obey the unit-height count \(O_N(\log(2+|T|))\). The local log derivative estimate needed for the same contour follows by subtracting its order-one product's log derivatives at \(2+iT\) and at the contour point: zeros at distance \(j\ge1\) contribute \(O(\log(2+|T|+j)/j^2)\), gamma terms are \(O(\log(2+|T|))\) by Stirling's formula, and a good ordinate stays \(\gg1/\log(2+|T|)\) from the nearby zeros by the count. Reflection bounds the far left. The residues are exactly those of §2.2 with no principal pole and with trivial zeros \(-1/2-j\), \(j\ge0\) (at \(-1/2\) interpret the kernel collision at \(z=1/2\) as in §3). The bad primes at squarefree level have one parameter of modulus \(p^{-1/2}\), so deleting their powers costs a bounded term on this line. Only the use of RH to bound the *other* zero residues by \(O(1)\) needs the open hypothesis. A finite-cutoff formula and the cancellation with a zero's own pole hold regardless. An off-line zero to the right can contribute a term of size \(x^{\Re\rho-1/2}\) and mask a critical-line peak. Analytic inputs: Iwaniec–Luo–Sarnak (2000), §3 (3.1)–(3.8) and §4 (explicit formula); for the order-one product and zero count, J. Lagarias, *Li coefficients for automorphic L-functions* (2005 preprint), Theorem 2.1. [Modular completion](https://web.williams.edu/Mathematics/sjmiller/public_html/ntprob19/handouts/Lfns/IwaniecLuoSarnak_LowLyiingZerosOfFamiliesOfLFns.pdf) · [Order and zero count](https://arxiv.org/pdf/math/0404394)

**12.3 CONDITIONAL.** Under the same individual RH, the positive **prime-only** walk of §12.1 already gives (2) about each fixed nonzero zero height for the forms of §11.2, since the correction in (5) is bounded throughout such a window. At the centre its profile includes the explicit half-log correction of §11.3. At level 11 the positive vertex walk of §13.3 realizes the exact good-prime-power coefficients, including at the centre. For a general tempered prime-only system the exact answer under the usual global analytic hypotheses is the full arithmetic sum minus the square sum of (4), up to a bounded error in \(S_{\rm pr}\), with the opposite sign in excess decay. Without control of \(b_{p,2}\) one cannot infer a bounded background at every proposed frequency merely from a local modulus bound. A fixed finite cutoff yields a trigonometric polynomial, so “resonance” always refers to the family as \(x\) grows.

## 13. Discriminant 11 and an exact positive power walk (B7, B5)

**13.1 STANDARD.** The algebra has generators \(i,j\) with \(i^2=-1,\ j^2=-11,\ ij=-ji\). Put \(z_0=(1+j)/2\). The order with integral basis \(1,z_0,i,iz_0\) is maximal, with two right ideal classes and unit stabilizers of orders 4 and 6. Their invariant probabilities are \(3/5,2/5\). In this order the norm (the quaternion times its conjugate) is \(Q(a,c,b,d)=a^2+ac+3c^2+b^2+bd+3d^2\). The unique cusp sector corresponds to the curve \(E:y^2+y=x^3-x^2-10x-20\), with \(a_p=p+1-\#E(\mathbb F_p)\) including the point at infinity. Its normalized form has expansion \(f=\sum_{j\ge1}a_j q_0^j=q_0\prod_{\ell\ge1}(1-q_0^\ell)^2(1-q_0^{11\ell})^2\), where \(q_0=\exp(2\pi i z_{\rm upper})\) for complex \(z_{\rm upper}\) in the upper half-plane. At 11 the local factor in unitary normalization is \((1-11^{-z-1/2})^{-1}\). References: G. Chenevier, *Arithmetic of quaternion algebras over \(\mathbb Q\)* (IHP lectures, 2009–10), §2.3 Example B and §3; LMFDB Collaboration, records 11.a2 and 11.2.a.a, sections “Curves in class” and “Expression as an eta quotient”, accessed 2026. [Ideal classes and norm](https://gaetan.chenevier.perso.math.cnrs.fr/coursIHP/chenevier_lecture6.pdf) · [Curve model](https://www.lmfdb.org/EllipticCurve/Q/11/a/) · [Newform](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/11/2/a/a/)

**13.2 PROVED.** Let \(a=\#\{Q=p\}/4\), \(b=p+1-a\). Then
\[
 A_p=\begin{pmatrix}a&b\\3b/2&p+1-3b/2\end{pmatrix}.
\]
A principal subideal of norm \(p\) in the order has exactly four generators of that norm, related by its units. The degree determines the first row. Detailed balance \(3 A_p(1,2)=2 A_p(2,1)\) and the second row sum give the rest. Its nonconstant eigenvalue is \({\rm tr}(A_p)-(p+1)\); a corresponding column eigenvector is \((2,-3)^\top\). This computes the matrix without using \(a_p\) or evaluating a modular form.

**13.3 PROVED.** On this particular \(X\), **every** \(M_{p,k}=C_k/(p^k+1)\) at a good prime is stochastic. Write \(\Pi\) for the matrix with both rows \((3/5,2/5)\), \(P=p^k\), and \(v=P^{1/2}b_{p,k}/(P+1)\) for the nonconstant eigenvalue of \(M_{p,k}\). The two eigenspaces give \(M_{p,k}=\Pi+v(I-\Pi)\). Its four entries are nonnegative exactly for \(-2/3\le v\le1\), by inspection. Temperedness gives \(|v|\le2\sqrt P/(P+1)\le2/3\) for \(P\ge7\). The \(k=1\) matrices are stochastic by definition. The only remaining \(k\ge2\) case is \(p^k=4\); at \(p=2\), \(a_2=-2\) by the norm count or point count, so the nonconstant eigenvalue of \(A_2^2-4I\) is zero. This proves positivity for arbitrarily large cutoffs.

Use these Markov kernels with dilation \(u\mapsto p^ku\) and rates
\[
 r_{p,k}=(p^k+1)p^{-k(\Re z+1/2)}\log p\,W_x(p^k).
\]
Multiplication by the sector eigenvalue gives exactly \(b_{p,k}p^{-kz}\log p\,W_x(p^k)\) after adding the dilation phase at \(\Im z\). Thus the classical eigenvalue is **exactly \(V(z,x)-\sum r_{p,k}\)**. At the critical weighting the rates are \((1+p^{-k})\log p\,W_x(p^k)\). The \(k=1\) terms have total asymptotic \(x/2\); higher powers contribute \(O(\sqrt x\log^2 x)=o(x)\) by counting prime bases at most \(\sqrt x\) and possible exponents. If the bad factor is wanted in this sector, add identity-on-\(X\) jumps with dilation \(11^k\) at rate \((\log11)\,11^{-k(\Re z+1/2)}W_x(11^k)\). This is a separate positive implementation of the known bad coefficient. The computations below use good primes throughout.

**13.4 PROVED.** The finite-quotient argument also gives a sufficient condition beyond discriminant 11. Suppose the row matrices are reversible for one strictly positive probability vector \(\pi\) and every sector orthogonal to constants is tempered in rank two with trivial central character. Then only finitely many good prime-power kernels can fail positivity. In the inner product \(\sum_i\pi_i\bar f_i g_i\), the operator norm of \(M_{p,k}-\Pi\) is at most \(\delta=2\sqrt P/(P+1)\), by its eigenvalues, where \(\Pi_{ij}=\pi_j\). Testing on normalized coordinate vectors gives \(|M_{ij}-\pi_j|\le\delta\sqrt{\pi_j/\pi_i}\). Once \(\delta\le\min_i\pi_i\) every entry is nonnegative. The row sum is one at every \(P\). Omitting the finitely many exceptional pairs changes the critical signal by \(O(1)\), so this positive prime-power walk retains even the central resonance under the sector's open RH. This argument is for a fixed finite quotient; its threshold depends on the smallest class probability.

## 14. A finite-dimensional quantum walk (B6)

**14.1 PROVED.** For any of the finite stochastic kernels \(P_l(i,j)\) above, with clock rate \(r_l\) indexed by jump label \(l\), give the Hilbert space one orthonormal ket per class. Use one jump per ordered transition, \(J_{l,ji}=\sqrt{r_lP_l(i,j)}\,|j\rangle\langle i|\). Include allowed stays. Then
\[
 {\cal L}(\rho)=\sum_{l,i,j}\bigl[J_{l,ji}\rho J_{l,ji}^\dagger
           -\tfrac12(J_{l,ji}^\dagger J_{l,ji}\rho+\rho J_{l,ji}^\dagger J_{l,ji})\bigr].
\]
The sum of \(J^\dagger J\) is \(RI\), \(R=\sum_l r_l\), by row stochasticity. On diagonal states the recycling terms give \(\sum_l r_lP_l^\top\) on the probability column, so this block is precisely the forward generator. On each off-diagonal matrix unit all recycling terms vanish and the eigenvalue is \(-R\). Opposite off-diagonal transitions do not commute: their two products are multiples of distinct one-state projectors. Both occur already at \(p=2\) for level 11 with \(x>2\). For a selected dilation frequency tensor each jump with the qubit phase unitary of §1.2 using its jump multiplier \(l=p^k\). On diagonal class observables times \(|0\rangle\langle1|\), the adjoint gives the tilted backward classical generator, by the same conjugation. The continuous translation register also works. Noncommuting microscopic jumps add no **arithmetic** eigenvalues in this construction; the extra class coherences have the common damping \(-R\). Positivity and trace preservation also follow directly from a compound Poisson expansion with recycling map \(\rho\mapsto R^{-1}\sum J\rho J^\dagger\) when \(R>0\).

## 15. Numerical evidence for B1–B7

**15.1 CHECKED.** The finite-matrix tests enumerate hyperplanes over \(\mathbb F_3\), compare block formulas including cancelling phases, and enumerate non-backtracking paths on the complete graph on four vertices. They check sphere, Hecke and power recurrences through \(k=6\), edge traces including the extra roots, the determinant at a complex argument, generator positivity, and both quantum realizations. [Script](checks/operators.py) · [Output with residuals](checks/operators.out)

**15.2 CHECKED.** For every good prime through 103, norm enumeration, independent exhaustive curve point counts and coefficients of the product of §13.1 gave the same adjacency eigenvalue. For example \(A_2=\left(\begin{smallmatrix}1&2\\3&0\end{smallmatrix}\right)\), \(A_3=\left(\begin{smallmatrix}2&2\\3&1\end{smallmatrix}\right)\), and \(A_5=\left(\begin{smallmatrix}4&2\\3&3\end{smallmatrix}\right)\), with nonconstant eigenvalues \(-2,-1,1\). Coefficients through \(10^6\) were obtained by Fourier convolution using Euler's pentagonal expansion of \(\prod(1-q_0^\ell)\); integer rounding errors are reported. The \(78\,729\) good prime-power kernels at this cutoff passed the entry test. [Implementation](checks/level11.py) · [All matrices and tests](checks/level11.out)

**15.3 CHECKED.** The zero computation does not fit the walk. With \(w=z+1/2\) the classical argument, put \(g(y)=f(iy/\sqrt{11})\). Termwise Mellin integration and splitting at \(y=1\), using the level-11 reflection \(g(1/y)=y^2g(y)\), give the completed value
\[
 (\sqrt{11}/(2\pi))^w\Gamma(w)L(w-1/2)
   =\int_0^\infty g(e^v)\,[e^{wv}+e^{(2-w)v}]\,dv .
\]
The reflection also follows by applying \(\eta(-1/z)=\sqrt{-iz}\,\eta(z)\) twice to the product of §13.1. The script evaluates the product directly, brackets sign crossings on \(w=1+it\) by Gauss–Legendre quadrature, and refines with 30-digit mpmath quadrature. At \(v=4\) the leading exponential is below \(2\cdot10^{-45}\) and decreases super-exponentially thereafter. The first three observed crossings are \(6.3626138947,\ 8.6035396193,\ 10.0355090972\); residual divided by local slope was below \(10^{-14}\) after refinement. This is a numerical scan without a completeness certificate. At \(z=1.5+1.2i\) the smoothed good-prime-power sum agrees with the independently differentiated Mellin value within \(8.3\cdot10^{-7}\). The exact finite decomposition (4) has residual below \(10^{-15}\). At \(x=10^6\) the excess decay of the prime-only walk at the first crossing is 10.249, versus \(-0.827,-1.300\) at the two offsets \(\pm\pi/\log x\); the exact power walk gives 11.156 versus \(-0.125,-0.189\). The raw prime clock is \(499257.823\). All reported height checks are finite-cutoff comparisons. [Numerical output](checks/level11.out)

## What this does and does not give

**16.1 PROVED.** The walks are physical finite-rate semigroups at each cutoff. Equations (1), (3), (4) and the quotient construction of §13 distinguish the generator eigenvalue, the zero-sensitive part of its real decay and the total clock rate. The equivalence in §5 needs control as \(x\) tends to infinity.

**16.2 CONDITIONAL.** Logarithmic peaks at every modular zero on one common sampling line require the open RH for that modular \(L\)-function in the argument given here. Finite-cutoff values at the measured frequencies require no RH.

**16.3 PROVED.** A universal positive vertex kernel for the power coefficients fails already at the square on the tree. Passing to edges gives arithmetic information through a trace. Passing to the two-class quotient can instead give the desired stochastic kernel itself. Normalizing the critical clock to rate one sends the relative logarithmic contrast to zero.

