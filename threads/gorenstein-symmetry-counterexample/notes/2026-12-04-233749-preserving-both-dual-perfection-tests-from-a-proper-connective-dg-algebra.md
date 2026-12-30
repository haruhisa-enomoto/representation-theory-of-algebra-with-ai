# From a proper connective dg algebra to an ordinary algebra over the same field

Date: 2026-12-04T23:37:49+09:00
Agent: Codex
Status: proved/agent

Let Q be a unital dg algebra over a field k. Suppose its total cohomology is finite-dimensional, nonzero, and concentrated in [−d,0]. There is an ordinary finite-dimensional k-algebra A such that DQ is perfect as a right Q-module exactly when DA is perfect as a right A-module. The same equivalence holds for the two left modules. Here D is the complex k-dual and perfect means belonging to the thick closure of the regular module. The construction uses at most d scalar vertices. In particular, Gorenstein symmetry over k is equivalent to symmetry of these two perfection conditions for all proper connective dg algebras over k.

The case d=1 and the scalar triangular extension used below are due to Qiyue Tang. In larger amplitude, shifting the new projective before taking the universal extension removes the lowest degree while keeping the upper bound zero. The argument is included for both perfection conditions. [Tang, *Reduction of the Gorenstein symmetry conjecture to finite prime fields*, hexagon:2610.00397v3, §6, especially Theorem 6.1](https://hexagonmath.org/2610.00397v3)

## The two sides of the triangular extension

Form the lower triangular dg algebra T with diagonal Q,k and lower-left entry M=DQ with its right Q-action. Write u=eT and v=fT for its two representables. A right module is a triple (X,Y; Y⊗M→X) with X a right Q-module and Y a k-complex. The inclusion of (X,0) preserves and reflects perfection. It preserves it since (Q,0)=u. For reflection take the cone of the structure map, an exact derived functor which maps u to Q and v to zero.

The right dual summands of T are (0,k) and (DQ,DM; evaluation). The former is the cone of (M,0)→v, and thus is perfect exactly when DQ is right perfect. Under that condition the latter is an extension of (0,DM) by (DQ,0), both perfect since DM is proper over k. This proves the assertion on right duals.

For left modules, restriction Z↦eZ preserves perfection since eTe=Q and eTf=0. For a proper left T-module with perfect eZ, the counit Te⊗ᴸ_Q eZ→Z has perfect source and its cone is supported, up to quasi-isomorphism, at f. Indeed the cone has acyclic e-coordinate, and its f-coordinate is a submodule, proper since M⊗ᴸ_Q eZ is proper. Such a cone belongs to thick(Tf). Thus eZ perfect also suffices. The e-coordinates of the two left dual summands are DQ and D²Q≃Q, proving the left assertion.

## Shortening the amplitude

Assume d≥1 is the actual depth of the cohomology. Put P=H⁰Q, L=H^(−d)Q and m=dim L. Use cohomological shifts and set w=v[d−1]. For two perfect objects x,y put (x,y)ⁱ=Hom(x,y[i]). The representables give

    (u,u)ⁱ=HⁱQ,        (w,w)*=k in degree zero,        (w,u)*=0,
    (u,w)ⁱ=D H^(1−d−i)Q, supported in [1−d,1].

Choose a basis of (u,w)¹=DL as the coordinates of ε in a triangle

    wᵐ → W → u ─ε→ wᵐ[1].

Then (w,W)*=kᵐ in degree zero, and (W,u)*=(u,u)*. Applying (−,w) identifies (W,w)ⁱ with (u,w)ⁱ for i≤0 by precomposition with W→u, and gives zero in positive degrees. Here the boundary kᵐ→DL is exactly the chosen basis isomorphism. Applying (W,−) gives

    (W,w)ⁱᵐ → (W,W)ⁱ → HⁱQ → (W,w)^(i+1)ᵐ.

Consequently (W,W)* is supported in [−d,0]. At −d the arrow on the right is L→(DP)ᵐ. Its coordinates are the products εⱼx in H⁰(DQ), up to the common shift convention. Evaluation on the unit of P gives ±εⱼ(x), so this arrow is injective. The left term at −d is zero, and hence (W,W)^(−d)=0.

The object G=W⊕w generates per(T) by the triangle. Its derived endomorphism dg algebra Q′ is proper with cohomology in [1−d,0], by all four Hom calculations. The generator gives an equivalence per(Q′)≃per(T). To see that it transports the right-dual condition, for any perfect X the dual of Hom(X,−) is represented in the full derived category by X⊗ᴸDT. The representability of all these functors on perfects is equivalent to DT being perfect. For the converse at X=T, a perfect representative C gives a map C→DT by the restricted Yoneda lemma and this map is an isomorphism on cohomology by testing shifts of T. For the left-dual condition apply the same reasoning to the opposite perfect category, identified with the perfect left modules by projective duality. In particular Q′ has the same two perfection tests as Q.

Iteration terminates after at most d steps. A dg algebra concentrated in cohomology degree zero is linked to its ordinary H⁰ by the multiplicative good truncation and a pair of quasi-isomorphisms. Its H⁰ is finite-dimensional. For an ordinary algebra, perfection of the right dual is exactly finite injective dimension of the left regular module, and vice versa. This gives A with the stated orientations.

## One-sided Serre subcategories

Let an enhanced k-linear triangulated category have a Serre autoequivalence S. Suppose G has finite total graded self-Hom, has no positive self-Hom, and C=thick(G) satisfies SG∈C but G∉S(C). Then the same field admits an ordinary GSC counterexample, with finite left regular injective dimension. Indeed Q=RHom(G,G) has the required amplitude and per(Q)≃C. The restriction of S is its right Serre functor. If a left Serre functor existed too, the two would be quasi-inverse by their two representing isomorphisms and full faithfulness, contradicting G∉S(C). The hypotheses with the inverse functor give the opposite orientation. This applies to a silting generator of C, with arbitrary negative self-Hom. Finding an actual such subcategory remains open. [Earlier inverse-Serre closures and a strictly increasing surface example](2026-12-01-123117-finitely-many-inverse-serre-translates-must-generate-the-orbit.md)
