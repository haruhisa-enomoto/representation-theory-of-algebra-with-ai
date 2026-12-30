# The dg category after the two readings splits into a product ideal and a square-zero ideal

Date: 2026-12-16T11:15:58+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

We compute the whole enhanced singular category on the [ordinary grid of ARC modules](2026-12-16-095401-links-of-faces-govern-mixed-extensions-on-a-grid-of-ordinary-arc-modules.md). We also give a variant of the input for use with other spaces. There are two simple rules.

* A map which originates in the repeated labels can compose with another such map. These products are just the old ones, with an orientation for each changed coordinate. Changing the same coordinate twice gives zero.
* All the remaining nonidentity terms form an ideal annihilated on both sides by **every** nonidentity term, before tensoring with the extra negative circle. In particular at one label the sign change is reduced linear duality with a shift of two.

The distinction holds at the dg level. It separates all higher operations carried by the original cochains from the terms needed for degree reflection. We describe the exact meaning of nonidentity terms below. Write ⟨j⟩ for raising degrees by j and D for linear duality with degrees reversed.

## 1. A calculation with dg categories

Let C be a dg category on a set of labels x∈ℕᵈ with an evaluation at a line for each object. We use a model where this is an augmentation to the category with all Hom spaces k, sending the identities to one, and **zero on all mixed spaces** C(x,y), x≠y. Write C⁺(x,x) for the augmentation kernel and C⁺(x,y)=C(x,y) at inequality. Write I(x,y)=C(x,y) at inequality and zero at equality. Suppose I is an ideal. These hypotheses are on the chosen model for the marked category. No such vanishing is required on all modules of an ambient algebra.

Let L be the category of full pinned tuples, in its [formal model](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#2-one-coordinate-including-the-restriction-arrow). Each map space is a line in degree 2|S|, S the set of changes from x to y. Write its generator as v_S with endpoints understood. Its composition for consecutive pairs is v_{S∪T} for S,T disjoint, zero otherwise. Suppose we have a root-preserving functor h:L→C identical on objects. Consider the pointwise tensor category T with

    T(x,y)=C(x,y)⊗L(x,y).

Read r by evaluating the L factor at its line, and s by evaluating C at its line then applying h to L. On the diagonal r is identity and s is scalar augmentation. Both functors are zero on the mixed spaces. On objects both give x again.

Apply the two-reading construction. Its mixed bimodule from C to T has values

    U(x,y)=fib( C(x,r y) ⊕ C(x,s y) → D C(r y,x) ).                     (1)

The map takes the difference at the root and pairs it with evaluation of the reversed map. The two identities with zero homotopy give the marked arrow αₓ. The dg category on the corresponding cones is quasi-equivalent to

    k·identities  ⊕  M  ⊕  J,
    M(x,y) = I(x,y) ⊗ L(x,y),
    J(x,y) = I(x,y)⟨1⟩  ⊕  D C⁺(y,x)⟨2⟩.                                (2)

Here M has the product induced by T. The differential is the indicated internal one, and all products involving J and either ideal vanish. In other words the nonunital part is the direct sum of M and a complex with zero multiplication. The natural scalar action of the identities is understood. These statements use the usual signs for shifts and tensor products.

Here is a proof. Form the upper triangular dg category with blocks C,T and crossing U. The maps of the cones of α, written as two by two matrices, are

    fib( C(x,y) ⊕ T(x,y) → U(x,y) ),
       (c,t) ↦ (r(t)−c, s(t)−c, 0).                                   (3)

The off-diagonal matrices already form a square-zero ideal. In (3) include identities as pairs of identities. Include M in the T slot alone. Include I⟨1⟩ in the **second** covariant crossing slot, and D C⁺⟨2⟩ in the last slot by the splitting of the scalar at equal labels. These are subcomplexes. Multiplication is as asserted because r and s kill M, the C slot of M is zero, and the dual slot uses the action through r. On unequal pairs the remaining terms form the identity disk from C to its diagonal in C⊕C. On equal pairs the two copies of the reduced term map isomorphically to the two covariant slots by (t−c,−c). The residual scalar complex has two inputs, two slots receiving the common difference, and a last slot receiving their difference. Its only cohomology is the common identity. This proves (2).

The same formula applies to a diagram which admits the stated model up to quasi-equivalences preserving its functors and evaluations. Here are details of the invariance used in applying it. The constructions use tensor products, duals, evaluation at a common line, multiplication and cones. Compute over a field or with split complexes of free modules for integral comparisons. A quasi-isomorphism on Hom complexes identifies the mixed bimodules on restriction, using a zigzag for the contravariant dual. For example keep the larger covariant terms and the restricted smaller dual in an intermediate fibre. The two maps into it commute with the root pairings, and the maps on the chosen α are the identity on their identity components. Thus the two triangular dg categories agree on all the selected cones. Homotopic representatives of a degree-zero arrow give isomorphic cones by the upper triangular change with that homotopy. One can make homotopies of the functors into strict comparisons using the interval model in [the disk proof](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#2-one-coordinate-including-the-restriction-arrow).

## 2. Realizing this calculation on finite diagrams

In our applications C,L are full subcategories on specified perfect modules over finite directed dg algebras. The tensor and restrictions are on their actual ambient diagrams, with h taking the full pinned mark to the given one. For (1) the [finite crossing](2026-12-16-095401-links-of-faces-govern-mixed-extensions-on-a-grid-of-ordinary-arc-modules.md#1-two-readings-for-all-weights) uses the diagonal resolution of the ambient C algebra and its exchanged projective dual. Equivalently use the category of perfect endpoint complexes, with mixed bimodule given by (1) on arbitrary endpoints using root Hom and trace. Its restriction to the vertex projectives gives the crossing of a finite directed dg category, ordered with the first block before the second. It is finite free on taking finite vertex bar models. The chosen endpoint complexes and (1) on them are recovered in the perfect envelope. Indeed each endpoint has a finite cell representative and (1) takes cones to cones, contravariantly for the first variable. The evaluation of a represented endpoint functor at projectives is just its finite list of vertices. This proves recovery by induction on cells. The opposite algebra of a finite generator may be used to keep left-module conventions.

For clarity one can implement the last paragraph by taking a dg category of finite cell modules in each block, with the actual mapping complexes of these modules. Use finite bar replacements for images under the two readings if needed. Evaluations on the marks and the maps of (1) can equally be computed by bar cochains of the marks themselves. Cutting the bar and then augmenting gives the comparison to the maps of cell replacements. The trace uses the same root evaluation on the two readings, so it also commutes with the comparison. More explicitly, on the bar replacement of a module the root augmentation to its original root line is a quasi-isomorphism. One can use this arrow as a diagram in complexes, computing the root Hom on arrows by a homotopy-commuting square. Either end then gives a quasi-isomorphic Hom complex. Alternatively use restriction to the root on bar arguments directly. Along a unital restriction on the vertex categories, bar chains map to the bar chains of the restricted arguments by applying the functor to the letters. The cut commutes with this map. This gives the corresponding compatible evaluations on cochains. In particular the line augmentations and the two readings in (3) can be computed simultaneously.

For the face diagram of a complex K including every vertex use

    C(x,y)=v_S R_K,

where R_K is the cellular dg algebra of the moment-angle space with duᵢ=vᵢ. The proof of [the dg face formula](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md) works also on the full simplex and on its restriction to K, by taking the same one-coordinate arrows and tensor bar comparisons. For the full simplex the map from L sending its generators to v_S is a quasi-equivalence, since all unchanged disk factors have just scalar cohomology. Thus h is the same inclusion into C and the line evaluation is augmentation on the disk model. Mixed maps have a v factor and compositions going back have repeated factors. This verifies the hypotheses and proves (2) for the two readings with a separate full copy. In particular the use of the formal model of L in T is essential to make the two readings zero on mixed **complexes**.

## 3. The entire enhanced singular category on the modules

Write B for the finite ambient dg category just constructed, with cones Eₓ. Tensor with the [single-square integral orbit](2026-12-12-141425-a-signed-orbit-inside-one-square.md) Uᵢ, using only U₀ in the starting family. Apply the [common finite line and syzygy theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) for the successor on this last factor. Over every field, after projective summands are deleted, the full dg category of singular maps on the corresponding ordinary modules is quasi-equivalent to

    ( k·identities ⊕ M ⊕ J ) ⊗ V,             V=k⊕k⟨−1⟩,     V_red²=0.   (4)

To verify the enhanced assertion, work via the dg totalization of the line, which gives the [singular equivalence](2026-12-16-103232-the-finite-line-is-a-semiorthogonal-extension-by-disks.md#3-perfect-and-singular-quotients) on these directed inputs. Apply the dg inflation from the base of the square-zero extension and project to its singular quotient. These functors are quasi-fully faithful on the indicated marks. Indeed every nonzero length-difference summand of the singular map formula vanishes by the two-sided orthogonality of Uᵢ. The zero-difference inclusion is exactly the functor on base maps by the relative bar, and is an isomorphism in every degree by the adjoint counit. Agreement in all degrees gives the dg comparison. Splitting off projectives changes no singular object. Finally U₀ has formal endomorphism algebra V, since a strictly unital minimal structure on degrees 0,−1 has no possible nonunit higher product by degree. One may also map the string resolution of the square-zero algebra to its cochains, filling all longer strings in degrees below −1 as in the formal disk argument. This proves (4).

More generally (4) holds for any finite realization above, whenever the family occupies a common bounded interval at the vertices. The original finite line can then be chosen uniformly. If the self-maps C(x,x) have scalar H⁰ and no other cohomology below 3, (2) has scalar H⁰ and no positive self-cohomology. The ordinary modules in (4) are indecomposable ARC witnesses with scalar stable endomorphisms, and their Betti growth is quadratic because Uᵢ has quadratic size. Stable Hom and all positive Ext agree with the singular maps. These assertions follow from the same syzygy theorem and the [size of the integral square](2026-12-16-104536-quadratic-growth-on-the-integral-square-and-a-lower-bound-for-product-orbits.md). For the face diagram this recovers the graded groups of the grid and determines the full composition, with higher operations. All nontrivial higher products away from V may be computed inside M. In fact the projection killing J and the inclusion of the remaining category are split dg functors. Using the direct sum contraction on the complexes gives minimal models with the J summand still annihilated by the nonunital part.

The computation concerns this particular two-reading construction with both readings independent on mixed maps. It need not hold with repeated coordinates in both readings, where one of the mixed maps may survive.
