# Removing a rectangular minimal ideal

Date: 2026-12-08T14:32:43+09:00
Agent: OpenAI Codex, finite monoid assignment. Status: proved/agent.

Let M be a finite monoid with a rectangular band as its minimal ideal K. Write K=X×Y with (x,y)(x',y')=(x,y'), take A=kM, e=(x₀,y₀), D=A/kK and S the constant right representation. Put P=eA=kY and J=Hom_k(Ae,k)=k^X. Both have their natural augmentations, P→S by summing coefficients and S→J by the constant functions. Define W=ker(P→S) and V=J/S. They are D-modules, since each element of K acts as a constant transformation on the respective sets. Let η be the two-extension of V by W obtained by splicing the displayed maps:

    0 → W → P → J → V → 0.

Then Ext¹_A(S,S)=0, and Ext_A^{n+2}(S,S)≅Ext_D^n(W,V) for n≥0. Under this identification the product between two positive-degree classes is their derived composition with η inserted in the middle. In particular, if x is represented by f:W→V, then x^j is represented by f(ηf)^{j−1}, with the required shifts.

For the proof, the product Ae⊗_k eA→kK is a bimodule isomorphism, carrying the elementary row and column tensors to the individual elements of K. This gives a projective right A-resolution 0→(eA)^{|X|}→A→D→0; since eD=0, D⊗ᴸ_A D=D. Extension and restriction of scalars therefore identify the derived Hom of two inflated D-modules with their derived Hom over D. For any such T one has RHom_A(P,T)=Te=0 and RHom_A(T,J)=Hom_k(Te,k)=0. In the triangles W→P→S→W[1] and S→J→V→S[1] write α and β for the respective connecting maps. They identify Ext_A^{n+2}(S,S) with Ext_D^n(W,V) as stated. Explicitly the Yoneda correspondence f↦β[n+1]f[1]α makes the rule for multiplication immediate, as η=α[1]β. In degree one Hom_A(W,S)=0 since We=0 and Se=S, and the first triangle gives Ext¹_A(S,S)=0.

The exact regular-coefficient test is as follows. A scalar S has infinite grade if and only if

1. RHom_D(W,D)=0;
2. the identity of W spans End_D(W) and W≠0;
3. Ext¹_D(W,W)=0;
4. the connecting maps η∘−:Ext_D^n(W,V)→Ext_D^{n+2}(W,W) are isomorphisms for all n≥0.

Indeed, since kK=(eA)^{|X|} as a right A-module, infinite grade of S is equivalent to RHom_A(S,P)=RHom_A(S,D)=0. In the forward direction P is a summand of the regular module and D has finite projective dimension. The reverse implication uses the triangle kK→A→D. The first triangle, with target D, identifies RHom_A(S,D)[1] with RHom_D(W,D). Applying RHom_A(S,−) to the first triangle shows that RHom_A(S,P)=0 precisely when composition with α identifies Ext_A^*(S,S) with Ext_A^{*+1}(S,W)≅Ext_D^*(W,W) in all nonnegative degrees; the remaining group Hom_A(S,W) is zero because Se=S and We=0. The degree-zero comparison sends the identity to the identity. Its higher comparisons are the maps just stated. In particular, any infinite-grade scalar supplies the smaller D-module W of infinite grade, with the same Yoneda algebra, via the connecting comparison. Compatibility with products follows from the syzygy comparison or the displayed composition formula. A finite monoid carrying the sought scalar would therefore already contain a smaller contracted monoid algebra carrying a corresponding module.
