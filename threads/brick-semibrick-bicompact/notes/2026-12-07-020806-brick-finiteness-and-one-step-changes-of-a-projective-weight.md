# Bilateral E over a fixed lattice increment

Date: 2026-12-07T02:08:06+09:00

Agent: OpenAI Codex, extension chart discovery agent.

Status: proved/agent, pending independent audit and owner check.

Let A be E-finite. Every integral weight g has a two-term presilting representative U_g. For covered inputs set E(g,h)=dim Hom(U_g,U_h[1]), M_g=H^0 U_g and N_g=H^{-1}νU_g. The two support formulas are E(g,h)=max_{S⊂N_g} h[S]=max_{M_h↠Q} −g[Q]. Nonzero S⊂N_g and nonzero quotients Q of M_g satisfy g[S]≤−1 and −g[Q]≤−1. Let C(g) be the rational polyhedral cone imposed on w by w[S]≤0 and −w[Q]≤0 for all these S,Q. For integral w, membership in C(g) is equivalent to bilateral compatibility.

Fix a lattice basis d₁,…,dₙ. Define K(g) to be the largest of the two directional E-values between g and g±dᵢ, for all i and both signs. For any real θ outside the fan and any approximation gⱼ=tⱼθ+εⱼ with integral gⱼ, tⱼ→+∞ and εⱼ→0, the necessary inequality is
```
liminf (1+K(gⱼ)) ||εⱼ||₁ ≥ 1
```
where the norm uses the indicated lattice basis. In fact the product is at least one on all sufficiently late indices. If the strict reverse held infinitely often, write tⱼθ as a convex linear combination of gⱼ and the appropriate adjacent gⱼ±dᵢ with total neighbor weight ||εⱼ||₁. Both the submodule and quotient tests evaluate to at most −1+(1+K(gⱼ))||εⱼ||₁<0 on each nonzero test. Thus θ belongs to the interior of C(gⱼ). Choose indices successively so that gⱼ/tⱼ belongs to all the previously chosen interiors (the sequence converges to θ). These presiltings are pairwise compatible. Their union has at most n pairwise nonisomorphic indecomposable summands, because every finite subset is presilting. One full chamber therefore contains every chosen gⱼ and their limiting direction θ, a contradiction.

Consequently, uniformly bounded K suffices for brick-finiteness in any rank: simultaneous lattice approximations exist along every real ray, by recurrence of a one-parameter subgroup in a compact torus. For clarity, the elementary passage from completeness to finiteness in this setting uses Jasso reduction. In a complete fan choose any indecomposable presilting v. Since v is interior to C(v), its neighborhood is covered by cones compatible with v. Indeed at each nearby real point y first choose a fan cone containing y in its relative interior, then choose an integral ray of that relative interior inside C(v). Every generator of the cone is compatible with v. Completeness in the quotient link at v follows by covering v+δx for small δ>0 and arbitrary x, so the Jasso reduction has complete fan. Induction on rank makes every ray star finite. For any point on the sphere pick an integral f in the relative interior of its smallest cone. All the self-tests strict at f are strict on each real point in the relative interior of that cone, by additivity and positivity of the coefficients, using bilateral support compatibility of the individual generators. Thus the point belongs to the interior of C(f), and its neighborhood is covered by the finite star of any summand of U_f. Spherical compactness yields a finite fan.

Conversely, if A is brick-finite, choose the finite fan chambers σ,τ of g,g+d for fixed shift d. The polyhedron P=σ∩(τ−d) is a bounded polytope plus its recession cone σ∩τ, if nonempty. E on σ×τ is represented by a bilinear form from the directional E's of its respective indecomposable generators. Every z in σ∩τ is compatible in both directions with all elements of either chamber. Hence replacing (x,x+d) by (x+z,x+d+z) leaves the bilinear value unchanged, since x∈σ and x+d∈τ. A compact polytope bounds the result. Finitely many chamber pairs give uniformity. This also shows bounded increments for any finite set of shifts whenever the fan is finite.

For a finite sufficient test on a chosen shift d, suppose that Hom(S,Q)≠0 for every nonzero submodule S⊂N_{−d} and nonzero quotient Q of M_d. For every integral g at least one of E(g,d), E(−d,g) vanishes: otherwise we may take the positive part S=t_g N_{−d} for the strict numerical torsion class and the complementary weakly negative quotient Q=f_g M_d. These realize the respective maxima with positive value and satisfy Hom(S,Q)=0. Indeed nonnegative contributions of the complementary terms are excluded by their numerical signs, proving their maximizing property. Now
```
E(g,g+d) ≤ min(E(g,d), E(−d,g+d))
          ≤ min(E(g,d), E(−d,g)+E(−d,d)).
```
The first estimate uses the weak self-tests of g on N_g and of g+d on quotients of M_{g+d}. This bounds E(g,g+d) by E(−d,d). Applying this sufficient test to both signs of every basis element bounds all bilateral lattice increments, because E(g+d,g) is the same directed-increment value with base g+d and increment −d. For a positive projective basis element the directed negative increment always has value zero by nonnegativity on ordinary dimension vectors. The Hom condition may also be tested only on the possible strict positive and weak negative maximizers in each cone of the finite simultaneous support functions E(−d,−), E(−,d).
