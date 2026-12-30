# Finite socle configurations lift witnesses through two radical layers

Date: 2026-11-18T18:06:04+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Consider the [two scalar submodule tests](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md) on a finite coefficient E. Work with its geometric basic action R and write J=rad R. A failure has an arbitrary nonzero witness and no finite witness. Assume J²E=0. For any semisimple submodule B with JE⊆B, the line interval from 0 to B gives an ordinary pair on the hereditary quiver with a common source and one sink for each simple in B. The number of arrows at a sink is its multiplicity in B. Restrict the fixed tests as in [the interval construction](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#restriction-to-an-interval) and include the old injective cogenerator on the outgoing side.

**Theorem.** In a failure, the torsion-free half on this hereditary interval has infinite representation type. Dually the torsion half on the interval from B to E has infinite representation type. When E has just one composition-factor type, the cutoff d cannot be either endpoint 0 or length(E)−1. A direct sum of at least three nonzero such coefficient modules therefore has every-field finite detection, with arbitrary tests. Every bicompact pair on its geometric scalar one-point extension from a one-simple old algebra satisfies Asai, including over arbitrary starting fields.

There are also explicit restrictions with no summand hypothesis. Write b=dim JE and t=dim E/JE in basic coordinates, and let U⊆Hom(E/JE,JE) be the action space of J. With one composition-factor type a failure has either

1. d=b−1 and dim Ux≥b−1 for every nonzero top vector x, or
2. d=b and dim(λU)≥t−1 for every nonzero functional λ on JE.

In particular, b,t≥dim U+2 suffice for finite detection over every field. A coefficient with a simple direct summand S and complement X having no simple direct summand can fail only if d=b and Ux=JE for every nonzero x in the top of X.

## Lifting when one interval has finitely many indecomposables on the required side

Assume the scalar test fails. Spread its two tests and action over a finitely generated integral arithmetic base. After localization, every geometric closed fibre has a finite nonzero common orthogonal, while the geometric generic fibre has none. This is the [finite-field specialization argument](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) applied to the source-generated module model with the old injective cogenerator. Choose compatible splittings of E and the simple idempotents on the same base. Fixed interval tests commute with specialization after keeping the ranks of their defining matrices.

On the generic fibre the restricted pair has no finite common orthogonal by the interval reduction and is functorially finite by [hereditary Asai](2026-11-12-030533-hereditary-asai-over-every-field-by-common-presentations.md). If its torsion-free half has finite representation type, there is one localization on which this half is the additive closure of the specialized finite list. Indeed the finite two-term silting certificate for the pair, the finite membership filtrations for both tests and the finite additive torsion-free class all spread. [Spreading the pair and its finite half](2026-11-18-115104-finite-quotient-halves-exclude-all-preinjective-cuts.md#the-two-step-filtration-for-witnesses)

Take any finite closed-fibre witness with kernel K⊆E⊗V. Put H=K∩(B⊗V). The source-generated configuration (V,H) on the interval receives no map from its incoming test. A nonzero such map would lift to the full coefficient, then compose to (V,K) with the same nonzero source map. Consequently (V,H) is a direct sum of configurations from the finite list. A source-generated direct sum has only source-generated summands.

In idempotent coordinates split E into Bⱼ and complements Tᵢ for E/B. These two layers are semisimple, and the radical actions are fixed spaces Uⱼᵢ of matrices Tᵢ→Bⱼ. For fixed H=(Hⱼ), where Hⱼ⊆Bⱼ⊗V, form the linear spaces

    Lᵢ(H) = {z∈Tᵢ⊗V | (a⊗1)z∈Hⱼ for all j and all a∈Uⱼᵢ}.

Each Lᵢ commutes with direct sums of configurations. Localize once so these kernels are vector bundles for the finitely many list members, simultaneously for all i. For every tuple of multiplicities their direct sums then give the kernels in all fibres. Every invariant K with intersection H is specified by arbitrary subspaces Zᵢ⊆Lᵢ(H) and arbitrary linear maps Zᵢ→(Bᵢ⊗V)/Hᵢ at common vertices. This follows by writing the projection of K in Tᵢ⊗V as Zᵢ and lifting it by the indicated graph modulo Hᵢ. The defining conditions on Lᵢ are exactly radical invariance. Absent coordinates contribute zero spaces. [Two-layer coordinates](2026-11-18-154404-two-radical-layers-and-a-simple-middle-with-full-products.md#two-radical-layers)

For each direct sum, Grassmann bundles for the Zᵢ followed by the bundles of graph maps cover these possibilities. Scalar frames on V recover any chosen copy of the direct sum H. The resulting parameter spaces are smooth over the same arithmetic open, independently of all multiplicities and ranks. The two Hom vanishings are open on each of them. A closed-fibre witness in one such open therefore gives a geometric generic witness in that chart, a contradiction. Dualizing the argument uses the annihilator of B in E* as the first interval of the reversed tests. On a hereditary star every representation splits into its source-generated submodule and an old semisimple complement. On the source-generated configurations the finite annihilator duality interchanges the two Hom tests and preserves indecomposability. Thus finiteness of the torsion half on the top interval gives finiteness of the reversed torsion-free half, including its finitely many old simple types. This proves both necessary infinite-type assertions.

## The remaining lengths of a one-simple coefficient

If d=0, apply the theorem with B=soc(E). A socle of length one gives a one-arrow hereditary interval of finite representation type. For socle length at least two, the first increment on the socle interval gives a finite preprojective torsion-free half by the [strict Kronecker slope bound and sink reflection](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#a-first-increment-at-the-socle). Either alternative contradicts the theorem. The dual excludes d=length(E)−1. Three nonzero direct summands exclude all interior d by the semisimple interval of length three in [Claim 162](../CLAIMS.md#162-kronecker-intervals-give-asai-for-one-point-extensions-of-a-one-simple-algebra).

Use B=JE for the remaining restrictions. Both [0,B] and [B,E] are semisimple intervals. The first-or-last increment rule on whichever one changes sides leaves just d=b−1 or d=b after removing the two endpoints. In the first case, if dim Ux≤b−2, take the inverse image of kx over B and choose inside B a subspace A of dimension b−2 containing Ux. These give a semisimple quotient of length three across d. In the second case, if dim(λU)≤t−2, take a top plane killed by λU. Its inverse image over B modulo ker λ is again a semisimple quotient of length three across d. Both contradict the first-or-last increment rule. The stated sufficient inequality follows since both images have dimension at most dim U.

Finally suppose E=X⊕S with no simple summand in X. An interior d=b−1 would be contradicted by evaluating the first bound on the top vector of S, since then b≥2. In case d=b the common kernel of λU on the top has dimension at most one, and already contains the top of S. Thus λU kills no nonzero element of the top of X in common, for every nonzero λ. This is equivalent to Ux=JE there. The ordinary extension statement and the descent to every field follow as in the [one-point argument](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#interior-cutoffs-and-ordinary-one-point-extensions).

## Canonical implications

The two-layer criterion in Claim 64 now uses finite representation type of the required half on either semisimple interval. For one simple type it leaves two adjacent lengths, with the stated row or column lower bounds, and settles arbitrary sums of at least three nonzero modules without constraints on their acting images.
