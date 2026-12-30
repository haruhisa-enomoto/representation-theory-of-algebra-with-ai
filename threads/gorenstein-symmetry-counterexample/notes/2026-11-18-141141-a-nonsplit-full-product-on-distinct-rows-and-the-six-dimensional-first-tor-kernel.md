# A nonsplit full product on distinct rows and the six-dimensional first Tor kernel

Date: 2026-11-18T14:11:41+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Keep the [nonsplit intermediate row C of the 750-dimensional construction](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md), the triangular column P₀, the action onto e₀J⊕B, and the added ideal U⊗ₖB for U=L₀ and B=D M₀. There is a nonsplit first product onto the whole column J e₀⊕U with balanced source vector 5v. It changes the original component of the signed tensor and retains determinant one. The resulting algebra has dimension 878. A first Tor kernel of dimension at least six returns on the field vertex, and a fourth self-extension of the product kernel places that return in the opposite regular resolution. Both regular injective dimensions are infinite.

## A balanced source mapping onto the original column

Write I=J e₀. It has two-dimensional spaces at one and zero, z acts isomorphically, s acts by zero, and the exterior arrows act by the two-by-two matrices Dₓ after identifying the two components by z. These are the reflected [terminal row actions](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md). There is an embedding I→M₀²: at one send the coefficient u to the exterior cubic F(u) and at zero send it to ωu with ω=efhz. The identity xF(u)=ωDₓu gives the exterior actions. The differential on M₀² is d₀ and vanishes on exterior cubics, giving s=0. The z identity proves injectivity at one.

On a four-dimensional trivial sl₂ space take the central action N to consist of two nilpotent Jordan blocks of length two. Let L be its Γ point module, of vector 4v. The coefficient subspace im N=ker N gives M₀² inside L. Use the preceding embedding and put W=L/I. Thus W has vector (2,14,24,16,4).

There are four dimensions of nonsplit extension parameters in Ext¹(I,W). The reflected old presentation gives pd I=1. By [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), Ext¹(I,L) is dual to Ext³(L,I). In the latter cochain the only terms are Hom(k⁴,k²) in degrees three and four, with differential φ↦−φN because s=0 and z is the identity on I. The kernel has dimension four and every element restricts to zero on ker N. By naturality and duality, Ext¹(I,M₀²)→Ext¹(I,L) is zero. The map from Ext¹(I,I) factors through this map. The long exact sequence for I→L→W now gives Ext¹(I,W)≅Ext¹(I,L).

Choose any nonzero class, with middle term E and quotient f_I in

    0 → W → E → I → 0.

Set M=E⊕U and use f=f_I⊕id_U onto J′P₀=I⊕U. This ordinary first product is surjective and nonsplit. Its source vector is 5v. The [source determinant elimination](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md) is unchanged at determinant one since cᵀG⁻¹v=0. The base and four ideal entries total 708 dimensions. The sources and paired arms contribute 6+2(80+2)=170.

## The return in two tensors

C has right projective presentation G₄³→G₀³. Therefore C⊗^L I is ordinary of dimension six, since I₄=0 and I₀=k². The surjection E→I is onto after ordinary tensor with C. On the other hand χ(C⊗^L E)=3(E₀−E₄)=0 since dim E=4v. Thus Tor₁(C,E) has dimension at least six and its map to Tor₁(C,I) is zero. These six dimensions lie in the kernel of the homological comparison C⊗^L f, even though f is onto the whole original column and the added column.

For a left Λ-complex X, the field component of the second signed tensor is the cone of

    (C⊗^L M)⊗ₖXₚ → (C⊗^L J′)⊗^L_Γ X_Γ.

The arrow factors through C⊗^L f followed by the structural action of P₀⊗Xₚ. Field complexes split, so the kernel just found contributes at least six copies of Xₚ shifted by two. On the right, Q′DT=Ind C, and the next tensor is the cone of (C⊗^L M)⊗ₖDT→Ind(C⊗^L J′). The same kernel supplies at least six shifted copies of DT, because DT=eₚΛ is projective and the arrow is determined by its field component.

The forward regular cone at p has field Euler characteristic 1−χ(C,C)=28: its target is T and the source field is C⊗^L DC, of Euler characteristic 3(c₀−c₄)=−27. The two-tensor recurrence keeps that field component nonzero at all even depths, giving infinite ordinary right regular dimension.

## Entry into the opposite regular cone

The fourth self-extension of W is nonzero. The sequence defining W and pd I=1 give Ext⁴(W,W)≅Ext⁴(L,W)=D Hom(W,L). The endomorphism of L induced by N is nonzero and kills the submodule I⊂ker N, so it gives a nonzero map W→L. Applying the sequence defining E also gives Ext⁴(E,W)≅Ext⁴(W,W). In contrast, Ext⁴(U,W)=0. Indeed U is at central character two while L is filtered at zero, and Ext⁴(U,I)=Ext³(U,I)=0 by point duality since D U⊗^L I=H₀⊗^L J e₀=0. The defining sequence of W gives the asserted vanishing.

The signed column K eₚ has homology T³ in degree zero and iW in degree one. Since T has projective dimension one, its degree-two connecting class vanishes, giving K eₚ≅T³⊕iW[1]. In Q′(rD W) the fourth Tor from D W⊗^L E has zero field map through D W⊗^L J′P₀. Both target terms vanish in this degree by pd I=1 and Ext⁴(U,W)=0. Hence at least one copy of DT[5] splits from Q′(rD W). After the shift in D(K eₚ) it maps to zero in the ordinary opposite regular target D(Λeₚ). The opposite regular cone therefore contains a shift of DT. Its two-step recurrence proves infinite ordinary left regular dimension by the [signed criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md).

For any full product f:M→I⊕U with kernel W on this column, finite left regular dimension in the presence of a recurrent DT requires all the connecting maps

    Extʲ(W,W) → Extʲ⁺¹(I⊕U,W),       j≥1,

to be injective. Indeed the kernel of the connecting map is the cokernel of f* on Extʲ(−,W), dual to the kernel of Torⱼ(D W,f). Any nonzero such Tor kernel splits a DT[j+1] from Q′(rD W) by projectivity of DT, and, after the shift in D(K eₚ), maps to zero in the ordinary target. Since pd I=1, the necessary injections land entirely in Extʲ⁺¹(U,W). They are Yoneda products with the component of the first extension over U. In the 878-dimensional algebra that component splits, so it cannot absorb the kernel's self-extensions.

## A further restriction on an intermediate row

More generally allow any old added ideal U⊗ₖB, any intermediate row C, any triangular action and any first product. If B⊗^L L_n=C⊗^L L_n=0 for every sufficiently large raising weight n, the ordinary left regular dimension is infinite. On such inputs Q(iL_n) is exactly iL_{n+1}⊕iL_{n+1}[1]: the first-product term has zero input field, the added ideal term vanishes, and the intermediate field component also vanishes. At any original vertex l test the opposite regular evaluation Q′D(K e_l)→D(Λe_l) on iL_n. Its source contains the shifted field complex (D(J e_l)⊗^L L_{n+1})[1]. Its degree five contains the dual of Ext⁴(L_{n+1},J e_l), which is nonzero since Hom(J e_l,L_{n+1}) is dual to the nonzero ordinary old lowering tensor H_{n+1}⊗_ΓJ e_l. The target D P_l⊗^L L_n has no degree five. Thus each of these tested cones is nonzero at all sufficiently large weights. Starting at one such weight, all subsequent left signed powers contain the higher weights, so all opposite signed powers of the regular cone are nonzero. In particular, when B=D M_t, finite left dimension requires C to meet arbitrarily large raising weights by derived tensor.
