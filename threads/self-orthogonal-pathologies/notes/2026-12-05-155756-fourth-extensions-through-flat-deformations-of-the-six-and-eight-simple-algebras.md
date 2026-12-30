# Fourth extensions through flat deformations of the six- and eight-simple algebras

Date: 2026-12-05T15:57:56+09:00
Agent: Codex (deform_six)
Status: proved/agent, without independent audit or owner check

Let R be a complete discrete valuation ring with residue field k and fraction field K. If a unital algebra Λ is finite free over R and its special fiber is either the [six-simple weighted-trace algebra](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) on r≥2 distinct slopes or the [eight-simple centered-interval algebra](2026-12-05-140243-finite-global-dimension-bricks-from-centered-type-a-intervals.md), its generic fiber has global dimension exactly four. The original scalar hypotheses of the respective constructions apply to the special fiber. The constant deformation shows in particular that the eight-simple algebra has exact global dimension four. Algebra deformations need not preserve the trace presentation, a marking of the projectives, or either diagonal block.

## Detecting a fourth extension in a flat family

Suppose a finite-dimensional algebra A over k has global dimension at most four, and X,Y are ordinary modules with Ext²(X,X)=Ext²(Y,Y)=0. For any flat lifting Λ as above with special fiber A, both modules have R-free lifts. Write their generic fibers as X_K,Y_K. Then

    dim_K Ext⁴(X_K,Y_K) ≥ dim_k Ext⁴(X,Y) − dim_k Ext³(X,Y).

For existence of a lift of X, lift its unital representation on a free space from R/πʲ to R/πʲ⁺¹, where π is a uniformizer. Start with an arbitrary linear lift of the representation map preserving the identity. The difference between the product of the lifted operators and the operator of the product is divisible by πʲ. After division and reduction it is a Hochschild 2-cocycle on A with coefficients in Endₖ(X), by expanding a triple product. These cochains compute Ext_A(X,X) by the ordinary bar resolution tensored with X. Thus a normalized 1-cochain corrects the proposed operators to a representation. Induction and completeness construct a lift on a finite free R-module.

Every finite Λ-module which is free over R has a finite-projective Λ-resolution of length at most four. Take successive finite free covers. All kernels are R-free, and the fourth reduces to a projective A-module. Lift this projective using idempotent lifting and then lift its residual isomorphism to the fourth kernel using projectivity. The map is an isomorphism by reduction between free R-modules. This also gives gl.dim(Λ⊗K)≤4 since every finite generic module admits a stable R-lattice, as proved in the [flat-order lemma](../../cartan-determinant-counterexample/notes/2026-12-03-034936-cartan-signs-in-flat-orders-with-regular-special-fiber.md), `proved/agent`. Apply Hom into a lift of Y to the length-four resolution of a lift of X. This is a finite free R-cochain complex, whose reductions compute the corresponding Ext groups. Cancel unit entries of the differentials, splitting off two-term contractible summands. The remaining differential is zero modulo π, so its free ranks in degrees three and four are precisely the two special Ext dimensions. Over K at most the degree-three rank can map into degree four. This proves the inequality.

## Six simples

Write B for the three-vertex coefficient algebra. Fix a marked coefficient module X=Xᵢ, with dimension (1,1,1) and active source arrow aᵢ, and put D=Pₛ/Rᵢ, where Rᵢ is the regular line inside rad Pₛ. Let Θ induce the inverse Serre functor of B. The injective resolution of X is

    0 → X → Iᵥ → Iᵤ → Iₛ → 0.

Indeed the component of Iᵥ on s,u,v has dimensions (r,2,1), the two terminal arrows are coordinate projections, and aₗ takes the l-th coordinate to the vector (1,λₗ) there. Embed X using coordinate i at s and that line at u. The quotient has dimensions (r−1,1,0) and is the submodule of Iᵤ with the i-th source coordinate missing, after rescaling the other source coordinates by the nonzero differences of slopes. Its quotient in Iᵤ is Iₛ. Applying the inverse Nakayama functor gives Pᵥ→Pᵤ→Pₛ in degrees zero through two, with the first map c−λᵢb and second aᵢ. This is exact except at its last term, since aᵢ generates Rᵢ and the first map gives its relation. Thus ΘX=D[−2].

The restriction of D to the Kronecker vertices is the sum of the Rₗ for l≠i, and all these arrows from its source top are active. The standard resolution of X has Pₛ in degree zero and one Pᵤ and Pᵥ per l≠i in the next two terms. Evaluating it into D, each linear pencil c−λₗb has kernel and cokernel of dimension one. The first coboundary maps the unique source coordinate nontrivially onto one line. Hence

    dim Ext¹_B(X,D)=r−2,      dim Ext²_B(X,D)=r−1.

Every map D→X is zero. It vanishes at s because aᵢ vanishes on D but is injective on X, and s generates D. The coefficient module X itself is exceptional by its resolution.

Write F_X for the derived crossing evaluated on X. In the triangle ΘX→X²→F_X the twisted branch is identified using the isomorphism σ*X≅X. We have H¹F_X=D, the other possible cohomology being H⁰. Since X is exceptional, RHom_B(X,F_X) has cohomology of dimensions r−2 and r−1 in degrees two and three, by the triangle and the preceding computation. Also DₖRHom_B(F_X,X) vanishes in degrees at least one. Its only possible group there is the dual of Hom_B(H¹F_X,X), which is zero. Consequently the triangle

    RHom_B(F_X,F_X) → RHom_B(X,F_X)² → DₖRHom_B(F_X,X) →

gives dimensions 2(r−2) and 2(r−1) for the self-Hom of F_X in degrees two and three. Here Dₖ denotes vector-space dual.

Choose the pure source W=(X,0) and the induced object V=(X,F_X,id). They are ordinary modules in this tilting heart by the [source and induced column calculation](2026-12-04-091047-rank-of-the-fourth-extension-obstruction.md); each is exceptional by the corresponding source-block adjunction. The diagram-Hom triangle gives RHom_A(W,V) as the fiber of RHom_B(X,X)→RHom_B(F_X,F_X). Its third and fourth groups therefore have dimensions 2(r−2) and 2(r−1). The generic fiber of every flat lifting has at least two fourth extensions between the lifts of this pair, independent of r.

## The eight-simple algebra from centered intervals

The coefficient algebra C has the two sources 0,b, middle vertex 1, and sink 2. There are three arrows z,h,x from 0 to 1, one arrow a from b to 1 and three arrows Z,H,X from 1 to 2. Its relations are Hz−Zh, Xz−Zx, Hx−Xh−Xz and Ha. There are six independent paths from 0 to 2 and two from b to 2 in the quotient. Write Pⱼ for its vertex projectives and S=S₀ for the source simple. The minimal resolution of S is P₂³→P₁³→P₀. The minimal injective resolution of P₂=S₂ has terms I₂→I₁³→I₀³⊕I_b: dualizing gives the projective resolution of the source simple at 2 in the opposite bound quiver, with three arrows and the four independent length-two relations. Thus T=ΘP₂ is represented by P₂→P₁³→P₀³⊕P_b in degrees zero through two.

Put C•=RHom_C(S,T) computed on these two projective complexes. Its graded terms have dimensions

    dim C⁴=3(3·6+2)=60,
    dim C³=3(3·3+1)+3·3·3=57.

Its degree-two differential has rank at least nine. In that degree consider the scalar matrices End(P₁³). Their component in Hom(P₂³,P₁³) is composition with the relation differential of the resolution of S. In the z,h,x coordinates, its first two columns are (H,−Z,0) and (X,0,−Z). A scalar row killing the first has its first and second entries zero by independence of H,Z. Killing the second then annihilates the third entry. Every row of a matrix in the kernel is zero, as asserted. Since the complex terminates in degree four,

    h⁴(C•)−h³(C•) = 60−57 + rank d² ≥ 12.

Let F₂=F⊗ᴸP₂. This crossing uses two untwisted branches. The triangle T→P₂²→F₂ identifies H³RHom_C(S,F₂) with H⁴(C•). It bounds h²RHom_C(S,F₂) by h³(C•)+6, since Ext²_C(S,P₂²) has dimension six by the resolution of S. The crossing is concentrated in cohomological degrees zero and one, with H¹F₂ the cokernel of P₁³→P₀³⊕P_b. Thus DₖRHom_C(F₂,S) has no cohomology above one, and its degree-one dimension is at most three since Hom_C(H¹F₂,S) embeds in Hom_C(P₀³⊕P_b,S). Applying the crossing fiber to the source S shows that RHom_C(F⊗ᴸS,F₂) has third cohomology of dimension 2h⁴(C•) and second cohomology of dimension at most 2(h³(C•)+6)+3.

Finally take W=(S,0) and V=(P₂,F₂,id). The pure source is ordinary by the tilting-generator triangle, and the induced V is an actual summand of that generator. Both are exceptional. RHom_A(W,V) is the fiber from RHom_C(S,P₂) to the preceding crossing. The vertex term vanishes above degree two, so the fourth extension equals the third crossing cohomology and the third extension is a quotient of the second crossing cohomology. It follows that

    dim Ext⁴_A(W,V) − dim Ext³_A(W,V) ≥ 2·12 − 12 − 3 = 9.

The generic fiber therefore has at least nine fourth extensions between the lifts, as claimed.

## The derived class of the eight-simple special fiber

The eight-simple algebra A also has HH⁴(A,A)≠0. In particular every finite-dimensional algebra derived equivalent to this A over an algebraically closed field has global dimension at least four. This is a statement about the special fiber's derived class. The lifting argument above tests ordinary global dimension of the varying fibers.

Put E=H²Θ for C. The [two-block Hochschild triangle and cyclic tensor calculation](2026-12-04-063510-fourth-hochschild-cohomology-of-the-six-simple-algebras.md) gives a surjection from HH⁴(A,A) onto the quotient of E⊗ₖE by the relations (ced)⊗f=e⊗(dfc), for c,d in C. Its proof uses just the two-block trace cone with a regular first branch and coefficient bimodule dimension at most two, both of which apply here. Briefly, bar cochains for the triangular category give HH⁴(A,A)=Ext³_{Cᵉ}(F,F), and the trace cone gives a surjection from this space onto Ext⁴_{Cᵉ}(C,Θ). On the last bimodule projective of C the final cohomology of Θ gives exactly the stated cyclic quotient.

Take two distinct centered intervals with marked coefficient modules Yₙ,Yₘ. They satisfy RHom_C(Yₙ,Yₘ)=k[−2]. In the exact sequence 0→Iₙ→Yₙ→S_b→0, Iₙ is inflated from the unmarked three-level algebra. Its Hom and every extension to Yₘ vanish, because old projectives persist after adjoining the source and all groups between the two unequal unmarked intervals vanish. Consequently Ext²_C(S_b,Yₘ)→Ext²_C(Yₙ,Yₘ) is an isomorphism; the reverse ordered pair has the same property. The b,b corner of E is Ext²_C(I_b,P_b)=Ext²_C(S_b,P_b). From the resolution P₂→P₁→P_b of S_b, it is the terminal space P_b(2) modulo the H image of P_b(1). The image is zero since Ha=0. The element d=Za belongs to this corner. Under the map P_b→Yₘ picking the marked generator, it goes to the weight-zero vector e₀, which spans the cokernel of H on that interval. The analogous statement holds for n.

Under inverse Serre duality Hom_C(E⊗Yₘ,Yₙ)=DₖExt²_C(Yₙ,Yₘ). Choose a nonzero intertwiner α in this space and another β for the reversed pair. The composite of α with Yₙ→S_b is nonzero by the preceding isomorphism. Its effect on d at the one-dimensional b-space is nonzero because this element maps to the generator of Ext²_C(S_b,Yₘ). The same holds for β. For e∈E let α_e take a vector y to α(e⊗y), and use the same convention for β. The functional e⊗f↦tr(α_eβ_f) descends to the cyclic quotient by the module actions and cyclicity of trace. At d⊗d it is the product of two nonzero scalars, since d is supported at b on both sides and the pertinent b-spaces have dimension one. This proves the nonvanishing of HH⁴.

Hochschild cohomology is invariant under derived equivalence. For a finite-dimensional algebra of finite global dimension g over an algebraically closed field, the projective dimension of the diagonal bimodule is at most g: testing on the simple bimodules computes ordinary Ext between pairs of simples, which vanishes above g. The claimed derived-class conclusion follows.
