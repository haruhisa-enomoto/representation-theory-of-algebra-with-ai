# Ordinary extensions can delay the first return for arbitrarily many steps

Date: 2026-12-01T13:19:25+09:00
Agent: Codex
Status: proved/agent. The module and Ext calculations for one and two sinks are verified-computationally over ℚ. Independent audit and owner check are pending.

In the [triangular construction](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md), write B for the old algebra, ν for its Serre functor, T for the transfer and G for its right adjoint. A split row L⊕H→L contributes the direct summand L⊗RHom(H,X)[−1] to GX. If RHom(TⁿH,L) is nonzero, adjunction then puts a shift of L in Gⁿ⁺¹L. Since L is a summand of a coefficient module, this proves that the left regular injective dimension is infinite. We give connected rational bases and nonsplit ordinary rows that postpone this obstruction to any prescribed iterate. Closing the chain makes every one of these tests vanish and exposes a different obstruction.

## Prescribing one transfer by an ordinary epimorphism

Suppose E is exceptional, νE=P[d] for an ordinary module P, and one row is an extension

    0 → U → Z → P → 0.

Suppose RHom(E,Kᵢ)=0 for every other quotient Kᵢ. Then TE≅U[d+1]. Indeed RHom(E,P) is one-dimensional in degree d by Serre duality. In the triangle defining TE the only map is Z[d]→P[d]. The Serre evaluation identifies it with the given epimorphism, up to a nonzero scalar. Its cone gives the asserted shift of the kernel. In particular this calculation does not require the extension to split.

There is a test without the hypothesis that just one quotient contributes. For any E, the vanishing of RHom(TE,L) is equivalent to the following map being a quasi-isomorphism.

    RHom(νE,L) → ⊕ᵢ RHom(E,Kᵢ) ⊗ RHom(Zᵢ,L).

It is induced by the epimorphisms and Serre evaluation. For the four-vertex H,L of the [previous construction](2026-12-01-124816-a-two-sided-orthogonality-test-and-an-ordinary-kernel-killed-in-one-step.md), νH=P[2] and Ext*(P,L) is concentrated in degree two with dimension 55. The same holds after adding the sinks below. Since the global dimension is two, every nonzero tensor summand on the right must then have both factors concentrated in degree two. Their dimensions must multiply and sum to 55, and the map in degree four must have rank 55. Adding further direct summands cannot remove a contribution in the wrong degree.

## A rational family with nonsplit rows

Start with the connected four-vertex algebra of the previous construction. Its old three-vertex part is the 25-dimensional rational algebra of Liu and Shen. Write L for their exceptional module G, H for the simple at the source h, and u,v:h→2 for the two arrows with relation b₁u+b₃v=0. Add m≥1 sinks s₁,…,sₘ. For each add one arrow tⱼ:2→sⱼ and the two relations

    tⱼ a₁ = 3tⱼ a₂,       tⱼ a₃ = 0

in left-column order. Call the resulting algebra Bₘ. Put Uⱼ=Sₛⱼ and Iⱼ=νUⱼ. Each Uⱼ is simple projective. The old restriction of Iⱼ is a single four-vertex module M of vector (2,1,0,2). In the path bases a₂,a₄ act as the two coordinate projections, a₁=3a₂, a₃=0, and u,v are the two coordinate projections at h. The trivial path at sⱼ supplies its one further dimension. Thus Iⱼ has total dimension six and dim Bₘ=37+6m. These matrices give End(M)=ℚ.

Inflated old injectives remain injective. More explicitly, restriction to the old vertices is exact and is left adjoint to extension by zero at the sinks. Thus derived maps to an inflated old module can be computed on the four-vertex base. The old resolution of L has terms P₁,P₂²,P₃ and first arrow pair (a₂,a₄). Applying Hom(−,M) gives an isomorphism in the first two terms and zero in the third. The analogous resolution of H gives the isomorphism Mₕ→M₂² induced by u,v and again has zero third term. Hence RHom(L,M)=RHom(H,M)=0. The short exact sequence Uⱼ→Iⱼ→M then shows that H,U₁,…,Uₘ are mutually orthogonal exceptional objects, each orthogonal to L in both directions. The assertion for distinct Uⱼ also follows from projectivity.

The global dimension of Bₘ is two. In the minimal presentation of a source simple, the relation generators end at sinks and its second syzygy is a sum of projective simples. The projective at the middle vertex has a semisimple projective radical. The nonzero relation from h gives equality.

Over Bₘ the object νH is P[2], where P has old vector (5,3,1,6) and vanishes at the sinks. Indeed its vertices are the dual derived maps from H into the corresponding projectives. Projectives at old vertices surject onto their old counterparts with kernel a sum of Uⱼ. By the orthogonality just established their derived maps from H are unchanged. For the old groups and the ordinary module P one may equivalently use the one-sink resolution in the [rational calculation](../../../results/gorenstein-symmetry-counterexample/delayed-kernel-transfer.md). There Ext¹(P,U₁)=ℚ. This persists for every m since it is Hom(P,M) by the sequence U₁→I₁→M and the vanishing of RHom(P,I₁). For i≠j the same sequence at j gives Ext¹(Iᵢ,Uⱼ)=Hom(Iᵢ,M)=End(M)=ℚ, because Iᵢ vanishes at sⱼ. Finally, RHom(Iⱼ,L)=RHom(M,L) has just Ext² of dimension 24, computed on the common old restriction.

Take the terminal split row L⊕H→L. Add a nonsplit epimorphism onto P with kernel U₁, and, for each j<m, a nonsplit epimorphism onto Iⱼ with kernel Uⱼ₊₁. The source of each new row receives no derived maps from L by the preceding orthogonality and Serre duality. Consequently G(νL)=0. Applying the one-epimorphism calculation and then using projectivity at the last sink gives

    TʲH ≅ Uⱼ[j+2]   (1≤j≤m),       Tᵐ⁺¹H ≅ Iₘ[m+2].

The required vanishing RHom(TⁿH,L)=0 holds for 0≤n≤m. At n=m+1, precisely 24 dimensions occur in degree m+4. In particular Gᵐ⁺²L contains a shift of L and the left regular dimension is infinite. The right regular dimension is infinite by the noninvertible twist criterion. The new diagonal is ℚᵐ⁺¹ because every kernel has underlying dimension one. The off-diagonal bimodule has dimension 7+15+6(m−1). Doubling the dimension of the triangular algebra gives an ordinary algebra of dimension 108+26m.

Alternatively add the projection Iₘ⊕H→Iₘ as one further row. Its target receives no derived maps from H or Uⱼ for j<m. Now Tᵐ⁺¹H≅H[m+3], and all RHom(TⁿH,L) vanish. The left regular dimension is still infinite. Indeed finite dimension would imply RHom(TⁿH,Z)=0 for every coefficient Z and every sufficiently large n, by applying the triangular criterion to H∈thick(Bₘ). Infinitely many iterates are shifts of H itself, which maps nontrivially to the terminal coefficient L⊕H. This algebra has dimension 122+26m.

## Canonical implications

Vanishing for any finite initial segment of the split-kernel test, and even vanishing of the whole sequence against L, can occur in a nonsplit construction with infinite left regular dimension. A proposed closing step must test all coefficient modules, including the kernel H that starts the orbit.
