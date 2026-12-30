# Embedded lowering and raising points return through every receiving module

Date: 2026-11-18T14:51:09+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

On the rational nonsplit intermediate row let the product source M contain P₀ and E=N(W)/P₀D as direct summands, for a nonzero bottom subspace D⊂W. If U contains any lowering point M_m=N(Symᵐ(k²),−m), m≥0, or any raising point L_m=N(Symᵐ(k²),m+2), m≥0, both ordinary regular dimensions are infinite. Inclusion as a submodule suffices. For M₁ even a nonzero morphism M₁→U suffices. This permits arbitrary α, product f and nonsplit additional receiver layers.

## A field direction inherited from an embedded module

Write B=D M₀ and R₀=e₀J. More generally suppose F⊂U satisfies

    B⊗^L F=0,       B⊗^L J⊗^L F=0,       Tor₁(C,F)≠0.

Set X=Q V_α. Its field Xₚ=C⊗^L U contains a nonzero degree-one vector v from Tor₁(C,F), since pd C=1 makes Tor₁(C,F)→Tor₁(C,U) injective. On this vector the field structural map P₀[1]→XΓ factors in the derived category through J⊗^L F. Indeed before the old signed quotient it factors through J′⊗^L F by naturality of the triangular action, and the added term on F vanishes. Hence B⊗^L of the structural map on v is zero. This persists even when B⊗^L J⊗^L U is nonzero.

In QX, restrict the signed arrow M⊗ₖXₚ→J′⊗^L XΓ to the direct summand E⊗ₖkv[1]. Its original component is zero because E is generated at four and (Je₀)₄=0. Its added component factors through f_U on E and the zero map B⊗^Lσ_X on v. Thus iE[2] splits from QX. The field maps through the target of the arrow. On the other hand the quartic on E has nonzero kernel and therefore Q(iE) contains T[1] or V_α[1] by the [cubic splitting and partial-deletion argument](2026-11-18-144839-a-partial-bottom-quotient-forces-a-nonsplit-lie-coefficient.md). The first alternative already returns T from QT. The second gives a cycle through V_α, X and iE. The forward old vertex-four cone reaches these modules through QT and the source P₀ summand. On the opposite side a recurrent T is detected by nonscalar End(M). In the second alternative the auxiliary comparison on X has target Xₚ[1] supported in degrees one and two. Its source contains (D M⊗^L E)[2], with positive self-extensions of E because χ(E,E)<0. It has homology above degree two. This proves both infinite dimensions.

Every embedded L_m and every embedded M_m for m≥2 satisfy these three conditions. The first tensor with J has nonzero kernel and cokernel giving respectively the next raising or previous lowering point. These both have nonzero central character, hence are killed by B. Their bottom spaces give nonzero first Tor with R₀, and C→R₀ is an isomorphism after derived tensor with F because the quartic is invertible. These are the [old raising and lowering formulas](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md).

## The first positive lowering weight

If f_U kills E the partial-deletion return already gives both infinities. Otherwise Ext⁴(U,M)≠0 by the same point duality argument, and finite dimension requires τ:U₄→U₀ to be injective. This excludes an embedded M₀ immediately.

Suppose Hom(M₁,U)≠0. If Tor_j(B,U)≠0 for j≥2, both Q V_α and Q(iU) contain iU[j]. The field complex is supported in degrees zero and one, and the signed arrow into the added term uses B⊗^Lα with field source in degree zero. The return is reached from T through V_α. The auxiliary evaluation on iU has zero target and a source containing (D M⊗^L U)[j], which is nonzero by the fourth extension.

It remains that B⊗^L U has no homology above degree one. For X=Q V_α and X=Q(iU), both the old and field components have homology only in degrees zero and one. In B⊗^L XΓ the fifth homology of B⊗^L J⊗^L U survives. For iU it occurs in a direct summand. For V_α use the old signed triangle with source M and the vanishing Tor₅(B,M)=0. The fifth group is nonzero because B⊗^L J=D M₁⊕D M₁[1], and Ext⁴(U,M₁)=D Hom(M₁,U) is nonzero by the assumed morphism.

Consequently QX contains iU[5] in both cases. Its field C⊗^L XΓ is supported through degree two. The added component of the signed arrow factors through the map of field complexes B⊗^L(P₀⊗ₖXₚ)→B⊗^L XΓ and has zero degree-five projection. This gives iU as a recurring summand after two tensors. The auxiliary evaluation on Q(iU) has target supported through degree two and a source containing (D M⊗^L U)[5]. The fourth extension again detects the left side, and the forward cone reaches the same recurrence. This proves the assertion for all raising and lowering indices.
