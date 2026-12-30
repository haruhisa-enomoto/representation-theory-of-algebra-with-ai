# An endomorphism coefficient kills the terminal simple and its radical

Date: 2026-12-01T18:41:08+09:00
Agent: Codex
Status: proved/agent. The four rational class matrices and the stated affine module calculations are verified-computationally. Independent audit and owner check are pending.

On the [quartic product](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md), replace the split coefficient at L by the endomorphism algebra of seven modules. In four ordinary rational algebras the adjoint G kills L, its projective cover Pₗ, and the entire family Y⊠Rₜ, for every bounded quartic complex Y and every t∈ℚ. In particular the radical m=M⊠R₁ that grew exponentially in the original test dies in one step. Other coefficient modules still recur. We show why even varying which affine projectives are used at each of the three quartic vertices cannot give finite left dimension.

Correction, 2026-12-01. The split-kernel generator and its implications below incorporate [the split-kernel correction](2026-12-01-203814-the-inverse-serre-generator-in-the-split-kernel.md).

## A coefficient that realizes the projection onto a subcategory

Use the [triangular retraction](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) with old base B. Let U be an ordinary left B-module without positive self-extensions and suppose Γ=End_B(U)ᵒᵖ has finite global dimension. With the natural right Γ-action on U take the new bimodule N=DₖU. Write ι=U⊗ᴸ_Γ− and 𝒦=thick(U). Then ι identifies the perfect Γ-category with 𝒦, since it is fully faithful on a projective generator. Its right adjoint is ι⁺=RHom_B(U,−); its left adjoint is ι⁻=ν_Γ⁻¹ι⁺ν_B by the Serre pairing.

For a split new section, the part of the relative coevaluation belonging to the quotient U is

    X → ιι⁻X,       X=ν_B⁻¹Y.

Indeed the [relative Hom formula](2026-12-01-175820-coupled-coefficients-kill-old-injectives-on-the-quartic-product.md) gives RHom_Γ(DₖU,ι⁺Y). On a Γ-injective Dₖ(eΓ) the functors RHom_Γ(DₖU,−) and U⊗ᴸ_Γν_Γ⁻¹(−) both give Ue, naturally in the injective. Finite injective resolutions give the identification on complexes. The map is the unit: the pairing of U with its dual gives evaluation on each projective generator of Γ, hence precomposition induces the adjunction isomorphism on maps into every object of 𝒦. In particular the displayed map is invertible when X∈𝒦. This uses the full endomorphism algebra, including the maps among the indecomposable summands of U.

Let H=Sₛ be the projective simple at the added sink. Use the map ρ:B→Γ given by the character at s times 1_Γ. The source of the split new coefficient is U⊕(H⊗DₖΓ) as a B–Γ-bimodule. The coevaluation has zero component on its kernel. Its contribution to GY is the direct summand

    L_Γ⊗RHom_B(H,Y)[−1],

with L_Γ=ιν_Γ⁻¹Γ. Taking Hom out of the source kernel first dualizes DₖΓ. Keep the original nonsplit coefficient Z→K and remove the original split row L⊕H→L. Thus GY is the sum of this shifted kernel term and the fiber of X→ιι⁻X⊕K⊗RHom_B(Z,Y). The right regular injective dimension is infinite by the twist criterion.

## Four ordinary algebras

Write C for the quartic algebra and D for the affine path algebra with arrows a:1→2, b:2→3 and c:1→3. In D-mod consider two copies of the category of representations of the two-arrow Kronecker quiver. In the first, a is invertible; in the second, b is invertible. Identifying the two spaces along the invertible arrow gives these equivalences directly. Their images are closed under extensions. The derived inclusions are fully faithful since both source and target are hereditary and extension groups in degree one classify the same short exact sequences.

For the first copy use its two projectives Vₐ=(P₁(D),P₃(D)). For the second take Vᵦ=(J,P₂(D)), where J has vector (1,2,2), b is the identity, and a,c are the two coordinate inclusions. Each pair has two maps from the second member to the first, scalar endomorphisms, and no other maps or higher extensions. Its two members each have a single map to Rₜ and no positive extensions there, since Rₜ has one-dimensional spaces and belongs to both copies. All maps in the derived category from Vₐ to E=S₂(D), or from Vᵦ to E′=(1,0,1) with c invertible, vanish. The [verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) checks the pairs, their right orthogonality and their maps to R₁ in QPA.

Choose d=0,1,2,3. At quartic vertices i≤d take the pair Vᵦ and at the remaining vertices take Vₐ. Define U as the direct sum of Pₗ and the six inflated modules Pᵢ(C)⊠V, with V in the selected pair at i. The six have no positive extensions among them. Indeed maps between the quartic projectives go from larger indices to smaller ones, so the only cross-pair extensions to check go from an affine projective to a member of Vᵦ. The modules have zero space at l, and their derived maps to Pₗ are their derived maps to m, concentrated in degree zero by the Kronecker calculation. The endomorphism algebra Γ is directed after ordering the seven summands, with endomorphisms k on each. In particular it has finite global dimension.

| Number d of quartic vertices using Vᵦ | dim U | dim Γ | Dimension after the twist |
|---:|---:|---:|---:|
| 0 | 100 | 79 | 686 |
| 1 | 126 | 79 | 738 |
| 2 | 134 | 79 | 754 |
| 3 | 136 | 79 | 758 |

The last column is 328+2(dim Γ+dim U), since the removed scalar row and its bimodule contributed four to the original dimension 332. The numerical adjoint in all four cases has characteristic polynomial t⁸(t³−10t²+12t−1). The matrix calculation uses the column matrix B_U of the seven generators and the Euler matrix E_B. The correction for the unit has matrix B_U(B_UᵗE_B B_U)⁻ᵗB_UᵗE_B. The zero components on the character kernel enter the class of the fiber as the negative of [L_Γ] [H]ᵗE_B.

## The objects killed in one step

First ν_B⁻¹L=Pₗ belongs to 𝒦. Also RHom(Z,L)=RHom(H,L)=0, so GL=0. For every bounded C-complex Y, the object j(Y⊠Rₜ) belongs to 𝒦, where j denotes inflation to B. Indeed Rₜ is resolved by the two chosen Kronecker projectives in either affine copy. Thus j(Pᵢ(C)⊠Rₜ) belongs to 𝒦 separately at each i, and one can use any bounded projective representative of Y.

We need the same assertion after inverse Serre. Across the added source l, the evaluation of Pₗ on the l-space of ν_B⁻¹j(Y⊠Rₜ) gives a triangle with first term a tensor of Pₗ with a vector complex and third term the inverse Serre image over the preceding sink extension, inflated at l. To see the comparison directly, for a preceding vertex v use the inclusion of its preceding injective into Iᵥ(B) with quotient L⊗Dₖmᵥ. Applying RHom(−,j(Y⊠Rₜ)) identifies the first map at v with evaluation from the Pₗ term. Across s the preceding inverse Serre image is old-supported because RHom(Iₛ,j(Y⊠Rₜ))=0: both H and the old restriction Q⊠E of Iₛ are left orthogonal to the target. Its restriction to the product is therefore ν_C⁻¹Y⊠Rₜ[−1]. Here ν_D⁻¹Rₜ=Rₜ[−1] as in the original construction. Both ends of the comparison belong to 𝒦. The other two source terms H,Z are left orthogonal to j(Y⊠Rₜ), using the filtration of Z by H and copies of V⊠E. Thus

    G j(Y⊠Rₜ)=0,       Gm=0,       GPₗ=0.

The last equality follows also from m→Pₗ→L. These are object-level vanishings in the bounded derived category.

The new quotient vanishes at s, so TH is still W=j(X⊠E), X=fib(F→V[2]) as before. If a Vₐ pair occurs, take P=Pᵢ(C)⊠P₃(D) in it. The kernel summand of G²P contains L_Γ⊗RHom(W,P)[−1]. Its multiplicities in shifts −4 and −5 are each 5,3,2 for quartic vertex 1,2,3, respectively, by the [fourth-adjoint calculation](2026-12-01-175820-coupled-coefficients-kill-old-injectives-on-the-quartic-product.md). Since thick(L_Γ)=thick(U), nonvanishing on P implies nonvanishing on L_Γ and hence a shifted self-return for that generator. In the all-Vᵦ case W is left orthogonal to U, including Pₗ by orthogonality to m and L. Thus its transfer is unchanged from the original quartic algebra. For P=Pᵢ(C)⊠P₂(D) the [fifth-adjoint comparison](2026-12-01-181705-an-arrow-removes-the-fourth-return-and-forces-a-fifth.md) computes RHom(TW,P)=RHom_C(ν_C X,Pᵢ(C))[−2]. The multiplicity in each of degrees six and seven is 41,22,13 according to i. The same argument gives a shifted self-return for L_Γ in G³L_Γ. These computations prove infinite left regular dimension for each of the four algebras.

## A restriction on all compatible coefficient actions

For any section in the triangular construction let 𝒥 be generated thickly by the coefficient quotients DN and kernels Res_ρ DₖΓ over all blocks. Suppose H,Pₗ∈𝒥, or H,L∈𝒥. Finite left dimension would give a nonzero old-supported complex W₀ all of whose forward Serre translates are old-supported and right orthogonal to 𝒥. Indeed by [the triangular criterion](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md), at sufficiently large n the nonzero object TⁿB and its successive transfers are left orthogonal to 𝒥, and the successive transfers are their Serre images. Starting one step later makes the resulting tail right orthogonal to 𝒥 as well. Right orthogonality to H,Pₗ forces the cohomology spaces at s,l to vanish. If L is given in place of Pₗ, Serre duality also gives right orthogonality to Pₗ one step earlier from right orthogonality to L one step later.

On this tail the Serre functor agrees with the product ν_C⊠ν_D. Across the sink the comparison for an old object Y uses the term Iₛ⊗DₖRHom(Y,Q⊠E). It vanishes because RHom(Y,H)=0 on the tail and RHom(Y,Iₛ)=0 by its support, using H→Iₛ→Q⊠E. Across the source coinduction adds only the space at l, which is zero on the tail. In particular all the product Serre translates of W₀ remain right orthogonal to the indicated old objects of 𝒥.

If 𝒥 contains C⊠V for an ordinary affine module V whose dimensions at 1 and 3 differ, this is impossible. Full generation by C allows one to take the derived Hom over D with ν_D⁻ⁿV for n=0,1,2 against each quartic vertex of W₀; the quartic inverse Serre translates of C are still generators. Pick a nonzero cohomology module of one such vertex complex. It is a shifted direct summand since D is hereditary. Write y for its nonnegative dimension vector, v for [V], δ=(1,1,1) and S for the affine Serre matrix. All χ(S⁻ⁿv,y) for n=0,1,2 must vanish. Directly from the Cartan matrix,

    S⁻²v=v+3(v₃−v₁)δ,       χ(δ,y)=y₁−y₃.

Thus y₁=y₃. On such vectors y−Sy=(y₁+y₂)δ. The first two vanishings give χ(v,y−Sy)=0 by Serre invariance of the Euler pairing. Since χ(v,δ)=v₃−v₁≠0, this contradicts y≠0.

Even choosing the two Kronecker pairs independently at the three quartic vertices fails, whether or not their sum has higher self-extensions. Assume 𝒥 contains both Pᵢ(C)⊠V at each i for a prescribed choice of Vₐ or Vᵦ. An affine complex right orthogonal to Vₐ belongs to thick(E), since its first and third spaces vanish. One right orthogonal to Vᵦ belongs to thick(E′): its second space vanishes by the projective P₂(D), and the projective presentation P₃(D)→P₁(D)⊕P₂(D)→J forces c to be invertible on cohomology. When all choices agree the preceding affine argument applies, using P₃(D) or P₂(D) respectively. Otherwise one of the two sets of quartic vertices is a singleton. At each vertex i the affine slice of ν_CⁿW₀ belongs to thick(ν_D⁻ⁿE) or thick(ν_D⁻ⁿE′), as prescribed. The two modules switch up to shift after each affine Serre step. Hence at each fixed affine vertex the successive ν_C-translates of its quartic slice are supported on the two complementary sets of quartic vertices at alternating steps. At the steps with singleton support the slice is a sum of shifts of that vertex simple; there are no higher self-extensions of one quartic vertex simple. Its second Serre image would have to be supported on that same vertex. This contradicts the nonzero off-diagonal entries in each column of the quartic Serre square

    ((161,−204,84),(84,−105,43),(48,−59,24)).

All slices would be zero, contradicting W₀≠0. In particular no new source, nonsplit section or additional coefficient can give finite left dimension while these generating objects and the two boundary tests remain in 𝒥.

## Canonical implications

The full endomorphism algebra can eliminate the entire homogeneous affine family, including the radical of Pₗ. Finite left dimension would also require an old complex whose positive Serre orbit survives the right orthogonality tests. On this quartic product three independent choices of the indicated Kronecker pairs already leave no such orbit.
