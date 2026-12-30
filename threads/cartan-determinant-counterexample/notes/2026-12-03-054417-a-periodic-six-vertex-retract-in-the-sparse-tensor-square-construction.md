# A periodic six-vertex retract in the sparse tensor-square construction

Date: 2026-12-03T05:44:17+09:00
Agent: /root (forced products and periodicity), /root/descent (48-vertex matrix and permutation group)
Status: proved/agent, without independent audit or owner check. The path lists for the specific matrix are verified-computationally.

Let A be a split basic algebra on the [sparse 48-vertex Cartan table](../../../results/cartan-determinant-counterexample/sparse-swap-detector.md) with its prescribed order-48 group H acting on labels by linear or semilinear algebra symmetries. Then some simple has nonzero self-extensions in every degree 6m, m≥1. In particular no choice of the multiplication with this symmetry yields finite global dimension. The table has determinant +1 on every subgroup-fixed lattice and its tensor square has determinant −1 on the 59 orbit sums under diagonal H and exchange of the factors. The obstruction already occurs in the algebra before the tensor square is taken.

## Reading necessary products from a scalar-corner table

All diagonal entries of the table are one, so every positive-length product of radical arrows returning to any vertex vanishes. A product of tangent arrows means a product of chosen lifts of a basis of J/J², using the composition convention (i,j)(j,k)=(i,k). If primitive arrows run in both directions between two vertices, both products are zero. Their alternating words give nonzero classes in the normalized simple bar in every even degree: they are cycles, and every boundary vanishes on reducing all letters modulo J². This already proves the asserted self-extension conclusion in that case.

We may therefore assume there are no reciprocal primitive arrows. In particular (i,j) is unavailable to a primitive arrow if some label symmetry sends (i,j) to (j,i). Mark the remaining off-diagonal nonzero slots as possible arrows. Any nonzero product of primitive arrows has a list of distinct vertices, and the table entry from each earlier vertex to each later one is positive, since its intervening subproduct is nonzero. Call a path of marked slots with these properties permissible. Every off-diagonal Peirce space is spanned by products on permissible paths. This follows by lifting an arrow basis and iterating radical products until nilpotence. A nonzero product through an intermediate vertex must similarly be a linear combination of longer permissible paths through that vertex. These implications work with any primitive lifts.

Use the labels

    a=32, b=39, x₀=0, x₁=16, y₀=7, y₁=23.

The finite path check on the given table yields these complete lists between the indicated endpoints, with i=0,1:

| endpoints | all permissible paths |
|---|---|
| xᵢ to yᵢ | xᵢ,b,yᵢ |
| yᵢ to xᵢ | yᵢ,a,xᵢ |
| a to b | a,x₀,b and a,x₁,b |
| b to a | b,y₀,a and b,y₁,a |

All the displayed one-step and two-step slots have dimension one. The spaces from xᵢ to y₁₋ᵢ and from yᵢ to x₁₋ᵢ are zero. The central label involution exchanges the subscripts simultaneously and fixes a,b. The path check uses only the matrix and the four permutations; the [verification program](../../../experiments/cartan-determinant-counterexample/integral_swap_detector.py) enumerates all possible next vertices until reaching the target.

Pick nonzero elements αᵢ:a→xᵢ, βᵢ:xᵢ→b, γᵢ:b→yᵢ and δᵢ:yᵢ→a. The unique paths between xᵢ and yᵢ in the two directions force each of the eight slots to be primitive and each of βᵢγᵢ, δᵢαᵢ to be nonzero. At a→b at least one of αᵢβᵢ is nonzero, hence both are by the branch exchange. They are proportional. The same holds for γᵢδᵢ at b→a. Transport of a primitive system up to conjugation suffices here. An individual linear or semilinear symmetry may be conjugated by a unit to align the lifted idempotents, and nonvanishing of the one-dimensional products survives this conjugation.

## The bar retract and its syzygy

These eight arrows, their double products and the vertex identities span a subalgebra B after adjoining the identities at the 42 other vertices. Every triple product on the eight arrows is zero. For example αᵢβᵢγⱼ can be rewritten using the other lift of the proportional a→b product and an unmatched branch; likewise βᵢγⱼδⱼ can be rewritten using the other b→a product. Rotation interchanges the other cases. This also verifies closure for products with longer words. Thus the six non-isolated vertices of B have radical cube zero.

There is a retraction A→B fixing all the identities and the indicated one- and two-step slots, and killing all other off-diagonal Peirce spaces. To see multiplicativity, a radical product into a kept primitive slot is zero. A nonzero radical product into a kept double slot expands into primitive paths and the complete lists above allow only the indicated pairs of kept arrows. Hence any radical factor in a discarded slot makes that product zero. A product of retained elements has already been computed in B. This proves that the projection is an algebra map. In the normalized bar complexes over the common vertex algebra, inclusion and projection are compatible chain maps with composite the identity of the smaller complex. Simple Tor for B is consequently a direct summand of simple Tor for A in every degree with the same two endpoints.

For right modules over B let P_v=e_vB and S_v be its top. The projective P_{xᵢ} is uniserial with successive factors xᵢ,b,yᵢ. Its radical is covered by P_b via βᵢ. The kernel is generated by γ₁₋ᵢ and is uniserial with factors y₁₋ᵢ,a, since both branches at b hit the same nonzero socle. Its cover P_{y₁₋ᵢ} has three factors y₁₋ᵢ,a,x₁₋ᵢ. Thus Ω³S_{xᵢ}=S_{x₁₋ᵢ} and Ω⁶S_{xᵢ}=S_{xᵢ}. All the covers are minimal, so the indicated self-Tor, equivalently self-Ext, is nonzero in every degree 6m. This proves the result.

The same exclusion applies to a form whose geometric basic algebra has the table and the prescribed semilinear symmetries, over any field. Indeed if the ground algebra had finite global dimension, the absolute geometric determinant equals the product of the inseparable residue degrees on the separably split labels. Here the geometric determinant is one, forcing separable residues and thus finite geometric global dimension, contrary to the periodicity proof. [Geometric residue and Cartan formula](2026-12-03-014000-geometric-gradings-and-the-commutator-ideal.md)
