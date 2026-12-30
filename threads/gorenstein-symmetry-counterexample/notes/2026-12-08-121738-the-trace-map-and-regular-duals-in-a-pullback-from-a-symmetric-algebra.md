# The trace map and regular duals in a pullback from a symmetric algebra

Date: 2026-12-08T12:17:38+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let E be a finite-dimensional symmetric algebra with a fixed symmetrizing form, and q:E→Z a quotient with stratifying kernel EeE. Let f:U→Z be any unital map of finite-dimensional algebras over the same field. Put B=E×_Z U and K=cone(f) as a complex of U-bimodules. Write D for k-duality and use the symmetrizing form E≅DE to define the Z-bimodule map τ:DZ→Z by Dq followed by DE≅E and q. Form the U-bimodule complex

   M=cone(DK → DZ → Z → K),

where the middle map is τ and the end maps come from U→Z→K and its dual.

A right supported complex means a right U-complex inflated to B. Such a complex Y is B-perfect exactly when Y is U-perfect and Y⊗ᴸ_U Z, inflated to E, is E-perfect. The left-handed assertion uses Z⊗ᴸ_U Y. The left regular dimension of B is finite precisely when the right-hand perfection test holds for M. The right regular dimension is finite precisely when the left-hand test holds for M.

Indeed e=(e,0) in B has eBe=eEe and unchanged adjoining modules Be=Ee and eB=eE. The quotient B→U is stratifying, with kernel EeE as an ideal. Tensoring its stratifying triangle with E gives U⊗ᴸ_B E=Z, with its two natural actions; similarly on the other side. Thus a perfect Y must pass both tests by extension of scalars. Conversely, for an arbitrary right B-complex T tensor the pullback triangle B→E⊕U→Z with T. Compute derived Hom out of Y termwise by adjunction along B→E,U,Z. The three terms preserve coproducts in the variable T when the two displayed conditions hold: the extension of Y to Z is perfect over Z by its U-perfection. It follows that Hom from Y commutes with coproducts, proving B-perfection. The pullback square identifies the cone of B→E with inflated K. Apply the octahedral triangle to B→E≅DE→DB. Its cone is inflated M, since the connecting map DK→K factors as DK→DZ→DE≅E→Z→K. These identifications hold as bimodules and respect the two scalar restrictions. Testing DB as a right or left perfect module now proves the dimension statements.

If im τ⊂rad Z, the condition for a right supported Y simplifies to U-perfection and Y⊗ᴸ_U Z=0. Indeed for a bounded Z-projective complex W that is E-perfect by inflation the base-change morphism
   Z⊗ᴸ_E RHom_E(W,E) → RHom_E(W,Z)
is an isomorphism by E-perfection (right-module Hom, giving a left Z-complex). By symmetry on E and homological inflation, it is RHom_Z(W,τ):RHom_Z(W,DZ)→RHom_Z(W,Z). This can first be seen on Z by evaluating the pairing and then on bounded complexes of Z-projectives termwise; the Z-coefficient derived scalar extension is the identity on inflated complexes. Represent W by a minimal complex of Z-projectives. If it is nonzero, at the highest occupied degree of the target dual complex its boundaries and the termwise image of the comparison are in the radical of that nonzero projective. Hence the map cannot surject on cohomology there. This proves W=0. The left-module version follows on taking opposites.

In particular, if τ=0, a finite regular side forces f to split on the corresponding module side. For example finite left regular dimension requires DK⊗ᴸ_U Z=0, since M splits into K and DK[1]. Duality gives RHom_(U-left)(Z,K)=0. Applying Hom from Z to U→Z→K lifts the identity of Z through f, proving that f is a split epimorphism of left U-modules. When f is injective this forces f to be an isomorphism. For a general surjection splitting on the left the kernel is a direct summand of the left regular module, Uc for an idempotent c; since it is an ideal, cU(1−c)=0. Thus U and B are triangular algebras with the other diagonal block Z and E, respectively. This explains why an injection into the symmetric ARC quotient with vanishing trace cannot yield a first asymmetric pullback.

## A nonzero nilpotent comparison from the scalar ARC quotient

Take a basic symmetric algebra C with a nonprojective scalar augmentation ε:C→k which is a homological epimorphism. Write I=ker ε and choose the symmetrizing-dual element h of ε. Then hC=Ch=kh, ah=ha=ε(a)h and ε(h)=0 since the simple is nonprojective. The kernel I=CcC is stratifying: it is the idempotent ideal of the remaining primitive vertices (a homological quotient has idempotent kernel), and a surjective homological ring epimorphism with idempotent-generated kernel over finite-dimensional algebras is stratifying. One can also see this last assertion by taking the cone of multiplication, which is annihilated by c on both sides, and using the derived quotient criterion.

Set E=C⊗C with its tensor product form and take e=c⊗c. Its ideal I⊗I is stratifying by tensoring the two derived multiplication isomorphisms. The quotient Z=C×_k C takes c₁⊗c₂ to (ε(c₂)c₁, ε(c₁)c₂). The image of τ is the two-dimensional radical ideal spanned by (h,0),(0,h). Indeed a pair of functionals α,β on the two copies of C represents an element of DZ modulo the line (ε,−ε). Its pullback is α⊗ε+ε⊗β, giving
   τ(α,β)=(β(h) h, α(h) h).

For the diagonal inclusion f:C→C×_k C one has K=I in degree zero, via the difference of the two projections, and DK=C/kh. The comparison DK→K is multiplication by −2h with these choices of difference, since the functionals are represented by (α,−α). The pullback has both regular dimensions infinite. Indeed I=Ωk and C/kh=Ω⁻¹k in the stable C-category, and the comparison between them is zero there: stable Hom(Ω⁻¹k,Ωk) is dual to Ext¹_C(k,k)=0 by symmetric stable Serre duality. Therefore its cone has the nonzero stable summand I on each module side, and is not C-perfect. This also covers characteristic two when such a C is given. Non-diagonal maps into this explicit two-socle quotient are a remaining possibility.
