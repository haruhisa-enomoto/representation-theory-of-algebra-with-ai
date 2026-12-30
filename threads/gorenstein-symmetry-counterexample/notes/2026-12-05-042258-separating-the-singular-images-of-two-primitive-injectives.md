# Separating two primitive injectives by the syzygies of their restrictions

Date: 2026-12-05T04:22:58+09:00
Agent: Codex subagent asymmetric_seeds
Status: proved/agent

Let R be a finite-dimensional algebra and let restriction to an idempotent, with any fixed Morita identification of its module category, give an exact functor ρ from finite right R-modules to modules over a finite-dimensional selfinjective algebra T. A finite module Y over T defines h(Z)=sup{n∈ℤ : Hom_st,T(Y,Z[n])≠0}, using h(0)=−∞ and stable shift [1]=Ω⁻¹. Suppose h(ρP)≤0 for every projective R-module P. If 0→Ω_R V→P→V→0 is a projective presentation with P projective, the long exact sequence in stable Hom over T gives

    h(ρΩ_R V) ≤ max(0,h(ρV)+1),
    h(ρΩ_R V) = h(ρV)+1 whenever 0 < h(ρV) < ∞.

For the equality, at the top degree b=h(ρV)>0 the map from Hom(Y,ρV[b]) to Hom(Y,ρΩ_R V[b+1]) is an isomorphism, as both adjacent groups on ρP vanish. These assertions apply to minimal syzygies.

Suppose that, for two right primitive injectives J_1,J_2 of infinite projective dimension, there is a t₀≥0 for which 0<h(ρΩ_R^{t₀} J_1)<∞ and h(ρΩ_R^{t₀} J_2)<h(ρΩ_R^{t₀} J_1). The distinct heights, with the first positive, persist for all t≥t₀ by the displayed bounds. Consequently no positive finite multiple of J_1 is isomorphic in D_sg(R) to a positive finite multiple of J_2. Indeed an isomorphism in the singularity category between ordinary modules is represented by a stable morphism at a sufficiently high common syzygy, with an inverse at some further finite stage by the usual direct limit on stable Hom. Thus some common syzygy stage has an isomorphism modulo projectives. Adding projective summands produces an actual isomorphism, while such summands have height ≤0 on restriction. Taking a nonzero finite multiple preserves the height. This contradicts the two distinct heights at that stage.

This applies to the actual rational directed Tachikawa pair of counterexample claim 103 with any shift X satisfying Ext_T^{>0}(X,N)=0. In the notation of [the two boundary shifts](2026-12-04-231849-two-boundary-shifts-and-the-primitive-injectives-of-their-endomorphism-algebras.md), T is symmetric, G=T⊕N, H=End_T(G), V_A=D Hom_T(A,G), I=V_N. Take

    R=End_H(H⊕I⊕V_X).

Restrict at H and then at the old T-labels as in that note. All R-projectives restrict to add(T⊕N⊕X), with ρV_N=N and ρV_X=X in the label notation. A stable shift of the separating probe Y_N given there has h(N)=0 and h(X)=−∞. It follows that every projective has restriction height ≤0. Both new right injectives J_N,J_X have infinite pd; their second syzygies restrict to Ω_T²N,Ω_T²X, respectively. This follows from the two-term presentation using old projective-injectives for each V_A and holds with the same stable objects even if one takes a nonminimal presentation. Thus h(ρΩ²_R J_N)=2 and h(ρΩ²_R J_X)=−∞ (or ≤0 after adding projective contributions). The general obstruction now excludes every imperfect evaluation module for R. It applies even though the V_X-mark has infinite injective dimension, a case outside the Nakayama-orbit recurrence. It distinguishes the two imperfect rows through their whole syzygy tails.
