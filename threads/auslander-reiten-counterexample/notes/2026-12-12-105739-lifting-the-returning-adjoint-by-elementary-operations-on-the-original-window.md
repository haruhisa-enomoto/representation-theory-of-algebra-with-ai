# Lifting the returning adjoint by elementary operations on the original window

Date: 2026-12-12T10:57:39+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

A forward map on objects of a localization has to satisfy an extra test to give an Auslander–Reiten counterexample. Its left adjoint on the finite algebra must take the successor back. Here is a finite construction of that adjoint from row and column operations. It works on the original directed window. It uses one variable of a bimodule at a time, so there is no joint localization theorem, enlargement of the window, or auxiliary polynomial variable in this step.

The main observation is that a **change of basis on the double localization can be done on just one side by changing the sources of individual cells**. The cost is an extension by objects already known to lift. The calculation only needs the consecutive differentials over an ordinary ring. Higher terms of the differential stay in the finite complexes throughout.

## The lifting test

Work over a field. Use dg categories, derived tensor products and finite complexes built by iterated cones of shifts of representables. All extensions below are derived. We can take opposites in either variable, so we write exterior products without specifying handedness here. Let

    q : A → S,        r : B → T

be localizations at lists of finite perfect tests, on finite proper dg windows A,B. More precisely their local modules are the right orthogonals of the tests and restriction is fully faithful, with the usual dg quotient models. Use finite projective models of the tests and finite based morphism complexes in the windows. Allow a Morita identification of a chart after localization. Write L for extension along q in the first variable and R for extension along r in the second. The two operations commute. Assume S,T connective and use nonpositive models. Assume each chosen S and T vertex projective has a finite lift in the corresponding window.

An object C over A ⊗ T is **supported** here if LC = 0. We want a finite object V over A ⊗ B with RV ≃ C and LV = 0. Assume C has a finite cell filtration with factors

    (P_i ⊠ T_j)[−a_i],             q_! P_i ≃ S_i.

The P_i may be different finite A-complexes for different occurrences of the same S vertex. The subscripts of S_i and T_j denote representables. Choose the identifications on the left. After applying L and reducing to H⁰S ⊗ H⁰T, each factor is a projective in one degree a_i. This gives a based ordinary complex C₀.

**Test.** Suppose C₀ reduces to identity disks by adding finitely many identity disks, permuting and changing signs, elementary row and column operations, and invertible basis changes over one ring with a fixed vertex in the other variable. Then C has the desired supported lift. One can perform the construction with finite cones and single-variable denominators, including when there is only one copy of the original window on each side.

Here basis changes are changes of the complex, so a change at one term also acts on the other differential incident to that term. A disk is a pair of consecutive terms joined by the identity. A disk on a one-variable unit is equally allowed by the rule. The ordinary complex can be obtained by attaching its cells successively. A map from a shifted projective into a complex of projectives can be represented by a chain map. Different lifts of the same attachment up to homotopy change the cone by an upper triangular shear. Induction on the filtration shows that the resulting basis is well defined up to elementary changes, for the chosen identifications of the factors. The same argument applies to a filtered equivalence inducing the prescribed identifications on the graded pieces.

## Finite denominators

We recall explicitly the two facts about one variable used in the proof. For P a finite A-object there are maps P_m → P inverted by q, with cones built from the killed tests, such that for a finite object Z over A ⊗ T and a T vertex V,

    colim_m Hom(P_m ⊠ V, Z[t])  ≃  Hom(q_!P ⊠ V, LZ[t]).       (1)

This works for every shift. A finite list of maps can thus be realized, or a finite list of equalities made true, by replacing P alone. The target version uses maps P → P^m. When a denominator in one variable is applied to an object killed in the other variable, the new object stays killed there.

For a proof, in the target construction start with Y and repeatedly take the cone of evaluation

    ⊕_a K_a ⊗ Hom•(K_a,Y) → Y,

using the tests K_a for the indicated variable. Take the list finite as in the application. Each transition kills the maps from every shift of each test, so the union (homotopy colimit) is local. Its map from Y is a local equivalence since each attachment is killed and extension preserves sums. Taking the perfect dual of this construction for the opposite category gives the source version. The opposite quotient inverts the dual tests, as is also seen by reversing the words in the dg quotient. On a single external target (1) now follows from perfect duality in A and tensoring the Hom complexes with the Hom in T. Finite cones give (1) for Z. The very same stages applied in one variable of a finite bimodule preserve vanishing in the other, since extension there commutes with these finite evaluations and cones. This gives ordinary source and target denominators for general finite bimodules as well, by applying Hom to the target tower or using the dual tower. Each stage is finite in the window variable. The other variable can have infinite Hom complexes and is retained as a coefficient. For a description by words see [the one-variable finite bar](2026-12-08-172928-finite-local-contractions-lift-the-corrected-successor-through-the-cech-square.md).

Call a supported object *liftable* if it has a finite lift killed by L. This property is closed under finite sums, shifts and cones of arbitrary maps between such objects. Indeed represent the map by an R-denominator between their lifts. This changes an endpoint by operations in the second variable only, preserving L-vanishing. In particular all objects

    K ⊠ T_j,        K finite over A,   q_!K = 0,

are liftable using the individual vertex lifts. If two objects are joined by an arrow with liftable cone, either one is liftable exactly when the other is, by rotation of the triangle. We will use this rule without assuming closure under retracts.

## Moving cells and changing bases

Here is the operation that allows a change low in a filtration. Replace the current partial object U by U′ → U with liftable cone. Given the next attachment P ⊠ V[−a−1] → U, its composite into the cone is zero after L. By (1) precompose it by a denominator on P to make this composite zero already over A ⊗ T. Lift the resulting attachment to U′ by the Hom exact sequence. The map between the new cones has liftable cone by the triangle for a map of triangles. Its two pieces are the previous error and the cone of the denominator tensored with V and shifted. Continue to the end. All the unprocessed factors retain their chosen identifications after L. Thus the operation preserves liftability in both directions.

Order the factors by decreasing a, earlier ones forming subobjects. To exchange an adjacent pair with the later degree at least the earlier one, the projected attachment has positive degree after L, hence vanishes by connectivity. Precompose on the later P as in (1) until the projected attachment vanishes. It then factors through the stage before the pair, so the two attachments can be taken independently at that stage. Propagate the replacement through later cells as above. The same procedure makes a whole group in one degree attach independently, by projecting each new attachment to the sum of the preceding factors in that degree. Reordering this way has only permuted or triangularly changed the ordinary basis. We have obtained a filtration by degree with factors that are direct sums of the displayed external objects. Consecutive boundaries after L are now simply matrices of degree-zero maps of the unshifted projectives, hence are exactly their H⁰ matrices.

An elementary change in degree a from one summand to a different one has entry a finite sum of tensors in H⁰S ⊗ H⁰T. Lift all the S entries by a common source denominator on the changing summand. Use that denominator on its diagonal, the specified lifted off-diagonal entries, and identities on the other summands. This gives a map of new factors to old whose cone is filtered by the cone of the denominator tensored with its T vertex, and contractible pieces. Precompose the degree-a attachment and propagate through all later cells. After L this performs precisely the change of basis. Elements of H⁰T can be used directly as maps.

For a pure S change with a common T vertex, lift each column on a source denominator in A. The cone is a q-killed object tensored with the common vertex. For a pure T change with a common S vertex, first give the different P's a common source by lifting their indicated isomorphisms from a single representative of that S vertex on one common denominator. The maps are all q-equivalences. Now use the T change literally. For the elementary and pure changes, use the new basis for the matrix of the preceding boundary and its inverse for the following boundary, as follows by projecting the map of triangles to consecutive factors. The same arguments permit changes between isomorphic one-variable vertex lists. Identity disks can always be added using the individual vertex lifts.

## Removing the disks

After the prescribed operations take the highest remaining degree b. Among the factors in degree b−1 choose those paired with the factors of degree b. Put these first in their group. Their attachment to the top group is the identity after L, in the chosen bases. Replace each source by a denominator so that this attachment becomes a direct sum of actual q-equivalences tensored with the corresponding T vertices. Indeed lift the prescribed S identifications in the paired entries and then use (1) on the difference of the two maps. Equality over H⁰ suffices here since the two groups have just one degree each. Propagate the change through the remaining cells.

The top subobject now formed by these two groups is liftable. Passing to the quotient by it preserves liftability in both directions. The remaining ordinary matrix consists of the remaining disks. Induction reaches zero and proves the test. In particular this procedure never requires a compatible filtration for two consecutive elementary matrices. The changes of source handle them one at a time.

## The actual adjunction

Here is the application in left module notation. Let B be a finite directed dg window with two localizations to the same chart D. Write u,v for the fully faithful embeddings of D-modules back into B-modules. The second reads the successor, so vX_n ≃ uX_{n+1} on the marks. Apply the test with first map the localization for u and second map the opposite localization for v. The desired two restrictions of the kernel K of the **left** adjoint are

    LK ≃ X,          RK ≃ Y.

Here X is the diagonal of D restricted on the right along the second map, and Y the diagonal restricted on the left along the first. Thus X is over D ⊗ Bᵒᵖ and Y over B ⊗ Dᵒᵖ. Their common further extension is the diagonal of D by full faithfulness.

Assume the window vertices under the two extensions are the specified chart vertices or finite sums of them, with individual finite lifts as above. Resolve X and Y by the chosen finite based window diagonal on their window side. Lift X alone to a finite K₀ by (1) on its successive attachments in the first variable. Each new cell has its own replacement P, with the prescribed chart basis. There is a canonical map in the second localization

    f : RK₀ → Y,

adjoint to LRK₀ ≃ RX ≃ Δ_D. This uses the fact that Y is restriction along the first map. Put C = cone(f). It is supported. Its ordinary based reduction is the cone of the comparison between the two window diagonals extended at both ends, identified by their augmentations. Indeed the chosen cell lift of X identifies its filtered localization with the given resolution of X. Extending on the other side expands a window vertex into its stated vertex list. The same evaluation on Y gives the second resolution. A choice of chain representative for the augmentation comparison changes its cone by the shear of a homotopy. This explains why the test can use the ordinary matrices calculated on the **original** window diagonal.

If the comparison passes the test, take V with LV = 0 and RV ≃ C. Lift the connecting map C[−1] → RK₀ by an R-denominator on its **source** V[−1]. The new source is still killed by L. The cone K of its numerator therefore has LK ≃ X and RK ≃ Y.

For G = K ⊗ᴸ_B − and F = RHom_B(K,−) this gives

    F u ≃ v,          G v ≃ u.

In particular the counit GF uZ → uZ is invertible. Both objects are in the image of u. Testing against every uZ′ in every degree gives exactly the map induced by F from maps between u-objects to maps between v-objects, which is invertible by full faithfulness. This last argument avoids any requirement to identify an independently chosen isomorphism with the counit. The kernel is finite on the given window, and all adjoints here are ambient adjoints.

## Application over finite fields

Use the [signed window with a fixed based diagonal](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md), with two coordinates and no face decoration. The following are the earlier inputs, all at proved/agent.

* The [window and chart construction](2026-12-08-082709-finite-face-windows-and-a-direct-lift-of-the-signed-arc-arrow.md), with the single root specialization of the [binary square](2026-12-08-094743-a-finite-odd-cycle-square-with-the-endomorphism-algebra-of-the-three-sphere.md), has the two required localizations. The first folds the layers and face identifications. The second further inverts the predecessor tests and identifies the resulting chart with the first by insertion. The signed block shift puts the crossing terms in strictly negative degrees. The two embeddings identify successive signed marks. For the localization and its image see [the predecessor argument](2026-12-09-084433-predecessors-on-the-punctured-cube-and-the-finite-adjoint-pair.md).
* Under the first map choose a representative layer for each vertex. Under the second the individual basic types become root and bulk plus root. Lift an inclusion of the root summand by a one-variable denominator and take its cone to lift the bulk. Products of these operations work on the coordinate lists. Equivalently perform the operation inside each signed block, inducting along the corresponding window and chart inclusions. This is the individual vertex argument of the [two-arrow proof](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md).
* The needed ordinary disk calculation is the matrix part of the [based comparison](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md), through its section on the signed arrow. The layer differences cancel by units. The relative cycle variables cancel by triangular operations with the two final root pivots acting on separate sides. Tensor products, duals and the triangular face and crossing cones keep this property. To see the cone rule directly, a contractible diagonal block splits off by eliminating its off-diagonal attaching map with its contraction, an elementary block shear. For a tensor product change one factor at a time and filter by the cells of the other. This uses the comparison of the actual extended window diagonals. The later inference about the image of a joint K-group in that proof is unnecessary here.

For clarity, if the ordinary calculation is recorded just by a balanced list of vertex pairs and separated stable torsion, the [elementary stabilization argument](2026-12-08-172928-refiltering-the-elementary-pivots-gives-the-unstabilized-adjunction-on-the-full-leaf.md) supplies precisely the disk test. Split off the first disk of a bounded contractible complex. Its complementary boundary image is stably a vertex sum, since adding the first term gives the second. Add an identity disk on the first term in the next two degrees to make this complement based, and continue. Propagate the resulting basis changes through adjacent disks by using the same automorphism at the two ends of a disk. The remaining alternating product is, after stabilization, a product of elementary and one-side units by the separation hypothesis. This only uses stable matrix operations. In particular no common choice of new layer numbers for these operations is needed.

The output is a single finite adjoint pair on the primary signed window. The marked self-maps are still one scalar in each of degrees 0 and −1. Pass to an ordinary ambient algebra as below and use the [line and square-zero extension](2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md) to obtain an ordinary ARC counterexample over the chosen field. These steps work in particular over 𝔽₂. Neither a regular-null simple nor a prescribed polynomial self-extension algebra is needed.

This gives a fieldwise alternative to the [enlarged presentation](2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md) and the [joint finite cones](2026-12-08-172928-finite-cones-extract-a-stabilized-successor-with-a-cell-count-recurrence.md). It retains the arithmetic marks, the punctured square, the degree reflection and the ordinary pivot computation. Finite denominators can increase the size of the kernel, even though the base stays fixed. No small multiplication table, numerical rank bound for that kernel or uniform integral extraction is claimed here.

## An ordinary ambient algebra by the same line construction

There is a direct way to finish from **any** finite directed dg window with scalar diagonal. It avoids transporting the comparison matrices between different presentations. Order the exceptional generators so the last object Z has no maps to the preceding ones. Suppose by induction the earlier part embeds fully faithfully by i into perfect complexes over an ordinary directed algebra A. Start with the field. The functor of incoming maps Hom(−,Z) on the earlier part is represented there by some M, since its values are proper and the directed bar resolution is finite. This assertion uses the dg module of incoming maps, with its action by composition.

Represent iM up to shift by an ordinary diagram Y of A-modules in positions 0 through d with consecutive maps composing to zero. Let H be the radical-square-zero line on those positions. Embedding the earlier part at vertex zero of A ⊗ H by the first simple is fully faithful. The right adjoint to this vertex embedding takes Y to its total complex by the resolution of that simple. Now adjoin a new source to A ⊗ H with radical Y, that is, use the ordinary triangular algebra

    [ A ⊗ H    Y ]
    [   0      k ].

Its new left projective P has no derived maps to objects supported on the old vertices. Incoming maps from old objects are computed into Y by restriction. Thus a shift of P has exactly the required incoming dg module by adjunction, and has scalar endomorphisms. This gives a fully faithful embedding of the enlarged dg category. More explicitly, the triangular dg category is determined by the earlier block and the incoming module, and a quasi-isomorphism on that module induces quasi-isomorphisms on all its mapping complexes. A zigzag of such maps suffices. The ordinary algebra stays directed, with dimension (2d+1) dim A + dim Y + 1.

The resulting embedding j has both adjoints by restricting Hom in either variable and using the finite directed diagonal. Transport G ⊣ F as jG jᴸ ⊣ jF jᴿ. The counit on embedded objects is unchanged. All these functors come from finite bimodules by their construction on projective generators and the finite diagonals. This recursive alternative can be much larger than the [three-block realization for the compressed signed presentation](2026-12-08-121706-an-ordinary-three-block-algebra-carries-the-signed-orbit.md).
