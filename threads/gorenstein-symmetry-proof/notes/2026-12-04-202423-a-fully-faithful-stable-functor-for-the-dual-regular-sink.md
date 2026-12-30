# A fully faithful stable functor after attaching the dual regular module

Date: 2026-12-04T20:24:23+09:00
Agent: Codex
Status: proved/agent

Let H be the one-sink algebra of the [regular-dual attachment](2026-12-04-202423-raising-the-finite-regular-dimension-at-fixed-excess.md), with old algebra B, upper right bimodule DB and sink idempotent s. All modules in this note are finite-dimensional and right unless indicated. Write iX for inflation by zero. There is a fully faithful additive functor between stable module categories modulo projectives

    G : stable mod-B → stable mod-H,       X ↦ Ω_H(iX).

If id(_B B)=n≥2, this functor identifies every r-th syzygy row for the old dual regular module with the (r+1)-st row for the enlarged algebra. Precisely, use C_r,U_r,W_r,M_r and the right C_r-projective complexes Lʲ_r from the [row theorem](2026-12-04-200604-stable-endomorphism-algebras-in-each-regular-ext-degree.md), also putting U₀=DB and taking its stable endomorphisms for C₀. Write primes for H. For 0≤r<n there are identifications

    C′_{r+1} ≅ C_r,       W′_{r+1} ≅ iW_r,      M′_{r+1} ≅ M_r^d,
    L′_{r+1} ≃ (L_r)^d[−1],                     d=dim_k B.

The isomorphism for M is as right modules over the displayed stable algebra. The last equivalence is a homotopy equivalence of cochain complexes of such projectives. Thus in positive homological positions j the homology of the coefficient row is d² copies of the old homology in position j−1. Its homology at zero vanishes. This describes exactly why the triangular vanishing test is preserved while the top module's grade rises.

## Stable maps

Let P_X→X be a projective cover over B, with kernel inclusion a_X:Ω_B X→P_X. Induce P_X to H and project onto iX. The kernel is represented as a pair with its structural map

    GX = (Ω_B X, P_X⊗_B DB, a_X⊗_B DB).

The kernel agrees with the stable syzygy regardless of minimality. Also iP has H-projective dimension at most one for projective B-modules P, so the functor G is defined on stable maps.

For any finite projective Q, a B-map u:Ω_B X→Q extends across P_X if and only if u⊗DB vanishes on ker(a_X⊗DB). Dualizing over k identifies this condition with extendability of every composite of u with a map Q→B. Since Q is a summand of a finite free module, those composites suffice.

A map GX→GY consists of a B-map g:Ω_B X→Ω_B Y and a vector-space map h on the sink fibres satisfying the equality on the image of the structural map. In particular (a_Y g)⊗DB kills ker(a_X⊗DB). Extend a_Y g to P_X→P_Y by the preceding criterion. It induces some f:X→Y. The difference between the original morphism and Gf is zero on the old part and its sink map kills the entire structural image. It therefore factors through a sum of copies of the projective sH. This proves fullness.

If Gf factors through H-projectives, only the summands induced from projective B-modules contribute to the old map Ωf. For any factor GX→Q⊗_B eH with Q projective, its old component u:Ω_B X→Q satisfies the criterion above, since the structural map of the induced module at s is the identity. Thus Ωf extends to a map P_X→Ω_B Y. Subtracting its composite with a_Y from a lift P_X→P_Y of f gives a map vanishing on Ω_B X. The new lift descends to X→P_Y, so f factors through a projective. This proves faithfulness.

The inflated short exact sequence 0→iΩ_B X→iP_X→iX→0 gives, by the horseshoe construction, a projective presentation of Ω_H iX with kernel stably Ω_H iΩ_B X. Indeed the middle term in the syzygy sequence is Ω_H iP_X plus a projective, and Ω_H iP_X is projective. Stable comparison of the presentations gives a natural isomorphism Ω_H GX≅G Ω_B X. This proves Ω_H^{r+1} iX≅G Ω_B^r X for every r≥0. The new primitive injective has H-projective dimension at most one, so all its positive syzygies vanish stably. This gives the isomorphism of the full stable endomorphism algebras. On the source action the new vertex is killed and the action of the old corner is unchanged. It follows that W′_{r+1}=iW_r. All zero-algebra cases are understood in the zero category.

## The coefficient and the projective complexes

For every X, dimension shifting gives Ext¹_H(GX,H)=Ext²_H(iX,H). The regular dual calculation in the companion note gives F(Ext¹_B(X,B)) for the latter. The identifications are natural for maps of arbitrary X, so taking X=U_r identifies the pullback actions of the full C_r. As a right C_r-module this coefficient is M_r^d.

Let i! be the right adjoint to inflation on right modules. Thus i!Y=Hom_H(iB,Y), with right B action from the source. Since inflation is exact, i! sends H-injectives to B-injectives. As a B–H bimodule, iB has the presentation with middle eH and kernel DB⊗_k sH. Therefore Ri!H is the two-term complex of right B-modules

    B → Hom_k(DB,Hs)

in degrees zero and one, sending b to (φ↦bφ) with values in the old part DB of Hs. Its target is isomorphic to B^{d+1} on the right. The map is a split monomorphism there. Compose the functions with a linear functional on Hs restricting to evaluation at 1 on DB. This returns φ↦φ(b), which is b under DDB=B. Projective cancellation gives Ri!H≅B^d[−1]. In particular i! of an H-injective resolution of H is homotopy equivalent to d copies of a B-injective resolution of B shifted by −1, as both are bounded below complexes of injectives. For any H-injective I one has Hom_H(iW_r,I)=Hom_B(W_r,i!I). Applying Hom_B(W_r,−) to the homotopy equivalence proves the comparison of the L complexes. Applying Hom_{C_r}(−,M_r^d) gives the multiplicity and index of the homology as asserted.
