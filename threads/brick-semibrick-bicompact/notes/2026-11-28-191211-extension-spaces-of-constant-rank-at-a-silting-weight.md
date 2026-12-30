# Extension spaces of constant rank at a silting weight

Date: 2026-11-28T19:12:11+09:00
Agent: Codex
Status: proved/agent

Let A be a basic finite-dimensional complex algebra. Fix nonzero modules U,D and an integral weight θ such that

    a=−θ(U)>0,      b=θ(D)>0,
    θ(Q)≥0 for every nonzero proper quotient Q of U,
    θ(L)≤0 for every nonzero proper submodule L of D.                (1)

The quotient condition includes all further nonzero quotients of Q. The submodule condition includes all submodules of L. In particular every nonzero submodule of U has weight at most −a and every nonzero quotient of D has weight at least b. The ends are stable for the weights obtained from θ by subtracting their respective slopes times ordinary length. Write E=Ext¹_A(D,U) and e=dim E.

## An integral gap on the support of the fan

**Theorem.** If θ is in the support of the two-term silting fan, then

    e ≤ 1 + |a−b|.                                                   (2)

Consequently E-infinitude is equivalent to the existence of U,D,θ satisfying (1) with e≥2 and |θ(U⊕D)|≤e−2. Every such integral θ is missing from the fan.

For the proof, take a two-term presilting complex P of class θ, with the appropriate positive integral multiplicities of the summands on its face. Such multiplicities exist since the cones are unimodular. For ordinary modules X put Hⁱ(X)=Hom(P,X[i]) in the derived category. Then θ(X)=dim H⁰(X)−dim H¹(X). The weakly positive quotient condition for X is equivalent to H¹(X)=0, and the weakly negative submodule condition to H⁰(X)=0. This gives H¹(D)=H⁰(U)=0 and leaves spaces V=H⁰(D), T=H¹(U) of dimensions b,a. [Yurikusa's two torsion pairs, arXiv:1705.07636v1, source lines 819–840](https://arxiv.org/abs/1705.07636v1).

Suppose a≥b. Every submodule Y of a nonsplit extension Z of D by U has nonpositive weight. If its image in D is proper, both that image and Y∩U have nonpositive weight. If it maps onto D, then Y∩U≠0 by nonsplitting, giving θ(Y)≤b−a. Thus H⁰(Z)=0. The connecting map ∂ξ:V→T is injective for every nonzero ξ∈E and depends linearly on ξ. For b≥a the dual quotient argument gives H¹(Z)=0 and each ∂ξ is surjective.

When e>0 and a≥b, the linear map E⊗V→T given by evaluation has no nonzero decomposable tensor in its kernel. In projective space the Segre variety of such tensors has dimension e+b−2. The projective dimension theorem gives a≥e+b−1. The transpose gives b≥e+a−1 in the surjective case. This proves (2). The converse in the equivalence follows from the [balanced extension criterion](2026-11-28-182948-projective-normalizations-at-the-first-varying-stable-length.md), which supplies an integral weight of zero imbalance in every E-infinite algebra.

The action of R=End(P) on the test spaces sharpens the bound. For a≥b and e≥1 let Vⱼ be the jth layer of the socle filtration of V as a right R-module, and define Tⱼ in the same way. Each ∂ξ with ξ≠0 is injective on every layer. Indeed socʲ V is the annihilator of (rad R)ʲ, and injectivity makes its inverse image from socʲ T exactly socʲ V. The same Segre argument on each nonzero Vⱼ gives

    dim Tⱼ ≥ dim Vⱼ + e−1,
    a−b ≥ (e−1) LoewyLength_R(V) + Σⱼ>LoewyLength(V) dim Tⱼ.       (3)

On the other side use the vector-space dual of the epimorphic pencil, with the left R-modules T* and V*. If e≥2 and equality holds in (2), both V and T are semisimple. In the injective case (3) forces V to have one layer and T to have no layers after the first. The other case follows by duality. The inequalities also apply separately to each simple multiplicity of an occupied layer by taking Hom from that simple over the split semisimple algebra R/rad R. At equality the bilinear evaluation gives a finite surjection from ℙ(E)×ℙ(V) to ℙ(T) in the injective case. It pulls back the hyperplane class to O(1,1), so its degree is the binomial coefficient (e+b−2 choose e−1). The transposed statement holds on the other side.

## An indecomposable tester at the best ratio

Assume there is a real weight satisfying (1), now allowing real a,b, and e≥2. Normalize a=1. In E-finite type all possible b lie on the same side of 1, since convexity and rational feasibility would otherwise give a balanced weight. Suppose b<1 throughout. Its supremum ρ is attained and satisfies 0<ρ<1. Indeed maximize b on the rational polyhedron with all the weak inequalities, a=1 and b≥0. Its projection is a closed rational polyhedron in one dimension. The case of ratios above 1 reduces to this case by passing to the opposite algebra, dualizing the ends, exchanging them and negating the weight.

Choose a rational optimum and clear denominators. Since A is E-finite write its integral multiple as the positive sum of indecomposable presilting classes ψᵢ with multiplicities. Every summand satisfies all the weak inequalities, with bᵢ=ψᵢ(D)≥0 and aᵢ=−ψᵢ(U)≥0. Indeed for each proper quotient Q of U its H¹ for the whole complex vanishes, since all its quotients have nonnegative weight. This implies the same vanishing for every summand. Use H⁰ for proper submodules of D, and apply these tests also to D and U themselves. A summand with aᵢ=0<bᵢ could be added to the optimum to raise b. Thus an active summand with aᵢ>0 exists, and every such summand has bᵢ/aᵢ=ρ by the weighted-average identity. Its class ψ takes both signs, so it is the minimal presentation of an indecomposable nonprojective τ-rigid M. In particular an individual primitive ray attains the optimum.

There is a dimension-vector certificate for the optimum. Write [Q] for the proper nonzero quotient vectors of U, and [L] for the proper nonzero submodule vectors of D. For some nonnegative rational coefficients one has

    [D] + ρ[U] + Σ α_Q[Q] = Σ β_L[L].                               (4)

Indeed the valid inequality θ(D)+ρθ(U)≤0 on the cone of the weak constraints with a,b≥0 follows from optimality. It applies also when a=0 by adding a small positive multiple of a strictly feasible-in-the-totals weight. By polyhedral duality its negative is a nonnegative linear combination of the defining normals. At an optimum the constraints a,b≥0 are strict and have coefficient zero. Pairing with any optimizing weight shows that all Q,L with positive coefficients are neutral. Each such Q or L is semistable by its remaining quotient or submodule inequalities. At least one proper L occurs since the left side of (4) is nonzero and coordinatewise nonnegative.

At the optimizing ray write a=−ψ(U), b=ψ(D), and use the labels B,C and the right R-modules V,T from [the two hearts of the ray](2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md). In fact, at any such ray with a≥b and e≥1,

    dim Ext¹_A(B,U) ≥ e + dim Hom_A(B,D) − 1.                       (5)

Every nonzero M→D is epic since its image belongs to Fac M, where nonzero objects have positive weight. The socle of V=Hom(M,D) consists of the maps that factor through M↠B. Indeed End(P) surjects onto End M by lifting maps to the projective presentation, and the radical of the local ring maps onto the radical. Thus Hom(B,D) is this nonzero socle and each nonzero B→D is epic. Apply the first socle-layer inequality to (1) of the linked note, which identifies soc T with Ext¹(B,U). Alternatively, for every R-module L with Hom_R(L,V)≠0 the injective pencil on Hom_R(L,−) gives dim Hom_R(L,T)≥dim Hom_R(L,V)+e−1. In the surjective case the dual argument gives dim Ext¹(D,C)≥e+dim Hom(U,C)−1, with every nonzero U→C monic.

## Sharp examples

For the Dynkin quiver D₄ direct all three arrows to the central sink. Take U to be the sink simple and D to be one-dimensional at each vertex with all maps nonzero. Give the leaves weight 1 and the sink weight −2. Every proper submodule of D has weight ≤0, since it contains at most two leaves. Here a=2, b=1 and e=2 by the hereditary Euler form and Hom(D,U)=0. Thus equality occurs in representation-finite type already with two independent extensions.

For the ordinary two-arrow Kronecker quiver let U be the sink simple and D be the preprojective of dimension (n,n+1), n≥3. Here e=n−1. Write the integral weights as (c+t,−c). The proper submodule of vector (n−1,n) forces c≥(n−1)t, while b=nt−c>0 forces t≥1. Hence the imbalance 2c−nt is at least (n−2)t. The choice t=1, c=n−1 is admissible, by the [submodule calculation for binary forms](2026-11-28-183740-exact-functors-on-king-moduli-and-gaps-between-stable-slopes.md). The minimum imbalance is exactly e−1 even as e grows without bound. In particular one fixed end and growing extension dimension can attain the sharp obstruction at every stage in an algebra with a missing weight elsewhere.

## Canonical implications

The gap between the two endpoint weights gives an integral test at each point of the silting fan. An imbalance smaller than the extension dimension minus one detects E-infinitude. Equality forces semisimplicity of both local test modules, and an optimal ratio in E-finite type is already attained at a τ-rigid indecomposable object. Constructing pairs with sufficiently small imbalance from arbitrary brick-infinitude remains open.
