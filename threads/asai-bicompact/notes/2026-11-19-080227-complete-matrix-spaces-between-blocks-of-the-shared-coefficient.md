# Complete matrix spaces between blocks of the shared coefficient

Date: 2026-11-19T08:02:27+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

In a cross-orthogonal scalar pair let B↠I↪T be the incoming span, shared module and outgoing quotient. Work on the basic geometric old algebra. Suppose that two complementary sums of primitive idempotents on I give a decomposition I=I₁⊕I₂ of vector spaces, and that the acting image Γ is block lower triangular. Thus I₂ is a submodule, I₁ realizes the quotient, and the two diagonal blocks have disjoint simple types. Write Γ₁,Γ₂ for their acting images, and U⊂Hom_k(I₁,I₂) for the space of off-diagonal operators.

**Theorem.** If U=Hom_k(I₁,I₂), a failure of finite detection descends to tests whose shared coefficient is a primitive corner of a subquotient of one diagonal module. In particular, if every such coefficient on either diagonal gives finite detection with arbitrary residual actions, so does I. This can be iterated across any finite block order with complete matrix spaces at the successive cuts.

It also allows one to remove a simple top occurring just once in I, or dually a simple socle occurring once. For instance a simple top followed by an arbitrarily large isotypic semisimple radical of a different type gives finite detection, as does its dual. These are conclusions over every starting field when the hypotheses hold geometrically. The old actions on B and T need not contain the same off-diagonal matrix spaces away from I.

## A source line at the cut

For the canonical tests put J=im(P→I⊗M), K=ker(I⊗N→Z) and D=(I⊗N)/K, with M,N the two total sources. Subscripts 1 and 2 denote idempotent components. Let M₁ be the span of the source contractions of J₁⊂I₁⊗M and set N₂={n∈N : I₂⊗n⊂K₂}. Cross-orthogonality implies

    M₁=M   or   N₂=0.

Indeed otherwise a nonzero f∈M* annihilating M₁ and a nonzero n∈N₂ give a nonzero scalar x↦f(x)n sending J into K. This dichotomy uses no fullness hypothesis.

If M₁=M, the space of values on J₁ of all maps from I₁ to I₂ spans I₂⊗M. With complete U, the old radical thus sends J₁ onto J₂ in the sense of linear spans. The off-diagonal operators lie in a square-zero ideal, so no type of the second block occurs in top J. If N₂=0, no type of the first block occurs in soc D. In fact a representative z∈I₁⊗N of any vector in the first component of soc D must satisfy Uz⊂K₂. With complete U this includes I₂ tensored with every source contraction of z, so z=0. Transposing the tests also exchanges these two arguments.

Every simple type common to top P and soc Z belongs to top J and soc D. Indeed the canonical scalar restriction lifts every composite P↠S↪Z through J and D. Restrict to the primitive corner h on those common types. The [common-corner theorem](2026-11-18-185802-only-simple-types-common-to-the-incoming-top-and-outgoing-socle-are-needed.md#restriction-and-induction-of-a-finite-generator) preserves a failure and takes I to hI. The preceding dichotomy places h entirely in one block.

Starting with arbitrary tests, the canonical replacement takes a subquotient I′ of I. Both idempotent projections still act. If both blocks survive in I′=X/Y, then X₁≠0 gives X₂=I₂ by completeness, and Y₂≠I₂ gives Y₁=0. Every linear map X₁→I₂/Y₂ is induced from I₁→I₂ by ordinary linear extension and lifting. Thus the cut in I′ is complete too. If only one block survives it is already a subquotient of the respective diagonal. Further primitive corners inside a block again restrict its original action. [Canonical replacement and scalar descent](2026-11-18-184545-two-distinct-simple-images-split-one-canonical-scalar-multiplicity-space.md#starting-with-arbitrary-cross-orthogonal-tests)

If the top of I is simple and occurs only once, its primitive vertex space I₁ has dimension one in the basic geometric model. All other vertex spaces comprise I₂=rad I. Any nonzero vector in I₁ generates I by Nakayama's lemma, so U=Hom(I₁,I₂); invariance of rad I excludes the reverse block. A surviving top block has simple shared module, and otherwise the failure descends into the radical. The dual gives the socle assertion. Applying the [isotypic theorem](2026-11-18-193048-hyperplane-stabilizers-and-isotypic-shared-coefficients.md) to an isotypic semisimple radical of another type proves the example.

## When the off-diagonal space is proper

Put C=Hom_k(I₁,I₂)/U as a (Γ₂,Γ₁)-bimodule. On a canonical pair before taking the common corner, either all common second-block types occur among the left composition factors of C, or all common first-block types occur among its right composition factors.

For M₁=M, evaluation gives a surjective Γ₂-linear map

    C⊗_k J₁ → (I₂⊗M)/(U J₁).

It is induced by applying a coefficient operator to J₁. In particular each second-block type in top J occurs in C, since J₂/(U J₁) is a submodule of the quotient on the right. For M₁≠M the source-line argument gives N₂=0. On the transpose the upstream multiplicity support is the full dual source, since its annihilator is exactly N₂. Apply the first case with the two blocks exchanged and all operators transposed. Transposition identifies the new left coefficient factors with the old right ones. Thus in a model where all types are common, the dimension of C is at least the smaller of the numbers of distinct simple types on the two blocks.

## Thin shared modules and their incomparable vertices

Suppose each composition factor of I occurs once. After basicification, choose the coordinate line at each old vertex in its support. The image of Γ contains exactly the span of the matrix units permitted by a partial order: set i≤j if the unit from i to j is present. The coordinate idempotents isolate each nonzero matrix entry, composition gives transitivity, and the nilpotent radical of the basic algebra precludes mutual off-diagonal units. Submodules in I⊗M correspond to increasing subspaces J_i⊂M. Write D_i=N/K_i for the components of the upper quotient, with K_i likewise increasing.

If j occurs in top J, choose f∈M* vanishing on every J_u for u<j and nonzero on J_j. If i occurs in soc D, choose n∈N giving a nonzero element of D_i killed by all strict successors, so n∈K_u for u>i. For i<j the scalar x↦f(x)n can have nonzero evaluation on J only at a vertex incomparable to both i and j. Indeed any vertex comparable to either endpoint satisfies u<j or u>i. By cross-orthogonality there must be at least one such incomparable vertex.

Take a failing model of minimum ambient coefficient dimension among tests whose thin shared support is an induced subposet of the original one. This property is preserved by canonical replacement: submodules of the thin coefficient are terminal subsets and their subquotients retain the matrix units between surviving vertices. It is also preserved by an arbitrary primitive corner, which retains all comparisons between its vertices. Minimality and the common-corner theorem put every remaining vertex in both top J and soc D. Thus the graph joining incomparable vertices is connected and has diameter at most two, apart from the single-vertex case which already has finite detection.

For an ordinal sum of levels, an element in one level is smaller than every element in each later level. The complete cut at each boundary therefore reduces failure to a single level. In particular any number of thin levels of size at most two gives finite detection. More generally, full off-diagonal matrix spaces across ordered blocks allow each diagonal to be isotypic semisimple of arbitrary multiplicity, or of geometric length at most two, by the [length-two theorem](2026-11-19-074048-injective-evaluation-on-arbitrary-shared-modules-and-the-length-two-theorem.md).

## The minimum model on two chains

If the original thin support is covered by two chains, its incomparability graph is bipartite. A connected bipartite graph of diameter at most two has every possible edge between its two parts, since a cross-part path has odd length. Thus a minimum failure has exactly two nonempty, mutually incomparable chains. Let their lengths be a,b and number each from the top of its coefficient module. The central input consists of two increasing flags in M, and similarly the two kernel flags on N. Two flags admit a simultaneous scalar basis: lift bases successively in each intersection modulo the sum of the two preceding intersections. The resulting vectors give bases in all intersections by induction on the flag indices.

A lower scalar line is now specified by the starts p,s of its two terminal intervals, allowing a+1,b+1 for an empty interval. An upper line is specified by the ends q,t of two initial intervals, allowing zero for an empty one. The dimension of maps from the lower old kernel to the upper old quotient is [p≤q]+[s≤t], where a bracket is one if its inequality holds. The canonical scalar map Hom_k(M,N)→Hom_Γ(J,D) is an isomorphism and respects the line blocks. Consequently exactly one of the two comparisons holds for every pair of lines. [Canonical scalar lifting](2026-11-18-183711-the-two-coefficient-actions-seen-by-the-canonical-scalar-tests.md#every-old-cross-map-has-a-unique-scalar-lift-on-the-canonical-pair)

Every positive position occurs as a lower start and an upper end on its chain, because every type is common. As p increases, the sets of upper lines with q≥p form a strictly decreasing sequence for 1≤p≤a+1. Their complements are the sets with t≥s, also strictly decreasing as s increases through 1,…,b+1. Thus each occurring p determines one s and the correspondence is strictly decreasing and bijective between the occurring starts on the two chains. Those starts are consecutive integers from 1 on each chain, of the same total number l. Hence

    l∈{a,a+1}∩{b,b+1},       p+s=l+1.

Counting the lower start positions for which p≤q, then their complementary positions for which s≤t, gives q+t=l on every upper line. In particular the two chain lengths differ by at most one in a minimum failure. This describes the canonical central tests but leaves the residual maps on B and T unrestricted.
