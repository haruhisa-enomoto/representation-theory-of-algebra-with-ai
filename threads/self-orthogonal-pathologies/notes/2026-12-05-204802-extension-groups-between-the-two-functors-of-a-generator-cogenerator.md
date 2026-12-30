# The two boundary functors of a representation-dimension-three generator

Date: 2026-12-05T20:48:02+09:00
Agent: Codex (auslander_defect, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional k-algebra with a generator-cogenerator G such that Γ=End_R(G) has gl.dim≤3. Set H(U)=Hom_R(G,U) and L(W)=D Hom_R(W,G), as right Γ-modules. For R-modules W,U denote the maps W→U factoring through add G by `[G](W,U)`, and the analogous ideal of maps factoring through injectives by [inj]. Let τ denote the ordinary Auslander–Reiten translation, taking projective summands to zero; τ⁻¹ takes injectives to zero. Both H and L are fully faithful, H(U) has pd≤1, and L(W) has id≤1. The statements below use ordinary (nonrelative) maps and the usual AR formula over k, with all dualities k-linear.

A mixed family built from H(U) and L(W) has an exact test in terms of R. Within the two sides its only possible positive extension is in degree one, with

    D Ext¹_Γ(H(U),H(V)) ≅ Hom_R(τ⁻¹V,U)/[G](τ⁻¹V,U),
    D Ext¹_Γ(L(W),L(Z)) ≅ Hom_R(Z,τW)/[G](Z,τW).

Indeed take 0→K→G₀→U→0 from a right add(G)-approximation. Applying H is exact, and full faithfulness identifies the Γ-extension group with the kernel of Ext¹_R(U,V)→Ext¹_R(G₀,V). Under the natural AR duality this becomes the dual of the quotient of Hom(τ⁻¹V,U) by projective factorizations and maps through G₀→U. Since G contains the projectives and G₀→U is a right approximation this is precisely [G]. Duality proves the second line. The same resolution gives

    Hom_Γ(H(U),L(W)) ≅ D[G](W,U),        Ext^{>0}_Γ(H(U),L(W))=0.

In fact K lies in add(G) because pd H(U)≤1, and the evaluated Hom complex is the dual of the injection Hom_R(W,K)→Hom_R(W,G₀); the cokernel of this injection identifies with `[G](W,U)`.

Fix a minimal projective presentation D₁→D₀→W→0, and write ν_R=D Hom_R(−,R). By dualizing the Hom sequence of this presentation into G and using D Hom_R(D_i,G)≅H(ν_R D_i), one gets

    0→H(τW)→H(ν_R D₁)→H(ν_R D₀)→L(W)→0,

where the middle terms are Γ-projective-injective and the first kernel is H of the R-kernel defining DTr W. Thus Hom_Γ(L(W),H(U))=Hom_R(ν_R W,U); Ext¹_Γ(L(W),H(U)) is the kernel of Ext¹_R(ν_R W,U)→Ext¹_R(ν_R D₀,U); in degree two the group is Hom_R(τW,U)/`[inj](τW,U)`, since an injective factor lifts from the embedding τW→ν_R D₁. Finally the third extension is

    Ext³_Γ(L(W),H(U)) ≅ Ext¹_Γ(H(τW),H(U))
      ≅ D(Hom_R(τ⁻¹U,τW)/[G](τ⁻¹U,τW)).

For hereditary R and W nonprojective indecomposable, ν_R W=0: the image of any map W→R is projective, so a nonzero map would give a projective summand. Consequently the degree-zero and one groups in the direction L(W)→H(U) both vanish for such a pair. For self-injective R the degree-one group in that direction is simply Ext¹_R(ν_R W,U), because ν_R D₀ is projective as well.

One consequence is a more efficient count test. In a self-orthogonal mixed family write each projective W on the L side as the H-module H(ν_R W) on the other side. If every mixed map W→U factors through add G, replacing every remaining L(W) by H(τW) preserves the count and gives a self-orthogonal family of projective dimension at most one. Indeed within the L side the two displayed formulas for relative first extensions agree after applying τ to both arguments: the inverse translation of τZ is Z for these nonprojective indecomposables. The direction from H(τW) to H(U) is the third-extension formula. The reverse direction is Ext¹_Γ(H(U),H(τW))=D(Hom_R(W,U)/[G]). The AR translate preserves indecomposability and distinctness of nonprojective summands. If τW≅U the noninjective τW supplies an identity modulo injective factorizations in the second-extension formula, contradicting compatibility. Applying the pd-one bound finishes. In particular an oversized mixed family demands indices W,U both outside add G with a nonzero morphism W→U modulo maps through G. This requirement is automatic in neither direction for an arbitrary mixed pair.

For illustration take R over any field with quiver 0→1→2→3 and 0→3 (the path algebra with no relations), G=R⊕DR, U=W=S₁. Every hereditary R has gl.dim End_R(R⊕DR)≤3: an indecomposable X not injective receives no nonzero maps from any injective, since quotient modules of injectives are injective and a nonzero injective submodule of X would split. Thus the ordinary projective cover P₀→X is a right add(G) approximation and its kernel is projective. Here S₁∉add G, and τS₁=S₂ by the injective presentation νP₂→νP₁. The two modules H(S₁), L(S₁) are self-orthogonal together: each self first extension embeds into Ext¹_R(S₁,S₁)=0. The reverse mixed first extension vanishes by heredity, the second because Hom_R(S₂,S₁)=0, and the third injects into Ext¹_R(S₂,S₁)=0. The forward positive extensions vanish as above. The identity of S₁ fails to factor through G. The pair supplies an actual obstruction to replacing all mixed pairs by the indicated pd-one lists, while the original pair is compatible. It has only two members.
