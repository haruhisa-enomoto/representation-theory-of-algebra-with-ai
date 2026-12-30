# One-sided approximations and Loewy length

Date: 2026-12-04T04:43:23+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over any field and let W be a full additive summand-closed subcategory of finite right A-modules. Suppose W is contravariantly finite or covariantly finite, and Extᵖ(W,W)=0 for 1≤p≤t, where t≥1. Then W has only finitely many indecomposable isomorphism types of Loewy length at most t. In particular if t reaches the Loewy length of A, then W has finite type. This rules out either one-sided approximation property for an infinite all-degree self-orthogonal subcategory, in arbitrary global dimension.

We prove the contravariant case. Write D=Dᵇ(mod A) and use cohomological shifts. A right W-approximation of Z is a map from a finite member of W through which every map from a member of W to Z factors.

## Approximating the simples in several consecutive degrees

Every Z in D has a right W-approximation in D. Choose a bounded-below complex of finite injectives representing Z. A map from a module W′ in degree zero to Z is represented by a map of modules from W′ to the degree-zero cycles, followed by the inclusion into the injective complex. A right W-approximation of that finite cycle module therefore gives the desired map in D. This applies to every shift of Z.

For each simple module S and 0≤j≤t−1 construct a triangle P→S→C→P[1] with the two properties

    P is a successive extension of objects Wₚ[−p],    Wₚ in W, 0≤p≤j,
    Hom_D(W,C[q])=0                                  for 0≤q≤j.

Start with Z=S. In order p=j,j−1,…,0, take a right W-approximation Wₚ→Z[p] and replace Z by the cone Z′ of the shifted map Wₚ[−p]→Z. For q=p the approximation is onto on Hom from W, and for p≤q≤j the subsequent obstruction lies in Extᑫ⁻ᵖ⁺¹(W,Wₚ)=0. Thus every previously killed degree remains zero and degree p is killed. Composing S→Z′ through these steps gives the desired triangle by the octahedral axiom.

There are finitely many simples and values of j. Let T be the finite direct sum of all the Wₚ used for these choices. For any semisimple finite module, direct sums of its simple triangles give the same properties using only shifts of add T.

## Lifting through the radical filtration

Let X have a filtration with m≥1 semisimple layers, and let j≥0 with m+j≤t. We construct a triangle P_X→X→C_X→P_X[1] such that

    P_X is a successive extension of objects from (add T)[−p] for 0≤p≤j+m−1,
    Hom_D(W,C_X[q])=0  for 0≤q≤j.

The case m=1 is the construction for semisimple modules. For m>1 take a short exact sequence Y→X→V with V the last semisimple quotient and Y filtered by m−1 layers. Use the asserted triangle for Y with j+1, and that for V with j. The composite P_V→V→Y[1] lifts to P_Y[1]. Indeed Hom(P_V,C_Y[1]) vanishes by the filtration of P_V, since Hom(W,C_Y[p+1]) vanishes for 0≤p≤j. Taking the triangle of the lifted map gives a morphism of triangles from P_Y→P_X→P_V to Y→X→V. The cones fit into a triangle C_Y→C_X→C_V; equivalently, form the two extension triangles by mapping cones from a homotopy-commutative square. The cohomological vanishing for C_X follows from the two ends. P_X is an extension of P_V by P_Y, giving the stated range of shifts.

## Factoring the identity

Let P be any successive extension of objects T′[−p] with T′ in add T and 0≤p≤t−1. For each W′ in W every map P→W′ factors through add T. For one piece of shift zero use the identity of T′. For a single piece with p>0 the map is zero by Extᵖ(W,W)=0. For an extension P₁→P→P₂ and a map f:P→W′, write its restriction to P₁ as a composite through T₀ in add T by induction. The map P₁→T₀ extends to P because Hom(P₂,T₀[1])=0. Indeed each piece of P₂ contributes Extᵖ⁺¹(T′,T₀)=0 with 1≤p+1≤t. Subtracting the resulting composite from f leaves a map through P₂, which factors through add T as well. This proves the factorization for the whole filtration.

Take an indecomposable X in W of Loewy length m≤t. Its radical filtration has m semisimple layers. Use its triangle with j=0. Since Hom(X,C_X)=0, the identity of X factors through P_X. The map P_X→X factors through add T by the preceding paragraph. Thus X is a direct summand of a finite sum of copies of T, in D and hence in mod A because the maps between modules are ordinary homomorphisms. Krull–Schmidt gives the finite bound on isomorphism types. Vector-space duality proves the covariant statement over the opposite algebra.

## Canonical implications

SOP-016 has a negative answer for all-degree vanishing over every finite-dimensional algebra. For its intermediate question the answer is positive. The tensor cube of the tubular construction admits an infinite functorially finite family with Ext¹=Ext²=0 in finite global dimension over every finite field and over the field of algebraic numbers. More generally there are examples with any prescribed finite range of vanishing as the algebra varies. The theorem shows that, when that range has length t, only finitely many members of any one example can have Loewy length at most t. [Tensor-power examples](2026-12-04-003255-tubular-tensor-powers-over-finite-fields.md)
