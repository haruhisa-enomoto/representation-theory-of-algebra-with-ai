# All labels near zero in the two endpoint cuts over Γ

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Continue with [triple extensions](2026-12-29-173736-adjoints-and-first-extensions-with-the-common-semistables.md). Let cut 0 at ψ(θ) use the strictly positive and weakly negative classes. Let cut 1 use the weakly positive and strictly negative classes. Write

    A_B = rB/T B,       D_B = Ext¹_C(C',B).

For a sufficiently small ε>0, all labels of **nonzero** absolute ψ(θ)-weight less than ε are precisely the following objects, with B an old label of the same sign and absolute θ-weight less than ε.

* At cut 0 the positive labels over B are the quotients Λ(B)/U(A') for all submodules A'⊆A_B. The negative label over B is the single reduced lift G(B)=Λ₀(B).
* At cut 1 the positive label over B is G(B). The negative labels over B are the preimages in Λ⁺(B) of all U(D') for submodules D'⊆D_B.

At weight zero the only labels are the simples of U, negative at cut 0 and positive at cut 1. Throughout, take ε smaller than the uniform positive lower bound on W≠0 and small enough that all old labels in the range are sufficiently long for the constructions of [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md). This is possible since the cut is strict and there are finitely many composition vectors of bounded size.

## Positive side

A positive label Z of either cut outside U has W=0 and V=V(Z)∈t nonzero. For cut 0 it has no maps into U. The same holds at cut 1 since the image of Λ(V)→Z is a nonzero strictly positive subobject, hence all of Z. For either cut this gives Z as a quotient of Λ(V) by a member of U, by the counit of [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md).

Suppose V₀⊆V is a nonzero submodule in t. Since T V₀⊆T V belongs to D, the lift Λ(V₀) exists. Its induced map into Z has nonzero strictly positive image and is therefore epic. The six-term sequence gives V/V₀=W(K), with K the kernel of the map. Its θ-value is less than ε, since V₀ has positive θ-value and θ[V]=ψ(θ)[Z]. Thus W(K)=0 and V₀=V. Hence V is a positive old label. At cut 1 there is also no nonzero subobject in U, giving the unique reduced lift.

Conversely for B a positive old label in the range, every quotient specified for cut 0 has V=B and is strictly positive. A nonzero strictly positive subobject has nonzero V, necessarily B by the old label property. The quotient belongs to R and has V=0, hence is semistable. This forces it to be zero by strict positivity. The reduced lift is also a cut 1 label by [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md).

## Negative side

For a negative label Z in the indicated range, the weakly negative test gives V∈f. The bound on W and the small absolute weight give W=0, so V is nonzero. At cut 1 the module has no maps from U. The same is true at cut 0, since a nonzero semistable image would give a proper nonzero weakly negative quotient by it, contrary to the label property. Equivalently use the map Z→Λ⁺(V), whose image is nonzero strictly negative. This map has kernel and cokernel in U. Indeed its target is in R, its cokernel is in R with V=0, and the image has V=V(Z) by the six-term sequence, leaving kernel with V=W=0. It is consequently monic, and its image contains G(V) by composition with the left adjunction.

For any nonzero quotient V→B₀∈f the corresponding map Z→Λ⁺(B₀) has nonzero strictly negative image. The right adjoint has this sign since it is weakly negative and has no maps from U. By the label test the map is monic, so V→B₀ is monic by left exactness. This proves the old negative label property. At cut 0 the absence also of nonzero quotients in U gives the unique reduced lift.

Conversely each intermediate object G(B)⊆Z⊆Λ⁺(B) specified for cut 1 has V=B, W=0 and is strictly negative. A nonzero strictly negative quotient Y lies in R with V(Y) nonzero in f. The map B→V(Y) has cokernel W(K) for the ordinary kernel K. The map is nonzero since W(K) belongs to t. It is therefore monic by the old label property, and W(K) must vanish by the small weight. Hence K belongs to U and is zero by strict negativity. The claim for the reduced lift at cut 0 was proved in [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md).

## Flags and morphisms

For two positive labels over the same B at cut 0 the Hom space from the quotient for A₁ to that for A₂ is k if A₁⊆A₂, and zero otherwise. Indeed a map lifts on precomposition by Λ(B) to a scalar by the left adjunction and the brick property of B. A nonzero scalar descends precisely under the indicated containment. Dually Hom of two negative labels over B at cut 1 is k precisely for D₁⊆D₂, and zero otherwise. Thus an infinite family of distinct submodules of the same dimension in either indicated module gives an infinite semibrick over Γ. This assertion concerns Γ, with all the resulting labels mapping to a single old brick. It alone gives no semibrick over C.
