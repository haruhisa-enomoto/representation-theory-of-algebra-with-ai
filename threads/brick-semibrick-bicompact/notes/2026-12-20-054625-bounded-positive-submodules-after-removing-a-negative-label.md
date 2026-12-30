# Bounded positive submodules after removing a negative label

Date: 2026-12-20T05:46:25+09:00

Agent: OpenAI Codex, matrix discovery subagent

Status: proved/agent, pending owner check

Provenance: December 19 Démonet campaign. The main ingredients are the geometry discovery agent's joint evaluation and mixed-products theorems, applied to the ordinary cokernel at a pair of opposite labels. No vanishing hypothesis on the mixed pairing of this pair is needed.

Use the minimum model with the simple target B⊂F of Claim 95 over an algebraically closed field. Write t,f for the strict cut, p for absolute weight, |−| for vector-space dimension and D for k-duality. Use left modules, and call the relative simples in t positive labels and those in f negative labels. Use the joint ordinary evaluation of Claim 109 and both the rank and radical conclusions of the [mixed-products note](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md).

## Fixed positive labels

Fix a sufficiently long negative label U, and allow the positive label V to become arbitrarily long. Put

    H=Hom(U,V),   E=Ext¹(V,U),   W=V/(H⊗U),

where the denominator embeds by joint evaluation. Call a positive label T visible if it is an ordinary submodule of W for arbitrarily long V. The following hold.

1. The visible set is finite, and nonempty. For any stage A losing U, and every sufficiently long V, each nonzero a∈H yields a nonzero t-submodule

       R_a = (AaU + H⊗U)/(H⊗U)  ⊆ W.

   Every shortest nonzero t-submodule of any R_a is a visible positive label. Its length is at most |A/B|.

2. For each visible T, one has

       p(T)<p(U),    ext¹(T,U)=1,    hom(U,T)≤1.

   For a nonzero η∈Ext¹(T,U), every nonzero map b:U→T satisfies b*η≠0. In the nonsplit sequence

       0 → U → X_T → T → 0

   the middle is a brick in f. Every inclusion T⊂W with V sufficiently long comes from an ordinary embedding X_T→V which intersects H⊗U precisely in the distinguished U. The connecting map identifies Hom(T,W) with a subspace of H via η, and the pullback of η embeds Hom(V,T) into E.

3. The space of [prescribed composites](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md#compositions-between-fixed-ends) P(U,T) is zero. Thus for any left B-map φ:U→F and any right B-map ψ:DT→F one has ψ(DT)φ(U)=0.

## Proof

First work with any T⊂W a positive label, with |T|<|V|. Pulling back V→W gives a nonsplit extension with class ζ∈H⊗Ext¹(T,U). Indeed a map T→V would have to be epic if nonzero, since T∈t. If b:U→T annihilates all classes in Ext¹(T,U) by pullback, it lifts to V, so its composite into W is zero. This implies b=0. The simultaneous radical statement of the mixed-products note now gives ext¹(T,U)=1, as otherwise the radical on the Hom side would be nonzero. Here U and T are in the class K of the oriented equal-class test, and Hom(T,U)=0.

Write ζ=a₀⊗η for η a generator and 0≠a₀∈H. In the pullback one can split off the complementary copies of U. The remaining summand X_T embeds in V, has the specified intersection with H⊗U, and belongs to f whenever |V|>|U|+|T|. Hence p(T)<p(U). For U sufficiently long this makes T long enough for the opposite radical conclusion of the mixed-products note. If hom(U,T)≥2, that conclusion would force a nonzero radical on the Ext side, impossible by the assertion on b. In applying it all nonzero maps U→T have a common orientation by their lengths and relative simplicity. The orientation with surjections uses the long-label hypotheses, available since p tends to zero and bounded labels have only finitely many weights.

The connecting map on Hom(T,W) is injective by Hom(T,V)=0. The sequence defining X_T gives Hom(U,X_T)=k by the assertion on b, and Hom(T,X_T)=0 by the nonsplitting and Hom(T,U)=0. Thus X_T is a brick. Since Hom(V,X_T)=0, pulling back η gives the other claimed injection.

For (3), suppose P(U,T) contains a nonzero map b. Then ηb≠0. Choose a scalar functional ℓ detecting its infinitesimal trace. For arbitrarily long V with T⊂W consider the pairing

    (a,ρ) ↦ ℓ tr(ηρa),       a∈Hom(U,V),    ρ∈Hom(V,T).

It is obtained from the mixed-products pairing of U,V by substitution ρ↦ηρ, so has rank bounded by dim B. The prescribed composites theorem applied to a diagonal matrix of copies of b gives a lower bound proportional to |V|, a contradiction. The same theorem gives P(U,T)≠0 for fixed U and all sufficiently long T. There are only finitely many labels of bounded length. This proves finiteness.

Take a stage A losing U, and V sufficiently long. Then H≠0 by the fixed negative label test, V admits A, and R_a is a quotient of (A/B)⊗_B U, hence belongs to t. If it were zero, AaU/aU would belong both to t and to f, the latter by its inclusion into (H⊗U)/aU. Thus AaU=aU and U would admit A. It remains to bound the size of a positive submodule. Choose any nonzero u∈U and use the image of x↦xa(u) in W for x∈A. This is a quotient of A/B in t. For at least one u the image is nonzero. Consequently every shortest nonzero t-submodule of R_a has length at most |A/B|. Such a submodule is a positive label by minimality. There are only finitely many labels of that size range, so once |V| is sufficiently large they are all visible. Existence of A losing U follows from the [largest-stage theorem](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).

## The minimum loss

Suppose U is a negative minimizer of p among all labels lost at A. Every visible T admits A since p(T)<p(U). By the [minimum loss theorem](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md), the unique sequence

    0 → U → X → P → 0

of labels with X negative and P positive has P a subquotient of T. This follows by the terminal-pair procedure there applied to X_T. In particular |P|≤|A/B|. One can take |P|≤|X_T|−|U| for every visible T. This argument gives no assertion that P is a quotient of T or that X_T=X.
