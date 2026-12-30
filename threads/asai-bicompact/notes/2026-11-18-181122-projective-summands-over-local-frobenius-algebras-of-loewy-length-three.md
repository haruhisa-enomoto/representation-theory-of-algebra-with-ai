# Projective summands over local Frobenius algebras of Loewy length three

Date: 2026-11-18T18:11:22+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** Over every field, Asai holds for every finite-dimensional algebra geometrically Morita equivalent to a scalar one-point extension of a basic local Frobenius algebra R with (rad R)³=0 by a module E containing a nonzero projective direct summand. Scalar finite detection in these coefficients holds with arbitrary test multiplicities. Consequently Asai on all scalar one-point extensions of geometric local Frobenius algebras of Loewy length at most three is equivalent, in the every-field problem, to Asai on all scalar one-point extensions of geometric split local radical-square-zero algebras.

## The projective part and the allowable cutoffs

Work geometrically and put J=rad R. If J²=0, a nonsemisimple basic local Frobenius R has simple radical and is the algebra of dual numbers. The field and dual numbers are representation-finite old blocks. Assume J²≠0. Then J²=kz is the simple socle and multiplication gives a nondegenerate, possibly nonsymmetric pairing β on U=J/J² with values in kz. Indeed J² is killed on both sides by J, and an element in either kernel lifts to the corresponding simple socle of R. Write m=dim U. When m=1, a lift of a generator has nonzero square and R is the representation-finite algebra k[x]/(x³). Hence assume m≥2.

Write E=Rᵖ⊕X, p≥1, zX=0. Such a decomposition exists because a vector with nonzero z-action induces an embedding of R. Its kernel as a cyclic map would otherwise contain the simple socle. The embedding splits by injectivity of R, so free summands can be removed until z kills the remainder. The module X has at most two radical layers.

Suppose X≠0. At the first cutoff d=0, the module zE consists of p simple copies and is a proper subspace of soc(E), since X has nonzero socle. The [socle projection theorem](2026-11-18-180958-simple-socle-types-and-ideal-ranks-in-a-minimum-scalar-counterexample.md#the-projection-of-a-torsion-free-kernel) restricts any failure to E[z]=Jᵖ⊕X. Zero is still outgoing and every nonzero coefficient submodule is incoming on this interval. But J² kills the new coefficient, and the [two-layer endpoint theorem](2026-11-18-180604-finite-socle-configurations-lift-witnesses-through-two-radical-layers.md#the-remaining-lengths-of-a-one-simple-coefficient) excludes just such a failure. Transposition excludes the last cutoff. The dual regular module is free over the opposite Frobenius algebra.

If E has at least three nonzero summands, [semisimple intervals of length three](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#interior-cutoffs-and-ordinary-one-point-extensions) exclude all interior cutoffs. The remaining case with X≠0 has p=1 and X indecomposable. Write x=length(X) and l=m+2+x. For every 2≤d≤l−3 there is a semisimple interval of length three from length d−1 to length d+2. In the regular summand take a two-step interval within J/kz, with lower length in R between 1 and m−1. In X take one composition step, with lower length between 0 and x−1. Their lower lengths realize every sum between 1 and m+x−2. The middle increment of such a semisimple interval cannot change sides. Thus d=1 or d=l−2. In the former case soc(X) must be simple, since three simple socle copies in E already give a forbidden interval at the bottom. In the latter case top(X) must be simple by the same argument on the dual. It remains to treat these two shapes and X=0.

## Subspaces in powers of the free summand and the remaining module

Choose a vector-space splitting X=T⊕B with B=JX. Its actions are linear maps aᵤ:T→B for u∈U. If X is simple, take B=0. For a finite multiplicity space V put F=kᵖ⊗V. The free part of E⊗V has top F, middle U⊗F and bottom F in coordinates obtained by lifting U to J and identifying z with 1 on the bottom. Place T⊗V in the middle group and B⊗V in the bottom group. A radical lift u acts from the top by l↦u⊗l, and on the middle acts by

    (c,t) ↦ (β(u,c), aᵤ t) ∈ F⊕(B⊗V).

Here β is contracted on U and aᵤ acts on T. The element z carries the top identically to the free bottom and kills all other groups.

For an invariant K let H be its bottom intersection, Z its middle projection from the intersection with the lower two groups, and L⊆F its top projection. Write H₀=H∩F, H₁=pr_{B⊗V}H. The bottom subspace is the graph modulo H₀ of γ:H₁→F/H₀. Write Z₀=Z∩(U⊗F), Z₁=pr_{T⊗V}Z. The subspace data obey

    L⊆H₀,       U⊗L⊆Z₀⊆U⊗H₀,       aᵤ Z₁⊆H₁   for every u.

The first two lower bounds come from acting on the top lifts by z and by u. Contraction by every β(u,−) gives the upper bound on Z₀. Given these data, lift Z₁ by a graph δ:Z₁→(U⊗F)/Z₀. Its reduction in U⊗(F/H₀) is prescribed uniquely by

    β(u,δ(t)) mod H₀ = γ(aᵤ t)     for all u and t∈Z₁.

This prescription is linear in t and exists for every γ, because β identifies U with its full dual. Every lift of the prescription gives a valid middle projection Z.

Choose a top lift with middle entries η=(ηᵤ,ηₜ):L→(U⊗F)⊕(T⊗V) and arbitrary bottom entries. The graph of the lower two groups is specified by θ:Z→(F⊕(B⊗V))/H subject to

    θ(u⊗l,0) = (β(u,ηᵤ(l)), aᵤ ηₜ(l)) mod H.

The right side prescribes a linear map on the actual subspace U⊗L of Z. It extends arbitrarily to the rest of Z. The bottom subspace, this lower graph and the top lifts span K. The displayed conditions imply stability under all radical lifts and under z. Conversely any invariant subspace supplies all these choices by taking sections of its projections.

For the shapes still in question the choices of H₁,Z₁ have Grassmann-bundle charts on one arithmetic base in every dimension. For X=0 or X simple there are no action conditions. For a nonsimple X with simple socle, B has dimension one and the aᵤ span T*. Indeed a top vector killed by all of them would lift to a further socle direction. Choose H₁⊆V and Z₁⊆T⊗H₁. For a simple top, T has dimension one and the aᵤ(T) span B because B=JX. Choose Z₁⊆V and H₁ containing B⊗Z₁. These choices give exactly the required containments.

All the other choices are Grassmann bundles, vector bundles, or affine bundles of lifts of a prescribed linear map. For instance choose H₀, L⊆H₀, then Z₀ between U⊗L and U⊗H₀. After those choices δ lifts a map to a bundle quotient and θ extends a map from a subbundle. The dimension of each space is fixed on its chart. Spreading the pairing and the spans of the fixed aᵤ and keeping their ranks requires only one arithmetic localization, independent of V and all subspace dimensions. Hence the charts through every closed-fibre configuration are smooth over that same base. Both scalar Hom vanishings are open, so the [finite-fibre witness argument](2026-11-18-180604-finite-socle-configurations-lift-witnesses-through-two-radical-layers.md#lifting-when-one-interval-has-finitely-many-indecomposables-on-the-required-side) excludes a failure. This includes every pure free coefficient. The ordinary one-point conclusion and descent follow from [the one-simple old block argument](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#interior-cutoffs-and-ordinary-one-point-extensions).

## Comparing the two classes of old algebras

Any remaining failure over a local Frobenius old algebra with J³=0 has coefficient killed by its socle, and hence factors through an old algebra with radical square zero. Its scalar configurations and all their maps are unchanged upon passing to this quotient. Conversely, a split basic local radical-square-zero algebra is k⊕U. If U≠0, choose any nondegenerate bilinear form β on U and form R=k⊕U⊕kz with uv=β(u,v)z and z annihilating U⊕kz on both sides. This is associative and Frobenius, since evaluation at z pairs the unit with z and pairs U nondegenerately with itself. Its quotient by kz is the given algebra. Inflating a coefficient through the quotient keeps the same finite and arbitrary configurations. The field case is already hereditary at the one-point extension. If a scalar failure occurs, adjoining the old injective cogenerator gives an ordinary bicompact pair that fails functorial finiteness on the corresponding one-point extension. Conversely ordinary failures give scalar failures by the same one-simple argument. Testing geometric instances suffices for the every-field equivalence by algebraic scalar extension and reflection.

## Canonical implications

For local Frobenius old algebras of Loewy length at most three, the entire projective-summand case is settled in every field. The unresolved extending modules use only the radical-square-zero quotient, and arbitrary split local radical-square-zero actions occur in this way.
