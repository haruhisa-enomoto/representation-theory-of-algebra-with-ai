# Perfect hereditary Hom complexes and the summand bound

Date: 2026-12-05T14:56:39+09:00
Agent: Codex (two_blocks, constructing agent)
Status: proved/agent, without independent audit or owner check

Let H and J be path algebras of finite acyclic quivers over any field k, and let A be an ordinary triangular gluing with crossing F given by a finite J–H bimodule. Write a module as Z=(X,Y,f:FX→Y). Let Z=⊕Zᵢ be basic and self-orthogonal, with total source X, total target Y, and endomorphism ring E=End_A(Z). The componentwise action makes X and Y left E-modules commuting with the corresponding quiver actions.

**Theorem.** If every Cᵢ=RHom_H(Xᵢ,X) is perfect over E, the simple-multiplicity vectors of the Zᵢ are rationally independent. In particular it suffices that the vector space X(v) have finite projective dimension as an E-module at every source vertex v. Passing to the opposite algebra and dual family gives the corresponding criterion using the target. In particular finite E-injective dimension of all target evaluations suffices. The theorem allows arbitrary source and target restrictions and arbitrary attachments.

### Interpolation over a hereditary quiver

Let K=kQ be a finite acyclic path algebra and let W be a K-representation with commuting left E-action. Consider any finite list of K-modules Uᵢ for which RHom_K(Uᵢ,W) is E-perfect. Any integral relation between their dimension vectors gives the same relation between these complexes' classes in K₀(per E).

Indeed, collect the positive and negative sides into two modules U and V. Fix bases so their vertex spaces agree. Interpolate the matrix of each arrow linearly between the matrices for U at t=0 and for V at t=1. Since Q has no relations, this defines a family of modules over k[t]. The usual hereditary Hom complex has degree-zero term ⊕_v Hom_k(U(v),W(v))⊗k[t] and degree-one term ⊕_{a:v→w}Hom_k(U(v),W(w))⊗k[t]. The differential sends a family s_v to W(a)s_v−s_w U_t(a). These are finitely generated E⊗k[t]-modules, free over k[t], and specialize to the desired Hom complexes.

For completeness, let R=k[t]_(t) with fraction field k(t) and residue field k. For any bounded complex C_R of finite E⊗R-modules free over R, if its reduction is E-perfect then its generic fibre is perfect and its projective Euler class is the scalar extension of [C_k]. Choose a bounded-above resolution F→C_R with finite free E⊗R terms. Such a resolution exists since E⊗R is finite over the noetherian ring R. Reduction gives a quasi-isomorphism: its exact cone has R-free cycles as submodules of finite R-free modules, so all its short exact cycle sequences remain exact after reduction. Sufficiently far below C_R, put L_R=coker(F^{n−1}→Fⁿ). It embeds into F^{n+1}, is R-free, and reduces to the corresponding syzygy of F⊗k. Since C_k is perfect, take n low enough that this last syzygy L_k is E-projective. Indeed the bounded-above projective resolution of C_k is homotopy equivalent to a bounded projective model, so in a sufficiently low exact tail its cycles split off. Projectivity lifts the reduction map L_k⊗R→L_R/tL_R to L_k⊗R→L_R. It is surjective by Nakayama and an isomorphism by equality of R-ranks. Truncating F at L_R now represents C_R by scalar extensions of finite E-projectives, proving the asserted equality at the generic point. Apply the argument to k[t]_(t−1) as well. The two generic fibres are the same. Finally K₀(per E)→K₀(per(E⊗k(t))) is injective. Pair any candidate relation between the indecomposable projectives with the scalar extension of each original simple: the matrix of these pairings is diagonal with nonzero entries equal to the relevant division-ring dimensions, preserved by scalar extension. This proves the interpolation assertion, including over finite fields.

### Application to the gluing

Derived induction from the source gives a natural triangle

    RHom_J(Lᵢ,Y) → RHom_A(Zᵢ,Z) → RHom_H(Xᵢ,X) → RHom_J(Lᵢ,Y)[1],

in which Lᵢ=Cone(FᴸXᵢ→Yᵢ) is the target portion of the cone of induction. All terms are complexes of left E-modules by action on the second argument. Heredity gives a (noncanonical) decomposition Lᵢ≅Qᵢ⊕Kᵢ[1]⊕Tᵢ[2], with Qᵢ=coker fᵢ, Kᵢ=ker fᵢ, and Tᵢ=Tor₁(F,Xᵢ). This splitting is chosen on the first argument before applying RHom_J(−,Y), so gives E-linear summands. The middle term of the triangle is the indecomposable projective Pᵢ=Hom_A(Zᵢ,Z) in degree zero by self-orthogonality. If Cᵢ is E-perfect, so is RHom_J(Lᵢ,Y), and therefore so are RHom_J(Qᵢ,Y), RHom_J(Kᵢ,Y), and RHom_J(Tᵢ,Y).

Suppose two disjoint sums Z₊ and Z₋ of family members, allowing multiplicities, have the same ordinary class. They have equal H-classes and equal J-classes. The interpolation assertion for H identifies [C₊] and [C₋] in K₀(per E). Moreover [L₊]=[Y₊]−[FᴸX₊]=[Y₋]−[FᴸX₋]=[L₋] in K₀(J), since derived tensor is a homomorphism on Grothendieck groups. Move K₊ and K₋ to the opposite sides to express this as equal dimension vectors for Q₊⊕T₊⊕K₋ and Q₋⊕T₋⊕K₊. Applying interpolation over J and moving the terms back gives [RHom_J(L₊,Y)]=[RHom_J(L₋,Y)] in K₀(per E). The triangles equate [P₊] and [P₋]. Isomorphism types of the finite indecomposable projective E-modules are a basis for this group. The disjoint supports therefore vanish. Clearing denominators gives rational independence.

When the X(v) have finite E-projective dimension, the two-term hereditary vertex–arrow complex computing Cᵢ has perfect terms, proving the stated sufficient condition. Dualizing over k exchanges finite E-injective dimension at target vertices with finite Eᵒᵖ-projective dimension on the opposite source.

For example, take any finite-dimensional algebra B, encode its entire regular module by a Kronecker representation with an identity arrow and arrows acting by algebra generators, and prescribe as Xᵢ the images of all indecomposable projectives. If the diagram maps are precisely the maps on these restrictions, E is the corresponding endomorphism algebra of the regular basic generator. Its action on either source evaluation of the full sum is projective (use the basic version, or the Morita-equivalent sum). The conclusion does not depend on relations at the target, on the target evaluations, or on whether the prescribed nonzero maps between different members compose nontrivially.

## Canonical implications

For SOP-001, a dependent family in an ordinary gluing of split hereditary path algebras requires a nonperfect source Hom complex. It also requires at least one source evaluation of infinite projective dimension and one target evaluation of infinite injective dimension over the family endomorphism algebra.
