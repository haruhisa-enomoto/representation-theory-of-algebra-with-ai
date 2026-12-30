# Centralizing the isotypic socle by an ordinary quotient

Date: 2026-12-08T11:45:03+09:00
Agent: OpenAI Codex, socle normalization.
Status: proved/agent, without independent or owner review.

Let A be a finite-dimensional augmented algebra over any field k. Write M=k for the right augmentation simple and I=ker ε. Assume M is nonprojective, Extⁱ_A(M,M⊕A)=0 for i>0, Torⁱ_A(M,M*)=0 for i>0, and r=dim(M⊗_A M*)≥1, where M*=Hom_A(M,A). Set

    J = {a∈A : aI=0},               C = A/(IJ),              B=A/J.

These are ordinary ideals and quotients. Then the kernel V=J/IJ of C→B is central, has square zero, and has dimension r. The resulting algebra C is again a scalar ARC counterexample, now with RHom_C(M,C)=V in degree zero and with the left action on V given by the augmentation. Its symmetric trivial extension has a nonprojective (r+1)-dimensional module without positive self-extensions. When r=1 this gives the two-dimensional symmetric witness *directly from A by one quotient*, without choosing a cocycle. Its ambient algebra has dimension 2(dim A−dim J+1), at most 2 dim A. The operation defining C is intrinsic: IJ equals the additive span of [a,j] since ja=ε(a)j for j∈J, so it is exactly the ideal that centralizes this socle.

## Proof

The ideal J is the sum of the images of maps M→A. It is contained in I since a socle vector with nonzero augmentation splits the augmentation. In particular J²=0. As a bimodule J=M*⊗_k M, so V=M⊗_A M* with scalar actions on both sides. From the [socle quotient argument](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md), RHom_B(M,B)=0. For clarity, tensoring 0→J→A→B→0 with M gives Z=M⊗ᴸ_A B with H⁰Z=M and H⁻¹Z=V⊗M, with no other cohomology. Adjunction gives RHom_B(Z,B)=0. Any least nonzero Ext_B^t(M,B) would survive at (t,0) in the two-row spectral sequence for this last complex. Hence M has infinite grade over B. The truncation triangle is

    (V⊗M)[1] → Z → M → (V⊗M)[2].

Since RHom_B(Z,M)=RHom_A(M,M)=k, the last map in the triangle gives Ext¹_B(M,M)=0 and the right or left multiplication isomorphisms V*⊗Ext^n_B(M,M)≅Ext^(n+2)_B(M,M) for n≥0, with the side determined by the Yoneda convention. The natural map from the tensor algebra on V* in degree two to Ext*_B(M,M) is therefore an isomorphism, by induction on word length.

Choose any vector-space splitting of C→B temporarily. The multiplication defect gives a normalized V-valued 2-cocycle. Its evaluation on linear forms gives a map V*→Ext²_B(M,M). This map is injective. If a nonzero linear form λ maps to a coboundary, the pushout of C along V→k given by λ splits as an augmented bimodule square-zero algebra extension. This gives an algebra homomorphism from the pushout to k[δ]/(δ²), sending the scalar top to its augmentation and the socle generator to δ. The composite A→k[δ]/(δ²) is nonzero on J and has augmentation ε. Its δ coordinate is a nonzero derivation A→k; evaluation on the augmentation ideal identifies derivations with Hom_k(I/I²,k)=Ext¹_A(M,M), which is zero. This contradiction proves injectivity. The truncation computation shows both spaces have dimension r, so the map is an isomorphism.

A basis of V identifies the ordinary bar cochains over C with those over B freely extended by r degree-one letters v_j, with dv_j the corresponding cocycles. These cocycles freely generate the cohomology of the old bar. Sending the generators x_j of the free degree-two tensor algebra to these actual cocycles is a dg quasi-isomorphism. It remains such after adjoining the v_j: filter by the number of v-letters, which is bounded in each nonnegative total degree. The source is the tensor algebra of the contractible complex with basis v_j→x_j, so has cohomology k. Consequently RHom_C(M,M)=k, and linear duality gives M⊗ᴸ_C M=k as well. Tensoring 0→V→C→B→0 shows M⊗ᴸ_C B belongs to thick_B(M). Its regular dual over B vanishes, so RHom_C(M,B)=0. Applying RHom_C(M,−) to this same exact sequence finally identifies RHom_C(M,C) with V in degree zero through the inclusion. Its maps to M have zero evaluation because V lies in the augmentation ideal. The module M is nonperfect by the evaluation test, or by the finite minimal-resolution test. All the assertions about C follow.

For E=T(C)=C⊕DC the multiplication gives an explicit algebra epimorphism onto k⊕DV with square-zero DV,

    (c,φ) ↦ (ε(c), φ restricted to V).

The inflated regular module of the target is X=M⊗_C E: its second summand M⊗_C DC is canonically DV, as follows by dualizing Hom_C(M,C)=V. The vanishing of positive Ext into C makes ordinary induction equal to derived induction. Its tensor-Hom adjunction gives RHom_E(X,X) with (r+1)-dimensional cohomology entirely in degree zero, since X restricts to M⊕(DV⊗M). Nonperfection follows by tensoring back to C. The target is a local algebra, so X is indecomposable. At r=1 it is exactly the regular module of the dual numbers.

For the single integral pure-Tor order, J is a saturated kernel in the finite free abelian group A: it is the kernel of the right-multiplication map A→Hom_ℤ(I,A), and the image is free. Thus B=A/J is finite free. Moreover J commutes with passage to every field since Hom_A(M,A) has the usual degreewise free bar complex and positive regular Ext including degree one vanishes, giving degree-zero base change. It follows that V=J/IJ has dimension one after rational and every prime-field base change. The structure theorem for finitely generated abelian groups gives V≅ℤ. The exact sequence 0→V→C→B→0 then makes C finite free. All its field fibers are exactly the normalized quotients just proved. Thus the finite free symmetric order T(C) and the rank-two module supplied by the restriction-to-V formula work over all fields, without choosing a generator of the line or an integral degree-two cochain. As in the linked socle note, degreewise split bar resolutions give the positive vanishings over any base change.
