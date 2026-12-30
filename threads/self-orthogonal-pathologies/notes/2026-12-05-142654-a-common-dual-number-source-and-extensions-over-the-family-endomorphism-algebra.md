# A common dual-number source in a triangular algebra

Date: 2026-12-05T14:26:54+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be an ordinary triangular gluing of finite-dimensional hereditary algebras H and J over a field k, with crossing functor F given by tensor product. Write Mᵢ=(X,Yᵢ,fᵢ) for r≥3 ordinary modules with the same source X, and put M=⊕Mᵢ. Assume End_H(X)=D=k[t]/(t²) and Ext¹_H(X,X)≠0. Assume source restriction identifies each End_A(Mᵢ) with k·1 and each Hom_A(Mᵢ,Mⱼ) for i≠j with k·t in D. The endomorphism algebra E=End_A(M) is then the radical-square-zero algebra of the complete directed graph on r vertices with one arrow for each ordered pair of distinct vertices. Normalize each arrow by restriction to t.

**Theorem.** If M is self-orthogonal, the target restriction Y=⊕Yᵢ has infinite injective dimension as a left E-module, where E acts by the target components of the endomorphisms of M. In particular a target on which all vertex evaluations have finite injective dimension over E cannot work. More precisely, for every i the E-module Ext¹_J(ker fᵢ,Y) is a direct summand of R⊗_D Ext¹_H(X,X), where R has fiber D at each E-vertex, each arrow acts by t, and its right D-action is ordinary multiplication. When H is an h-arrow Kronecker algebra and X has arrows (1,t,0,…,0) on the two copies of D, this last tensor product is R to the power 2h−3.

### The comparison as a module over E

Write Kᵢ=ker fᵢ, Qᵢ=coker fᵢ and Tᵢ=Tor₁ of the crossing bimodule against X. In the triangle from the derived induced source on X to Mᵢ, the cone is supported wholly on J. There it is Lᵢ=Cone(FᴸX→Yᵢ), which splits as Qᵢ⊕Kᵢ[1]⊕Tᵢ[2] by heredity. For each fixed i choose this splitting once, before applying RHom_J(−,Y). Thus the ensuing direct summands respect the E-action on Y. Derived adjunction gives the triangle

    RHom_J(Lᵢ,Y) → RHom_A(Mᵢ,M) → RHom_H(X,⊕ᵣX) → RHom_J(Lᵢ,Y)[1].

In degree zero the source restriction in this triangle is the inclusion Pᵢ=Eeᵢ↪R. At vertex i its image in D is k·1 and at the other vertices it is k·t. The quotient is the indecomposable injective Iᵢ=Dₖ(eᵢE), with one socle vector at i and one top vector at each other vertex mapping into that socle. The notation Dₖ denotes the k-linear dual.

Self-orthogonality now gives the following isomorphisms of left E-modules:

    Hom_J(Kᵢ,Y) ⊕ Ext¹_J(Qᵢ,Y) ≅ Iᵢ,
    Ext¹_J(Kᵢ,Y) ⊕ Hom_J(Tᵢ,Y) ≅ R⊗_D Ext¹_H(X,X),
    Ext¹_J(Tᵢ,Y) = 0.

Indeed the degree-one source group is Ext¹_H(X,⊕ᵣX), with postcomposition by t on every off-diagonal arrow. This is exactly the tensor expression, using the postcomposition D-action on Ext¹_H(X,X).

If Y had finite injective dimension over E, so would Hom_J(P,Y) for every projective J-module P, as a direct summand of a finite sum of Y. Compute Hom_J(Kᵢ,Y) and its first Ext by the length-one projective resolution of Kᵢ. Its Hom kernel is an injective E-module by the first comparison. Both middle terms have finite E-injective dimension, hence so does its final cokernel Ext¹_J(Kᵢ,Y), by the two short exact sequences. The corresponding differential for Tᵢ is onto by the third comparison, so its kernel Hom_J(Tᵢ,Y) also has finite E-injective dimension.

Every finite nonzero D-module is a sum of copies of D and k. The corresponding E-modules R and U=R⊗_D k both have infinite injective dimension. Indeed U is the sum of all simples. Its injective envelope has quotient U to the power r−1. The socle of R is another copy of U, and the injective envelope of R has quotient U to the power r−2. To see the latter, each simple occurs once in the socle, every target of an arrow in the envelope belongs to that socle, and the dimension of the quotient at each vertex is r−2. Successive injective envelopes of these semisimple quotients therefore never terminate. Since Ext¹_H(X,X)≠0, the second comparison contradicts finite injective dimension of Y.

For the stated Kronecker X, normalize the first arrow to the identity in the hereditary vertex–arrow complex. For each of the h−2 zero arrows the cokernel has a copy of Endₖ(D), free of rank two under left multiplication by D. For the arrow t the cokernel is Endₖ(D)/[t,Endₖ(D)], free of rank one over D. For instance, multiplication by t on the quotient takes the class of the map t↦1, 1↦0 to the nonzero class of the projection onto k·t. The commutator space has codimension two, by the centralizer of t. This gives rank 2h−3 in every characteristic.

### Four vertices with one-dimensional Hom spaces

Here is a candidate with singular Cartan matrix for the generated parts, to which the theorem applies. Let B be a second copy of the radical-square-zero complete graph algebra on r vertices. Give its module W the vectors aₗ,bₗ at each vertex l, with each arrow l→p sending aₗ to bₚ and killing bₗ. The map t taking aₗ to bₗ and bₗ to zero commutes with B. Encode W over a hereditary Kronecker algebra J by putting its underlying vector space at both ends. Use an identity arrow together with the vertex projections and arrow actions of B. This encoding preserves Hom, since commuting with these matrices is precisely B-linearity.

The submodule Kᵢ spanned by aᵢ and all bₗ with l≠i is the B-projective at i. Its quotient Yᵢ=W/Kᵢ is the B-injective at i. Take the preceding h-arrow source X and any crossing for which F(X)=W with F(t) the indicated t. Use the quotient maps for fᵢ. Such a crossing exists. At the two source idempotents take the J-module W, with the contravariant arrow maps (1,t,0,…,0). Tensoring against (1,t,0,…,0) identifies the anchor copies and gives W⊗_D D=W. Since fᵢ is epic, a map between the resulting diagrams is uniquely specified by a+b t on X that sends Kᵢ into Kⱼ. For equal indices this requires b=0. For unequal indices it requires a=0. Thus these are distinct scalar bricks with precisely the Hom spaces in the theorem. For r≥5 their number exceeds the four simple types.

At either J-vertex the family evaluation ⊕ⱼYⱼ, as an E-module, splits into the r injectives Iₗ. In the l-th summand its vector at j is the residue of aₗ when j≠l and of bₗ when j=l. The off-diagonal t maps give exactly the arrows into that socle. Consequently the family has a nonzero positive Ext for every choice of the crossing realizing these data.

This obstruction persists if more independent hereditary factors are added to the target, provided the family still has the prescribed source maps and the same diagrams on this factor. Indeed Hom_J(Kᵢ,Y) on the displayed factor is Iᵢ, by evaluating a map from the encoded B-projective at i. Its length-one Hom complex over J has injective E-modules in both terms. Its injective kernel splits off, and the image then splits off from the last term. Thus Ext¹_J(Kᵢ,Y) on this factor is injective. It is nonzero, since for m arrows of J its dimension at every family vertex is 1+(m−2)r² by the hereditary Euler form, using the dimension vectors (r,r) and the one-dimensional Hom. The second comparison would put this nonzero injective as a direct summand of a power of R even after adding the other factors. But R is indecomposable. An endomorphism preserves its socle at every vertex, and commutation along i→j equates the scalar at the top at i with the scalar at the socle at j. For r≥3 these scalars are all equal, leaving a square-zero ideal of maps from tops to socles. Its endomorphism ring is local, and R has infinite injective dimension as shown above. Krull–Schmidt rules out the required summand.

## Canonical implications

For SOP-001 a gluing of two hereditary algebras with the common dual-number source and the specified cross maps must exhibit infinite injective dimension on the target over the family endomorphism algebra. The four-vertex quotient diagrams realize arbitrarily many distinct bricks with the required ordinary Hom spaces, and their target evaluations preclude positive self-orthogonality.
