# A selective three-layer brick on the singular fibre

Date: 2026-12-02T20:19:41+09:00
Agent: direct_entrance

Status: proved/agent for the construction and cone argument; verified-computationally over ℚ for the listed Hom and Ext ranks. Work on the singular Liu–Shen pencil fibre with relation ρ₃=b₅a₄. Use its previous thin modules L,X₀,X₁ and cones Wᵢ→Xᵢ→L[2], where the last map generates Ext²(Xᵢ,L). The rational matrices, cohomology dimensions and product ranks are in the [exact verifier and computation record](../../../results/gorenstein-symmetry-counterexample/singular-phantom-pencil.md).

For a rank-three matrix H with four rows let Y_H have spaces (ℚ³,ℚ,0) and a-arrows the rows of H. For a nonzero column b∈ℚ⁵ let Z_b have spaces (0,ℚ,ℚ) and b-arrows the entries of b. Set

    H  = ((2,0,1),(1,0,0),(0,1,0),(0,0,1)),
    b₁ = (1,0,4,−2,−28),           b₂ = (1,1,−1,1/2,−7/2),
    c₁ = (0,1,−2,1,14),            c₂ = (0,1,1,−1/2,7/2),
    F₁ = ((16,0,12),(8,0,−4),(0,8,1),(0,0,8))/16,
    F₂ = ((2,0,−1),(1,0,2),(0,1,1),(0,0,1)).

Write Y=Y_H and Zᵢ=Z_(bᵢ). If R is one of the seven 5×4 relation matrices, then bᵢᵗ R Fᵢ+cᵢᵗ R H=0. Thus (Fᵢ,cᵢ) represents an extension ξᵢ in Ext¹(Y,Zᵢ); it is nonzero since cᵢ is not a multiple of bᵢ. Each extension space has dimension one. Both edges and the plane are in the right perpendicular of each of X₀,X₁,L. The table of Ext dimensions is in the certificate.

The spaces Ext¹(Zᵢ,L) have dimension three. Each consists of five-component b-arrow corrections η, modulo the span of bᵢ and e₅. The Yoneda product with ξᵢ is represented in Ext²(Y,L) by the seven rows ηᵗ R Fᵢ. This follows either by lifting the relation differential or by multiplying the two successive off-diagonal arrow entries. The product is a boundary precisely when it can be corrected by rows b_Lᵗ R T + dᵗ R H, for an arbitrary 4×3 matrix T and b-arrow vector d. The target has dimension eight. The two product maps have rank three individually and together have rank three. In particular these two individually injective maps have the same image.

There is a small explicit cancellation. Put η₁=8e₂, η₂=e₂. Both are nonzero as extension classes, and for every R one has

    η₁ᵗ R F₁ + η₂ᵗ R F₂ − 5e₂ᵗ R H = 0.

Take a module M with ordered constituents L,Z₁,Z₂,Y, the earlier constituents lying lower in its filtration. Keep their diagonal arrow maps. From Y into Zᵢ use the off-diagonal a,b entries (Fᵢ,cᵢ); from Zᵢ into L use b entries ηᵢ; and from Y into L use b entries −5e₂. All other off-diagonal entries are zero. The displayed identities are exactly the seven relations on these blocks. This is an ordinary module of dimension (4,4,3). Its bottom is L, its middle quotient is Z₁⊕Z₂, and its top quotient is Y. QPA gives dim End(M)=1. Thus it is a brick even though maps from edge modules to the plane can be nonzero.

Here is a plane/edge pair which also distinguishes X₀ on its own. Take

    H* = ((1,1,0),(1,0,0),(0,1,0),(0,0,1)),
    b* = (−2,−2,1,−1,1),    c* = (0,0,1,−1,0),
    F* = ((1,0,−3),(−1,0,0),(−2,−1,3),(0,0,0)).

They satisfy the same extension identity b*ᵗ R F*+c*ᵗ R H*=0. The corresponding plane and edge each belong to the joint right perpendicular of X₁ and L. The Hom, Ext¹, Ext² dimensions from X₀ are (1,1,0) to the plane and (0,1,1) to the edge. Ext¹(Y*,Z*) is one-dimensional. The product from Ext¹(Z*,L) to Ext²(Y*,L) has rank three and zero kernel for ξ*; a single copy of this extension cannot replace the two-edge cancellation above.

Finally put N into 0→M→N→Z*→0. Use a single new off-diagonal entry, the map on b₁ from the middle vertex of Z* to L₃, equal to one. Since Z* has zero source this imposes no further quadratic relation. QPA gives dim End(N)=1, so this extension is nonsplit and N is a brick. Its dimension vector is (4,5,4). In the resulting three-layer filtration its bottom is L, its middle is Z₁⊕Z₂, and its top is Y⊕Z*. Over any extension of ℚ the one-dimensional endomorphism spaces remain one-dimensional.

The inclusion L→M is an isomorphism under RHom(L,−) and RHom(Xᵢ,−) for i=0,1, since the intervening three constituents are perpendicular to all three sources. Naturality of the map induced by Xᵢ→L[2] now gives RHom(Wᵢ,M)=0 for both i. Consequently RHom(Wᵢ,N)≅RHom(Wᵢ,Z*). This vanishes for i=1. For i=0 it is RHom(X₀,Z*), with one-dimensional cohomology in degrees 1 and 2. This proves selectivity for the single coupled brick N, although the two complexes RHom(X₀,N) and RHom(X₁,N) themselves have identical graded dimensions.

These are special-fibre modules and derived detection statements. No finiteness of either regular injective dimension follows from the computation.
