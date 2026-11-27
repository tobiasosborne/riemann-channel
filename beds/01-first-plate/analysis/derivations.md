# Counting the ways home

## Corrections to the brief

In these corrections, n means a whole-number length, measured in moves. All the reference round-trip counts, building-block counts and twelve tones are correct. The bound printed in the brief is correct too. The qualifications below concern what those numbers mean.

* “Two choices at every step, so about 2ⁿ walks in all” needs a starting-place convention. From one specified place there are **exactly** 2ⁿ walks of length n. From all twelve places there are exactly twelve times that many. The number close to 2ⁿ is the number that return. Section a distinguishes these counts.
* “On the circle is the quietest a pair can be” is an assertion about the **exponential size over arbitrarily large lengths**, not about the contribution at each length. A pair on the circle can contribute zero at some lengths and a substantial number at others. Section c proves the precise assertion. “Returns are as evenly spread as returns can be” does not follow as a statement about separate starting places or lengths: the bound concerns their total. The justified replacement is the bound and the smallest possible exponential growth rate for each non-forced pair.
* For the cube there is a second forced large tone, −2. It comes from the fact that each move changes between two groups of corners. A circle comparison must remove it as well as 2, and must remove the extra tones at 1 and −1. Sections b and e specify exactly what is being removed.
* The description of the packaged loop function as “the generating function of the loop counts” needs precision. It is a **product** over building-block loops. It is different from simply adding the loop counts times successive powers of a variable. Section d shows how to turn the product into a sum that records round trips divided by their lengths. Section d proves the distinctions. Also, the circle of the six tones and the circle of the corresponding points where that function becomes unbounded have radii that are one divided by the other. Section d states both radii.

No mathematical claim about an infinite sequence below is justified merely by the first twelve checks. The arguments give those claims; the script separately checks the finite arithmetic.

## Reading conventions and the specimen

A corner is a point, and an edge joins two different corners. Unless stated otherwise there is at most one edge between two corners, and any corner can be reached from any other by following edges. These assumptions describe every example below. They matter when asking for a small example. We do not allow an edge from a corner to itself, repeated copies of an edge, or separate disconnected pieces.

Give the tetrahedron's corners the names 0, 1, 2 and 3. Join every pair. A **place** is an edge with a heading. Write a place as `(a,b)` when it heads from corner a to corner b. The parentheses here specify an ordered pair: `(a,b)` and `(b,a)` are different places. From `(a,b)` the next place may be `(b,c)` provided c is different from a. There are six edges, twelve places and two possible next places each time.

Use n for a nonnegative whole-number length. Write Rₙ for the total number of round trips of that length, including the starting place. Length zero has one empty round trip at each place, so R₀ is twelve. For loops later we use only positive lengths.

Some notation that will recur: a sum sign means add one term for each item specified underneath it; a product sign means multiply instead. An expression such as d | n means that n is a whole-number multiple of d, or, in words, that d divides n. The symbols ≤ and ≥ allow equality; < and > do not. Vertical bars around a complex number mean its distance from zero. A square root of a positive real number always means the positive square root. The letter i is the complex number with square −1. A bar over a complex number changes the sign of its imaginary part. This is its complex conjugate. Powers with exponent zero are one, including when we count a zero-length walk. A polynomial is a finite sum of constant multiples of nonnegative whole-number powers of a variable. A root is a value that makes it zero.

Tables are matrices. Their entries are indexed by their named rows and columns. Use I for the identity table of whichever size is specified: ones on the main diagonal, zeros elsewhere. The determinant of a square table M is written det(M). It is the signed sum, over permutations of the columns, of one entry in each row and column. A permutation means a rearrangement. We use the usual rules of matrix multiplication and determinant row operations from first-course linear algebra. A superscript T interchanges rows and columns. No name for a more advanced result is needed.

## a. Why powers count, even when eigenvectors do not fill the space

Let B be the twelve by twelve table whose entry in row e and column f is one if place e can be followed by place f, and zero otherwise. Here e and f name places, not edges without headings. For definiteness its order can be `(0,1),(1,0),(0,2),(2,0),(0,3),(3,0),(1,2),(2,1),(1,3),(3,1),(2,3),(3,2)`.

Matrix multiplication gives a counting proof. The entry of B² in row e and column f adds, over all intermediate places, the product of the two move indicators. Each legal two-move route contributes one, each illegal choice zero. If an entry of Bⁿ counts n-move routes, multiplication by B appends one legal last move in every possible way. Induction therefore proves that the entry of Bⁿ counts n-move routes for every n. B⁰ is I and counts the empty routes correctly. Taking f equal to e and adding gives

\[
R_n=\sum_e (B^n)_{ee}.
\]

There are exactly 2ⁿ routes from a specified place: append either of two moves, independently at each stage. There are twelve times 2ⁿ routes if all starts are allowed. Only some of these return.

Call an eigenvalue of B a **tone**. An eigenvalue t means that B sends some nonzero column vector to t times that vector. To count tones with repetitions, use the roots, with their repeated factors, of det(xI−B), where x is a complex variable. This is the **tone equation**. A repeated factor counts that tone repeatedly, even when it does not provide independent eigenvectors.

We need two short linear-algebra arguments. First, if X and Y are square tables of the same size, adding the diagonal of XY gives the same answer as adding the diagonal of YX: both add X's entry in row j, column k times Y's entry in row k, column j over all pairs j,k. Consequently a change of basis does not change the diagonal sum. If U is an invertible change-of-basis table, apply that equality to U⁻¹M and U to compare U⁻¹MU with M. Powers change basis in the same way because consecutive U and U⁻¹ cancel.

Second, every complex square table has a basis in which all entries below the diagonal are zero. Here is an induction that does not assume a full set of eigenvectors. Choose one eigenvector as the first basis vector. The table has its eigenvalue at the top left, zeros beneath it, and a smaller square table at the bottom right. Apply the same construction to that smaller table, and continue. Expansion of the determinant down the resulting triangular table gives the product of x minus its diagonal entries. These entries are exactly the tones with their required repetitions. Multiplying triangular tables multiplies their diagonal entries, so the diagonal of the n-th power consists of the n-th powers of the tones.

For completeness, the existence of a complex root used in that induction can also be justified without a named result. A nonconstant complex polynomial grows in size outside sufficiently large disks, since its highest power dominates all its smaller powers. Its distance from zero therefore attains a minimum on some closed disk. The elementary minimum fact follows, for example, by choosing successively smaller closed squares that contain points whose values approach the lowest possible size; their common limiting point has that value. If the polynomial at that point were nonzero, divide its nearby values by that nonzero value. In a small displacement h this quotient is 1 + c hᵏ plus higher powers, where k is the first nonzero power and c is nonzero. Choose the direction of h so that c hᵏ is negative real. The remaining terms are bounded by a constant times |h|ᵏ⁺¹, so for sufficiently small |h| the quotient has size less than one. This contradicts minimality. There is a root, and division by its linear factor repeats the argument for all remaining roots.

Apply the two table arguments to B. If t₁ through t₁₂ denote its twelve tones, with repetitions, then

\[
\boxed{R_n=t_1^n+\cdots+t_{12}^n\quad(n\geq0).}
\]

For example, the three by three table with 2 on its diagonal, 1 immediately above the diagonal and zero elsewhere cannot be diagonalised: its eigenspace for 2 has only one independent vector. Nevertheless its n-th power has three diagonal entries equal to 2ⁿ. The formula needs the repeated roots, not a complete collection of eigenvectors.

## b. From corners to places

### The tetrahedron first

Let A be the four by four table with a one when two different corners are joined and a zero otherwise. On a vector with all four entries equal, A multiplies by 3. On a vector whose four entries add to zero, the sum of the three other entries is minus the entry at the current corner, so A multiplies by −1. The constant vectors have dimension one; the vectors with sum zero have dimension three. Together they fill the four-dimensional space. Thus A's eigenvalues are 3 once and −1 three times.

Suppose f is a corner vector with eigenvalue a under A. Write f_w for its entry at corner w. Use t for a root of the quadratic equation

\[
t^2-at+2=0.
\]

Assign the place `(v,w)` the value t f_w − f_v, and call this place vector g. Adding g over the two allowable next places gives

\[
(Bg)_{(v,w)}
 =t\bigl(a f_w-f_v\bigr)-2f_w
 =t^2f_w-tf_v
 =t g_{(v,w)}.
\]

The first equality removes the forbidden return to v from the sum over all neighbors of w. This explains the quadratic and constructs a place eigenvector **when g is not zero**. That qualification matters: for a constant f and t equal to 1 the constructed g is zero. Counting eigenvectors this way alone could lose tones. We now prove an identity of entire tone equations, which avoids that problem.

Let S be the four by twelve table with a one in a corner row when that corner is the tail of the column's place. Let H be the corresponding table for heads. Let J be the twelve by twelve table that reverses a place. Then HᵀS allows every next edge, J selects the forbidden immediate reversal, and

\[
 B=H^{T}S-J,\qquad J^2=I,\qquad SH^{T}=A,\qquad SJH^{T}=3I.
\]

The last equality counts the three edges leaving a corner. Each reversal turns a tail into a head at that same corner.

We shall use a small determinant calculation. For rectangular tables U and V whose products UV and VU are square, the determinants of I−UV and I−VU agree. To see this, take the block table with identity tables on its diagonal and U,V off its diagonal. Eliminating its lower-left block with row additions leaves I−VU at bottom right; eliminating its upper-right block instead leaves I−UV at top left. In both cases the other diagonal block is an identity, and neither row operation changes the determinant.

Temporarily take x different from 1 and −1. Since J² is I, the inverse of xI+J is (xI−J)/(x²−1). In each pair of reverse places xI+J has a two by two block with x on the diagonal and ones off it. Its determinant is x²−1. There are six such blocks. Factoring xI+J out of xI−B and then using the preceding rectangular-table calculation gives

\[
\begin{aligned}
\det(xI-B)
 &= (x^2-1)^6\det\bigl(I-S(xI+J)^{-1}H^T\bigr)\\
 &= (x^2-1)^{6-4}\det\bigl((x^2+2)I-xA\bigr).
\end{aligned}
\]

On the constant corner vector the last table multiplies by x²−3x+2; on each of the three independent sum-zero vectors it multiplies by x²+x+2. Therefore

\[
\begin{aligned}
\det(xI-B)
 &=(x^2-1)^2(x^2-3x+2)(x^2+x+2)^3\\
 &=(x-2)(x-1)^3(x+1)^2(x^2+x+2)^3.
\end{aligned}
\]

We proved the equality away from two x-values, but both sides are polynomials. Their difference has infinitely many roots, so it must be zero: a nonzero polynomial of degree k has at most k roots by repeated division by linear factors. Thus the formula includes x equal to 1 and −1, with all repetitions retained.

The two roots from corner eigenvalue 3 are 2 and 1. The two roots from −1 are (−1+i√7)/2 and (−1−i√7)/2, each repeated three times. The factor (x²−1)² adds two further 1s and two −1s. These are precisely the twelve reference tones. “Extra” or “leftover” means **factors in this identity**, not necessarily separately identifiable eigenvectors.

### Any equal-degree shape

Use v for the number of corners, m for the number of edges, and d for the number of edges meeting every corner. Use q for d−1, the number of choices after arriving along an edge. For now assume d is at least two. There are 2m places, because each edge has two headings. Counting edge ends gives 2m=dv, so m−v is nonnegative.

Define A, B, S, H and J exactly as above with these new sizes. The only change is SJHᵀ=dI. The same determinant proof gives

\[
\boxed{\det(xI-B)=(x^2-1)^{m-v}\det\bigl((x^2+q)I-xA\bigr).}
\]

If a₁ through a_v are the corner eigenvalues with repetitions, triangularising A as in section a turns the last determinant into the product of x²−a_j x+q for j from 1 to v. Thus each corner eigenvalue gives two tones, and there are an additional m−v copies of each of 1 and −1. The total is 2v+2(m−v)=2m. The place vector t f_w−f_v gives the same direct explanation of each quadratic, with q replacing 2.

The constant corner vector has eigenvalue d. Its two tones are q and 1, since x²−dx+q=(x−q)(x−1). For a connected shape there is only one constant-eigenvalue direction: choose a corner where a real eigenvector with eigenvalue d is largest; the equality between d times its entry and the sum of its neighbors forces those neighbors to have the same entry. Repeat along paths. The same conclusion follows for complex vectors by treating their real and imaginary parts separately.

The corner eigenvalues are real. Indeed, multiply Af=af by the row formed by conjugating f and transposing it. The scalar sum of conjugate(f_j) times (Af)_j is real, because every joined pair contributes a number plus its conjugate. The sum of |f_j|² is positive, so a is real. Such a symmetric real table also has a basis of eigenvectors: the perpendicular space to a real unit eigenvector is preserved by A, since the inner products with that vector can be moved across A. Induction on that space proves the assertion.

The same argument using a largest absolute entry gives |a|≤d. Equality with a=−d forces opposite values at adjacent corners. This is possible exactly when the corners can be split into two groups so that every edge changes groups. Then the vector +1 on one group and −1 on the other gives eigenvalue −d, and its two tones are −q and −1. Connectivity again makes this direction unique. These possible ±q tones are the **forced large tones**. Throughout section e, “non-forced” also excludes all 1 and −1 tones contributed by these factors and by m−v. Without this convention no example with m>v would have all its non-forced tones on the larger circle.

There are small-degree exceptions to the wording “additional m−v tones.” If d=1, a connected shape is one edge, its two by two place table is zero, and both tones are zero. The displayed identity still works after cancelling a factor x²−1, but m−v is negative and cannot count additional tones. If d=0, a connected shape is one isolated corner and there are no places or tones. Its place determinant is the empty product, one. These cases have no continuing walker. When d=2, q=1 and m=v; the formula has no additional factors and remains valid, including coincident quadratic roots.

### Corners with different numbers of edges

Use d_w for the number of edges at corner w. Let D be the corner table with d_w in its diagonal entry at w and zeros elsewhere. Now SJHᵀ=D. The identical calculation gives

\[
\boxed{\det(xI-B)=(x^2-1)^{m-v}
       \det\bigl(x^2I-xA+D-I\bigr).}
\]

If m<v, read the equality after multiplying both sides by (x²−1)^v; all negative powers cancel. The proof away from ±1 and then the polynomial argument justify it. A corner vector now generally encounters different multipliers d_w−1 at different corners. There is no common q and no general rule assigning one scalar quadratic to each eigenvalue of A. Nor is there a single choice-count circle. The displayed corner-table equation is the replacement. The script checks it on a triangle with a one-edge tail and on a single edge as well as on the tetrahedron.

## c. Pairs, the circle, and the error in the count

For positive q, take a real corner eigenvalue a. The roots of t²−at+q multiply to q: expand (t−r)(t−s) and compare the constant terms, where r and s name the two roots. If a² is at most 4q, the roots are

\[
\frac{a+i\sqrt{4q-a^2}}2,\qquad
\frac{a-i\sqrt{4q-a^2}}2.
\]

Their squared distances from zero are q. This includes the equal real roots when a²=4q. If a²>4q, both roots are real and their absolute values have product q. They cannot have equal absolute values: they have the same sign and would then be equal roots. Thus one distance is smaller than √q and the other larger. This proves the circle-or-straddling description, using the reality of the corner eigenvalues as well as the product rule.

For the tetrahedron, define cₙ to be the sum of the n-th powers of the two roots of t²+t+2. Each root obeys t²=−t−2, so

\[
c_0=2,\quad c_1=-1,\quad
c_n=-c_{n-1}-2c_{n-2}\quad(n\geq2).
\]

It follows from the complete tone list that

\[
\boxed{R_n=2^n+3c_n+3+2(-1)^n.}
\]

Each of the two roots has distance √2 from zero. The distance of a sum is at most the sum of the distances, so |cₙ|≤2(√2)ⁿ. This proves the more precise centered bound

\[
|R_n-2^n-(3+2(-1)^n)|\leq6(\sqrt2)^n,
\]

and therefore the brief's bound

\[
\boxed{|R_n-2^n|\leq6(\sqrt2)^n+5.}
\]

There are six circle tones, each with coefficient one, hence the coefficient 6. The remaining small tones add 5 at even lengths and 1 at odd lengths; hence 5 is a uniform bound for their contribution. At length zero the last inequality is an equality: twelve minus one is six plus five. For positive lengths the proof does not assert that this is the best possible additive constant when combined with the oscillating term.

Here is a precise meaning of quietest. For a fixed pair r,s, consider the **exponential size** of its sequence: take |rⁿ+sⁿ| to the power 1/n, then take the largest limiting value along arbitrarily large lengths. Equivalently, this value is the smallest growth base that bounds the sequence up to a constant after any arbitrarily small enlargement of that base. This “largest limiting value” is often written limsup.

Let M be the larger of |r| and |s|. Their product forces M≥√q. If the roots are real, their even powers are positive, so Mⁿ≤|rⁿ+sⁿ|≤2Mⁿ at even lengths. At every length the upper bound still holds. Their exponential size is M. If they are complex, write them as √q times points at angles θ and −θ. Their sum of powers is 2(√q)ⁿ cos(nθ), where cosine is the horizontal coordinate of a unit point at the given angle. For any angle h, the identity cos(2h)=2cos²(h)−1 shows that either |cos(h)|≥1/2 or |cos(2h)|≥1/2. For arbitrarily large n, therefore, one of lengths n and 2n has a sum of size at least (√q) to that length. The exponential size is exactly √q. It is the smallest possible, attained exactly by pairs on the circle.

This is not a minimum at every length. For example, the pair i√q and −i√q contributes zero at odd lengths and has magnitude 2q at length two. Any statement about one particular length needs its angles as well as its distances.

The tetrahedron's coefficient 6 is also sharp in the leading exponential envelope. To see this, points at angles 0, θ, 2θ, …, Nθ occupy N equal angle intervals around the circle. Two lie in one interval, so some positive multiple kθ with k≤N is within a full-turn/N of a full turn. As N increases, either such k become arbitrarily large, or one fixed k is an exact full turn and its multiples do the job. Along an unbounded sequence of lengths cos(kθ) tends to one. Thus 3c_k/(√2)ᵏ tends to 6; the bounded term 3+2(−1)ᵏ disappears after this division. No coefficient smaller than 6, accompanied by any fixed additive constant, can bound the tetrahedron's absolute error at every length.

## d. Forgetting the start, and removing repetitions

A round trip of positive length n is a cyclic list of n places, with every transition legal, including the last-to-first transition. A **loop** forgets which entry in this list was first: lists related by a rotation represent the same loop. Reversing all headings and traversing in the opposite direction is not part of this identification. The two directions around a triangle count as two loops.

A **building-block loop** is one that is not a shorter cyclic list repeated two or more times. Write Pₙ for the number of building-block loops of length n, and Lₙ for the number of all loops of that length.

Here is why every loop has a unique building block. Among its cyclic shifts that leave the word unchanged, take the smallest positive shift d; if only a full turn works, take d=n. Division with remainder shows d divides n: otherwise shifting by the nonzero remainder of n on division by d would also leave it unchanged. The first d entries therefore repeat, and no smaller cyclic shift fixes them. The length-d loop is unique after forgetting its start. Conversely, repeating any building block of length d to length n gives one loop whenever d divides n. There are exactly d different starting words, not n, because shifts differing by d agree and no smaller positive shift agrees. Consequently

\[
\boxed{R_n=\sum_{d\mid n}dP_d,\qquad
       L_n=\sum_{d\mid n}P_d.}
\]

These formulas count actual words and rotations; no approximation is involved.

There is an inversion that needs no theory of special integers. Define integer weights w(d) recursively: w(1)=1; for each integer d>1, take the negative of the sum of w(e) over positive divisors e of d smaller than d. This definition says that the sum of w(e) over **all** divisors of d is zero unless d=1, when it is one. For lengths one through twelve the weights are

\[
1,-1,-1,0,-1,1,-1,0,0,1,-1,0.
\]

Multiply R_{n/d} by w(d) and sum over divisors d of n. Substitute the preceding formula for R. A fixed building-block term kP_k acquires the sum of w(d) over divisors d of n/k. That sum is zero unless k=n, when it is one. Hence the exact inverse is

\[
\boxed{P_n=\frac1n\sum_{d\mid n}w(d)R_{n/d}.}
\]

In particular, repeated loops cannot simply be counted by dividing all round trips by n.

| Length n | Round trips Rₙ | Building blocks Pₙ | All loops Lₙ |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 24 | 8 | 8 |
| 4 | 24 | 6 | 6 |
| 5 | 0 | 0 | 0 |
| 6 | 96 | 12 | 20 |
| 7 | 168 | 24 | 24 |
| 8 | 168 | 18 | 24 |
| 9 | 528 | 56 | 64 |
| 10 | 1200 | 120 | 120 |
| 11 | 1848 | 168 | 168 |
| 12 | 3960 | 320 | 346 |

For example, the 96 returns at length six consist of 6 times 12 from new building blocks and 3 times 8 from triangles walked twice. At length twelve the decomposition is 12 times 320, plus 6 times 12, plus 4 times 6, plus 3 times 8, totaling 3960.

### One function for the building blocks

Let u be a complex variable. Define a function Z by giving each building-block loop of length d the factor 1/(1−uᵈ), and multiplying all these factors. That factor is the series 1+uᵈ+u²ᵈ+… and allows zero, one, two, or more copies of this particular building block. Thus

\[
Z(u)=\prod_{d\geq1}(1-u^d)^{-P_d}.
\]

One can first read this as a rule for coefficients: for any fixed power only finitely many loops can contribute, so the multiplication is meaningful one coefficient at a time.

For a statement about complex values we must check convergence. We already know dP_d≤R_d≤12·2ᵈ. If |u|<1/2, the double sum of P_d |u|^{dk}/k over positive integers d,k is at most

\[
12\sum_{d\geq1}\frac{(2|u|)^d}{d(1-|u|^d)}.
\]

This converges because 1−|u|ᵈ is at least 1−|u| and the remaining terms are bounded by a convergent geometric series. Here is the series algebra needed to turn the product into a sum; it requires no calculus. Define exp(z) as ∑_{j≥0}zʲ/j!, where j! is the product of the integers from 1 through j and 0!=1. For complex numbers a,b, multiplying absolutely convergent series and expanding the powers of a sum proves exp(a+b)=exp(a)exp(b): the coefficient for aʲbᵏ on either side is 1/(j!k!).

For |z|<1, put H(z)=∑_{k≥1}zᵏ/k and F(z)=exp(H(z)). We claim F(z)=1/(1−z). One purely algebraic way to check is the following rule on series: lower each positive exponent by one and multiply its coefficient by its old exponent. For a product the result is the sum of applying the rule to its first factor and to its second, because the exponent of a product is the sum of the two exponents. Thus applying the rule to F gives F times the result for H, namely F/(1−z). Write a_n for the coefficient of zⁿ in F. Comparing coefficients in (1−z) times that rule-result equals F gives (n+1)a_{n+1}−na_n=a_n, so a_{n+1}=a_n. Since a_0=1, every coefficient is one, as claimed. These coefficient operations can first be made on each finite degree separately; convergence supplies their values inside the disk. We may therefore use −log(1−z) as a name for H(z), with this branch of log fixed by log(1)=0. Exponentiating it gives 1/(1−z), by the proof just given.

Absolute convergence permits regrouping. A term of total length n has d dividing n and k=n/d. Therefore

\[
\begin{aligned}
\log Z(u)
 &=\sum_{d\geq1}P_d\sum_{k\geq1}\frac{u^{dk}}k\\
 &=\sum_{n\geq1}\frac{R_n}{n}u^n.
\end{aligned}
\]

Use section a and the same logarithm series for each of the twelve tones. The result is

\[
\boxed{Z(u)=\frac1{\det(I-uB)}
 =\frac1{(1-2u)(1-u)^3(1+u)^2(1+u+2u^2)^3},
 \qquad |u|<\tfrac12.}
\]

This proves both the product formula and its equality to a rational function. A rational function is a quotient of two polynomials. Its formula is meaningful at other complex values wherever its denominator is nonzero; the original infinite product need not converge there.

The six circle tones give denominator roots at their reciprocals, of distance 1/√2. The other denominator roots are 1/2, 1 and −1. Their repetitions are respectively one, three and two; each reciprocal circle root has repetition three. These roots are points where Z becomes unbounded, not zeros of Z. The tone circle and this circle are different circles.

For an extra exact check, the coefficients of Z from power zero through twelve are

\[
1,0,0,8,6,0,48,72,39,272,600,624,1772.
\]

These coefficients count collections of building blocks with total length, rather than single loops. The script enumerates collections of actual building blocks, multiplies the geometric factors directly, and divides the denominator series; all three procedures give these coefficients.

### How close is Pₙ to 2ⁿ/n?

The forward count formula gives an especially transparent exact error. Define Eₙ=Rₙ−2ⁿ. Removing the repeated shorter loops gives

\[
\boxed{nP_n-2^n
 =E_n-\sum_{\substack{d\mid n\\d<n}}dP_d.}
\]

Every proper divisor d of n is at most n/2. Also 0≤dP_d≤R_d≤12·2ᵈ. Write h for the largest integer at most n/2; the same integer is written ⌊n/2⌋ using floor marks. Summing over all integers from 1 to h, including some that are not divisors, gives an upper bound 24(2ʰ−1), since 2+4+…+2ʰ=2(2ʰ−1). Section c therefore proves, for every positive n,

\[
\boxed{
\left|P_n-\frac{2^n}{n}\right|
\leq\frac{6(\sqrt2)^n+5+24(2^{\lfloor n/2\rfloor}-1)}n
<\frac{30(\sqrt2)^n}{n}.}
\]

The strict last inequality follows from 2ʰ≤(√2)ⁿ and 5−24<0. Dividing by 2ⁿ/n shows that the relative error is less than 30·2^{−n/2}, which tends to zero. This proves the sense of “close,” with an explicit bound at every length.

Both sources of error are visible. The circle gives the size (√2)ⁿ for Eₙ. Repetitions of shorter loops can also reach that scale because a length-n loop can be a doubled loop of length n/2. If a non-forced pair left the circle its larger distance would replace √2 as that pair's exponential size in the return error; the repetition argument would still apply. No assertion of a nonzero error at every length follows, because different contributions can cancel.

The estimate also proves that the absolute logarithmic expansion of the product cannot converge when |u|≥1/2. Its k=1 terms include P_d |u|ᵈ, and for sufficiently large d the proved estimate makes P_d at least 2ᵈ/(2d). At |u|=1/2 this dominates 1/(2d). The sum of 1/d diverges: each block from 2ʲ through 2^{j+1}−1 contributes at least 1/2. For larger |u| even individual terms do not tend to zero. Thus |u|<1/2 is exactly the disk of absolute convergence meant above.

## e. Other small specimens

To give exact tone lists compactly, define F_q(a) to mean the pair of roots of t²−at+q. For real a its entries are (a±√(a²−4q))/2 if the expression under the square root is nonnegative, and (a±i√(4q−a²))/2 otherwise. A statement that this pair occurs k times means that **each** of its two roots is repeated k times. This notation specifies exact numbers, not numerical approximations.

### The cube

Label the eight corners by triples whose entries are 0 or 1; join two when exactly one entry changes. There are three edges at each corner and twelve edges in all. For each selection of positions in the triple, form a corner vector that is +1 or −1 according to whether the sum of the selected bits is even or odd. If k positions are selected, changing a selected position negates the value and changing an unselected one preserves it. Adding over the three neighbors therefore multiplies the vector by 3−2k.

These eight vectors are independent: the entrywise product of two different ones has equally many +1 and −1 entries, since toggling one position on which their selections differ pairs opposite values. Their pairwise inner products are zero. For k equal to 0, 1, 2, 3 there are respectively 1, 3, 3, 1 selections, so the corner eigenvalues are 3 once, 1 three times, −1 three times and −3 once.

The place tones are

* 2 and −2, once each;
* 1 and −1, five times each;
* (1+i√7)/2 and (1−i√7)/2, three times each;
* (−1+i√7)/2 and (−1−i√7)/2, three times each.

There are twenty-four in total. The extra factors supply four of each sign at 1 and −1; the corner eigenvalues ±3 supply the fifth copies as well as ±2. Every move changes the parity of the sum of the three bits. This explains the forced negative tone and the absence of odd-length returns. All twelve remaining tones lie on the circle of radius √2.

### Every pair joined on five corners

There are five corners, ten edges and four edges at every corner, so q=3. The constant corner vector has eigenvalue 4. On the four-dimensional space whose entries sum to zero the eigenvalue is −1, by the same argument as for the tetrahedron.

The twenty place tones are 3 once; 1 six times; −1 five times; and (−1+i√11)/2 and (−1−i√11)/2, four times each. After removing the forced and extra real tones, all eight remaining tones lie on the circle of radius √3.

### The Petersen shape, defined without a picture

Start with five labels. A corner is an unordered pair of distinct labels; join two corners exactly when their pairs have no label in common. There are ten corners. Each has three neighbors, the pairs chosen from the three remaining labels, giving fifteen edges.

Here is a full derivation of its corner eigenvalues. The constant vector has eigenvalue 3. Choose five real numbers whose sum is zero and assign to a corner the sum of its two labels' numbers. When adding the values on its three neighbors, each of the three remaining numbers appears twice. The result is −2 times the original pair sum. These vectors fill a four-dimensional space: the five zero-sum numbers have four freedoms, and if every pair sum is zero, comparing two pairs sharing a label forces all numbers equal and hence zero.

The remaining five-dimensional perpendicular space consists of assignments h to pairs for which the sum on the four pairs containing any particular label is zero. To justify this description and its dimension, consider the five row vectors that indicate which pairs contain each label. They are independent: a linear combination that vanishes on every pair would give label numbers with every pair sum zero, forcing all numbers to vanish. Their span is the constant direction and the four directions just constructed. Its perpendicular space has dimension ten minus five.

For an assignment in that remaining space, the sum over all pairs is zero, because summing the five label conditions counts every pair twice. At the corner representing labels a,b, the sum on pairs that touch a or b is zero plus zero minus h at the pair a,b, because that pair was counted twice. Subtracting this from the total zero leaves h at a,b on the disjoint pairs. Thus this five-dimensional space has eigenvalue 1. We have accounted for the full ten dimensions: corner eigenvalues 3 once, −2 four times and 1 five times.

The thirty place tones are 2 once; 1 six times; −1 five times; −1+i and −1−i, four times each; and (1+i√7)/2 and (1−i√7)/2, five times each. All eighteen remaining tones lie on the circle of radius √2.

### A twelve-corner example that leaves the circle

This is the smallest example found in this work. I do **not** claim that the search proves absolute minimality among all possible three-edge-per-corner shapes. The construction, its exact tones and its failure of the circle test are proved below, without relying on a search or a decimal eigenvalue.

First make a six-corner piece by joining each of corners 0,1,2 to each of corners 3,4,5, and remove the edge joining 0 to 3. Make a second piece from triangles 6,7,8 and 9,10,11, add edges 6–9, 7–10, 8–11, and then remove edge 6–9. Finally join 0 to 6 and 3 to 9. There are twelve corners and eighteen edges; every corner has three edges. The two pieces and the joining edges are connected. There are thirty-six places.

Define the polynomial f by

\[
f(x)=x^4+2x^3-5x^2-6x+4.
\]

The corner tone equation is

\[
\boxed{\det(xI-A)=x^4(x-3)(x+2)(x^2-x-4)f(x).}
\]

Here is an elementary reduction that proves it. The difference of values at corners 1 and 2, with all other entries zero, is sent to zero, since those two corners have exactly the same neighbors. The difference at 4 and 5 gives another zero eigenvalue. In the second piece, assignments of opposite values at 7,8 and at 10,11, with zero elsewhere, are preserved. On their two free values the corner table is

\[
\begin{pmatrix}-1&1\\1&-1\end{pmatrix},
\]

giving eigenvalues zero and −2.

In the remaining eight-dimensional space, values at 1,2 agree, values at 4,5 agree, values at 7,8 agree, and values at 10,11 agree. Interchange the two sides of both pieces: 0 with 3, the pair 1,2 with 4,5, 6 with 9, and the pair 7,8 with 10,11. This interchange commutes with the corner table. Every vector splits into a part preserved by it and a part negated by it, by taking half the sum and half the difference with its interchanged copy.

Write p for +1 in the preserved part and −1 in the negated part. Write a for the value at 0, b for the common value at 1,2, c for the value at 6, and d for the common value at 7,8. The values on the other side are p times these values. Call the resulting four by four table M_p. Neighbor sums give

\[
M_p=
\begin{pmatrix}
0&2p&1&0\\
p&2p&0&0\\
1&0&0&2\\
0&0&1&1+p
\end{pmatrix}.
\]

Direct expansion of det(xI−M_p) gives x(x−3)(x²−x−4) for p=+1 and f(x) for p=−1. Together with the four dimensions already removed, this proves the stated equation. All entries and both expansions are checked exactly in the script.

To list every tone explicitly, the corner values are:

* 0, four times;
* 3 and −2, once each;
* (1+√17)/2 and (1−√17)/2, once each;
* the four numbers (−1±√(13±4√5))/2, with the two signs chosen independently, once each.

For the last line, set y=x²+x. Then f(x)=y²−6y+4; solving the quadratic for y and then for x gives exactly those four values. The thirty-six place tones are **F₂ of each of the twelve corner values just listed**, with the stated repetitions, together with six additional 1s and six additional −1s. This is an exact list using nested square roots and the explicitly defined pair F₂. In particular the four zero corner values give i√2 and −i√2 four times each, while corner value 3 gives 2 and 1.

There is a corner eigenvalue strictly between −3 and −2√2. Indeed f(−3)=4, while f(−2√2)=28−20√2 is negative, since 28²<20²·2. A real polynomial varies continuously, so it has a root between those points. Equivalently that value is (−1−√(13+4√5))/2. It is not the forced −3. Section c implies that its pair F₂ has one negative tone of absolute value greater than √2 and one of absolute value smaller than √2. Thus this shape fails the circle test. No approximation or plot is needed to establish the failure.

## f. Painting edges and counting signs

Paint each edge either plain or red. Give a plain edge the sign +1 and a red edge the sign −1. Write s_{ab} for the sign on the edge between a and b; it is the same as s_{ba}. A round trip gets the product of the signs on its crossed edges, including multiplicities. This product is +1 when it crosses red edges an even number of times and −1 otherwise. Consequently adding these products counts even round trips minus odd round trips.

Use A_s for the corner table with the edge signs in place of its ones. Use B_s for the place table that puts the sign of the **next** place's edge on a legal transition, and zero on an illegal transition. In a closed list of places every edge appears once as a next edge, so this convention gives exactly the desired product. The multiplication argument of section a now proves that the diagonal sum of B_sⁿ is the signed round-trip count, and the triangular-table argument proves that it is the sum of the n-th powers of B_s's tones. No assumption of nonnegative entries was used in that argument.

### Deriving the signed tone equation

Let W be the diagonal place table whose entry is the sign of that place's edge. Then B_s=(HᵀS−J)W. Reversal does not change the sign, so W commutes with J and W²=I. Put J_s=JW and S_s=SW; then

\[
B_s=H^TS_s-J_s,\qquad J_s^2=I,
\qquad S_sH^T=A_s,\qquad S_sJ_sH^T=D.
\]

Each reverse-place block of xI+J_s has determinant x²−1, since its two off-diagonal entries are the same sign. The proof in section b now goes through word for word with these displayed equalities, giving

\[
\boxed{\det(xI-B_s)
=(x^2-1)^{m-v}\det(x^2I-xA_s+D-I).}
\]

For the tetrahedron D=3I. Every eigenvalue a of A_s therefore gives F₂(a), and there remain two additional 1s and two additional −1s, regardless of the painting. For a direct vector check, if A_s f=af and t²−at+2=0, assign `(v,w)` the value t f_w−s_{vw}f_v. Adding the signed allowable next values gives t times this value, by exactly the same neighbor subtraction as in section b. The determinant identity again handles any zero constructed vectors and repeated roots.

### Which paintings really differ?

There are six independent edge choices, hence 2⁶=64 paintings. A useful change flips all signs on the edges touching one chosen corner. In a closed trip the number of crossings incident with that corner is even: the number of departures equals the number of arrivals. Therefore this change leaves every trip's product unchanged. More generally choose a sign c_a at each corner and replace s_{ab} by c_a s_{ab} c_b. On a closed trip every c_a occurs an even number of times, so its product cancels. The corner table changes by putting the diagonal table of c_a on both sides; its square is I, so this is a change of basis and preserves its eigenvalues too.

The product of the three edge signs around a triangle is also unchanged by such corner flips. Take c_0=1 and c_a=s_{0a} for the other three corners. This makes all three edges at corner 0 plain. The three remaining edge signs are now freely chosen, giving eight normalized paintings. They are determined by the signs of the three triangles containing 0; thus two paintings have the same normalized version exactly when corner flips relate them. There are eight corner-flip classes, each containing eight paintings: the sixteen corner-sign assignments give the same change in pairs, since changing all four corner signs makes no change on any edge. No other repetition occurs on a connected shape, because c_a c_b=1 on all edges forces all c_a equal.

There are four triangles. Their four sign products multiply to +1, since each edge belongs to two triangles. Conversely, any four prescribed triangle signs with product +1 occur: prescribe three using the normalized painting and the fourth is then forced. Thus the number of negative triangles is 0, 2 or 4. Relabeling the four corners permutes their four opposite triangles in every possible way, so any chosen pair of negative triangles is equivalent to any other pair. This leaves three answers up to relabeling, with respectively 8, 48 and 8 paintings. They are genuinely different answers: each negative triangle subtracts rather than adds its two directions times three starts, so the signed length-three counts are 24, 0 and −24 respectively.

Here are all three tone lists. For every line, remember the two extra 1s and two extra −1s; below they have already been included where real multiplicities are stated.

| Triangle signs | A representative | Corner eigenvalues | All twelve place tones | Circle verdict |
|---|---|---|---|---|
| All positive | All edges plain | 3 once; −1 three times | 2 once; 1 three times; −1 twice; F₂(−1) three times | Six on radius √2; five inside; one outside |
| Two negative | One edge red | 1, −1, √5, −√5, once each | F₂(1), F₂(−1), F₂(√5), F₂(−√5); also 1 twice and −1 twice | Eight on radius √2; four inside |
| All negative | All edges red | −3 once; 1 three times | −2 once; −1 three times; 1 twice; F₂(1) three times | Six on radius √2; five inside; one outside |

The first corner list was proved in section b. All-red changes A to −A and B to −B, proving the last list and multiplying every signed length-n count by (−1)ⁿ relative to the all-plain count.

For the middle list, name the red edge's ends 0,1 and the other corners 2,3. The vector with entries 1,−1,0,0 has eigenvalue 1; the vector 0,0,1,−1 has eigenvalue −1. On vectors with values a,a,b,b the neighbor sums act on a,b by the table with rows (−1,2) and (2,1). Its tone equation is x²−5, giving √5 and −√5. This accounts for all four corner directions and proves the middle list.

To spell out its complex tones, F₂(1) and F₂(−1) are (1±i√7)/2 and (−1±i√7)/2, respectively. F₂(√5) and F₂(−√5) are (√5±i√3)/2 and (−√5±i√3)/2. All eight have squared distance 2. **No painting has all twelve tones on the circle**, because the four extra tones at ±1 always remain. Only the middle class has all eight quadratic-derived tones on it.

### Averaging the tone equation over all paintings

An average here means add the quantity for all 64 paintings and divide by 64, treating their edge signs as independent equal choices. We average the **tone polynomial** det(xI−B_s), with its highest-power coefficient fixed at one. Averaging its roots, averaging its reciprocal, or taking the tone polynomial of the averaged table would be different operations.

First let y be a separate complex variable and average det(yI−A_s). Expand the determinant as a signed sum over rearrangements of the corners. Every rearrangement separates into cycles: following the destination of a corner returns to it, and repeating with unused corners accounts for the rest. A fixed corner contributes y. A two-corner cycle uses an edge twice, so its edge-sign product is one; its determinant contribution has sign minus. A cycle through three or more distinct corners uses each of its edges once. Averaging over the sign of any one such edge makes that term zero. Different cycles of the rearrangement use disjoint corners, so another cycle cannot cancel that singly used sign.

Only disjoint pairs and fixed corners survive. Thus the coefficient counts ways to choose edges that **share no corners**. Choosing k such edges leaves v−2k fixed corners and contributes (−1)ᵏ y^{v−2k}. On the tetrahedron there is one empty choice, six choices of one edge, and three choices of two disjoint edges. The three double choices are `01 and 23`, `02 and 13`, and `03 and 12`. Write “average” with a subscript s for that equal average over paintings. The result is

\[
\operatorname{average}_s\det(yI-A_s)=y^4-6y^2+3.
\]

This derivation proves the count interpretation of every coefficient. It also works on any shape satisfying the edge assumptions at the start, with its own counts of disjoint-edge choices; no theorem about those more general roots is being assumed here.

Substitute y=(x²+2)/x and multiply by x⁴ in the tetrahedron's signed determinant identity. The substitution is initially for x different from zero, and polynomial equality supplies its value at zero. Write Q(x) for the averaged place tone polynomial. Then

\[
\begin{aligned}
\boxed{Q(x)}
 &\boxed{=(x^2-1)^2\bigl[(x^2+2)^4-6x^2(x^2+2)^2+3x^4\bigr]}\\
 &=(x^2-1)^2(x^8+2x^6+3x^4+8x^2+16).
\end{aligned}
\]

For its roots, solve the averaged corner equation by first solving for y². The four answers are √(3+√6), −√(3+√6), √(3−√6), and −√(3−√6). They are real and each has square strictly between zero and 8: √6<3, and 3+√6<6<8. The eight roots of Q supplied by these four values are exactly F₂ of each of them, once each, and all eight lie on radius √2. The other roots are 1 twice and −1 twice, inside the circle. This locates every root exactly.

There is a second countable average that must not be confused with this one. For a **fixed round trip**, averaging its sign product is one if it crosses every individual edge an even number of times and zero otherwise. If any edge is crossed an odd number of times, pairing each painting with the painting obtained by flipping just that edge cancels its contribution. If all are even, its product is always one. Hence the average signed round-trip count is exactly the number of round trips that use each edge evenly. Enumerating them at lengths one through twelve gives

\[
0,0,0,0,0,24,0,24,0,480,0,912.
\]

The script checks this independently both by testing edge-use parity on each enumerated word and by averaging the 64 signed counts.

These average counts are **not** power sums of the roots of Q. At length six the count average is 24, but the sixth-power sum of Q's twelve roots is −24. Here is an exact calculation of the latter without approximating roots. Let y range over the four roots of y⁴−6y²+3. Their squared values are 3+√6 and 3−√6, each twice. Thus their second-, fourth- and sixth-power sums are 12, 60 and 324. For a pair F₂(y), repeated use of t²=yt−2 gives a sixth-power sum y⁶−12y⁴+36y²−16. Summing over the four y's gives 324−12·60+36·12−4·16=−28. The four roots at ±1 add 4, giving −24. Averaging a determinant and then extracting root powers does not commute with averaging root powers. The disjoint-edge interpretation belongs to the averaged equation; the even-edge-use interpretation belongs to averaged counts.

## g. Things worth noticing

* **There is a hole at length five.** There are twenty-four returns at lengths three and four, none at five, then ninety-six at six. This follows exactly from the recurrence in c and independently from the word enumeration in d. A picture of returns need not grow at every step.
* **Lengths seven and eight tie.** Each has 168 returns, but their building-block counts are 24 and 18. Length eight contains repeated squares, whereas length seven has no possible shorter nonempty building block dividing its length. Section d proves the distinction.
* **Twelve arrows always land on an integer.** Six rotating complex powers combine with six real powers to give Rₙ. Conjugate pairs cancel their vertical components; the recurrence and the counting proof explain the integer horizontal total. Sections a–c give both explanations.
* **The term 2ⁿ overcounts badly at first.** At length five it is positive while the return count is zero. The proved error bound allows this. “About” here describes an estimate and its eventual relative accuracy, not a replacement for small counts.
* **The two real leftovers have a visible rhythm.** The three 1s and two −1s contribute 5 at even lengths and 1 at odd lengths. The other six small tones rotate on the same circle. Section c separates these contributions exactly.
* **One red edge removes the large unsigned tone.** All eight quadratic-derived tones then lie on the circle, while the four extra ±1 tones remain. Redrawing more edges can give exactly the same answer: there are 48 paintings of this type. Section f classifies them.
* **Averaging equations counts edge pairings.** The coefficients 1, −6, 3 of the averaged corner equation come from choosing zero, one or two edges with no shared corner. The 64 paintings have disappeared into three small integer counts. Section f proves the cancellation edge by edge.
* **The average equation and the average return count can even have opposite signs.** At length six the former's root powers add to −24 and the latter is +24. The final calculation in f prevents a tempting but incorrect interpretation.
* **At length twelve there are 346 loops but only 320 building blocks.** Dividing 3960 returns by twelve would give 330, a third number. Repeated loops have fewer distinct starts than their displayed length. The exact decomposition in d explains all three numbers.

## Scope of the checks

The infinite-length return identity, the corner-to-place identities, the pairing bound, the loop inversion and product, their convergence and error estimates, the comparison tone lists, the sign classification and both averaging identities are proved above. Finite counts in the tables and transcript are also computed by direct enumeration, independent of the formulas: the script generates legal closed words, forgets starts by explicitly rotating words, and tests repetitions by comparing repeated shorter words. It enumerates every painting and every disjoint-edge subset. Exact table calculations use integer or symbolic arithmetic. No floating-point eigenvalues are used by the verifier.

The twelve-corner counterexample is an explicit proved example, not a proved global minimum. Absolute minimality was not established. Apart from that deliberately limited search claim, no requested mathematical assertion is left as an unproved numerical observation. The verifier checks concrete examples of non-diagonalisable and unequal-degree tables; their general treatment is supplied by the proofs, not by a finite test.

## Names for these things

These names are optional labels for objects already constructed above.

* Corners and edges form a **graph**; corners are **vertices**. Having d edges at each corner makes it **d-regular**. The tetrahedron is the **complete graph K₄**; the five-corner example is **K₅**. A split into two groups with every edge crossing between groups is **bipartite**. The six-corner piece used in the counterexample starts as the **complete bipartite graph K₃,₃**.
* The corner table is the **adjacency matrix**. The place table is the **non-backtracking matrix**, also called the **Hashimoto matrix**. Its eigenvalues form its **spectrum**. The diagonal sum is the **trace**. The triangular-table proof includes **algebraic multiplicity**, so it also covers defective matrices. The corner-to-place determinant identity is often called the **Ihara–Bass determinant formula**.
* Building-block loops are **primitive closed non-backtracking cycles**, with orientations kept distinct. The recursive weights w(d) are values of the **Möbius function**; the inverse formula is **Möbius inversion**. The product Z is the **Ihara zeta function**, an **Euler product**. Its logarithmic series, rather than Z itself, directly records the return counts divided by length.
* When the non-forced corner eigenvalues have absolute value at most 2√q, the shape is called **Ramanujan**. The corresponding non-forced place tones lie on radius √q. The formulation using the reciprocal roots of Z's denominator is called a **Riemann-hypothesis analogue** for this finite object. It does not assert anything about the classical Riemann hypothesis.
* Painted edges are a **signing**; corner flips are **switching**. Choosing edges with no shared corner is choosing a **matching**. The averaged corner polynomial is the **matching polynomial**. The argument here proves its particular roots directly, without importing a general theorem about matching roots.
* In physics, closed trips are **periodic orbits**, the tone description is a **spectral description**, and the count-equals-powers identity is a **trace formula**. Calling the tones **resonances** is a useful analogy in this finite setting; the precise objects computed here are matrix eigenvalues. The fluctuations about the leading count are the subleading tones' contributions.

Verification transcript follows. It is the complete standard output of `python3 beds/01-first-plate/analysis/verify.py`, copied after a successful run.

```text
PASS a: 12 places, 2 choices; enumerated round trips 1..12 = [0, 0, 24, 24, 0, 96, 168, 168, 528, 1200, 1848, 3960]; length 0 = 12
PASS a: non-diagonalisable 3 by 3 example agrees through length 12
PASS b: tetrahedron corner and place polynomials; unequal-degree and single-edge identities
PASS c: exact power recurrence, constants 6 and 5, and bounds through length 12
PASS d: enumerated building blocks 1..12 = [0, 0, 8, 6, 0, 12, 24, 18, 56, 120, 168, 320]
PASS d: enumerated all loops 1..12 = [0, 0, 8, 6, 0, 20, 24, 24, 64, 120, 168, 346]; repetition and inversion checks
PASS d: loop product coefficients 0..12 = [1, 0, 0, 8, 6, 0, 48, 72, 39, 272, 600, 624, 1772]; exact denominator; count error bounds
PASS e: cube: corners 8, edges 12, exact corner and place tones; circle test
PASS e: complete five: corners 5, edges 10, exact corner and place tones; circle test
PASS e: Petersen: corners 10, edges 15, exact corner and place tones; circle test
PASS e: 12-corner, 18-edge example: exact 36-tone equation and radicals; a corner tone strictly between -3 and -2 sqrt(2)
PASS f: 64 paintings: 8 corner-flip classes, 3 distinct answers with sizes 8, 48, 8; triangle returns 24, 0, -24
PASS f: all signed round-trip counts 1..12 independently enumerated; all exact signed tone equations verified
PASS f: mixed painting: eight tones on circle, four at +/-1; no painting has all twelve on circle
PASS f: enumerated disjoint-edge choices 1, 6, 3; averaged polynomial and exact circle roots
PASS f: edge-even round trips 1..12 = [0, 0, 0, 0, 0, 24, 0, 24, 0, 480, 0, 912]; average polynomial power sum at 6 = -24, average count = 24
PASS g: no length-5 returns; lengths 7 and 8 tie; length-6 and length-12 decompositions; all reference values match
PASS ALL: every finite assertion succeeded; general statements are proved in derivations.md
```
