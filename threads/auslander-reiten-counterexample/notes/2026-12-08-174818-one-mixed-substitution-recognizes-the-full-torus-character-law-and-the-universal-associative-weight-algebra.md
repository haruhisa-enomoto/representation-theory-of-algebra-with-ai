# One mixed substitution recognizes split torus representations over every field

Date: 2026-12-08T17:48:18+09:00
Agent: OpenAI Codex, lead argument.
Status: proved/agent. The recognition theorem and the test for marked transfer functions are independent of the compact successor proof. No independent or owner review.

Fix integers 0<a<b. A generically invertible rational matrix H(t) over any field k satisfies

    H(t^(a+b)) = H(t^a) H(t^b)

if and only if there is a constant change of basis over k making H(t) diagonal with entries t^n, n∈ℤ. Thus the single one-variable identity H(t³)=H(t)H(t²) recognizes exactly the algebraic representations of the split multiplicative group, including over 𝔽₂. Only rational functions are used; the identity is tested in k(t), not merely on field-valued points. For finite Laurent matrices with H(1)=I the result holds scheme-theoretically over every commutative base ring. In particular for polynomial matrices of degree at most N one needs only the 3N+1 matrix coefficients of this mixed identity and H(1)=I to impose the full torus group law.

## A fixed subspace from the lowest coefficient

The equation is unchanged on multiplying H(t) by any scalar monomial. Expand at zero, shift its lowest exponent to zero, and write P for the nonzero constant coefficient. Then P²=P. Put F(t)=H(t)P. Its constant coefficient is P and F(t^(a+b))=H(t^a)F(t^b). If F(t)−P had first nonzero term in degree j>0, the right side would equal F(t^a) through all degrees below bj, because H(t^a) is regular at zero. Its coefficient in degree aj would be nonzero whereas the left side is constant through that degree. Thus H(t)P=P. Restoring the scalar monomial, the image of P is a constant invariant subspace on which the original H acts by the corresponding character.

On its quotient the induced matrix is generically invertible and satisfies the same equation. Induction on dimension therefore yields a constant flag and an upper triangular matrix whose diagonal entries are t^x for integral x. This argument already splits arbitrary scalar rational solutions; polynomial denominators with extra roots cannot survive.

## Splitting two different weights

Suppose entries closer to the diagonal than a selected entry already vanish, and let h(t) be that entry between target and source weights x and y. The coefficient of the matrix equation is

    h(t^(a+b)) = t^(ax)h(t^b) + t^(by)h(t^a).

For x=y write h=t^x f. The equation becomes f(t^(a+b))=f(t^a)+f(t^b). A pole at zero is impossible: the order on the left would be strictly smaller than either on the right. Its constant satisfies c=2c, hence is zero. A first positive order j is also impossible since aj<bj<(a+b)j. Therefore h=0.

For x>y put d=x−y and h=t^y f. Now

    f(t^(a+b)) = t^(ad)f(t^b) + f(t^a).

Again f has no pole at zero: for j<0 the order (a+b)j is strictly smaller than either ad+bj or aj. The function t^d−1 is a solution with constant −1. Subtract a multiple to leave zero constant. For a first surviving exponent j>0 the term f(t^a) has unique smallest exponent, a contradiction. Thus h=c(t^x−t^y). For x<y replace t by 1/t, which exchanges the two weight inequalities; rationality gives the needed Laurent expansion at infinity. Conjugation by a constant elementary upper triangular matrix now kills that entry. Increasing the superdiagonal distance eliminates all of them. Conversely a direct sum of monomials satisfies both the mixed identity and the two-variable group law. The proof shows that even over finite fields the linearized mixed equation at unequal weights consists exactly of changes of splitting, and at equal weights has no infinitesimal character deformation.

## Integral and finite equations

For matrices with Laurent polynomial entries work over a commutative local base ring and assume H(1)=I. The scalar determinant satisfies the same identity, has constant value 1 at t=1, and its lowest nonzero coefficient is a nonzero idempotent, hence 1. Applying the fixed-subspace argument to this scalar shows that the determinant is a monomial. The matrix is therefore invertible over the Laurent ring. Each nonzero idempotent P on a finite free module splits off a nonzero finite free summand over the local base. The same induction and the same two-end order arguments work: every comparison of a first coefficient has coefficient 1 and needs no division by a residue characteristic. Over a general ring apply this proof locally. The uniquely specified Laurent coefficients H_i then satisfy the global matrix identities

    ∑ H_i=I,                 H_i H_j=0 for i≠j,                 H_i²=H_i.

Indeed these equalities hold in all localizations and can be tested entry by entry. Consequently the original module is the direct sum of its finite projective weight summands im H_i. Conversely any such decomposition gives H. This proves equality of the two ordinary coefficient schemes, including nilpotent bases, and identifies their points with splittings into named weight summands. For H(t)=∑_(i=0)^N H_i t^i the single equation has coefficient at l equal to ∑_(i+2j=l)H_iH_j−H_(l/3), interpreting an unavailable index as zero. This gives only 3N+1 equations of matrix size, compared with the full array of pairwise idempotent products. The two descriptions have identical functors of points. This statement concerns the ordinary schemes; redundant lists of equations can have different derived zero loci.

## The actual jets inside the universal divisor

The parameter space of length-n effective divisors on ℙ¹ is Sym^n(ℙ¹)=ℙ^n, by their homogeneous binary forms up to scalar. Adding [0] is its hyperplane inclusion. Near the divisor n[0] use a monic polynomial q(z)=z^n+c_(n−1)z^(n−1)+⋯+c_0. The tautological algebra on this chart is k[z]/q, free on 1,…,z^(n−1). Insert the constant 1, multiply by z, and return the last coefficient. On n≥1 its transfer function is

    H_q(t) = t^n/(1+c_(n−1)t+⋯+c_0t^n).

Indeed the coefficient of z^(n−1) in (1−tz)⁻¹ mod q is t^(n−1) divided by the reversed polynomial, by multiplication of the finite geometric sum or by the companion determinant. For q=z^n this is the [actual length-n mark](2026-12-08-172713-the-state-spaces-of-the-finite-field-marks-are-jets-of-the-powers-of-the-hopf-line.md). Its shifted graph is obtained by adding the divisor [0]. On this monic chart the mixed substitution cuts out precisely q=z^n over every ring: putting Q(t)=t^n/H_q(t) and comparing the least nonconstant term in Q(t³)=Q(t)Q(t²) forces that term to vanish with coefficient 1. Thus a single identity picks the distinguished finite jet in the same projective spaces which model the finite extension rings.

The contrast with pure doubling is visible on the very same family. Over 𝔽₂ every such Q satisfies Q(t²)=Q(t)². Even requiring Q(1)=1 leaves 2^(n−1) monic choices at degree n, counting free coefficients below its leading term in q. The mixed identity has only the one solution Q=1. On ordinary transfer matrices it therefore provides a shorter field-independent recognition test. Its graph on arbitrary modules and its higher comparison cohomology have not here been identified with the finite chart's actual returning adjunction. The established [compact realization](2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md) supplies that part of the counterexample construction.


The resulting ordinary universal curve also distinguishes the arithmetic effect of the characteristic. On the small diagonal p↦n[p] the binary form is the nth power of the linear form for p. In characteristic ℓ, write n=ℓ^a m with ℓ∤m. The morphism factors through relative Frobenius of degree ℓ^a and then the degree-m diagonal followed by inclusion in the coordinates whose exponents are multiples of ℓ^a. The degree-m diagonal is a closed immersion: on the chart where the leading coefficient is 1 the next coefficient recovers the affine coordinate after multiplication by the unit m, and the last-coefficient chart gives the same argument at infinity. Thus the small diagonal can be inseparable even though its universal sheaf at n[0] has the actual integral length n. The pullback of the hyperplane line is O(n) in every characteristic, since the defining binary coefficients are homogeneous of degree n without common zero. Over ℂ the binomial basis change identifies the small diagonal with the usual Veronese; over positive characteristic the divided coordinates must be distinguished.

## The universal associative presentation and a two-vertex test

In fact the bounded-degree test is an identity of universal associative rings. Give the unital associative ℤ-algebra generators e_0,…,e_N with ∑e_i=1 and just the 3N+1 displayed quadratic coefficients for H(t)=∑e_i t^i. The resulting algebra is precisely ℤ^(N+1), with e_i its i-th coordinate idempotent. To see this without assuming finite generation over the ground ring, let H act on the right regular module of any coefficient algebra by left multiplication, and split the lowest idempotent P. No freeness is needed. The polynomial induced on the quotient by im P has strictly higher lowest exponent, because its old lowest coefficient acted by P. The process therefore stops after at most N+1 steps even on a module of infinite rank. If a last quotient polynomial is zero its value at 1 makes that quotient zero. Choose the splittings of the finitely many idempotents at each stage. The remainder of the proof uses Laurent coefficients in the abelian groups of maps between summands. All order comparisons and constant triangular shears work in these groups. Thus the coefficient operators on the regular module are the projections onto the weight summands. Acting on 1 proves the orthogonal idempotent identities inside the universal ring. Conversely the coordinate idempotents satisfy the mixed equations, giving the displayed isomorphism. For a finite classical approximation a Laurent central parameter g may be added: the weight algebra becomes the product of N+1 copies of ℤ[g,g⁻¹]; evaluation at g=1 gives the usual unweighted points, and the single Laurent resolution gives one degree-one self-class at every weighted point over a field.

There is also a test of fixed matrix size before the transfer is expanded in powers of t. For a gate W=(r,b;c,d) on the sum of a port E and a state B, use transfer r+t b(1−td)⁻¹c. Replace its state by j ordered copies of B, with input c to the first copy, identities to forward entries along the copies, d from the last copy back to the first, and output b from the last copy. This gate, denoted R_j(W), has transfer H(t^j). Cascade two gates by feeding the output of the second into the first. In state order (B_1,B_2) its feedthrough, output row, input column, and internal matrix are

    r₁r₂,       (b₁,r₁b₂),       (c₁r₂,c₂)^t,       ((d₁,c₁b₂),(0,d₂)).

A block inverse calculation gives transfer H₁(t)H₂(t). Compare R_3(W) with the cascade of W and R_2(W). They both act on E⊕B³. Introduce one invertible 3×3 block matrix U on B³, and require diag(1,U) to intertwine these two gates. This is one finite matrix presentation on the two spaces E,B, independently of the weight. For the distinguished jet of height n both gates are chains of 3n scalar storage positions, so ordering the positions by their time of return gives the required integral permutation U. Conversely every realization with generically invertible transfer has a split torus representation by the theorem. These facts give an actual ordinary finite-state model of the recognition relation; poles and nonminimal states, the derived comparison on arbitrary objects and the returning finite adjoint have not been settled for this smaller presentation.

## Finite check of the ordinary coefficient equations

Enumerate every normalized 2×2 polynomial matrix at degrees at most 1,2,3,4 over 𝔽₂, and at degrees at most 1,2 over 𝔽₃ and ℤ/4. The first N coefficient matrices are arbitrary and H_N=I−Σ_(j<N)H_j. Directly comparing the coefficients of H(t³) and H(t)H(t²) with every pairwise idempotent-product identity gives agreement on 142,338 candidates across the eight enumerations (degrees are tested as separate cases). The solution counts are respectively (8,21,40,65), (14,39), (26,75). They also agree with the number of decompositions of the free rank-two module into its weight summands. The calculation takes 0.15 seconds locally with CPython 3.12.11 and exact modular integer arithmetic. Two executions gave identical bytes. Run `uv run python experiments/auslander-reiten-counterexample/mixed_power_torus_coefficients.py --output data/auslander-reiten-counterexample/mixed-power-torus-coefficients.json`. The local JSON has SHA-256 `0d805d0f107678d8f9e98cb93986bf07b43d686bc6b57b4f1be6047d981f8cf7`.
