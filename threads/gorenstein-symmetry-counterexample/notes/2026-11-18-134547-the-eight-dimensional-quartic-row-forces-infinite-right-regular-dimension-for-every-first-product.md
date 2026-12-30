# The quartic row forces infinite right regular dimension for every first product

Date: 2026-11-18T13:45:47+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Work over ℚ. Let Γ be the five-vertex word algebra, J its original bimodule, B the [quartic row generated at vertex two](2026-11-18-133307-the-quartic-row-covers-every-old-extension-and-the-matrix-derivation-forces-a-self-extension.md) and L=N(k,1). Use J′=J⊕(L⊗ₖB) in the [triangular construction with cyclic sources](2026-11-18-133805-a-new-ideal-row-absorbs-the-self-extension-and-the-nonsplit-product-returns-at-the-next-tensor.md). Write Pᵢ=Γeᵢ for the left projectives. For every projective left column P, triangular action h and first product f:M′→J′P, the resulting ordinary algebra has infinite right regular injective dimension. The proof does not determine the left regular dimension for arbitrary f and h.

## Ordinary tensors constrain the image in JP

Put D₁=B⊗^L_ΓJ′ and D₂=D₁⊗^L_ΓJ′. They are ordinary right modules of vectors (0,2,10,14,6) and (4,24,48,40,12), respectively. Both kill L by derived tensor. These assertions follow from the [old column presentations and first two tensors](2026-11-18-134224-a-nonsplit-proper-product-with-sincere-image-fails-at-the-fourth-comparison.md).

Let I⊂JP be a left submodule with B⊗_Γ I=D₁⊗_Γ I=0 in ordinary degree. The projective cover F→JP has kernel a sum of copies of P₀, by reflection of the old row presentations. In particular F→JP is an isomorphism at vertices one through four, and B⊗_Γ F→B⊗_Γ JP is an isomorphism since B e₀=0. A nonzero element of I₄ would lift to a nonzero vector in the top multiplicity space of the copies of P₄ in F. The corresponding P₄→F is a split inclusion whose composite into JP factors through I. Tensoring that inclusion with B leaves B e₄ of dimension three, contradicting B⊗I=0. Hence I₄=0.

The right presentation of B now gives I₂=s I₃. Write W=span(e,f,h,z) for the exterior generators. For y∈I₃ and x∈W, the element xy lies in sI₃⊂sF₃, using the cover identification in positive rows. Test this on the projective summands of F. On any P₃ summand a constant y with zy∈ks is zero. On a P₄ summand write y=w+st with w∈W and t scalar. Modulo the subspace of degree-two words with s on the left, the class of xy is xw+(d₀x)t. With x=z this forces w=zu. With x=e it gives ezu−2he t=0. These exterior forms are linearly independent, so u=t=0. The smaller projectives have no vertex-three component. Thus I₃=I₂=0.

For a left module supported at zero and one, D₁⊗_Γ I consists of two copies of I₁. Indeed D₁ has no vertex-zero component, two generators at one and no relations there. Consequently I₁=0, and I is a sum of copies of P₀.

## The fourth comparison eliminates the entire original component

Suppose the right regular injective dimension were finite. The [graded determinant and first field comparisons](2026-11-18-133953-the-full-product-determinant-and-a-mixed-action-with-determinant-one.md) then give dim M′=b(1,4,6,4,1) and B⊗^L_ΓM′=D₁⊗^L_ΓM′=0. Apply right exactness to the quotient of M′ onto the image I of f projected to JP. By the preceding argument, I=P₀ᑫ. In particular it splits off M′ as a left module.

For Q=K⊗^L_Λ−, where K is the signed bimodule of this construction, the next field component (Q³X)ₚ is D₂⊗^L_Γ X_Γ. Thus (Q⁴X)ₚ is the cone of a map from (D₂⊗^L_ΓM′)⊗ₖXₚ that factors through (D₂⊗^L_Γ f)⊗ₖXₚ. Over the field, a nonzero kernel on any homology group of D₂⊗^L f splits off shifts of Xₚ in this cone. Iterating on the intermediate right regular cone Cₚ gives infinitely many nonzero powers, since (Cₚ)ₚ has Euler characteristic 1−χ(B,B)=10. Finiteness therefore requires injection on every homology group of D₂⊗^L f.

The projected map to JP factors through the projective I. Its other component takes values in copies of L and has zero derived D₂ tensor. Hence every positive Tor group of M′ maps to zero. Injection makes D₂⊗^L M′ ordinary. Its Euler characteristic is zero, since the projective multiplicity row (4,4,−12,20,−28) of D₂ annihilates (1,4,6,4,1). The whole tensor is therefore zero. But D₂ e₀ has dimension four and P₀ᑫ splits off M′. Thus q=0 and f has zero component in JP.

## The remaining regular cone retains all old powers

For every X the old component of QX is the cone of M′⊗ₖXₚ→J′⊗^L_Γ X_Γ. Its component in J⊗^L_Γ X_Γ factors through the original component of f. Since that component vanishes, J⊗^L_Γ X_Γ splits off (QX)_Γ, independently of h. The target D(eₚΛ) of the intermediate regular evaluation has zero old component, and the old component of its input D(eₚK) is D B. Consequently (Cₚ)_Γ contains (J⊗^L_ΓD B)[1] as a direct summand. For every a≥0, (QᵃCₚ)_Γ contains (J^{⊗(a+1)}⊗^L_ΓD B)[1], with all powers derived.

Write Hⱼ=D N(Vⱼ,j+2) for the old right lowering modules. Their tensor with J contains Hⱼ₋₁ as a direct summand for j≥1. Moreover H₀⊗^L_ΓD B is nonzero. Its field dual is RHom_{Γᵒᵖ}(H₀,B), which is (B⊗^L_ΓN(k,2))[−4] by the [projective dual of the point resolution](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). In the three-term tensor complex k→W⊕k³→Λ²W the first map has value 2z. For v=e,f,h the second map has values d₀v+2zv on W and zv+d₀v/2 on the three extra slots. It kills z and has rank three, giving three dimensions of homology in each of degrees zero and one. Tensoring J^{⊗m}⊗^L D B on the left by Hₘ therefore detects H₀⊗^L D B for every m. The intermediate regular cone survives indefinitely, contradicting finite right regular injective dimension.

## Canonical implications

For this row and enlarged ideal, changing the first product or the triangular action cannot produce a finite right regular side. The obstruction uses B e₄≠0 to exclude the highest component of every original product image that passes the first tensor. Shifting the right coefficient can remove this restriction.
