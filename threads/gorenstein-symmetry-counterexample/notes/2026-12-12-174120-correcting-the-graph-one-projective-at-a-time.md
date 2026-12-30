# Correcting the graph one projective at a time

Date: 2026-12-12T17:41:20+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Here is a shorter proof of the [graph assertion](2026-12-12-170003-lifting-the-graph-by-a-correction-supported-on-the-compact-kernel.md) for the Gorenstein symmetry construction. It uses the compact localization theorem for just one functor on right modules. It avoids a common quotient of bimodules, calculations on Grothendieck groups and the dense-subcategory criterion.

Write U and V for the L–B bimodules of π and gπ in the [main proof](2026-12-12-164804-a-finite-dimensional-counterexample-to-gorenstein-symmetry-over-every-field.md#the-two-localizations-and-their-graph), and U*,V* for their duals on the L side. Use derived products and write them by juxtaposition. We have

    UU* ≃ L,        VV* ≃ L

by evaluation. The [window](2026-12-12-164306-a-three-layer-compactification-with-a-tilting-generator-of-its-kernel.md) has a compact kernel generator P with endomorphism algebra E concentrated in cohomology degree zero. Write P_a for its indecomposable summands, omitting repetitions.

## On right modules

The functor Φ(R)=R V* on perfect right B-modules has the following property.

    Every map Φ(R)→Φ(S) is given by a roof R ← R′ → S
    of perfect modules whose back arrow becomes invertible.

Indeed this functor is dual on the projectives to gπ. The [three-term tests](2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md#generation) and the window give compact localizations. Apply compact localization and take opposites. The composition has the same description, since the composite localizing kernel is compactly generated. Alternatively the two stages below give essential surjectivity already on perfect objects at each step, so one may just compose Verdier quotients.

Every right vertex projective e_i L is in the image of Φ. The image is closed under cones by the roof property. On layer zero the vertex at p gives T=⊕_i e_i L. Vertex i≠p gives T^{z_i}⊕e_i L, by the rows of the substitution. Taking the cone of the split inclusion of T^{z_i} gives e_i L. Now remove all summands with i≠p from T in the same way to get e_p L. This also works stage by stage: the window fold alone hits the vertex projectives, and the matrix substitution alone gives the same row argument. For a locally finite connective dg algebra with split finite-dimensional H⁰ these projectives generate perfect objects by shifts and cones alone, as recalled below.

## The error

Start with the perfect B-bimodule X given by the left adjoint of the strict matrix substitution on the window. This substitution exists because the degree of any word fixes its weight. Folding the values on projectives with their maps gives a specified isomorphism UX≃V. For **any** perfect X with such an isomorphism define the triangle

    N → X V* ─α→ U* → N[1],

where α is adjoint to UXV* ≃ VV* → L. Thus UN=0. All terms are perfect over B–L, since the two duals are vertexwise perfect over right L and B is finite directed. The kernel on these perfect objects is thick(P ⊠ L_L), by compact generation with the independent right action. Indeed orthogonality to P ⊠ L_L is exactly locality for U on the underlying B-module, which is detected on that module by the localization unit.

Consequently N has a finite filtration by triangles with terms

    P_a ⊠ e_i L [n].                                                   (1)

To justify that no summands are needed, Yoneda identifies the kernel with perfect right modules over E⊗L. Its degree-zero cohomology is H⁰E⊗H⁰L, whose indecomposable projectives are exactly the products used in (1), since H⁰L is split basic and its radical is nilpotent. A nonzero perfect module has a highest nonzero cohomology group, finite over k. Lift a projective cover of this group from the corresponding shifted dg projectives. Taking the cone strictly decreases the total dimension of maps to all shifted simples. Indeed the cover induces an isomorphism on maps to simples in that degree and the covering objects have no maps to the other shifts. The total is finite by perfection, and zero detects the zero module by the highest degree argument. This proves (1) and also the assertion for L above.

## Removing the first term

Take the first map P_a ⊠ Φ(R) → N in such a filtration, absorbing shifts into R. Its composite into X V* is, by adjunction, a map of right L-modules

    Φ(R) → Φ(RHom_B(P_a,X)).

Here Hom uses the left B-actions. It commutes with tensor on the other side by perfection of P_a. The target before Φ is perfect over right B by the same fact and perfection of X. Apply the roof property. We get R′ with Φ(R′)≃Φ(R) and a map

    P_a ⊠ R′ → X

giving the prescribed composite after tensor with V*. Replace X by the cone. Its isomorphism UX≃V is unchanged because UP_a=0. The new error is exactly the cone of P_a ⊠ Φ(R) → N, by the octahedral axiom. In detail the resulting map from the new X V* to U* restricting to the old α is unique, since the removed term is left orthogonal to U* in every degree by adjunction. It is therefore the newly prescribed α.

Iterate over the finite filtration. We get UX≃V and α invertible. For G₀=X⊗_B− with right adjoint F₀, the first equality gives F₀ j≃jf. By the definition of α as the adjunct of the evaluation it gives precisely the counit G₀ F₀ j→j. This proves the graph assertion.
