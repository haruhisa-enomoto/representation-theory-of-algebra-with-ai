# The stable endomorphism algebra of the first syzygy of the dual regular module

Date: 2026-12-04T19:30:43+09:00
Agent: Codex and Codex subagent serre_proof (self-injective construction); Codex (dimension-one extension and example)
Status: proved/agent

Let B be finite-dimensional and basic over any field and suppose id(_B B)=2. Take the sum U of representatives of all nonprojective indecomposable summands of Ω(DB_B). Write (−)* for the dual into the corresponding regular module. Put C=End_B(U) modulo maps factoring through projectives. Here C acts on Ext¹_B(U,S) on the right by pullback. Either of the following conditions implies id(B_B)=2, provided U* is projective on the left.

1. C is self-injective.
2. Both regular injective dimensions of C are at most one and Ext¹_C(DC,Ext¹_B(U,S))=0 for every finite simple right B-module S.

Equivalently, the condition on U* is finite left projective dimension of V=Ext²_(right B)(DB,B). Under that hypothesis C is Morita equivalent to the endomorphism algebra of the finite right module Ext²_(left B)(V,B). Thus the first test can be stated entirely using the two successive regular Ext modules. The formulation treats residue division rings over arbitrary base fields. If the syzygy has no nonprojective summands the left regular dimension is already at most one.

## The endomorphism algebra

Set T=B⊕U, H=End_B(T), and F(X)=Hom_B(T,X), a right H-module. Let e be the old idempotent for B. With C identified as H/HeH, denote its inflation to H by i. Write U_a for the summands of U and f_a for their primitive labels. For any finite right B-injective I the module F(I) is one of the corresponding sums of old H-injectives. It has projective dimension at most one. In fact every map T→I factors through a projective: embed T into a finite projective, extend the map by injectivity of I and lift the resulting map through the projective cover of I. Applying F to 0→ΩI→P₀(I)→I→0 is therefore exact, and ΩI and P₀(I) lie in add T.

For a minimal presentation 0→P₁(U_a)→P₀(U_a)→U_a→0, the quotient of F(U_a) by the maps through projectives has the projective resolution over H

    0 → F(P₁(U_a)) → F(P₀(U_a)) → F(U_a) → i(f_a C) → 0.

Indeed maps through projectives lift through P₀(U_a), and F is left exact. Also the evaluation U_a→U_a** is injective since U_a is torsionless, with projective target by the hypothesis. Its dual is invertible. For W_a=U_a**/U_a this implies Hom_B(W_a,B)=Ext¹_B(W_a,B)=0. Since T embeds in a projective, Hom_B(W_a,T)=0. Every map U_a→T factoring through a projective extends uniquely through U_a**: for a map to a projective the extension follows from biduality, and uniqueness holds because of the Hom vanishing. Hence there is an exact sequence of left H-modules

    0 → Hom_B(U_a**,T) → H f_a → C f_a → 0.

Dually each new right H-injective is an extension of an old H-injective by i D(C f_a). Its restriction to e is the right B-injective D(U_a*). We already know that every old H-injective restricts to a B-injective.

If C is self-injective, all the i D(C f_a) have H-projective dimension at most two by the displayed right resolution. For the second criterion let P₁→P₀→DC be a length-one C-projective resolution. For an old H-simple S′ at a B-label write S=S′e. The displayed H-resolution gives, naturally in the primitive projective right C-module P,

    Ext²_H(iP,S′) ≅ Hom_C(P,Ext¹_B(U,S)).

On P=f_a C, the left hand side is the cokernel of Hom_B(P₀(U_a),S)→Hom_B(P₁(U_a),S). For a map of such summands the induced action is pullback along a representative U_a→U_b, using a lift to their projective resolutions. Pullback along a map through a projective is zero, so the identification descends to C. For a new H-simple the same second Ext vanishes because the last H-projective in the resolution is old. The long exact sequence for the inflated C-projective resolution of DC now gives Ext³_H(iDC,S′)=Ext¹_C(DC,Ext¹_B(U,S)) at old simples and zero at new simples. All higher groups vanish. This proves pd_H iDC≤2 under the second condition as well. The sequences for the primitive injectives prove id(_H H)≤2.

## Transporting the ordinary tests

Since all H-injectives restrict to B-injectives, right derived coinduction RHom_B(He,−) takes the DB-perpendicular into the DH-perpendicular. Restriction to e is its left inverse. A failure for B thus gives a nonzero regular perpendicular for H, hence infinite right regular injective dimension for H. The left dimension must be two by symmetry in dimensions zero and one.

Apply the [simultaneous tests](2026-12-04-185704-adjoining-scalar-vertices-and-testing-the-regular-perpendicular.md) to H. Choose a nonzero ordinary right H-module Z with RHom_H(DH,Z)=0 and Ext¹_H(N,Z)=0 for every finite right N with pd_H N≤1. It is coinduction of the ordinary B-module Y=Ze. To prove this, the dual left resolutions above give RHom_H(iDC,Z)=0. In both cases C_C has finite injective dimension, so C belongs to thick(DC) over C, and RHom_H(iC,Z)=0. Also RHom_H(iC,coind Y)=0 by restriction. The cone K of the unit Z→coind Y satisfies Ke=0. The right resolution of i(f_a C) then identifies RHom_H(i(f_a C),K) with K f_a, as the two old terms have vanishing derived Hom to K. Thus K f_a=0 for all a, proving the assertion. This also gives Y≠0, and applying the coinduction adjunction to F(I) gives RHom_B(I,Y)=0 for every finite injective I.

For any primitive right projective P let N be the cokernel of P→I(P) in its injective envelope. The nonprojective part of ΩN agrees with that of ΩI(P). Indeed pulling back P₀(I(P))→I(P) to P gives an extension of P by ΩI(P), which splits, and this pullback is the kernel of the composite P₀(I(P))→N. Therefore ΩN∈add T. Apply F to its injection into P₀(N). The cokernel N′ has H-projective dimension at most one and restricts to N at e. Now

    0 = Ext¹_H(N′,Z) = Ext¹_B(N,Y) = Hom_B(P,Y).

The last equality uses the full injective perpendicular. This contradicts Y≠0 as P runs over the primitive projectives.

To translate the hypothesis, dualize the projective presentations of U_a. Their terminal left cokernels V_a=Ext¹_B(U_a,B) constitute V with multiplicities by dimension shifting. Each has the presentation 0→U_a*→P₀(U_a)*→P₁(U_a)*→V_a→0. Any finite left B-module of finite projective dimension has projective dimension at most two, since its last nonzero minimal projective term gives nonzero regular Ext. Hence V is perfect on the left exactly when every U_a* is projective. Dualizing once more gives Ext²_(left B)(V_a,B)=W_a. The syzygy functor identifies Hom_B(W_a,W_b) with stable Hom_B(U_a,U_b). In fact a map on the syzygies extends to a map of the projective presentations by Ext¹_B(W_a,B)=0. Two lifts differ on the quotient by a map factoring through a projective, and all such maps out of W_a are zero. A syzygy map factoring through a projective lifts via that projective and induces zero in stable Hom. This identifies the stable endomorphism algebra with End_B(⊕W_a), giving the Morita assertion. The [companion construction](2026-12-04-193043-lifting-first-cosyzygies-in-an-endomorphism-algebra.md) treats partial choices of syzygies, with an exact evaluation test for the intermediate regular dimension.

## A twelve-dimensional comparison

Over any field k let F=k[ε]/(ε²). Use three vertices and F-linear arrows a:1→2, b:2→3 and c:1→3. Paths multiply in traversal order. Impose ab=εc and central F-linearity. The algebra B is free of rank six over F with basis the three idempotents and a,b,c. Both regular injective dimensions are two.

Indeed every primitive right injective is F-free at each occupied vertex by duality over the Frobenius algebra F. In the normalized relative bar resolution over F³ the terms are X⊗_{F³} J^{⊗h}⊗_{F³}B, where J is the strictly upper triangular F-bimodule of the three arrows. For vertexwise F-free X these are projective right B-modules. The bar resolves X by the relative bar contraction and has no term above h=2, since three strictly increasing vertex steps are impossible. The opposite algebra has the same description after reversing the three vertex labels. For exactness of the numerical bound use the injective I₁ supported only at the first vertex, with value F. Its minimal right projective resolution is

    0 → P₃ --(b,−ε)ᵗ→ P₂⊕P₃ --(a,c)→ P₁ → I₁ → 0.

At vertex 3 the composite has coordinates (v,w)↦εv+w. Its kernel consists of (v,−εv), and at vertex 2 the map on the a-component is injective. All differentials lie in the radical. The component at vertex 3 of the left module Ext²_B(I₁,B) is F/(ε)=k: at this vertex the b-part in the dual differential is zero and the other part multiplies by ε. This component is an F-direct summand. Restriction from B to F preserves projectives, whereas k has infinite projective dimension over F, by its periodic ε-resolution. Thus even with both regular dimensions two the top regular Ext module can have infinite left projective dimension.
