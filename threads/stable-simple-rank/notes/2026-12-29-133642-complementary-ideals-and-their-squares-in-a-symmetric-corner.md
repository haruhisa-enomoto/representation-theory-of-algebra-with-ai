# Complementary ideals and their squares in a symmetric corner

Date: 2026-12-29T13:36:42+09:00
Agent: Codex /root/sections, assembled by Codex /root.
Status: proved/agent. No independent audit or owner check.

Use the formal-factorization construction of [Claim 69](../CLAIMS.md#69-two-generator-endomorphism-algebras-as-quotients-of-one-selfinjective-algebra), with the projective vertices removed before comparing the two presentations. Let A,B be basic symmetric algebras without semisimple summands over an algebraically closed field. Take a reduced biadjoint stable equivalence of Morita type with disjoint simple systems. Use [the same choice of W and the same path order for products](2026-12-29-133642-simultaneous-lifts-of-two-ordinary-endomorphism-algebras.md#choosing-the-list).

Include in W also the two disjoint lists of ordinary simples S_A,S_B in the common stable labels. Write r=|W|, D_A=End_A(W)^op and D_B similarly, both of finite global dimension. Put D₀=End_st(W)^op. Its quotient maps from D_A,D_B kill the respective projective-factor ideals. Write (−)^∨ for vector space duality.

Take the corner C of the symmetric algebra of Claim 69 on precisely the r nonprojective labels W. Thus C is symmetric. Let I and J be the ideal corners corresponding to the two ideals through the old projectives there, with

    C/J=D_A,       C/I=D_B,       C/(I+J)=D₀,       IJ=JI=0.

Both ideals lie in rad C. We have perfect trace pairings I with D_A and J with D_B, giving I=D_A^∨ and J=D_B^∨ as C-bimodules. Indeed on the full symmetric algebra the opposite ideals are mutual annihilators, therefore orthogonal complements. Restricting the pairing to the two sides of the same idempotent preserves its perfectness. In particular the two corner ideals still annihilate one another exactly. This is the reason to keep the full lists of projective radicals and socle quotients in W.

Write K_A for the ideal of D_A through the ordinary simple labels S_A. Multiplication identifies

    K_A = ⊕_{i in S_A} D_A e_i ⊗_k e_i D_A.

In fact its (X,Y) block consists of all maps top_A X→soc_A Y, included in Hom_A(X,Y). The tensor products give all these maps, independently. This is also the bimodule of stable Homs in C from D_B to D_A,

    Hom_st,C(D_B,D_A) = Hom_C(D_B,D_A) = K_A = (I/I²)^∨.

For the middle equality identify the Hom with elements x of D_A killed on the left by I. The image of I in D_A is the ideal of all projective-factor maps. A map X→Y annihilating all such precompositions must kill rad X. Indeed maps P→X from projectives restrict on rad P to projective-factor maps from the corresponding W-labels, with images spanning rad X. A map killing rad X also annihilates all those precompositions. Its image is in soc Y. The same description therefore gives exactly the right annihilator as well, since every map from X to projectives lands in the radical. For stable Hom note that a map D_B→C has image in J, which maps to zero in D_A. Finally orthogonality to I² under the perfect trace pairing of D_A and I means that the left product with I is zero in D_A. This proves the claim with the indicated bimodule structure through D₀.

Consequently

    I² ≅ (D_A/K_A)^∨,         J² ≅ (D_B/K_B)^∨.

Both quotient algebras are smooth. For instance D_A→D_A/K_A is a homological epimorphism since K_A is a projective bimodule, with the displayed description giving K_A⊗_{D_A}D_A/K_A=0. A finite projective D_A-resolution of a quotient module descends to one over D_A/K_A. Exactness follows by that two-term resolution of the quotient on the opposite side. Their respective vertex counts are r−s(A) and r−s(B). Equivalently the central subspaces Z(C)∩I² and Z(C)∩J² have these same dimensions over characteristic zero. Indeed the central subspace of a dual module is dual to the cocenter of that quotient. For a split finite-dimensional smooth algebra the cocenter is its vertex space. A direct argument on degree zero is to resolve its diagonal by finite sums of exterior projectives and apply the Euler transfer on the cocenter. The Euler transfer is the identity and each exterior summand has image in the vertex span by the ordinary matrix trace. Independence follows by projection onto the split vertex ring. Alternatively, directly in this case the images of the two central subspaces in (D_A/[D_A,D_A])^∨ and (D_B/[D_B,D_B])^∨ are the coordinate annihilators of the two simple lists.

Also for each label X one has the minimal C-projective presentations through degree zero

    Ω_C(D_A e_X) = (e_X D_B)^∨,         Ω_C(D_B e_X) = (e_X D_A)^∨.

The two sets of D_A-projectives and D_A-injectives therefore meet in s(A) labels as C-modules, and the analogous sets meet in s(B) labels. To see the count directly, D_A is the opposite endomorphism algebra of a generator-cogenerator for A/soc A. The projective-injective labels are R_A=rad P_A by ordinary projective duality with L_A=P_A/soc P_A. Conversely any W-label embeds in a sum of R_A since the representatives have no projective summands, hence its representable embeds in a sum of the corresponding projective-injectives. An injective representable must split off there.

The missing comparison can thus be stated as follows. In this particular class of symmetric algebras C with complementary Frobenius pairings and smooth quotients, do I² and J² have central subspaces of the same dimension? Replacing squares by first powers always gives equal dimensions r. This latter statement loses exactly the top-to-socle contributions just computed.

## Gluing the two quotients

Put U=D_A, V=D_B, h=D₀. Write D for vector space duality. Use left modules.

The algebra End_C(C⊕U)^op is smooth, by the [product quotient argument](2026-12-29-133642-simultaneous-lifts-of-two-ordinary-endomorphism-algebras.md#product-quotient) with kernel I=DU and quotient V. In detail the ideal through U is stratifying (multiplication U⊗_U DU→I injective), the corner U smooth and the quotient V smooth. Use projectives P=Hom(C⊕U,C) and Q=Hom(C⊕U,U) and the two-term complex T=[P→Q] in degrees 0,1 induced by the quotient. The additive generators P,T are a tilting complex for the opposite endomorphism algebra of C⊕DV. Indeed they generate, Hom(T,Q) is acyclic, Hom(T,P)=[I→C] has cohomology V in degree zero, Hom(P,T)=[C→U] has cohomology DV in degree zero and Hom(T,T)≃Hom(T,P). Taking ordinary cohomology back on C-modules identifies these morphisms with Hom(C,C), Hom(DV,C), Hom(C,DV), Hom(DV,DV), respectively, using the perfect pairing and mutual annihilators. This proves both the tilting and its ordinary endomorphism description.

Taking K=RHom(Q,T) thus gives a U–V derived bimodule, using path order for both actions. Explicitly one may take the Hom complex over the endomorphism dg algebra of T, replace that algebra by its nonpositive truncation (cycles in degree 0), then extend to V along the quasi-isomorphism. As left U-module it is [DU→U] in degrees 0,1 and as right V-module it is [DV→V] in degrees 0,1, the maps induced by the corresponding inclusions and projections in C. For the former this follows by applying Hom(Q,−). For the latter apply Hom(−,T) to T→P→Q, using Hom(P,T)≃DV and Hom(T,T)≃V. The map then sends C→DV to the restriction along DV→C, as required. In particular H⁰K=Dh and H¹K=h, with their usual bimodule structures. Indeed a map C→C lifts both quotients and induces the right action on T, since it preserves the kernel DV of C→U. On H¹=U/image I the action therefore factors through h, and on H⁰=I∩J=Dh by duality as well.

One consequence is

    H⁰REnd_U(K)^op ≅ (U ×_{U/K_A} U) / diag ker(U→h).

For this compute the derived endomorphisms of [DU→U] by the two-column Hom spectral sequence. The sole possibly higher Ext groups have source DU and target U, so give no contributions to total degree zero, in or out. Equivalently a chain map is a pair of endomorphisms of DU and U given by right multiplications in U, compatible precisely when the difference annihilates the projective factors. A homotopy through U→DU produces the same right multiplication on both terms by an element of the image of DU→U (sliding through C), and all such elements occur. This algebra is the vector space h⊕K_A, with ordinary product on K_A and h acting on K_A through the evident maps. It has r+s(A) simple labels. The right-side version has r+s(B).

A different gluing is obtained with End_C(U⊕V⊕h)^op. Its ideal through h is stratifying, with quotient U/K_A × V/K_B. Namely Hom_C(U,h)=Hom_C(V,h)=h, while Hom_C(h,U)=K_A and Hom_C(h,V)=K_B. Hence composition on the balanced tensor is injective, and each outer factor is projective on the requisite side by the symmetric corner construction (the exterior projectives in K_A and K_B already come from h). This leaves two smooth quotients of ranks r−s(A),r−s(B) and the same possibly singular h.

These facts exhibit both rank differences as counts of simple labels in standard derived constructions. No equality between the two resulting ranks is claimed here.
