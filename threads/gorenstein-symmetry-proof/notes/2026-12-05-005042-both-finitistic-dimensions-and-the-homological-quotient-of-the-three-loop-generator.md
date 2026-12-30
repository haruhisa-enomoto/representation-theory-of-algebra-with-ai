# The homological quotient of the three-loop generator and both finitistic dimensions

Date: 2026-12-05T00:50:42+09:00
Agent: Codex
Status: proved/agent

Use the algebra A=End_B(G)ᵒᵖ over the fixed four-dimensional B in [the three-loop construction](2026-12-05-004647-gorenstein-symmetry-over-one-fixed-four-dimensional-local-base.md), with input H of dimension d≥2. Its projection A→H is a homological epimorphism. Inflation gives a fully faithful functor on derived categories on each side. For each nonzero finite right H-module X and left H-module Y it satisfies

    pd_right-A X = pd_right-H X + 2,
    pd_left-A  Y = max(2,pd_left-H Y).

Allow infinity. For little finitistic dimension, the supremum of the projective dimensions of finite modules with finite projective dimension, one has

    findim_right(A) = 2 + max(2,findim_right(H)),
    max(2,findim_left(H)) ≤ findim_left(A) ≤ 2 + max(2,findim_left(H)).

Thus the same G transfers finiteness or infinitude of all four side-specific dimensions, both regular and both finitistic ones.

## The three distinguished idempotents

Recall A=Λ⋉J with Λ=[[k,U],[0,C]], C=[[k,E],[0,H]], E=H^m. Write e for the outer scalar idempotent, p for the inner scalar idempotent, q for the H vertex, and f=p+q. Put U₀=eΛ. The ordinary square-zero bimodule is J=P⊗ₖ Q with P=D U₀ and Q a right Λ-module. Its derived square over Λ is zero, and Q has the right Λ-projective resolution

    0 → pΛ → (eΛ)³ → Q → 0.

It has projective dimension one. At q, U₀q=E and Qq≅E² are right H-free. Also qΛ has just the regular H row at q. The three-loop construction gives a right C-projective resolution of U with terms (0,E²) and (pC)³ in homological degrees one and zero. These structural facts and the calculation Ext²_Λ(Sₑ,U₀)≠0 for the outer right scalar simple are in the cited construction.

For a left H-module Y inflated to Λ, Q⊗ᴸ_Λ Y=0 by the displayed resolution: both p and e annihilate Y. Hence J⊗ᴸ_Λ Y=0, and the counit A⊗ᴸ_Λ Y→Y is an isomorphism of left A-modules, as seen by restricting to Λ. In particular

    H⊗ᴸ_A H ≅ H⊗ᴸ_Λ H ≅ H.

The last equality uses the right Λ-projective qΛ, which is the inflated regular H. The identification is the multiplication map. The derived restriction along A→H is therefore fully faithful on either side by tensor–restriction adjunction.

The minimal left Λ-projective resolution of the inflated Y induces a minimal resolution over A. Induction is valid by the counit calculation and preserves minimality because rad Λ maps into rad A. Thus pd_left-A Y=pd_left-Λ Y, including infinity. With v=pd_left-H Y, the triangular bounds give v≤pd_left-Λ Y≤max(2,v) when v is finite, and infinite v forces infinity. The lower bound two always holds. Over the outer triangular algebra use the triangle from the induction of the C-component of Y, whose fibre at e is U⊗ᴸ_C Y. Derived Hom of the induced term to the left scalar simple vanishes by adjunction. The resolution of U identifies Tor₁^C(U,Y) with E²⊗_H Y, which is nonzero. Thus Ext²_left-Λ(Y,Sₑ)≠0. This proves the left formula.

## Projective dimensions of right modules

For a right A-module M, write M′ for its right Λ-restriction. The fibre F of M′⊗ᴸ_Λ A→M restricts to M′⊗ᴸ_Λ J. Indeed on restriction the map is the identity from M′ together with the action from M′⊗ᴸ J. Since J⊗ᴸ_Λ J=0, the induction counit for F is an isomorphism by this same calculation. If pd_Λ M′=u<∞, the complex

    M′⊗ᴸ_Λ J = (M′⊗ᴸ_Λ P)⊗ₖ Q

has projective dimension at most u+1 over Λ: the first factor is a scalar complex in degrees −u through zero, and Q has pd one. Inducing preserves this bound. The fibre triangle gives pd_right-A M≤u+2. Conversely restriction at q takes all right A-projectives to right H-projectives: Λq is free as a right H-module, as is Jq=P⊗ₖ E². Thus pd_H(Mq)≤pd_A M. The two triangular bounds give pd_Λ M′≤max(2,pd_H(Mq)) for a finite M′ with Mq≠0 of finite pd; for Mq=0 the bound is two by the two scalar terms alone. This proves the stated upper bound for the right finitistic dimension.

For a right H-module X, the inflated module over Λ is X⊗_H qΛ and has pd v=pd_H X. For finite v, its scalar tensor X⊗ᴸ_Λ P is the dual of RHom_H(X,E) by adjunction. Its lowest nonzero cohomology lies in degree −v: the last term of a minimal finite projective resolution gives nonzero Extᵛ_H(X,H) and E=H^m. The two-layer projective-dimension formula applied to the module inflated from Λ in internal degree zero gives

    pd_right-A X=max(pd_Λ X, pd_Λ(X⊗ᴸ_Λ J)+1).

This is the specialization to an action of zero in internal degree one: the cone there is (X⊗ᴸ J)[1], and all higher tensors vanish. The second term is v+2, since scalar complexes split and pd Q=1. Infinite v is detected by restriction to q. This proves the right formula. To reach four even when findim_right(H)<2, instead inflate the outer right scalar simple Sₑ from Λ. This module has pd_Λ≤2, and Ext²_Λ(Sₑ,U₀)≠0. The same calculation of the lowest scalar degree and the same two-layer formula give pd_A Sₑ=4.

## A bound on the left finitistic dimension

The left finitistic dimension of Λ equals max(2,findim_left(H)), by the triangular bounds, restriction of left Λ-projectives at q, and the inflated Y calculation above. Also pd(Λ_A)=2 by the right inflation formula over Λ itself: Λ⊗_Λ J=J is a nonzero sum of right modules Q of pd one. For a finite left A-module M of finite pd b, reduce its minimal projective resolution modulo J. This yields a bounded minimal complex of finite left Λ-projectives, still with nonzero term in degree −b because J is nilpotent. Its cohomology computes Torᴬ(Λ,M) and is supported in degrees −2 through zero. For b>2 the cokernel of the differential entering degree −2 now has a minimal projective resolution over Λ of length b−2 by exactness of the preceding terms. Thus b≤2+findim_left(Λ). The inflated Y gives the lower bound.

Over every field one may take H to be the product of a known algebra of infinite left little finitistic dimension and its opposite. The resulting A has two infinite little finitistic dimensions. In particular this G cannot be completed, even up to additive closure, to a finite B-module with endomorphism ring of global dimension at most three: every corner of such a ring has finite little finitistic dimensions. Over ℂ one may instead take the Cummings enlargement with infinite left and zero right finitistic dimension. The resulting three-loop endomorphism algebra then has infinite left and exactly four right little finitistic dimension, with both regular dimensions infinite by the input result. These two cases locate precisely why the finite-finitistic-dimension proof for the two-loop algebra cannot be applied to unrestricted generators over the three-loop algebra. [Every-field input](../../openai-homological-counterexample-audit/notes/2026-10-07-160448-finitistic-dimension-over-every-field.md) · [The complex asymmetric-finitistic input](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-three-paper-proof-audit.md) · [Its regular dimensions](../../gorenstein-symmetry-counterexample/CLAIMS.md#1-cummings-enlargements-have-two-infinite-regular-injective-dimensions) · [The corner estimate](2026-12-05-004647-finite-finitistic-dimensions-for-all-endomorphism-rings-over-the-two-loop-base.md)
