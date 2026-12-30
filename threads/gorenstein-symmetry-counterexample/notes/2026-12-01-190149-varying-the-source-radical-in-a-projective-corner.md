# Varying the source radical in a projective corner

Date: 2026-12-01T19:01:49+09:00
Agent: Codex
Status: proved/agent, with the finite polynomial identities in the linked verifier checked computationally. Independent audit and owner check are pending.

The endomorphism coefficient can be made smaller by retaining only selected projectives of the old base. We also vary the module attached at the source l. This gives no finite left regular dimension whenever the dimensions of that module agree at all three affine vertices separately for each quartic vertex. All module structures of all these dimension vectors are covered. The argument uses a restriction on the Serre orbit at just one quartic vertex.

## One missing quartic vertex on alternating Serre steps

Let C be the [quartic algebra](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md) and write S for its Serre matrix. For each i the three rows eᵢᵗ,eᵢᵗS²,eᵢᵗS⁴ are independent. Their determinants in vertex order are −4752, −9108 and −9108. If a bounded C-complex Y has zero cohomology at vertex i after each of the Serre powers 0,2,4, then Y=0.

Indeed the full subcategory with cohomology zero at i is generated thickly by the two other simples, by truncation and composition series. For i=1 or 3 this is the hereditary category on the adjacent pair of vertices: their only maps between distinct simples are first extensions in the forward direction; equivalently use the fully faithful inflation from the convex subquiver. For i=2 the only maps between distinct remaining simples are four maps S₁→S₃[2], from the quadratic relations. The pair S₁,S₃[2] is a tilting generator of this subcategory, with hereditary four-arrow endomorphism algebra. The full faithfulness follows on the two generators, then on their thick closure. In all three cases every nonzero indecomposable in the subcategory has nonzero class in K₀(C): it corresponds to a shift of an ordinary hereditary module, and the two basis classes remain independent in K₀(C). For each indecomposable summand of Y, the three support conditions force its class to pair to zero with the three independent rows. This rules out every summand. The same statement holds starting at any fixed Serre translate.

Retain the notation E=S₂(D), E′=(1,0,1), Vₐ=(P₁(D),P₃(D)) and Vᵦ=(J,P₂(D)) from [the endomorphism-coefficient construction](2026-12-01-184108-an-endomorphism-coefficient-kills-the-terminal-simple-and-its-radical.md). In the presence of H and Pₗ in the thick subcategory of coefficient kernels and quotients, finite left dimension would give a nonzero old product complex W whose forward product Serre translates are all right orthogonal to the coefficients. The proof there applies to every old-supported source radical, since it uses only the two boundary vertices and the old sink attachment.

It already suffices to have **one** i with both old Pᵢ(C)⊠V for V in a single pair Vₐ or Vᵦ in the tested subcategory. At vertex i, the affine slice of (ν_Cⁿ⊠1)W would then belong to thick(ν_D⁻ⁿE) or thick(ν_D⁻ⁿE′), respectively. The two affine modules interchange up to shift at every step. At any affine vertex j, the quartic slice of W must consequently have zero space at i in one parity of its successive C-Serre images. Applying the three-step result to that parity gives zero. This holds at every j, contradicting W≠0. This argument permits arbitrary other coefficient blocks and sections.

## Replacing the source radical

Start with the ten-vertex old algebra consisting of C⊗D and the sink s attached by Q⊠E. Add l with projective radical m, any ordinary module on the nine old product vertices inflated by zero at s. Keep the original nonsplit row Z→K. Its kernel is V⊠E, where V is the original quartic point. The module K is an extension of V⊠E by H=Sₛ. Thus H belongs to the thick subcategory tested by the regular criterion, irrespective of m. This row and its exact sequences inflate from the preceding algebra. For every corner used below the endomorphism defining the dual twist is noninvertible, so the right regular injective dimension is infinite by [the twist criterion](../CLAIMS.md#25-a-noninvertible-twist-of-the-dual-forces-an-infinite-right-regular-dimension).

Choose any subset I of the ten preceding vertices and let e consist of I together with l. Replace the original scalar row at L by the coefficient U=Be, Γ=eBe, N=DₖU. Here B denotes the algebra after adjoining l. The finite-global-dimension algebra Γ is directed. Allow any ρ:B→Γ for which the new coefficient sequence splits as a B–Γ-bimodule sequence, including every diagonal section. In the adjoint, projection from the split source onto U has zero component on its kernel. Hence the functor

    Y ↦ fib(ν_B⁻¹Y → ιι⁻ν_B⁻¹Y ⊕ K⊗RHom_B(Z,Y)),       ι=Be⊗ᴸ_Γ−,

is a direct summand of G, independent of that kernel. Call it G₁. This is the [projection formula](2026-12-01-184108-an-endomorphism-coefficient-kills-the-terminal-simple-and-its-radical.md) for the ordinary projective generator of the corner. If the left regular dimension is finite, a common power of G₁ must kill K,H and every selected projective, including Pₗ. Also G₁L=0 since ν_B⁻¹L=Pₗ and RHom(Z,L)=0. Therefore a power of G₁ kills m by m→Pₗ→L.

## The ten-dimensional calculation

Write D₀ for the ten-vertex Cartan matrix with projectives in columns, E₀=D₀⁻ᵗ, k=[K], z=[Z] and h=[H] in those coordinates. Treat m also as a ten-dimensional column with last coordinate zero. For the restriction matrix π onto I set

    F(I)=E₀−πᵗ(πD₀πᵗ)⁻ᵗπ,      B(I)=D₀F(I)−k zᵗE₀,      A(I)=B(I)−m mᵗF(I).

When I is empty the subtracted term defining F(I) is zero. The last column of (G₁)₍*₎ is zero, and its upper left block is A(I). Indeed the Cartan matrix after adjoining l is ((D₀,m),(0,1)) in block form. Subtract from its inverse Serre matrix the corner correction in the projection formula and the original row correction. The upper block is exactly (D₀−mmᵗ)F(I)−kzᵗE₀. Finite left dimension thus requires eventual vanishing under A(I) of h,k,m and all columns (D₀)ᵥ for v∈I.

Let W be the B(I)-invariant rational span generated by these columns. It is also their A(I)-invariant span since the two operators differ by a map into ℚm. Under the necessary vanishing A(I) is nilpotent on W and induces B(I) on the quotient. For an upper bound on the quotient omit m from the generators and write W₀ for the resulting B(I)-invariant span. Subtracting the corner term from B(∅) does not affect this span or the quotient action: its image is in the span of the chosen projective columns. With h and k alone the B(∅)-orbit has rank seven and quotient characteristic polynomial (t+1)(t²+9t+1). Adjoining any one of the nine old product projectives raises the rank to ten. Adjoining only the sink projective adds h again. The verifier checks these ten small ranks. A necessary characteristic polynomial of A(I) is therefore t¹⁰ when I contains an old product vertex. For I empty or I={s}, the possibilities are t¹⁰⁻ᵈq(t) for the four monic divisors q of the displayed cubic and d=deg q.

Now suppose that m has constant dimensions across D at each C-vertex. Thus m=J₀y for the 10×3 matrix which repeats each entry of y three times and appends zero. This is a dimension-vector hypothesis only. If I contains the first and third affine vertices over one quartic vertex the one-pair obstruction applies. If it contains a complete affine slice, the unequal-endpoint obstruction of the preceding note applies to C⊠Pⱼ(D). For j=2 use the short exact sequence from the full vertex projective to its old restriction, whose kernel is supported at s and so belongs to thick(H). These two exclusions cover 674 of the 1,024 possible I.

For each of the remaining 350 sets and each allowed target polynomial, the rank-one determinant identity reads

    det(t−A(I))−det(t−B(I)) = yᵗJ₀ᵗF(I) adj(t−B(I)) J₀y.

Its coefficients are linear equations in the six entries of the symmetric matrix yyᵗ. Of the 356 systems, 260 are inconsistent. In 78 cases there is a unique matrix and some two-by-two minor is nonzero. The other 18 solution sets are lines; the six distinct two-by-two minors have greatest common divisor one on each line. Thus none of the systems admits even a rank-at-most-one solution over an algebraic closure. The [exact verifier and calculation record](../../../results/gorenstein-symmetry-counterexample/quartic-projective-corners.md) give all the input matrices, the rank tests and the per-system results. This proves two infinite dimensions throughout this family of rational algebras, with no bound on y.

## A source injective supported at unequal affine dimensions

One can instead take for m the old injective at v=(i,j), j=1 or 3, and include v in I. The primitive modules Pᵥ and Pₗ alone suffice to put L,m and Pₗ in the kernel of the adjoint with the scalar-at-s section. Indeed Iᵥ(B) fits into m→Iᵥ(B)→L since mᵥ=k. The source row Z and H are left orthogonal to Iᵥ(B) and L by support. The inverse Serre images of these two injectives are the selected projectives, so both injectives and hence m and Pₗ are killed. For I={v} the new diagonal is the ordinary one-arrow algebra. For v=(1,3) the resulting dimension is 360; the radical has dimension four, the projective Pᵥ has dimension thirteen and Pₗ has dimension five.

Here every possible source sequence for the one-arrow coefficient with these two projective endpoints splits as a bimodule diagram. Its right arrow is Pᵥ→Pₗ. The right arrow of the kernel is surjective, as for the injective right module DₖΓ. Choose B-linear splittings of both endpoint epimorphisms. The difference between their lifts of the quotient arrow is a map from Pᵥ to the first kernel. Projectivity lifts this difference through the surjective kernel arrow, giving compatible splittings. This argument also works for matrix amplifications at the endpoints.

For all six choices of v and all 512 subsets I containing v, the verifier checks A(I)¹⁰k≠0 with exact integers. A vector killed by a power of a ten-dimensional operator is killed by its tenth power. Thus K obstructs every one of these split corner coefficients. For the six single-arrow corners the splitting argument covers every section. The case m of constant affine dimensions above requires the rank-one calculation, since in that case the entries of m are unbounded.

## Canonical implications

The middle-vertex Ext² between the remaining simples still permits a hereditary description after a shift. This prevents a missing quartic vertex on one entire parity of a late Serre orbit. For a corner with a split source sequence, changing the source radical acts on the old lattice by a rank-one matrix with linked row and column. On the quartic product these restrictions exhaust all projective corners for radicals of constant affine dimensions.
