# One trinomial relation and two flags

Date: 2026-11-18T12:08:46+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let Q be a finite acyclic quiver and let ρ be a nonzero linear combination of distinct parallel paths. Call an arrow shared if it occurs in at least two terms of ρ. If the subquiver of shared arrows is a disjoint union of directed paths, the algebra kQ/(ρ) satisfies Asai over every field, as do its geometric forms. In particular one defining relation with at most three path terms always satisfies Asai. For three terms, two distinct shared incoming arrows at one vertex would each use at least two of the three paths, and no one path could use both. The same holds for outgoing arrows. Acyclicity now gives the directed-path condition.

The full conjecture over each field is equivalent to the quartic source-to-sink test. Consequently, in any presentation of a failure in that test, the relation must have at least four terms and some vertex must have two distinct shared incoming arrows or two distinct shared outgoing arrows. This also applies after any choice of arrow bases. [The single-relation reduction](2026-11-18-120731-one-relation-socle-quotients-test-asai-over-each-field.md)

## Reducing each term to a map between two subquotients

Fix the dimensions and use framed representations. Arrows outside ρ are free. Put an integral interval normal form on each directed chain of shared arrows and reapply unrestricted changes of vertex bases at the end. The normal forms cover every geometric point. All lengths, images, kernels and splittings of their contiguous subpaths are now fixed in coordinate spaces over ℤ. Work over an integral base on which the finitely many nonzero coefficients of ρ are units.

Write S,T for the common input and output spaces of the paths. At most one term can consist entirely of shared arrows: along the shared subquiver there is at most one directed path from the input to the output. Write C₀:S→T for its fixed map including its coefficient, or zero if it does not occur.

For each other term i take the maximal shared prefix and suffix. Write K_i⊆S for the kernel of the prefix and B_i⊆T for the image of the suffix. Both lists form flags, allowing repetitions, since shared arrows at the input follow one chain and shared arrows at the output trace back along one chain. An empty prefix gives K_i=0 and an empty suffix gives B_i=T. If there is an all-shared path then K_i⊆ker C₀ and im C₀⊆B_i for every i. In fact these prefixes and suffixes lie on that very path.

The private arrows of term i give a string from S/K_i to B_i. At each intervening run of shared arrows factor its fixed map through its image, and for consecutive private arrows use the identity as the intervening map. Each original private matrix maps onto the space of effective matrices obtained by restriction to a fixed input subspace and projection to a fixed output quotient. This map of matrix spaces is split surjective, so unused entries contribute an affine space. The coefficient of the term can be absorbed in one private matrix. By definition a private arrow belongs to just this one term. The different strings have independent matrix variables, including when they pass through the same original vertex.

In each string fix an interval type and hence the rank e_i of its composite. A prescribed composite of that rank can be filled by the string whenever the interval type realizes it. These choices have smooth charts relative to the rank-e_i composite: locally use an invertible minor to carry the composite to its coordinate rank form, and use internal bases and endpoint pairs stabilizing that form on the standard interval representation. The stabilizer is smooth over ℤ by its block description. [Interval charts with a prescribed endpoint composite](2026-11-18-120731-one-relation-socle-quotients-test-asai-over-each-field.md#monomial-and-binomial-relations-of-arbitrary-length)

It remains to cover the endpoint matrices in all ranks. Write their factorizations as surjections f_i:S/K_i→P_i followed by injections g_i:P_i→B_i, where P_i has dimension e_i. Write f_i also for its composite on S and g_i for its composite into T. The required equation is

    Σ_i g_i f_i = −C₀.

## Choosing the image flag before solving the linear equations

Split S into coordinate summands D₁,…,D_h along the increasing flag of K_i. Each K_i is an initial partial sum; the last summand is a complement of the largest K_i when that complement is nonzero. On D_j allow f_i to be nonzero exactly for i in J_j, the indices for which D_j occurs after K_i. The sets J_j form an increasing chain. Terms with K_i=S necessarily have e_i=0 and may be omitted in choosing the endpoints. Unless C₀=0, it vanishes on all summands except possibly the last because every K_i⊆ker C₀. The image on the last summand is then its entire image. If there are no private terms, just test the fixed shared composite for zero.

For a prospective tuple g put W_j=Σ_{i∈J_j} im g_i. These W_j form a flag in T. Fix its dimensions and its relative position with the fixed flag of B_i, augmented at the bottom by im C₀. Require im C₀⊆W_h. This is a condition on the relative position alone. Flags in each such position have smooth parameter covers over the base: start with a coordinate representative of that position and act by the parabolic group preserving the fixed flag. This covers all points by choosing bases simultaneously adapted to two flags. Intersection ranks with all B_i are then constant.

Let j(i) be the first j permitting i. Choose g_i with image in B_i∩W_j(i). These choices form vector bundles. Impose injectivity of each g_i and that the collective maps from ⊕_{i∈J_j}P_i span W_j for every j, both open conditions. Now the column of the maps f_i on D_j must solve the linear equation with prescribed right side −C₀|D_j in W_j. The combined map of the permitted summands onto W_j is surjective, so the choices form a locally affine bundle. They give f_i vanishing on K_i as requested. Impose the surjectivity of the separate f_i openly. This parametrizes all solutions, including ranks zero, since every solution supplies its own image flag and its own relative position.

Finally attach the strings with composite g_i f_i, restore the original private matrix entries and change the bases of the shared chains. The resulting charts are smooth over one arithmetic base in all dimensions and cover each geometric fibre. Thus every representation-scheme projection is universally open there. The finite-field specialization theorem and scalar descent prove the assertion. [Specialization](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion)
