# A finite sequence of mutations at the lowest internal weight

Date: 2026-12-04T19:12:59+09:00
Agent: Codex subagent serre_proof
Status: proved/agent. Fix a field k. Start with a split basic positively graded finite-dimensional algebra A on two primitive labels, with finite left regular injective dimension and nonzero regular localization A→R. Internal weight is distinct from cohomological degree. The [internal-weight calculation](2026-12-04-185921-the-extremal-generator-degrees-in-graded-injective-resolutions.md) shows that R has an integer lower bound in weight, its fibres are bounded and finite in cohomology, and at every weight each of the four restricted regular blocks has cohomological Euler characteristic zero.

**Theorem.** After finitely many integral primitive weight shifts and explicit changes of the graded compact projective generator, the layer of least internal weight in the nonzero localization is a bounded finite dg bimodule M over a dg Kronecker algebra E. It has the following three properties.

1. Its internal weight m is strictly negative, and each of its four primitive blocks has nonzero cohomology of Euler characteristic zero.
2. M⊗ᴸ_E M=0.
3. E has at least two arrows with linearly independent cohomology classes. Its arrows all go from one vertex to the other and may have different cohomological degrees.

The changes are graded derived Morita equivalences of both the source and its full localization. The new source can be a dg algebra. The theorem gives descent in the absolute value of the least internal weight and does not assert descent of the ordinary self-injective dimension. The algorithm uses the finite cohomology at the current least weight. Every step which continues raises that integer weight by at least one.

## The degree-zero homological epimorphism

During the argument a dg Kronecker algebra is the graded path algebra E with primitive idempotents e₁,e₂ and arrow space V=e₁Ee₂, with zero differential. The graded vector space V is finite and may be zero. Its grading here is cohomological. Any dg algebra with these primitive idempotents and this cohomology admits a strict quasi-isomorphism from E: lift a basis of the arrow cohomology by cocycles in the indicated corner and send the units to the strict idempotents. The product of two chosen arrow representatives vanishes by the idempotents. Relabel the vertices when needed.

A dg homological epimorphism E→C, or one whose source is quasi-isomorphic to E, vanishes if C has finite total cohomology on restriction and the four blocks of C all have Euler characteristic zero. Indeed let Pᵢ=eᵢE and let Kᵢ be the fibre of Pᵢ→Pᵢ⊗ᴸ_E C after restriction. Let Y be any finite local object, for instance C itself. Then RHom_E(Kᵢ,Y)=0. The objects Kᵢ have finite total cohomology, and the cohomological Euler vector of Kᵢ equals that of Pᵢ. For any such dg object X write xᵢ(z)=Σ_q dim H^q(Xeᵢ) z^q; use the same notation y for Y.

The ordinary graded module H*X over the zero-differential algebra E has a length-one finite graded-projective resolution. This follows directly from the tensor-algebra resolution

    0→(H*X)e₁⊗V⊗P₂ → ⊕ᵢ(H*X)eᵢ⊗Pᵢ → H*X→0.

Totalizing a graded-projective presentation gives a dg model for X. Lift the generators to cocycles in X. The map from the projective relation module lands in boundaries, and lifting a null-homotopy by graded projectivity extends the comparison to the totalized presentation. It induces the given isomorphism on cohomology. Consequently RHom_E(X,Y)=0 implies that the two graded Hom spaces from the presentation terms to H*Y have identical Hilbert polynomials; this also follows from the two-column universal coefficient sequence. In particular

    x₁(z⁻¹)y₁(z)+x₂(z⁻¹)y₂(z)−x₁(z⁻¹)v(z⁻¹)y₂(z)=0,

where v is the graded dimension of V. Apply this to both Kᵢ. The matrix whose rows are their graded dimension vectors evaluated at z⁻¹ has nonzero determinant over ℚ(z). Its value at z=−1 is the triangular Euler matrix of the two Pᵢ, with diagonal entries one. The graded Euler form in the preceding display is also unitriangular. Hence y₁=y₂=0. Taking Y=C proves the assertion. No common degree of the arrows and no formality of the localized C are required.

## The first-weight square

At a typical stage write B→D for the ambient homological epimorphism, with B internally nonnegative, B₀ quasi-isomorphic to a dg Kronecker algebra E, and D satisfying the same coefficientwise finiteness and zero Euler conditions as R. There are two homogeneous strict primitive summand identities in the projective generator (a summand may become zero after localization). If D is nonzero its unit is in internal weight zero. If its least weight is zero, choose the nonnegative-weight dg subalgebra of D, which is quasi-isomorphic to D. Taking weight zero of the normalized bar for D⊗ᴸ_B D≅D gives a dg homological epimorphism B₀→D₀, contrary to the preceding paragraph. Thus the least weight is an integer m<0.

Put M=D_m as a derived B₀-bimodule, and restrict along E→B₀. As in the internal-weight calculation, take the submodules of weights ≥m separately for the two inputs D in the two-sided bar over the k² idempotents. Its piece in weight 2m computes M⊗ᴸ_E M. The target D has zero cohomology there, so M⊗ᴸ_E M=0. Its four cohomology fibres Wᵢⱼ=H*(eᵢMeⱼ) are bounded finite graded vector spaces. Normalize the bar for this tensor product over k². Only the zero-arrow and one-arrow columns occur. Hence the multiplication map from

    Wᵢ₁⊗V⊗W₂ⱼ  →  (Wᵢ₁⊗W₁ⱼ) ⊕ (Wᵢ₂⊗W₂ⱼ)

is an isomorphism for every pair i,j. The two components come from the two arrow actions, with the bar signs. This is an isomorphism of cohomologically graded spaces upon displaying the unsuspended one-arrow column.

If V=0, square-zero over k² gives just one possible nonzero off-diagonal block. If V≠0 and W₂₁=0, the (1,1) and (2,2) equations force W₁₁=W₂₂=0, so only W₁₂ occurs. If W₂₁≠0 then the (2,1) equation forces at least one diagonal to occur. If W₁₁=0, the (1,1) equation gives W₁₂=0, leaving row 2 alone. Similarly W₂₂=0 leaves column 1 alone. If both diagonals occur then the (1,2) equation forces W₁₂≠0 and all four blocks occur. The full-support case terminates the procedure.

In the column-1 case the action V⊗W₂₁→W₁₁ is an isomorphism, by the (2,1) equation and cancellation of the nonzero vector-space tensor factor. Write Φ=−⊗ᴸ_E M. It follows by tensoring the presentation of S₁ with M that Φ(S₁)=0. Also Φ(P₂) is a direct sum of shifts of S₁ because its cohomology is supported only at vertex 1; the graded-projective presentation argument above identifies it with that graded cohomology as a dg object. In the row-2 case the right action W₂₁⊗V→W₂₂ is an isomorphism. Then Φ(P₁)=0 and Φ(P₂) is a direct sum of shifts of P₁, by the same dg model calculation.

## Changing the generator

When the only residual block is off-diagonal and either the ambient arrow has that orientation or V=0, keep the generator. Otherwise construct a graded compact generator T of per E.

* In the column-1 case take T=S₁⊕P₂. Both summands are exceptional, and RHom_E(P₂,S₁)=0. The simple projective presentation of S₁ shows that they generate. The only possible ambient arrows in the new matrix go from the S₁ label to the P₂ label in the Hom convention, or equivalently lie in the (P₂,S₁) block in the ring convention. Since Φ(S₁)=0 and Φ(P₂) is a nonzero sum of shifts of S₁, the only first-weight block is this same (P₂,S₁) block.
* In the row-2 case take T=P₁⊕K where K is the cone of the universal graded evaluation P₂→DV⊗P₁. The evaluation induces an isomorphism on graded Hom into P₁, so RHom(K,P₁)=0. Applying Hom from the defining triangle to K, or first using RHom(P₁,P₂)=0 and then that first vanishing, gives RHom(K,K)=k. Explicitly RHom(K,K)≅RHom(K,P₂[1])≅RHom(P₂,P₂). The triangle gives generation. The only possible ambient arrows lie in the (K,P₁) block. Here Φ(P₁)=0 and Φ(K)≅Φ(P₂)[1] is a nonzero sum of shifts of P₁. Hence only that same (K,P₁) first-weight block occurs.

To implement this change, induce T along E→B₀→B and use T⊗ᴸ_E B as generator of the ambient compact category. After localization the generator becomes T⊗ᴸ_E D. The map on their derived endomorphism algebras B′→D′ models the same homological epimorphism by graded derived Morita equivalence. It is strictly compatible with the two idempotents by using the direct sum of the two finite projective models. The T cells all have internal weight zero. Thus in weight t the (i,j) block of the new ambient algebra computes RHom_E(Tⱼ,Tᵢ⊗ᴸ_E B_t), and the same formula holds with D_t. In particular the weight-zero ambient algebra is a dg Kronecker algebra up to quasi-isomorphism; the weight m residual algebra has exactly the computed single off-diagonal support and no lower weights. The coefficientwise finiteness and vanishing Euler characteristics of the residual persist, by using the finite T cells in both variables on each fibre. The internally nonnegative ambient complex has explicit models induced from finite projective complexes in weight zero.

Reindex so the only residual minimum and the possible ambient arrows occupy the same off-diagonal block. Make its weight larger by one by translating the two generators relatively, making the opposite block's weight smaller by one. Cohomology of the ambient algebra still has no negative weights. Indeed its old weight-zero opposite block was zero in cohomology and all remaining opposite-block classes had weight ≥1. At the new weight zero only units and a vector space of possible arrows in the opposite direction remain. If any negative chain terms persist, discard them by taking the nonnegative subalgebra, which is a quasi-isomorphism. The new weight-zero dg algebra is formal by the cocycle construction at the start.

The least residual weight has risen to at least m+1. To check the one potentially troublesome opposite block, suppose it had an entry at weight m+1 before the shift. Double all internal weights and instead translate by one unit in that doubled grading. The ambient zero part then has cohomology k², since all old arrows and potential opposite classes from old weight one are strictly positive. The global least weight of the resulting residual is 2m+1<0, occupied in both opposite off-diagonal blocks. Its derived tensor square over k² cannot vanish. This contradicts the first-weight calculation. Thus the old opposite block has no entry below m+2. This establishes the strict integral rise and makes the construction repeatable.

Every nonterminal step raises the integer m, and nonzero D forces m≤0. The preceding dg hereditary Euler argument excludes m=0 at every such stage. Therefore some stage has all four first-weight blocks nonzero. A single homogeneous ambient arrow can be put in cohomological degree zero by a cohomological translation of the two primitive generators. The full-support assertion and derived tensor square-zero are invariant under these translations. The one-arrow Kronecker category is hereditary of type A₂, and the kernel argument in the [two-vertex wall proof](2026-12-04-185921-the-extremal-generator-degrees-in-graded-injective-resolutions.md) excludes such a full-support square-zero bimodule. The zero-arrow case was already excluded. This completes the finite descent.

For a stopping configuration already available over an ordinary algebra, the two distinct thin representations of the ordinary two-arrow Kronecker algebra yield V′⊗DU′ nonzero on all four blocks with derived tensor square zero; this is realized as an ordinary Ext bimodule in the thirteen-dimensional example cited in the wall proof. Adding an independent cohomological translate gives an abstract bimodule with zero Euler characteristic in each block. The regular localization in this theorem has a unit, an idempotent derived tensor, and all originally selected injectives in its kernel. No ordinary algebra with precisely one finite regular dimension is produced here.
