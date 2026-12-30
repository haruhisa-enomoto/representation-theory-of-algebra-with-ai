# First two nonzero regular Ext groups in arbitrary degrees

Date: 2026-12-04T23:15:28+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

All modules in this note are finite. The [two-row note](2026-12-04-231528-a-finite-coefficient-test-for-the-first-two-regular-ext-groups.md) gives the coefficient construction and a four-vertex algebra separating the two methods in degrees one and two.

Let A be a finite-dimensional algebra and S a finite left simple. Write Xᵛ=RHom(X,A) using the indicated side, and * for the ordinary regular dual. Assume Sᵛ is bounded above, as holds if id(_A A) is finite. Let g<h be the first two nonzero regular Ext degrees of S with g≥1, and put T_g=Ext^g_l(S,A), T_h=Ext^h_l(S,A). The connecting map for τ_≤h Sᵛ is a class κ∈Ext^(h−g+1)_r(T_h,T_g).

Suppose j:N→T_h is nonzero, grade_r N≥h, u:M→T_g, grade_r M≥g−1, and some β∈Ext^(h−g+1)_r(N,M) satisfies u_*β=j*κ. If Yoneda composition with β induces an injection

    Ext^(g−1)_r(M,A) → Ext^h_r(N,A),

then S embeds in a finite left module of projective dimension at most h. Indeed let T be the middle term of the triangle M[−g]→T→N[−h]→M[1−g] representing β. The equality of the connecting classes gives a map T→τ_≤h Sᵛ and thus a map to Sᵛ which induces j in degree h. In the regular dual triangle the outside terms Nᵛ[h] and Mᵛ[g] start in degrees zero and minus one, respectively. The sole possible negative cohomology of Tᵛ is the kernel of the displayed map. When it vanishes, the adjoint of T→Sᵛ gives a nonzero ordinary map S→H⁰(Tᵛ). Choose a finite-termwise right projective complex representing T and zero above h. The dual of its terms in degrees 0,…,h is exact in degrees −h,…,−1 and exhibits H⁰(Tᵛ) as a submodule of the cokernel of (P¹)*→(P⁰)*. This cokernel has projective dimension at most h, and the nonzero map from S is monic. The choice M=0 works whenever j*κ=0.

The same truncation argument gives an all-row pointwise consequence. If Sᵛ≠0 has upper cohomological degree d and Sᵛᵛ has zero negative cohomology, then S embeds in a finite module of pd≤d. Use T=Sᵛ and the identity T→Sᵛ in the preceding argument. In particular grade_r Ext^q_l(S,A)≥q for every q suffices, by filtering Sᵛ by cohomological degree. When finite left regular dimension and asymmetry are assumed, each simple quotient of the stabilized top must have some nonzero negative regular double-dual cohomology, by the [embedding theorem](2026-12-04-223018-embeddings-of-the-simple-quotients-of-the-stabilized-top-ext.md). The mixed tests allow cancellations between cohomological degrees in this criterion.

### A splitting criterion on the first regular Ext

Take g=1, h=2 and N of right grade at least two mapping nontrivially to T₂, with α=j*κ. If T₁ is right projective and the kernel of θ:T₁*→Ext²_r(N,A), φ↦φ_*α, is a direct summand of T₁*, then S embeds in a module of pd≤2. For finite right projective T₁ there is a natural isomorphism

    Ext²_r(N,T₁) ≅ Hom_l(T₁*,Ext²_r(N,A)).

This follows by taking T₁ as a summand of a finite free module; it sends α to θ. Split T₁*=K⊕P with K=ker θ. Then T₁=K*⊕P*, and the K* component of α vanishes. Its component β in Ext²_r(N,P*) induces the injective map θ|_P, and taking M=P* in the two-row result proves the assertion. In particular it applies when T₁* is semisimple as a left A-module or im θ is projective. It requires no determination of whether α itself vanishes.

### Where a failed evaluation reappears in right regular Ext

Continue with g=1, h=2 and write Pᵢ for the finite left projectives in a minimal resolution of S. Set J=im(P₁*→P₂*) and K=(Ω²S)*=ker(P₂*→P₃*). The class κ is represented, up to the conventional sign, by the splice of

    0 → T₁ → Tr S → J → 0,      0 → J → K → T₂ → 0.

For j:N↪T₂ write K_N for the preimage of N in K. The same splice with K_N and N represents α. The map θ:T₁*→Ext²_r(N,A) is the composite of the two connecting homomorphisms. The first connecting map T₁*→Ext¹_r(J,A) is always monic. In fact (Tr S)*=Ω²S, and P₂→Ω²S is onto. Equivalently every regular functional on Tr S factors through Tr S→P₂*, which kills T₁. It follows that ker θ embeds in the image of Ext¹_r(K_N,A)→Ext¹_r(J,A). In particular θ is injective if Ext¹_r(K_N,A)=0, or if the composition factors of that Ext are disjoint from the simple types in the socle of T₁*. Both tests concern finite modules.

Assume id(_A A)=2. If a hypothetical simple quotient S of the stabilized top has right grade(T₂)≥2, take j=id and K_N=K. If its grade were two, T₁=0 and the coefficient T₂ itself would already give an embedding by the degree-two pairing. Its grade must therefore be one, and the mixed target theorem makes ker θ≠0. Choose a simple submodule of this kernel. It is a constituent of soc(T₁*) and a composition factor of Ext¹_r((Ω²S)*,A). For all i≥2, the dimension bound gives Ext¹_l(Ωⁱ S,A)=0. Hence

    0 → (Ωⁱ S)* → Pᵢ* → (Ωⁱ⁺¹ S)* → 0

is exact, and dimension shifting gives isomorphisms of left modules

    Ext¹_r((Ω²S)*,A) ≅ Extᵖ_r((Ωᵖ⁺¹S)*,A),       p≥1.

The same simple appears in every one of these right regular Ext groups. The conclusion applies when the whole T₂ has right grade at least two. For a proper eligible submodule N, the finite K_N obstruction still holds, while the displayed tail uses K itself.
