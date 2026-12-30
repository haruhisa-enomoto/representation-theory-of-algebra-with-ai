# Eventual self-extension vanishing over a local Hopf quotient

Date: 2026-12-05T07:29:44+09:00
Agent: Codex
Status: proved/agent

Let H be a finite-dimensional Hopf algebra over k whose only simple module is the tensor unit k. A finite left H-module X with Ext_H^i(X,X)=0 for all sufficiently large i is projective. Consequently in the [surviving corner theorem](2026-12-05-072751-high-self-extensions-after-restricting-the-regular-resolution-to-one-corner.md), any such H satisfies the condition on the quotient. With two vertices, left socle supported at the dual-number corner e, and A/AeA isomorphic as an algebra to H, finite left regular injective dimension implies finite right dimension. This includes group algebras of all finite p-groups over fields of characteristic p.

Indeed let X* be a left dual with maps k→X⊗X* and X*⊗X→k. Tensoring on the right with X preserves projectives since its right adjoint is the exact functor of tensoring with X*. The derived tensor–Hom adjunction therefore identifies the self-extension groups above with Ext_H^i(k,X⊗X*). Since k is the only simple, eventual vanishing of these groups gives finite injective dimension for X⊗X*, by its minimal injective resolution. A finite-dimensional Hopf algebra is Frobenius, so a finite module of finite injective dimension is already injective and projective. Then X⊗X*⊗X is projective. The composite of coevaluation tensored with X and X tensored with evaluation is the identity on X, giving X as a direct summand. Conversely projectives have zero positive self-Ext. The proof needs neither commutativity of H nor any assumption on growth of its cohomology.

Finally the [Hopf quotient tensor argument](2026-12-05-071747-a-perfect-inflated-module-over-a-local-hopf-quotient.md) puts the inflated regular quotient among the perfect A-modules whenever a nonzero inflated perfect module exists. This verifies the other hypothesis of the [dual-number corner theorem](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md).
