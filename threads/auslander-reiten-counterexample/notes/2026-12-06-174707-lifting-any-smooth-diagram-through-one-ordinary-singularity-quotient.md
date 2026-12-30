# Lifting any smooth diagram through one ordinary singularity quotient

Date: 2026-12-06T17:47:07+09:00
Agent: Codex
Status: proved/agent

Consider a diagram of singular objects, including the compositions and homotopies of its arrows. Over a finite algebra R the objects are represented by modules up to shifts, but their ordinary maps generally differ from their singular maps. For diagrams indexed by a smooth finite algebra there is a single change of ambient algebra which prescribes the full ordinary diagram and its passage to singularities. The entire singular category is preserved. The price paid in regular extensions is an eventual orthogonality condition determined by the image of the diagram.

Write S(R) for the dg-enhanced singularity category and L(R) for its subcategory of objects with bounded regular dual. The term *smooth* for a finite-dimensional k-algebra E means that E has a finite projective resolution as an E–E-bimodule over k. In particular E has finite global dimension, by tensoring such a resolution with a left or right module over E. A finite poset algebra is smooth over every field: its diagonal has the finite relative bar resolution indexed by strict chains between its vertices. Every category and functor in the diagram statement is enhanced and k-linear. A triangulated functor supplied without an enhancement is outside this statement.

## Prescribing a diagram and computing its effect on the regular locus

**Theorem.** Let R be any finite-dimensional k-algebra, E a smooth finite-dimensional k-algebra, and Φ any enhanced exact functor from Dᵇ(mod E) to S(R). There are a finite-dimensional ordinary algebra B, a k-linear exact functor J:mod E→mod B and an equivalence S(B)≃S(R) such that the ordinary derived functor of J is fully faithful and its composite through S(B) is Φ. Under the equivalence,

    L(B) = {x ∈ L(R) | Hom_S(R)(x,Φ(E)[n])=0 for n≫0}.

The object Φ(E) may equivalently be replaced by the entire image Φ(Dᵇ(mod E)), requiring eventual vanishing for each object. The equivalence may include one uniform shift. The algebra is obtained by adding E as a single terminal block. The number of simple types is the sum of those of R and E.

First assume a bounded complex K of R–E-bimodules induces Φ by derived tensor over E followed by passage to S(R). Represent K there, as a bimodule, by a shift K₀[t] of a sufficiently high projective syzygy. More explicitly K and K₀[t] differ by a finite succession of perfect bimodule cones. Choose the syzygy far enough that K₀ is projective as a right E-module; the projectives in the original bimodule resolution restrict to projective right E-modules and E has finite global dimension. Tensoring a perfect R–E-bimodule over E with any bounded Y gives a perfect R-complex. Consequently the ordinary exact functor F(Y)=K₀⊗_E Y represents Φ up to the single shift t on all inputs and arrows.

Take T=Hom_{Eᵒᵖ}(K₀,E), an E–R-bimodule projective as a left E-module. Let B consist of two diagonal blocks R,E and a lower left block T. Its left modules are triples (X,Y,a:T⊗_R X→Y). Evaluation at the new block E has the exact right adjoint

    JY=(FY,Y,ev),              FY=Hom_E(T,Y)=K₀⊗_E Y.

The evaluation of JY at E is Y. Hence J preserves all ordinary derived Hom complexes and, as the right adjoint of an exact functor, takes injectives to injectives. Old restriction (X,Y,a)↦X induces an equivalence on singularity categories. Its exact right adjoint sX=(X,0,0) has counit or unit isomorphism there, since modules supported on E are perfect over B. Indeed their inclusion jY=(0,Y,0) takes E-projectives to B-projectives. The old induced projective (R,T,id) maps onto sR with kernel jT, so s preserves perfects. Restriction composed with J is F. Shifting the equivalence by t gives the asserted Φ.

For a bounded R-complex W the pure new component of the mapping complex is

    RHom_B(sW,jL) ≃ RHom_E(T⊗ᴸ_R W,L)[−1] ≃ RHom_R(W,F L)[−1].

Apply derived Hom to the triangle j(T⊗ᴸ_R W)→(W,T⊗ᴸ_R W,id)→sW; the middle term is old induction. Since E has finite global dimension, boundedness for L=E implies boundedness for L=T and for every bounded E-complex. The old-projective sequence jT→(R,T,id)→sR and RHom_B(sW,sR)=RHom_R(W,R) then give the asserted locus, first ordinarily and then singularly by upper-degree comparison on L(R). Shifts of the equivalence preserve it. [One source and the upper-degree comparison](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)

The full regular complex on the new diagram has an additional interpretation. The sequence jY→JY→s(FY) gives, naturally in Y and L,

    RHom_B(JY,jL) ≃ fib( RHom_E(Y,L) → RHom_R(FY,F L) ).

The arrow is induced by F: the adjunction identifies it with precomposition by evaluation T⊗ᴸ_R FY→Y. This gives the discrepancy between ordinary maps before and after applying the lift F, including the actual natural map. Taking L=E gives the entire new regular column. The sequence for the old projective gives a triangle from this formula with L=T to the remaining column, and then to RHom_R(FY,R).

## Why every enhanced diagram has such a kernel

For clarity, in this argument tensor products of small stable k-linear categories mean their idempotent-completed derived tensor products. There is an equivalence

    Dᵇ(mod R) ⊗ per(Eᵒᵖ)  ≃  Dᵇ(mod R⊗Eᵒᵖ).

On exterior products this is the mapping Künneth formula. To see generation, take a bounded R–E-bimodule complex K and tensor it over E with a finite projective E-bimodule resolution of the diagonal. Each term is built by sums and summands from K restricted to R, tensored over k with E. These terms have bounded finite cohomology and build K. Under this equivalence the perfect subcategory of R⊗Eᵒᵖ is generated by per(R)⊗per(Eᵒᵖ). The universal property of the Verdier quotient therefore gives

    S(R⊗Eᵒᵖ) ≃ S(R) ⊗ per(Eᵒᵖ).

For instance a biexact functor on Dᵇ(mod R) and per(Eᵒᵖ) factors uniquely through the latter tensor product of the quotient when it kills every tensor with per(R). Taking the quotient in idempotent-complete stable categories makes no change to the finite-algebra singularity categories here. Indeed an idempotent in S(A) becomes an idempotent in the stable module category on a sufficiently high syzygy, where it splits. This is Chen's general idempotent-splitting corollary for Artin algebras. [Chen, arXiv:1104.4006v1, Section 2](https://arxiv.org/abs/1104.4006v1)

Finally per(E) is dualizable with dual per(Eᵒᵖ). Evaluation is tensor over E; values are perfect over k by finite dimensionality. Coevaluation is its diagonal bimodule, perfect by smoothness. The two triangle identities are the ordinary identities for tensoring with the diagonal. Thus S(R)⊗per(Eᵒᵖ) is the category of enhanced exact functors per(E)→S(R), with a kernel K acting by K⊗ᴸ_E −. Here per(E)=Dᵇ(mod E). The equivalence is an equivalence of stable categories and includes coherent natural transformations. Every object of S(R⊗Eᵒᵖ) has a bounded bimodule lift. This supplies precisely the K used in the construction. [Toën, derived Morita theory](https://arxiv.org/abs/math/0408337v1)

## Objects, finite diagrams, and hypotheses

With E=k the new brick Jk is injective, and its image in the singular category can be any prescribed object, up to the common shift. Taking E=kⁿ realizes any n specified singular objects by mutually ordinary-orthogonal scalar injectives in one finite algebra. With the common shift one needs finite module representatives in the same degree; a simultaneous high syzygy supplies these. Their prescribed singular maps, including negative maps and higher compositions, can be entirely different from their ordinary intertwiners. For a lifting module U at a single vertex the new regular column is fib(k→RHom_R(U,U)). Thus positive ordinary self-extensions and the regular test need not record the same part of the chosen singular object.

Finite poset shapes prescribe all coherent incidence diagrams by extending them from the representable objects of their linearized category to the perfect category; use the opposite poset according to the variance of the desired arrows. This includes the face diagram of every finite simplicial complex. All arrows and their composites are fixed together. The construction requires the coherent diagram as input; its objectwise cohomology groups do not determine it.

Smoothness is necessary for the stated identification of all diagram kernels in this generality. If E=k[ε]/(ε²) and R=k, the right side of the singular kernel identity is zero and the left side is nonzero. Even finite global dimension of E alone does not establish the identity over an imperfect field: take k of characteristic p with a purely inseparable extension L of degree p, and R=E=L. Then S(R)=0 while R⊗_k Eᵒᵖ≅L[t]/(tᵖ) has nonzero singularity category. The triangular construction itself only needs finite global dimension of E and a supplied bounded kernel.

Every distinguished triangle in S(R) has a particularly simple consequence. Use the path algebra of the two-vertex quiver. Its two indecomposable projectives are joined by an inclusion, and their quotient is the third indecomposable module. An enhanced exact functor out of its perfect category is specified by the images of those projectives and their single arrow. Choose the given first arrow of the triangle. The construction represents that triangle by an actual nonsplit short exact sequence of three exceptional modules over B. Each has scalar ordinary endomorphisms and no positive self-extensions; the quotient has a one-dimensional first extension into the submodule, generated by the sequence. These ordinary assertions hold even for a split or zero image triangle, by full faithfulness of J. The same argument with a linearly oriented quiver of type A realizes every finite sequence of composable singular arrows by a flag of monomorphisms of modules: use the nested indecomposable projectives. Every nonempty interval subquotient of this flag is an ordinary exceptional module. The prescribed singular quotients are its iterated cones. This exhibits a finite filtration, including its extension classes, without choosing separate ordinary lifts for each cone.
