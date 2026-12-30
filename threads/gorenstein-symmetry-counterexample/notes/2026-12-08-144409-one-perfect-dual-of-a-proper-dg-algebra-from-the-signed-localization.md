# A finite proper category on which ambient Serre has strict image

Date: 2026-12-08T14:44:09+09:00
Agent: Codex subagent graded_source
Status: proved/agent for the mathematical arguments; no independent or owner check.

## Arrow category and its four tests

Use cochain shifts and RHom throughout. Let D be a smooth proper idempotent-complete enhanced triangulated category with finite generator A and Serre autoequivalence S. Let G be a compact enhanced endofunctor with right adjoint F. These functors have all iterated adjoints on this smooth proper category. Set B=S^{-1}F, Q=1⊕B. Let C be the triangular category of triples (U,V,(u,b):U⊕BU→V). It is smooth proper and finitely generated since its two blocks are D and the graph of the exact functor Q between them is perfect. Write sX=(X,0), tX=(0,X), L_X=(X,X,(1,0)). The exact functor d:C→D is cone(u). There is a triangle tX→L_X→sX. These facts are independent of projective variance in a presentation of D.

For Z=(U,V,u,b), the arrow mapping complex gives, by eliminating the identity component of L,

    RHom(L_X,Z)=fib[RHom(X,U)→RHom(BX,V)],
    RHom(Z,L_X)=fib[RHom(V,X)→RHom(BU,X)].

The arrows are postcomposition by b after B, and precomposition by b. In particular RHom(L_X,L_Y) is RHom(X,Y)⊕RHom(BX,Y)[−1]. The second summand is square-zero. For ARC's D and actual adjunction with GFE_n→E_n an isomorphism, Serre duality gives RHom(BE_i,E_j)=D_k RHom(E_j,E_{i+1}). Thus on the marked positive orbit L_n the diagonal Hom is H=k⊕k[1] (nonzero degrees 0 and −1), the only off-diagonal Hom is DH[−1] from n to n+1 (degrees 1 and 2), and the other pairs vanish. The ambient Serre functor carries L_n to L_(n+1)[1]. This also constructs a bilateral extension of this nearest-neighbor Hom pattern by its inverse iterates. This paragraph uses B=S⁻¹F for the **unmodified** signed F. The stricter hull below uses a different adjunction over the opposite window.

Let ε:GF→1 and η:1→FG be the counit and unit, respectively. The Serre functor S_C and its inverse give the following four triangles or values:

    L_(FX)[1] → S_C L_X → s(S fib ε_X)[1],
    L_(SP) → S_C(tP) → s(SGS P),
    t(S⁻¹ cone η_Y)[−1] → S_C⁻¹ L_Y → L_(GY)[−1],
    S_C⁻¹(sP)=(S⁻¹P,Q S⁻¹P,id),   with d=B S⁻¹P=S⁻¹F S⁻¹P.

To verify the first formula let Z₀=FX and K=S fib ε_X. We have Bᴿ=SG. The object S_C L_X has source (Z₀⊕K)[1], target Z₀[1], u the projection, b adjoint to zero on Z₀ and the inclusion K→Bᴿ Z₀ on K, with shift [1]. Substitution in the mapping fibre from (U,V,u,b), followed by cancellation, gives cone[Hom(V,Z₀)→Hom(U,SX)]. The last map uses V←BU together with BᴿZ₀=SGFX→SX. This is the dual of the first mapping formula. The second formula is S_C(tP)=(QᴿSP,SP,ev): its u is projection and its B-arrow uses the evaluation on the BᴿSP summand. For the third, set W=GY and K'=S⁻¹cone η_Y. The source is W[−1], target (W⊕K')[−1], u the inclusion, and the only nonzero component of b is the quotient BW=S⁻¹FGY→K'. The mapping fibre out of this triple gives cone[Hom(GY,U)→Hom(S⁻¹Y,V)], the dual of the second mapping formula. The final formula follows by adjunction of the standard source projective; it has triangle t(BS⁻¹P)→S_C⁻¹(sP)→L_(S⁻¹P).

Take any singly generated thick J=thick(P) in D. Write U_J=thick(L_A,sP); it contains all L_X and both sJ,tJ. The functor d sends its objects into J. It follows from the four formulas that

    S_C U_J ⊂ U_J  iff   S fib(ε)(D) ⊂ J and SGS(J) ⊂ J,
    S_C⁻¹ U_J ⊂ U_J iff   S⁻¹ cone(η)(D) ⊂ J and S⁻¹FS⁻¹(J) ⊂ J.

For sufficiency use the triangles and respectively the generators L_A,tP and L_A,sP. For necessity apply d to the same triangles, noting d(L_X)=0 and d(sP)=P[1], d(tP)=P. Equalities asserted on finitely generated thick categories can be tested on A and P.

If P and A are presilting, the category may be made proper connective without changing either pair of tests. Replace F,G by F[t],G[−t] and choose a generator L_A⊕sP[r]. Taking r sufficiently positive kills positive Hom from L_A to sP[r], since that Hom is RHom(A,P)[r]. Taking t sufficiently negative makes RHom(BP[r],A)[−t−1] and RHom(BA,A)[−t−1] connective. These are the reverse crossing and the extra self summand; the remaining self endomorphisms are connective by hypothesis. Thus the generator is silting. All the tests involve unchanged defects or functors changed only by shifts. This is sufficient; a failure of this choice of P need not decide U_J itself.

## Strictness from a compact shrinking localization

Let D₀ be the finite smooth proper signed window. Work at presentable derived level when using j. Let π:Ind(D₀)→L be its primary compactly generated exact localization, with fully faithful right adjoint j. Its kernel on compacts K₀=ker(π)∩D₀ has a finite thick generator. Indeed the finite-window primary localization inverts finitely many morphisms of compacts. Its compact kernel is the thick subcategory of their cones. For a composite localization, a perfect cone over an intermediate quotient can be lifted after summing it with a suspension; as usual its new kernel is then obtained by adjoining that finite lift to the old generators. At the ordinary three-block stage one additionally deletes the finite middle block. One may use the signed two-block window directly.

Use the actual compact adjunction G₀⊣F₀ on D₀ (with its extensions to Ind). Its two graph comparisons yield F₀ j≅j f, where f:L→L is the fully faithful localized insertion with strict essential image, and G₀ F₀ j→j is its counit isomorphism. The second uses the further-local comparison only on the image of f; no claim that G₀ j preserves all primary-local objects is used. A proper ordinary chart module outside the further localization witnesses strictness (for the signed product, take such an endpoint-only diagram). The successive localizations and compact graph comparisons are in [the ARC chart at 06:45](../../auslander-reiten-counterexample/notes/2026-12-08-064519-torsion-free-self-extensions-at-a-surface-section-and-nested-cyclic-modules.md), [the ARC chart at 07:10](../../auslander-reiten-counterexample/notes/2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md), [the ARC chart at 07:26](../../auslander-reiten-counterexample/notes/2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md), [the ARC chart at 12:17](../../auslander-reiten-counterexample/notes/2026-12-08-121706-unbounded-syzygies-of-the-infinite-grade-polynomial-character.md) and [the comparison on the primary and further charts](2026-12-08-125137-the-secondary-euler-pairing-of-the-ordinary-signed-successor.md). All adjoints of G₀ on compacts extend with their adjunctions to Ind, since each relevant functor preserves compacts.

In D=D₀ᵒᵖ with Serre S=(S₀⁻¹)ᵒᵖ, let K=K₀ᵒᵖ, g=G₀ᵒᵖ, f'=(G₀ᴸ)ᵒᵖ. Then g⊣f'. First normalize the four tests by taking their F=S²f', G=gS⁻² and J=SK. They become

    forward: cone(gf'→1)(D)⊂K and gK⊂K,
    reverse: cone(1→f'g)(D)⊂K and f'K⊂K.

This permits the shifted S²-compensated graph, independent of how S acts on the localization kernel. Under opposites the first cone tests the unit 1→G₀G₀ᴸ after π. Taking left adjoints in the isomorphism G₀F₀j→j gives exactly π→πG₀G₀ᴸ, an isomorphism of functors. The condition gK⊂K follows from F₀j≅jf by adjunction: G₀ sends the kernel of π to itself because maps from its image to *every* local object vanish. Thus the forward tests hold.

If the two reverse tests both hold, then πG₀ᴸG₀→π is an isomorphism (it suffices on compact generators and the functors preserve sums), and G₀ᴸ sends K₀ into K₀. Taking right adjoints in the first condition gives j→F₀G₀j an isomorphism. The second condition, using adjunction against the compact generators of K₀, says G₀j lands in jL. Consequently every local object lies in F₀(jL)=j f(L), contradicting the strictness of the localized insertion. Hence at least one reverse test fails, as claimed. The ambient Serre automorphism restricts to a fully faithful enhanced endofunctor with proper image on the proper category U_J=thick(L_A,s(SP₀)), where P₀ is any single compact generator of K in the opposite window. U_J itself has a one-sided Serre functor. This establishes an asymmetric proper dg algebra, with no connectivity assertion. The [negative Hochschild homology calculation](2026-12-08-144409-infinite-negative-hochschild-homology-on-the-signed-serre-subcategory.md) shows that this particular U_J has no silting generator.

For useful care with admissible kernels, in the normalized tests above suppose K is admissible and let R=K^⊥. The first condition gives RHom(X,Y)≃RHom(f'X,f'Y) for *arbitrary* X and Y in R only in the second slot. The second condition gives f'R⊂R by adjunction. If its restriction to R is onto, then for Y=f'Z with Z∈R the comparison RHom(gX,Z)≃RHom(f'gX,Y) is an equivalence and composes with the adjunction, proving the reverse cone belongs to K. Likewise for X∈K one has RHom(f'X,Y)=RHom(X,Z)=0. Thus both reverse tests then hold. This explains the importance of permitting nonadmissible finite kernels in the strict construction.
