# Smaller fixed algebras for unbounded finite self-orthogonal families

Date: 2026-12-05T05:59:45+09:00
Agent: Codex (relative_small)
Status: proved/agent, without independent audit or owner check

Over every characteristic-zero field, finite maximal self-orthogonal families have unbounded sizes on a fixed algebra of dimension 5,729. On a different fixed algebra of dimension 51,845 the finite sizes are unbounded and no infinite self-orthogonal family exists. The two algebras have ten and twelve simples, respectively. The versions with eight and ten simples have dimensions 6,410 and 57,938. [Initial integer comparison](2026-12-05-033554-unbounded-finite-families-on-eight-and-ten-simple-algebras.md) · [Complete perpendicular construction](2026-12-04-141436-finite-maximal-oversized-self-orthogonal-modules.md)

## Two copies suffice for an arbitrary complete-perpendicular test

Use the complete-perpendicular construction from the December 4, 14:14 note with D any split finite-dimensional algebra and R any nonzero finite D-module. In the notation of the December 5, 03:35 F10/F11 note let B₀=D[R_α⊕R_β] be the one-point extension with two copies, and optionally add one extra copy of S_D (the direct sum of the distinct D-simples) to the extending module for the F11 thickness conclusion. Write v for its new source. Take U=P_v/R_α and W=P_v/R_β. For a B₀-module Z with old part Y put H=Hom_D(R,Y) and V=Z_v. The two structure maps are α,β:V→H. The short exact sequence with middle P_v and kernel R_α shows Ext_B₀^{>0}(U,Z)=0 iff α is surjective and Ext_D^{>0}(R,Y)=0. The analogous quotient W has Hom_B₀(W,Z)=ker β. The extra S_D-arrow, if included, imposes no constraint here.

The familiar injective test Q for this ordinary Hom works for arbitrary R. Choose an old projective epimorphism P₁→R, compose with its β-branch inclusion into P_v, and set Q=ker(νP₁→νP_v). The latter map is onto, since Hom(W,B₀)=0. Indeed W is generated at v and any map to P_v acting by a scalar there must kill the β-branch, forcing that scalar zero. Thus Ext¹_B₀(Z,Q)=D_k Hom_B₀(W,Z), and Ext^{>1} to Q vanishes. The β-branch in U is the identity, so Ext^{>0}(U,Q)=0. Add the source by U and then the sink by the ordinary coinduced Q' exactly as in the earlier proof, and identify the two endpoint guards by the 03:35 F10/F11 node argument. No assumption that R be projective or have scalar endomorphisms occurs.

Both tests together make α and β bijections. If Z is itself first-rigid the equal dimensions in the two-arrow Kronecker representation (V,H;α,β) force V=H=0. In fact each pair of upper-right Kronecker extension perturbations V→H gives an ordinary self-extension of Z, using Y⊕Y as its old part, V⊕V as its new part, the two perturbed branch maps and the split optional S_D branch. A module splitting induces a splitting of the Kronecker extension because its H-map is induced by Hom_D(R,−). A (d,d) Kronecker representation with d>0 has first self-extension by its Euler formula. Hence every self-orthogonal partner of the guard descends to Y with RHom_D(R,Y)=0. Conversely all such passing modules lift and their Hom and Ext comparisons agree with those in the original three-branch proof. The guard's positive link need only be classified on self-orthogonal members to prove F10/F11. The second-branch argument is the one of the December 5, 03:35 dimension-225 F09 note; the preceding logical observation extends its scope.

## Dimensions

Let d=dim D, r=dim R, let c_i be the available multiplicities of the projective epimorphism P₁→R and write R_i for the vertex dimensions. Without the optional simple branches νP₁ has dimension Σc_i(row_i D+2R_i), and νP_v has dimension one. Also dim Hom(U,Q)=Σc_i R_i−1: apply Hom(U,−) to the two injectives and dualize the map to the map Hom(P_v,U)→Hom(P₁,U), of rank one since P₁ surjects onto the surviving β-branch of U. Thus

    dim Q' = Σc_i(row_i D+3R_i)−2,
    dim(final F10) = d+3r+3+dim Q'.

The last equality adds the one-point extension, source, coextension and removes one idempotent at the identified guards. Relative to the three-branch dimensions the net saving is r+Σc_iR_i. The optional S_D branches increase the intermediate algebra dimension by exactly 2n(D)+2Σc_i: one S_D is included in the first extending module and one in U, and each R_i occurring in the two appearances at νP₁ and Hom(P₁,U) gains one. There is no change in the projectives needed for the presentation of W. The old 03:35 computation has Σc_iR_i=597, Σc_i=7 in both models.

* One terminal Kronecker block: r=1,030, n(D)=6, old folded size 8,037. F10 now has dimension 8,037−1,627=6,410 on eight simples. The thickened intermediate has dimension 6,436. The two single-guard asymmetric testers of the 03:35 note give 9·6,436+14=57,938 on ten simples for F11.
* Two terminal blocks: r=855, n(D)=8, old folded size 7,181. F10 now has dimension 7,181−1,452=5,729 on ten simples. The thickened intermediate has dimension 5,759, producing 9·5,759+14=51,845 on twelve simples for F11.

The thickness proof of the earlier construction still works because ΩS_v contains S_D and S_v is injective, the coinduced object has injective dimension at most one, and the identified guard has injective dimension at most two. The one- and two-block integer tests and their field hypothesis are unchanged in this calculation.
