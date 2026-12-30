# Two consequences of the one-sided orbit criterion

Date: 2026-12-05T05:58:22+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

In [the one-sided presilting orbit criterion](2026-12-05-052946-a-one-sided-presilting-orbit-suffices-for-ordinary-arc.md), the final ordinary module can also be obtained by one ordinary syzygy without making a simple deletion. In fact take any finite module M over any finite-dimensional algebra A such that pd M is infinite, Extⁱ(M,M)=0 for i>0 and Extⁱ(M,A)=0 for i≥2. Then ΩM is a nonprojective ARC witness over A itself. Its positive regular Ext vanishes by dimension shift. For a projective cover with kernel ΩM the two long exact sequences give, for every i≥1,

    Extⁱ(ΩM,ΩM) ≅ Extⁱ⁺¹(M,ΩM),
    Extⁱ(M,M) → Extⁱ⁺¹(M,ΩM) → Extⁱ⁺¹(M,P₀).

The flanking terms vanish. Infinite projective dimension of M guarantees nonprojectivity of ΩM. In particular the scalar-vertex shortening argument in the linked note needs no assumption on the division rings of its ordinary algebra at this last step.

The same orbit criterion forces unbounded numbers of presilting summands on its original finite-global-dimension base B. This consequence was observed independently by the injective and graded assignments. Replace F by the power in the linked note. The counit on FʲE gives full comparison of maps from FʲE into any target with maps from Fʲ⁺¹E into its image. Thus RHom(FʲE,FⁱE)=0 for j>i, and F induces isomorphisms of all diagonal endomorphism algebras. Choose a nonzero indecomposable summand U of E. The FʲU are indecomposable, pairwise nonisomorphic even up to shift, and presilting. Given any finite initial segment, choose shifts aⱼ successively so that aⱼ−aᵢ is at least the largest nonvanishing degree of Hom(FⁱU,FʲU[*]) for all i<j for which this complex is nonzero. Such a bound exists by smoothness and properness. The shifted summands then form one presilting direct sum, by the backward orthogonality and these forward bounds. A further iterate is left orthogonal to the entire thick subcategory of that sum. In particular even a sum attaining the number of simples of B need not generate if the desired orbit exists. This consequence supplies a necessary test for the orbit strategy.
