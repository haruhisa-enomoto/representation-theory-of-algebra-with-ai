# The regular dual detects the cycle without its trees

Date: 2026-12-14T03:58:06+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

This is a refinement of [the tree calculation](2026-12-13-234629-why-one-cycle-is-special-in-a-gluing-by-twists.md) for a finite connected bipartite graph G with at least one edge and with all edges directed from the sources to the sinks. Work over a field k with right modules. Put the same finite-dimensional algebra A at each vertex, and give each edge a:i→j the bimodule A_{σₐ} for an automorphism σₐ. Denote the resulting upper triangular algebra by T. A local system Z here is a finite right T-module with all its edge maps gₐ:(Mᵢ)_{σₐ}→Mⱼ isomorphisms, where Mᵥ=Zeᵥ. The term refers to these individual edges, including parallel ones.

Write ν_A M=D RHom_A(M,A)≃M⊗ᴸ_A DA. This is a right module complex, in general unbounded on the left. At every vertex choose a functorial bar resolution Pᵥ→Mᵥ. Put Hᵥ=Pᵥ⊗_A DA. The map gₐ is σₐ⁻¹-semilinear on vectors. Lift it by applying σₐ⁻¹ also to every A-letter. Then

    hₐ(p⊗l) = gₐ(p) ⊗ (l ∘ σₐ)

gives a chain isomorphism (Hᵢ)_{σₐ}→Hⱼ. Indeed precomposition by σₐ is σₐ⁻¹-semilinear on both sides of DA. Write H for the resulting complex of local systems.

**Theorem.** On a cycle, including the two-edge cycle, there is a natural isomorphism

    ν_T Z ≃ H[1].                                                     (1)

One chooses an orientation to fix its common sign. Conversely assume ν_A Mᵥ≠0 at one (thus every) vertex. If all cohomology modules of ν_T Z are local systems, then G is a cycle. In particular attaching a nonempty tree preserves the comparison on Hom complexes of local systems but destroys (1). A unique independent circuit need not be a cycle without trees.

## The incidence calculation

Write iᵥP=P⊗_A eᵥT for induction and rᵥK=Hom_A(Teᵥ,K) for coinduction. By the vertex and edge presentation, a projective resolution of Z is the cone of the map

    ⊕_{a:i→j} iⱼ Pⱼ → ⊕ᵥ iᵥ Pᵥ.

On edge a it goes into the arrow summand of iᵢ Pᵢ by gₐ⁻¹ and into iⱼ Pⱼ by −1. This follows by identifying the two ends with Pⱼ by the edge isomorphism. At a sink one quotients a direct sum of the incident copies and one extra copy by their differences. At a source there is just the vertex copy.

Apply −⊗_T DT. An induced term becomes rᵥ Hᵥ. Indeed eᵥDT=D(Teᵥ), and the finite free right A-module Teᵥ gives

    Pᵥ⊗_A D(Teᵥ) ≅ Hom_A(Teᵥ,Pᵥ⊗_A DA),
    p⊗l ↦ (u ↦ p ⊗ [b ↦ l(ub)]).

Hence ν_T Z is the cone of

    d : ⊕_{a:i→j} rⱼ Hⱼ → ⊕ᵥ rᵥ Hᵥ.                              (2)

Each edge still has component −1 into the coinduced sink. The component to the coinduced source is projection to the a-coordinate followed by hₐ⁻¹. In detail, the source component of rⱼ Hⱼ is a sum over c:i→j of copies (Hⱼ)_{σ_c⁻¹}, given by evaluation on the generator of c. For c=a, l on the edge after this evaluation becomes l∘σₐ. Applying hₐ⁻¹ gives gₐ⁻¹(p)⊗l, precisely tensoring the original inclusion with DT. The arrow inclusion tests none of the other coordinates. This verifies the maps as well as the terms.

For each sink j, index its incident edges by Iⱼ, let dⱼ=|Iⱼ|, and put

    Kⱼ = ker(∑: Hⱼ^{Iⱼ}→Hⱼ).

At j the map (2) is minus summation. It splits as a map of complexes. Thus (ν_T Z)eⱼ≃Kⱼ[1]. At a source i first project (2) to the coinduced sink terms. This projection is split onto by the same sums in each coordinate c. Its kernel at i is ⊕_{c:i→j} (Kⱼ)_{σ_c⁻¹}. The remaining map to Hᵢ is

    Fᵢ : (z_c)_c ↦ ∑_{c:i→j} h_c⁻¹ (pr_c z_c).                     (3)

Here z_c is a tuple over Iⱼ summing to zero, and pr_c selects the entry c. This second index matters even for the graph with only two vertices. We have (ν_T Z)eᵢ≃cone(Fᵢ). In fact removing the split projection removes the cone of an isomorphism. Whenever (3) is onto the arrow c of the shifted kernel representation is projection to z_c, evaluated on the generator of that edge.

For a cycle give the edges signs εₐ=±1 alternating around the circuit. At a sink, identify Hⱼ with Kⱼ by u↦(εₐ u)_{a∈Iⱼ}. At a source identify Hᵢ with ker Fᵢ by

    u ↦ z_c = (εₐ h_c(u))_{a∈Iⱼ}      for each outgoing c:i→j.

The two source contributions sum to zero. Conversely (3) forces the two transported values to agree, since the signs are opposite. All sums split, including (3), so the inclusion of this common kernel shifted by one into the cone is a quasi-isomorphism. Projection to z_c becomes h_c. This proves (1), including characteristic two.

To see the converse, choose a degree in which every Hᵥ has nonzero cohomology of common finite dimension m. At the sinks the corresponding dimensions after the shift are (dⱼ−1)m. They would have to coincide for a local system. If all dⱼ=1 then every Kⱼ=0 and the coinduced source survives unshifted, giving a nonzero source and zero sinks. Otherwise all sinks have a common degree d≥2. Each map (3) is then split onto: choose one outgoing c, prescribe its c-entry, subtract at another edge of the same sink and set the remaining entries zero. Thus at i the corresponding dimension is (dᵢ(d−1)−1)m. Equating it to (d−1)m gives

    (dᵢ−1)(d−1) = 1.

Every vertex has degree two as asserted.

## The dual-number pencil

Let A=k[ε]/(ε²), σ(ε)=qε for q∈kˣ. In either the two-arrow cycle or its four-edge subdivision use the simple K everywhere. On one edge use σ and scalar λ∈kˣ and on the others the identity. Call the module V_λ. In ν_A K≃D Hom_A(K,A)≃K the left-dual generator before D is 1↦ε. The transpose on this line is f↦σ f g, multiplication by qλ. Thus (1) reads

    ν_T V_λ ≃ V_{qλ}[1],           ν_T^r V_λ ≃ V_{qʳλ}[r]  (r≥0).

In particular the [finite-support duality](2026-12-10-093257-the-empty-interior-locus-is-the-isotropic-cone-of-the-pairing-of-perfectly-factoring-maps.md) gives D HⁿI_T(V_λ,V_μ)=Ext^{1−n}_T(V_μ,V_{qλ}). For q of infinite order and μ=λ there is no ordinary map or extension in any degree on the right. For then the return in ordinary degree j≥0 has scalar q^{j+1}. This explains the vanishing of all finite-support groups by moving the parameter once. Even the top tensor test is just Hom(V_λ,V_{qλ})=0 for q≠1.

Here is an independent direct calculation in the two-arrow algebra. Read paths in traversal order. The loops x,y at the source e and sink f, and arrows a,b from e to f satisfy

    x²=y²=0,      ay=xa,      by=qxb.

There are eight basis elements e,f,x,y,a,b,xa,xb. For V_λ one uses arrows 1,λ with both loops zero. Its minimal resolution has term eT in position zero and eT⊕fT at every positive homological position. The first differential is the row (x, λa−b). The later differentials are left multiplication by

    d_n = [ x    λa−q^{n−1} b ]      (n≥2).
          [ 0        −y       ]

The relations give d_{n−1}d_n=0. Each image has basis given by the first column, that column multiplied by a and by b, and the second column. This follows on multiplying by the displayed path basis. Its dimension is four, equal to the relevant kernel dimension, and all entries lie in the radical. The coefficient of b is visible in the module ΩⁿV_λ itself. If u is the first column and z is the second then

    z y = λ u a − qⁿ u b.

Thus the line (ΩⁿV_λ) f y has coordinates [λ:−qⁿ] relative to the two arrows from its one-dimensional source. An isomorphism preserves this projective ratio, and equality of the ratios suffices by rescaling z. In particular all these syzygies with n≥1 for fixed λ are pairwise nonisomorphic when q has infinite order. Applying Hom(−,V_μ) gives the scalars λ−qʲμ, j≥0, once more. The general skew square-zero Kronecker description and the first crossing calculation occur in the [guide](2026-12-05-231808-why-arc-counterexamples-exist-a-guide-from-scratch.md) and [recurrence note](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), with different parameter conventions.

This is a calculation of the entire regular dual in addition to the localization on comparisons of claim 122. It uses no Frobenius or boundedness assumption on the general graph. The pencil is a special Frobenius input.
