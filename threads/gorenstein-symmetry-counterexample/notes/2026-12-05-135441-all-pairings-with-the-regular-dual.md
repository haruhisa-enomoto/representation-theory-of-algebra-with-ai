# The opposite regular dimension for every pairing with the ordinary regular dual

Date: 2026-12-05T13:54:41+09:00
Agent: Codex subagent nonreflexive_dual
Status: proved/agent

Let Γ,N be any reflexive, indecomposable, nonprojective module in the left positive regular perpendicular, with Ext⁺_Γ(N,N)=0. Assume Tor⁺_Γ(N*,N)=0, the canonical evaluation N*⊗_ΓN→End_Γ(N) has one-dimensional kernel and cokernel, and some positive Ext^i_{Γᵒᵖ}(N*,Γ⊕N*) is nonzero. Failure of Gorenstein-projectivity of a reflexive N already gives this last property via Ext^i(N*,Γ). These hypotheses hold for the chosen high syzygy of the 816 donor.

Take any bimodule map ψ:N⊗ₖN*→Γ. Set C to be the algebra with old and new blocks

    [ Γ    N                 ]
    [ N*   k⊕(N*⊗_Γ N)       ].

The old-valued crossing is ψ and the new-valued crossing is m·n=m⊗n. All products involving a new tensor use these same contractions and scalar multiples of the identity at that vertex. For example (m⊗n)(m′⊗n′)=m⊗ψ(n,m′)n′. The equations are associative by the two Γ-linearity properties of ψ. The new tensor ideal in the new diagonal is nilpotent. Indeed it acts on N by finite sums of maps n₀↦ψ(n₀,m)n, which factor through Γ and hence belong to rad End_Γ(N); its action kernel annihilates the tensor ideal on the relevant side, as seen by the tensor product formula. This makes the new vertex primitive when the ground field is the residue field of End(N). The arguments below use the scalar quotient C/CeC, where e is the old block and q=1−e. Multiplication identifies its ideal CeC with Ce⊗ᴸ_Γ eC since the multiplication map on the new tensor block is the identity and the higher Tors vanish by hypothesis.

For every ψ one has id(C_C)=∞. Let S,S′ be the left and right quotient simples. The left module X=Ce⊗ᴸ_Γ N is ordinary since the positive Tors vanish. Its realization as the kernel of Cq→S gives X=ΩS. Induction adjunction shows Ext_C⁺(X,C)=0 since eC=Γ⊕N. If the right regular injective dimension were finite, X would be Gorenstein-projective by dualizing its exact projective resolution (the finite opposite-id argument in the scalar-simple construction). Thus its ordinary right dual Z=Hom_C(X,C) would satisfy Ext_{Cᵒᵖ}⁺(Z,C)=0.

Write v_i=dim Ext^i_{Γᵒᵖ}(N*,Γ⊕N*) for i≥1. The right regular dual of S′ is the fibre of C→RHom_{Γᵒᵖ}(Ce,Ce) by applying the right regular dual to the stratifying triangle. Its cohomology in degree j≥2 has dimension v_{j−1}, since Ce=Γ⊕N*. This only uses the crossing modules.

Induction adjunction identifies Z with Hom_Γ(N,eC). Its e part is N*, its q part End_Γ(N). The induced map Ze⊗ᴸ_Γ eC→Z on q is the ordinary canonical evaluation

    m⊗n ↦ [x↦m(x)n],

independently of ψ: multiplication from the e-coordinate Hom_Γ(N,Γ) to Hom_Γ(N,N) acts by postcomposing with Γ→N. On e it is the identity. Therefore the cone W is supported on the new quotient, with one-dimensional cohomology in degrees 0 and −1, and it is S′⊕S′[1]. Here the splitting takes place in the derived category because the quotient k is homological. If Ext_{Cᵒᵖ}⁺(Z,C)=0, dualizing this induction triangle gives for n≥2

    Ext^n_{Γᵒᵖ}(N*,Γ⊕N*) ≅ H^{n+1}RHom_{Cᵒᵖ}(W,C).

The dimension on the right is v_n+v_{n−1}. Hence v_{n−1}=0 for every n≥2, contrary to the assumed nonzero positive group. This proves infinite right regular dimension for every ψ with no boundedness requirement on the old positive regular extensions. For the 816 input the left regular dimension is infinite for all these pairings by the separate rectangle theorem. Thus changing only the old-valued product cannot give a counterexample on this input.
