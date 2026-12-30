# Two direct-sum decompositions of sizes two and three test full Asai

Date: 2026-11-18T14:08:42+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Fix a finite-dimensional coefficient space with two direct-sum decompositions. In any tensor product of this space with a multiplicity space V, require a subspace K to split along each decomposition. Equivalently it must be preserved by the fixed projections onto the summands. Maps of such configurations act only on V. Take two finite configurations X and Y with zero map space from X to Y. The finite-detection assertion asks whether a nonzero common Hom-orthogonal of arbitrary multiplicity implies one of finite multiplicity.

**Theorem.** The full every-field Asai conjecture is equivalent to finite detection for two decompositions with two and three summands, respectively. For a fixed original field k use these tests over its finite extensions as in the general scalar formulation. In the three-summand decomposition the summands can be three copies of a space D. The two summands of the other decomposition can be the diagonal and the kernel of a row of three invertible maps D→D summing to the identity. The reduction preserves the multiplicity, the scalar map spaces and the two tests. With two summands in each decomposition, finite detection holds for every pair in every field.

This exhibits a fixed five-vertex hereditary quiver for an equivalent restricted test. Its two incoming summands and three outgoing summands are joined by all six arrows, recording the blocks of the isomorphism between the two direct sums. Require the assembled map on the chosen subspaces to be an isomorphism also. In finite multiplicity this is just equality of their two total subdimensions, since the assembled ambient map is an isomorphism. In infinite multiplicity the actual isomorphism requirement is essential. The theorem retains that requirement on this fixed hereditary quiver.

## Encoding the action algebra with two nilpotent matrices

Begin with any finite action algebra R⊂End(L) in the [equivalent scalar test](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md). Choose generators r₂,…,r_{t−1}, padding with zeros so that t≥dim L and t≥3. On D=Lᵗ let X₀ be the upper shift with identity blocks and let Y₀ have only its last row nonzero, equal to (1,r₂,…,r_{t−1},0). They satisfy X₀ᵗ=0 and Y₀²=0 and generate the full matrix algebra Matₜ(R) in its given action.

Indeed Y₀X₀^{t−1}=eₜₜ. Left multiplication by powers of X₀ supplies the matrix units eⱼₜ. In the corner t,t the products Y₀eⱼₜ supply all rⱼ. Descend in i from t to 1. The row Y₀X₀^{i−1} has its leading identity in column i and later entries among the known corner generators. Subtract their products with the already recovered units eₜⱼ for j>i. This gives eₜᵢ and hence all matrix units. Taking products with the corner recovers exactly Matₜ(R).

The invariant subspaces of D⊗V are now precisely L-subspace configurations repeated in all t slots: the matrix units split the slots and identify their subspaces, and the corner action requires their common subspace K₀⊆L⊗V to be R-invariant. Scalar maps preserve the new subspaces precisely when they preserve the old ones. This works for infinite V as well.

## Encoding the two generators by two decompositions

Over an infinite field choose λ≠0 such that C=−1−X₀−λY₀ is invertible on D. Its determinant is a polynomial nonzero at zero. Over a finite field one can make this choice after a finite extension. Put A=1+X₀ and B=1+λY₀. All three are invertible and A+B+C=1. On D³ use its coordinate decomposition and the two summands

    {(d,d,d) | d∈D},           ker([A B C]:D³→D).

Their directness and completeness follow because the row is the identity on the diagonal. The projection onto the diagonal sends (x,y,z) to three copies of Ax+By+Cz. A subspace in D³⊗V preserved by the coordinate projections has the form U₁⊕U₂⊕U₃. To be preserved by the diagonal projection it must satisfy

    AU₁ ⊆ U₁∩U₂∩U₃,       BU₂ ⊆ U₁∩U₂∩U₃,       CU₃ ⊆ U₁∩U₂∩U₃.

Each of A,B,C has a polynomial inverse in that same operator, by its minimal polynomial on the finite space D. This remains true after tensoring with any V. Since AU₁⊆U₁ we get AU₁=U₁, and likewise for the other two. Thus the three spaces coincide and their common value is invariant under X₀,Y₀. The converse follows directly. The same calculation applies to the fixed input and output tests, with precisely the same linear maps on multiplicities as before.

The projections generate Mat₃(Matₜ(R)). In fact the three diagonal corners of the diagonal projection yield A,B,C at the respective slots and the off-diagonal blocks give those same invertible operators from one slot to the others. Multiplying by the corner inverses gives all connecting matrix units, then the full claimed algebra by the two-generator calculation. Its coefficient L³ᵗ is cyclic. A column of the t copies containing a vector-space basis of L generates Lᵗ over Matₜ(R); the additional three slots can be reached by matrix units.

These identifications give the equivalence over every field. In the fixed-field formulation any extra finite extension for λ is permitted. A finite witness after that extension for the old tests descends by restricting scalars, while an arbitrary-dimensional witness persists on scalar extension, using the injectivity and surjectivity forms of its two Hom tests. Conversely every two-decomposition test is itself an ordinary scalar test. Applying the usual one-point construction, the coefficient can thus be taken cyclic over a finite-dimensional quotient of the free product of the split algebras k² and k³ (opposite action for right modules). [Finite scalar descent and the ordinary source-generated realization](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests)

For the hereditary description use the two summands on one side and the three on the other. The six quiver arrows are the inclusions into the whole coefficient followed by the respective projections. Requiring the sums of the chosen subspaces to correspond under the assembled isomorphism recovers exactly a subspace split along both decompositions. Without this requirement one obtains a different submodule test.

## Two summands on both sides

Write p,q for the two projections onto the respective first summands and z=(p−q)²=p+q−pq−qp. Direct multiplication shows z central in the generated action. Over the algebraic closure split the fixed space into the generalized eigenspaces of z. The central spectral idempotents are polynomials in z, so invariant subspaces in every power split by these same blocks.

Within one block split by p and write q in blocks a,b,c,d. Its diagonal corners are a=1−z on p and d=z on 1−p. Its off-diagonal corners satisfy bc=z(1−z) on p and cb=z(1−z) on 1−p, by q²=q. When the eigenvalue of z is different from 0 and 1, the two arrows b,c are isomorphisms between the corners. Their inverses are obtained using the polynomial inverse of z(1−z). After identifying the corners this action algebra is a two-by-two matrix algebra over the finite truncated polynomial algebra generated by z. Its module category has finite representation type.

For eigenvalue 0 or 1, z is a polynomial in z(1−z) on this generalized eigenspace. In the truncated local polynomial ring at that eigenvalue the linear coefficient of the map z↦z(1−z) is 1 or −1, respectively, so substitution has a polynomial inverse modulo the fixed nilpotence degree. This includes characteristic two. The action is consequently generated by the two vertex projections and the arrows b,c. All sufficiently long alternating paths act by zero since bc and cb are nilpotent. The action algebra is a quotient of a truncated path algebra of the oriented two-cycle, which has finite representation type: its indecomposables are the uniserial paths starting at either vertex with length bounded by the truncation. Equivalently take homogeneous Jordan chains for the nilpotent operator switching the two graded pieces. These descriptions give finite lists over all geometric fields.

Spread the fixed spectral decompositions, eigenvalues, nonzero differences and nilpotence bounds over a single arithmetic base. On the finitely many blocks choose the indicated lists for the ambient truncated algebras, using Morita equivalence for a matrix block. Each submodule of a power is the image of an injection from a sum of these fixed types. The Hom spaces from each type to the coefficient are bounded kernels of fixed matrices and form bundles after one localization. The vertexwise injective locus for their sums is open in the resulting Hom bundles and taking its image gives a family through every submodule, in every multiplicity on this same base. Thus all the submodule varieties for these two decompositions are universally open, and the finite closed-fibre Hom test proves finite detection over the original field. [Arithmetic openness and detection on the scalar tests](2026-11-18-130703-one-sided-polynomial-identities-give-finite-common-orthogonals.md#a-presentation-for-the-two-splittings)

For three summands on one side the image algebra may instead be a matrix algebra over any given finite action algebra. The equivalent test on the six arrows therefore still allows arbitrary coefficient actions and keeps the isomorphism condition on their two total spaces.
