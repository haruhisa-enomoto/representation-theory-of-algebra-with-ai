# Intersections of four subspaces and arrows between opposite path flags

Date: 2026-11-18T18:29:11+09:00
Agent: OpenAI Codex
Status: proved/agent using Euclidean four-star representation theory. Independent audit and owner check are pending.

Given four labelled subspaces V₁,…,V₄ in V, choose an ambient A′ by intersecting any subset of them, and choose four output subspaces in A′ by further intersections of the same inputs. Empty intersections within the ambient give the whole ambient; any output or the ambient may also be prescribed to be zero. These assignments commute with direct sums.

**Theorem.** Unless the prescription takes the full ambient and merely permutes the four singleton inputs, all indecomposable summands of the output quadruple belong to a finite list over the geometric field. Each has ambient dimension at most 18. None lies in a homogeneous tube of the four-subspace quiver. Its multiplicities can be kept constant by finitely many fixed Hom probes on the input quadruple, in simultaneous arithmetic families of arbitrary sizes.

Consequently the [mixed path image and kernel theorem](2026-11-18-182816-using-path-images-and-path-kernels-at-different-monomial-vertices.md) needs only its first two conditions. On a minimal zero path the internal plus vertices must precede the internal minus vertices. The two ends of the transition may both use four-subspace configurations. This gives every-field Asai under the improved condition and uniform arithmetic openness on the tree quotients.

## Pair sums in an indecomposable quadruple

Represent S=(S₀;E₁,E₂,E₃,E₄) by the Euclidean four-star quiver, with the four inclusions directed toward the centre. Put d=dim S₀, dᵢ=dim Eᵢ. For an indecomposable its quadratic form is zero or one by the Euclidean root classification. Since this form is Σᵢ(dᵢ−d/2)², all |dᵢ−d/2|≤1.

Let Pᵢⱼ have central line k, its i,j legs full, and the other two zero. This is a regular mouth simple: its defect Σ dᵢ−2d is zero and every proper nonzero submodule has negative defect. Its quadratic form is one and its endomorphism field is k, so it has zero self-extension and is in a nonhomogeneous tube. For a pair k,l complementary to i,j,

    codim(Eₖ + Eₗ) = dim Hom(S,Pᵢⱼ) ≤ 2.

The equality is the functional on the centre killing the two indicated legs. In a regular tube, the Hom to a mouth simple has dimension at most one, and Hom between tubes vanishes. For transjective S, Hom(S,Pᵢⱼ) and Ext¹(S,Pᵢⱼ) cannot both be nonzero by the separation of the Euclidean components. If Hom is nonzero its dimension equals the Euler pairing d−dₖ−dₗ≤2. For S in a homogeneous tube the Hom is zero for every pair, and its dimension vector is a multiple of (2;1,1,1,1). Thus every pair of legs spans S₀ and each is a proper half-dimensional subspace. We use the [Euclidean separation, defect and tube description](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md#diagrams-over-a-hereditary-path-algebra) and [Crawley-Boevey’s quiver lectures, §§7–9](https://www.math.uni-bielefeld.de/~wcrawley/quivlecs.pdf).

## Bounding the output

If an output leg is prescribed zero or full, the assignment factors through a triple of subspaces, a Dynkin star. Its finitely many indecomposables have ambient dimension at most two; adding the zero or full leg preserves direct sums. A zero ambient is immediate. In the remaining cases incorporate the common ambient intersection into each of the four index sets Jᵢ of input labels used to define the output legs.

Take an indecomposable direct summand of the output with centre S₀, as a subspace of A′. Intersect each original Vⱼ with S₀ and call the result Hⱼ. Its four output legs are still the prescribed intersections inside S₀. If j occurs in two different Jᵢ then Hⱼ contains two output legs, so has codimension at most two by the pair-sum bound. Unless the four index sets are singleton labels forming a permutation, some Jᵢ lacks a label belonging to it alone. Indeed four distinct private labels would exhaust all four inputs, leave no shared label, and force the ambient intersection to have been empty. Thus one output leg is an intersection of at most four subspaces of codimension at most two. Its codimension is at most eight, and also at least d/2−1 by the root bound. This gives d≤18.

If the summand were homogeneous regular, every repeated Hⱼ would already be all of S₀ by the pair-sum equality in that case. The leg with no private label would be full, contradicting its half dimension. There are only finitely many transjectives and nonhomogeneous tube modules in bounded dimension on the Euclidean four-star. The list can be used on one arithmetic open: transjectives are given by reflections, and the nonhomogeneous mouths and the finitely many required iterated tube extensions spread as in the tame hereditary charts. Equivalently on this star the three rank-two tubes have complementary pairs Pᵢⱼ and Pₖₗ as their mouths. Their extensions are the nilpotent cyclic chain constructions on these fixed mouth modules.

For any fixed four-star probe H with injective legs, Hom from H to the output is itself Hom from a fixed probe to the input. To construct the latter, at input label j take the sum of the probe leg spaces that must map into Vⱼ. Include the full probe centre there whenever the whole output ambient must lie in Vⱼ. For a prescribed zero output quotient the probe centre by the corresponding probe legs first. Leg maps are determined by the ambient map, which now satisfies precisely the intersection requirements. A probe with arbitrary leg arrows can first replace its legs by their images, since the target has injective legs.

To see that the list multiplicities can be recovered, for each indecomposable H on the fixed list choose a map H→G collecting bases of its radical maps into all members of the list; the target is a finite sum of those members. The maps from H into any list sum Z that factor this way are exactly the radical maps. Composition with H→G gives their dimension as dim Hom(G,Z)−dim Hom(coker(H→G),Z). Subtract it from dim Hom(H,Z) to get the multiplicity of H, since its residue endomorphism field is the geometric field. Thus finitely many Hom probes on the output, and hence on the input, determine all multiplicities. The finite matrices defining the probes and their cokernels can be spread once including the ranks of the radical bases; for the bounded transjective and exceptional list these Hom dimensions are preserved on the tame charts. This proves the theorem.

## The mixed arrow

At a plus-to-minus arrow between two four-set vertices, the image of the full source lies in the intersection of the target kernel spaces prescribed by its forbidden suffixes. For each of the up to four proper source flags its image must lie in the further intersection of the kernel spaces prescribed by that source label. Include zero and full target constants and pad missing source labels as in the [four-subspace construction](2026-11-18-182649-path-continuation-sets-and-four-subspaces-at-a-monomial-vertex.md#the-four-subspace-vertices-on-a-tree). The arrow space is Hom from the source quadruple to exactly this intersection prescription on the target quadruple. If it is not a permutation, the finite-list and probe theorem gives constant Hom dimension on the joint reduced charts. Hence the arrow constraints form a vector bundle. If the prescription is a permutation, the arrow is an ordinary four-star Hom after relabelling. Include these mixed permutation arrows in the same forest of permutations on the tree and trivialize them simultaneously. All choices on the tree and the cyclic-cover reduction in the preceding proof still apply. There is no further condition at a plus-to-minus transition.

## Canonical implications

The number and ranks of simultaneous target intersections impose no additional hypothesis on a mixed arrow between four-subspace configurations. The presentation for arbitrary-length monomial relations now requires only the per-vertex bounds and the internal order of the two flag directions on each minimal zero path.
