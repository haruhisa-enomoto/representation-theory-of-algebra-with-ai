# Which module categories are extensions of a family of ARC bricks?

Date: 2026-12-16T17:28:55+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [trefoil computation](2026-12-16-171524-a-trefoil-filling-gives-the-multiplicative-formal-group-and-a-truncated-cycle-of-extensions.md) leads to a module category on an alternating pair of ARC witnesses. Here is a converse realization result with no restriction on the field. It concerns extension closure in the ordinary module category, with its induced exact structure.

Let R be a split basic finite-dimensional algebra over k, with simples S_i. The following are equivalent.

1. The category mod R is equivalent, as a k-linear exact category, to the objects filtered by a finite family of pairwise Hom-orthogonal ARC bricks over a finite-dimensional algebra.
2. The same holds over a symmetric algebra, with bricks of dimension three.
3. For every i, Ext¹_R(S_i,S_i) = Ext²_R(S_i,S_i) = 0.
4. In a minimal bound quiver presentation of R, there are no loops and no minimal relations starting and ending at the same vertex.

Here the bricks are nonprojective modules with zero positive Ext to themselves and the regular module. In (2) they have scalar endomorphisms, all maps among filtered objects survive stably, and Ext of degree at least three between any two filtered objects vanishes in the ambient module category. The realization induces isomorphisms on Ext in degrees 0, 1 and 2 between the simples. One also gets the same extension category on infinite-grade ARC bricks over a nonsymmetric algebra.

## Necessity

The simples for the induced exact structure are precisely the given bricks. Indeed, each nonzero filtered object has a first filtration subobject, and a filtered subobject of one of the bricks has to start with an isomorphism by Hom-orthogonality. The subcategory is full and extension closed. Ext¹ is therefore unchanged. The comparison from its Yoneda Ext² to the ambient Ext² is injective. For a spliced extension, write the two sequences as extensions of Z by Y and of X by Z, respectively. Ambient vanishing of the splice means the second lifts to an extension of X by the middle of the first. This lifted extension belongs to the subcategory, and equality after pushout is already detected on Ext¹ there. Thus the splice vanishes internally. This proves (3).

Write F=kQ, J the arrow ideal, R=F/I with J^N ⊂ I ⊂ J². Use right modules and paths in traversal order. Arrows and a basis of I/(JI+IJ), separated by endpoints, count the dimensions of the corresponding first and second Ext groups. Indeed the kernel in the presentation of rad(e_i R) by the direct sum of the projectives on its outgoing arrows is e_i I/e_i JI by cutting off the first arrow. Its top gives the indicated relation space. This proves the equivalence with (4).

## From a presentation to three layers

Choose polynomial lifts ρ of the basis above with their respective endpoints. They suffice on nilpotent representations. Indeed I is contained in the ideal they generate plus JI+IJ, and iteration moves the remainder into arbitrarily high powers of J. This argument avoids requiring the chosen lifts to generate I as an ordinary ideal.

Adjoin auxiliary arrows for longer products, successively defining each by a product of two earlier arrows, so all the equations for the ρ are linear combinations of paths of length two. One can choose the final step in each word to be its last original arrow. Use no new duplicates for a product already defined. This gives an equivalent presentation on representations of the chosen equations. Denote the enlarged arrow set by A and the collection of all equations by H, including the auxiliary definitions.

Now use copies of the vertices at levels 0, 1, 2. Between consecutive levels put an identity link at each vertex and one copy of every arrow in A. Require commutation of each arrow with the links, and put H across the three levels, padding linear terms by a link. The resulting ordinary algebra B is finite-dimensional of global dimension at most two. For instance the relative bar over the vertices has no composable nonidentity triple. These relations are linearly independent in the two-step paths. The commutations just identify the two placements of an arrow padded by a link. In the resulting space the defining equations are independent by their distinct padded terms. Substitution into F kills them and leaves the independent ρ. Consequently the kernel of path multiplication from the tensor of consecutive arrow spaces has precisely the given basis of relations.

Put L_i equal to a line at each level over vertex i with identity links, all arrows in A acting by zero. A representation filtered by these lies in the full subcategory where all links are invertible. Identifying the levels by the links exhibits that subcategory as representations of the enlarged arrows satisfying H. The objects filtered by the L_i are exactly those for which the original arrows act nilpotently as an ideal. One implication follows by lowering a filtration. Conversely these are the modules over R by the preceding observation, with the auxiliary products forced, so composition series give the desired filtrations. This identification is full and exact in both directions, and its image is closed under kernels, cokernels and extensions.

## The ambient derived maps

For two such representations the B mapping complex has slots for the vertices, arrows and relations in degrees 0, 1, 2. The arrow differential at a path is the sum over all cuts at one arrow, with the given representations on the two sides. This follows from the relative bar by cancelling the degree-one slots on composable products against a complement of the kernel of path multiplication in degree two. Equivalently resolve B by putting a free degree −1 generator on each relation. No nonidentity path can extend a generator and the rows are independent.

Eliminate the two extra vertex slots against the two variations of the identity links and the second arrow copies against commutations. Eliminate the auxiliary variations in definition order against their defining equations. Each pivot is an identity and substitution differentiates the corresponding product. For L_i,L_j the remaining complex has zero differential and precisely the following entries.

    degree 0     k if i=j and zero otherwise
    degree 1     one k per original arrow i→j
    degree 2     one k per chosen relation i→j.

In particular the comparison on Ext² between simples is an isomorphism by injectivity and dimension. Higher ambient groups all vanish.

More precisely the dg maps on the image agree with those of the same modules over the free dg path algebra with original arrows and one degree −1 generator d⁻¹ρ for each chosen ρ, with differential ρ. Indeed send every link to 1 at its vertex, the arrows to their expanded words, the auxiliary and commutation generators to zero and the remaining generators to d⁻¹ρ. The induced comparison of bar cochains is a quasi-isomorphism by precisely the slot eliminations above, using the free diagonal on both dg presentations as in [the cochain comparison](2026-12-16-171427-the-singular-category-on-the-local-systems-remembers-their-cochains.md#1-the-weight-zero-category-with-its-two-evaluations). One can check this by sending the slot at a generator to its cut derivative in the target resolution. Thus higher compositions can still read the full words in the relations.

## Transfer

Use [the integral character and homological quotient](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#two-consequences-of-the-vanishing). Inflate first to Δₖ⊗B and then to its symmetric trivial extension. At the first step tensoring with the scalar character preserves all derived maps and gives infinite grade. At the second step derived induction is inflation on these modules, and it again preserves all derived maps by adjunction. These exact embeddings have extension-closed images by the isomorphism on Ext¹. They preserve the dimension of each L_i. At the first step a nonzero image cannot be perfect by regular biduality on perfects. At the second step no nonzero map between the images factors through projectives, by the homological quotient argument. Equivalently, the [cyclic completion formula](2026-12-08-104133-cyclic-completion-of-singular-morphisms-under-symmetric-induction.md) adds precisely the square-zero shifted dual of the reversed B mapping complexes to their singular maps. These extra terms have only strictly negative cohomology. This proves all the assertions.

## Examples and the role of the second condition

Take an oriented cycle of length c≥2 and kill all paths of length d≥2. The criterion is c ∤ d. In particular on two vertices it gives every odd d≥3 over every field. The first nonzero alternating Massey product has length d. To see the full indeterminacy, use upper triangular modules with successive quotients the marked bricks. Lifting over a missing extreme corner is exactly the defining-system problem, as in [the hexagon argument](2026-12-16-171649-two-arc-hexagons-with-identical-graded-maps-and-different-massey-products.md). In this case the matrices in the free dg path algebra model have only degree-zero actions on a flag of ordinary vector spaces, so the condition is just the path equation outside the extreme corner. Equivalently use the relative bar of the ordinary ambient algebra, whose degree-one cochains are variations of arrow and product matrices. Triangular flags in B normalize at the links even modulo that corner. The two transfers give quasi-isomorphisms on dg maps, so the calculation can be made before transfer. Every shorter flag lifts. At length d the corner on the unique alternating path is the product of the nearest entries and cannot be zero when those entries are nonzero. Thus the product excludes zero. Even lengths on the two-cycle are impossible as minimal relations in an extension closure of ARC bricks.

No absence of oriented cycles is needed. For instance the odd truncated two-cycle has infinite resolutions internally, even though all the ambient positive Ext between its filtered objects stops by degree two. It is the distinction between Yoneda extensions inside the filtered category and higher ambient Ext that makes the criterion depend only on the first two steps.
