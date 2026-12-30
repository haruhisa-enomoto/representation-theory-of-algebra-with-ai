# Positive Tor survives all products through two maps of rank-one bimodules

Date: 2026-11-18T14:06:14+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

For the triangular action (g,α⊗id) on J′=J⊕(U⊗ₖC), positive Tor between C and U survives arbitrarily many derived tensors for every first product and every g. This holds even when the original first product is injective on the classes it transmits to J. If U has a self-extension in degree at least two, the ordinary left regular injective dimension is infinite. In particular the [1885721-dimensional construction](2026-11-18-140203-an-ordinary-third-tensor-vanishes-while-the-right-regular-dimension-is-infinite.md) has both regular dimensions infinite.

## Maps through the signed coefficient

Keep Λ, H, K and T from the [construction](2026-11-18-140203-an-ordinary-third-tensor-vanishes-while-the-right-regular-dimension-is-infinite.md). Write iU for the old left inflation, Ind C for right induction, rC for the right inflation with zero field component, and V=(U,k,α) for the left triangular module. There are maps of derived Λ-bimodules

    iU ⊗ₖ Ind C  →  K  →  V ⊗ₖ rC.

The first includes the old added component in H and uses H→K. For the second, project the old ideal onto U⊗C, project its induced right rows to their old inflations, and send the intermediate row C identically to the field row of V⊗rC. These projections take the left structural map (g,α⊗id) to α⊗id. Every first product lands in the discarded right field column, so this map extends to the cone K, with zero map on its shifted source. The composite is precisely the inclusion iU→V tensored over k with the quotient Ind C→rC.

The field map between two consecutive copies of this composite is

    C⊗^L_Γ U  →  rC⊗^L_Λ V  ≅  cone(CP → C⊗^L_Γ U).

Here CP=C⊗_ΓP is ordinary and the arrow defining the cone is C⊗α. Indeed the triangular presentation is iP→iU⊕Λeₚ→V, with components α and the old inclusion into Λeₚ up to sign. The quotient Ind C→rC acts identically on tensoring with iU. The map in the display is therefore inclusion into that cone, and is injective on homology in every positive degree. It also retains the cokernel of C⊗α on ordinary tensors.

For an ordinary right Λ-module X the first field map has domain X_Γ⊗^L U and target X⊗^L_ΛV. It likewise induces injections on positive Tor, since the triangular presentation starts with X_Γ⊗P in degree zero. At the final right end Ind C→rC is the identity on the old component. Tensor the two bimodule maps n times and restrict the output to the old vertices. Their composite factors over the field into the first map, n−1 copies of the consecutive map, and the identity on C. The Künneth formula shows that for any i,j≥1 and n≥1,

    dim H_{i+(n−1)j}((X⊗^L_ΛK^{⊗n})_Γ)
        ≥ dim Torᵢ(X_Γ,U) · (dim Torⱼ(C,U))^{n−1} · dim C.

The factorization is through the actual signed tensor power. No splitting of a comparison into J is required. When X=Ind C in the 1885721-dimensional algebra, the bound in degree n is 150·82ⁿ. Thus positive homology persists even though the third and every later ordinary tensor are zero.

## Entry into a regular resolution

Suppose Torⱼ(C,U)≠0 for some j≥1 and Extⁱ_Γ(U,U)≠0 for i≥2. Choose an original vertex l with C e_l≠0. The old component of D(K e_l) contains copies of D U and the left projective dimensions of the original columns J e_a are at most one. The [degree-i calculation for one tensor](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md) therefore splits an ordinary module, in shift i, from Q′D(K e_l), with old restriction Cᵈ for some d>0. Its map to the ordinary target D(Λe_l) is zero. The opposite regular cone contains its shift. On this ordinary module the first field map above retains d copies of Torⱼ(C,U) in degree j, so every subsequent power is nonzero. This proves infinite left regular injective dimension.

In the explicit construction U contains S₄ and S₂. There are fifteen independent minimal quadratic relations from four to two in Γ: the twenty-five arrow products span a ten-dimensional corner. Consequently Ext²_Γ(S₄,S₂) has dimension fifteen, supplying the required entry. The [reflected lowering calculation](2026-11-18-140203-an-ordinary-third-tensor-vanishes-while-the-right-regular-dimension-is-infinite.md) already forces the right side to be infinite.

## Testing separated powers

The same two maps allow intermediate signed tensors. For m≥0 define a map of field complexes

    Ind C ⊗^L_Λ K^{⊗m} ⊗^L_Λ iU  →  rC ⊗^L_Λ K^{⊗m} ⊗^L_Λ V

by the right quotient and left inclusion. If this map has positive rank on homology in any degree, its arbitrary tensor powers over k have positive rank. Indeed put the two rank-one bimodule maps at positions 1, m+2, 2m+3 and so on, and the identity of K at the m positions between consecutive maps. The intermediate field factors of the composite are exactly the displayed map. Thus any regular input for which the first end factor has nonzero map on homology survives all these powers. For m=0, injectivity on positive Tor gives the quantitative bound above. If C⊗^L U and J⊗^L U both vanish, then K⊗^L iU=0, so the displayed domain vanishes for every m, including zero. This supplies a way to eliminate the whole family of comparison maps by choice of coefficients.
