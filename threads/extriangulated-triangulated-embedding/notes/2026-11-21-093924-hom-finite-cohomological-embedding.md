# A full cohomological embedding for arbitrary Hom-finite input

Date: 2026-11-21T09:39:24+09:00
Agent: Codex (`/root`)
Status: `proved/agent`. Independent audit and owner checking are outstanding.

**Theorem.** Let C be any essentially small Hom-finite k-linear extriangulated category over a field. There exist a k-linear abelian category A, an exact autoequivalence S of A, and an additive functor J:C→A with natural isomorphisms for all r≥0

    Eʳ(Y,X) ≅ A(JY,SʳJX).

Here E⁰=C(−,−) and the positive groups are the intrinsic Yoneda extensions. These isomorphisms preserve products, using S to compose on the right-hand side. Every conflation X → M → Y with class δ gives an exact sequence in A

    ⋯ → S⁻¹JY → JX → JM → JY —Jδ→ SJX → SJM → SJY → ⋯ .

In particular J is fully faithful and gives exactly the prescribed groups of maps into the first shift. Extension spaces may have arbitrary dimension. A carries an abelian exact structure and S is an autoequivalence; the theorem asserts exactness of these rows. A triangulated realization would require distinguished triangles and cones for all maps.

## 1. Cohomological functors in both directions from degree zero

Write D for k-linear duality and h_Y=C(Y,−). A graded system K consists of k-linear covariant functors Kⁿ:C→Vect and natural k-bilinear actions of E(Y,X) taking Kⁿ(Y) to Kⁿ⁺¹(X). By the coend definition of Eʳ, the iterated actions give balanced, associative actions of all positive Yoneda products. Maps of systems commute with the functors and actions in all degrees. Call K cohomological if the long sequence associated with each conflation is exact in every degree.

A covariant functor G is half-exact if G(X)→G(M)→G(Y) is exact at the middle for every conflation X→M→Y. Its positive prolongation is

    PʳG(A) = ∫ᵁ Eʳ(U,A) ⊗ₖ G(U),       P⁰G=G.

For half-exact G this gives the long exact sequence in nonnegative degrees, with connecting map given by Yoneda multiplication. This follows by iterating Gorsky–Nakaoka–Palu's half-exact coend lemma. It also applies in the opposite category. See versioned TeX lines 1085–1110, 1217–1224, 1330–1350. Their two one-sided negative extension functors and boundary maps are at lines 1979–2022. [Gorsky–Nakaoka–Palu, *Positive and negative extensions in extriangulated categories*](https://arxiv.org/abs/2103.12482v1)

For such a G form a cohomological system T(G). In degrees r≥0 take DD(PʳG). In degree −r for r>0 take

    T(G)⁻ʳ(A) = Natₖ(Eʳ(A,−), DDG)
              ≅ D ∫ᵁ Eʳ(A,U) ⊗ₖ DG(U).

The negative formula continues in degree zero by Yoneda. The coend on the second line is the positive prolongation of the contravariant half-exact functor DG on Cᵒᵖ. Vector-space duality is exact, including for infinite-dimensional spaces. Thus the negative half is exact through degree zero, and the double dual of the positive prolongation is exact from degree zero. They have the same degree-zero functor DDG and the same old morphism actions there. The connecting maps at negative degrees precompose a transformation with Yoneda multiplication. At degree −1 this evaluates it on the extension. The construction is functorial in G.

For each Y we also have a system H_Y with H_Yʳ(A)=Eʳ(Y,A) in degrees r≥0. Use Natₖ(Eʳ(A,−),h_Y) in degree −r. Indeed h_Y is half-exact and pointwise finite-dimensional, so h_Y≅DDh_Y. Co-Yoneda identifies Pʳh_Y with Eʳ(Y,−). The preceding dual proof on the negative side therefore glues directly to the original positive Yoneda sequence. There is a map H_Y→T(h_Y) which is the bidual inclusion in nonnegative degrees and is induced by h_Y≅DDh_Y in negative degrees. Applied in the opposite category, the same argument gives the other one-sided negative system exactness in all degrees. This proves the one-sided exactness of the two C-dual constructions throughout the Hom-finite class; it makes no identification of the two negative bifunctors.

## 2. Comparing all systems at degree zero

For any cohomological K, put G=K⁰ and form K′ by keeping K in degrees ≤0 and using PʳG in degrees r≥0. The splice is cohomological by the coend lemma. There are maps

    K ← K′ → T(G).

To K, use the identity in nonpositive degrees and the given action of positive extensions on G in nonnegative degrees. To T(G), use the bidual inclusion of PʳG in every nonnegative degree. In degree −r send z∈K⁻ʳ(A) to the transformation that sends an extension e∈Eʳ(A,U) to the bidual image of e·z∈G(U). This commutes with all the connecting maps by associativity, including the boundary into degree zero. In particular K′→T(G) is injective in every nonnegative degree.

Choose a small full k-linear category D₀ of cohomological systems containing all H_Y and closed under grading shifts in both directions, finite sums, and the operations K↦K′ and K↦T(K⁰). Such a choice is set-sized. Take Y in a small skeleton, successively apply the stated operations to sets of systems, and take the union over the finite stages. The maps between systems form sets. Fix realizations of the constructions with P⁰G=G so the displayed comparison maps belong to this full category.

Take A to be the abelian category of k-linear functors D₀→Vect. Put JY(K)=K⁰(Y). Precomposition with the shift K↦K[1], with K[1]ⁿ=Kⁿ⁺¹, gives S. The required sequences in A are exact by evaluation at each K. An element e∈Eʳ(Y,X) acts as a natural map JY→SʳJX, compatibly with multiplication and old morphisms.

To prove that these are *all* the maps, let t:JY→SʳJX be natural, r≥0. Its value at H_Y on 1_Y is an element of Eʳ(Y,X). Subtract its action, so t at H_Y kills 1_Y. For any K in D₀ and y∈K⁰(Y), Yoneda gives a map h_Y→G=K⁰ taking 1_Y to y. Naturality along

    H_Y → T(h_Y) → T(G)

shows that t at T(G) kills the bidual image of y. Naturality along K′→T(G), which is injective in degree r at X, now gives t at K′ zero on y. Finally K′→K is the identity in degree zero, so t at K also kills y. This proves surjectivity; evaluating the action of e on 1_Y at H_Y recovers e and proves injectivity. This finishes the theorem.

The same systems give a faithful k-linear extriangulated functor into an actual triangulated category if fullness is dropped. Send A₁ in C to the family of graded vector spaces H_Y⁎(A₁), indexed by old Y, with the indicated connecting maps. In the split triangulated category of graded vector spaces with grading shift, a row of three graded spaces and their successive shifts gives a distinguished triangle whenever its component sequence is exact. Indeed in each degree one can split off the image of the preceding map, and exactness identifies the complementary summand with the next image. The row is then the direct sum, degreewise, of elementary split triangles and their rotations. Degree-zero evaluation at 1_Y detects every old morphism and every positive extension product. The target product has additional morphisms, including a generalized inverse to every linear map in every coordinate.

## 3. The step from exact rows to triangles

Here is a constraint on promoting the abelian model. In any triangulated category let X —f→ Y —g→ Z —h→ X[1] be distinguished. Fix a cone triangle X —f→ Y —i→ T —p→ X[1]. Suppose there is a map d:T→Z with di=g and hd=0. Then f has a generalized inverse, meaning there is b:Y→X with fbf=f.

Indeed there is a triangle isomorphism t:T→Z with ti=g and ht=p. Since (t−d)i=0, write t−d=u p. Then (1−hu)p=0 and exactness gives 1−hu=v f[1], with the rotation sign absorbed in v. Multiplying by f[1] on the left and using f[1]h=0 gives f[1]=f[1]v f[1]. Shift back to obtain b.

In particular, if one sends the displayed exact rows into a dg model using strict chain maps f,g,h with gf=hg=0 strictly, the usual cone map d=(g,0) has precisely these two properties. Fullness on the original objects would force a generalized inverse already in C. A nonsplit monomorphic inflation, for example, has none: monicity would give bf=1. Thus taking strict representatives of the zero composites in the abelian model does not produce the general triangulated realization. The exact rows control the required morphism groups while leaving the necessary cone and triangle structure to be constructed.

## Canonical implications

For general Hom-finite input one can simultaneously preserve the full nonnegative Yoneda morphism spaces and make every rotated row exact in an abelian category with shift. One can also preserve all conflations faithfully in a triangulated category of graded vector spaces. A target having both the required fullness and distinguished triangles remains open here.
