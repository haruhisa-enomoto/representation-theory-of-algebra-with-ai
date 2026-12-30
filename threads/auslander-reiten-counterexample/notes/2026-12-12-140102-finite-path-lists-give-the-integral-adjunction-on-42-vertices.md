# Finite path lists give the integral adjunction on 42 vertices

Date: 2026-12-12T14:01:02+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [bounded path construction](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md) works on the original 42-vertex diagram **without the two-arrow factor**. In particular the signed marks retain just one self-map in each of degrees 0 and −1. The extra hypothesis for this shorter construction is the ordinary matrix calculation already used in the [elementary lift](2026-12-12-105739-lifting-the-returning-adjoint-by-elementary-operations-on-the-original-window.md). Here there are no denominators to find. One works with finite lists of paths throughout, including for the changes of basis. All formulas can be used over the integers before choosing a field.

We use the following idea. Resolve the two graphs on opposite sides of the diagram and compare them. Enlarge path lists in the **right** variable as each elementary change of basis is performed. A single matrix of the successive changes exhibits the error as an iterated extension of right modules killed on the required inputs. It can now be cut by path lists in the **left** variable. Take the fiber of one map.

## 1. The construction with a matrix hypothesis

Use finite directed graded free dg diagrams A,B in nonpositive degrees. Let S,Q be obtained from A,B respectively by adding finite lists of homotopy inverses to degree-zero matrices of paths. We use the [path lists and tensor test](2026-12-12-134719-finite-lists-of-paths-suffice-for-the-adjoint-on-the-original-diagram.md#1-a-finite-set-of-paths-for-a-single-test). Recall that on the right a list D at a vertex of Q contains its identity and is closed under removal of the last letter, individual differential replacements and completion of a terminal row of inverse letters. The latter rule groups y,h together and κ,t together in the four blocks for each inverse. All lists are finite by that calculation, and the span DB inside Q is a right B-module. For any Q-module N, evaluation on N gives

    (DB) ⊗ᴸ_B N ≃ eN.                                                    (1)

The same holds on the left with the opposite rule. Take proper M over S and N over Q and suppress restrictions to A,B.

Suppose X,Y are finite cell S–Q bimodules. The right differential entries of X lie in B, the left ones of Y lie in A. Write X₀ over S–B and Y₀ over A–Q for the formulas using these smaller rings. Suppose

    DₖM ⊗ᴸ_S X₀ ≃ DₖN,         Y₀ ⊗ᴸ_Q N ≃ M.

We can have any family of such pairs. Let β:X → Y be a bimodule equivalence, now in the **opposite direction** from the one used with the two-arrow matrix. Put C = cone(β). Require its based reduction to H⁰S and H⁰Q to pass the following disk test. All the operations refer to the generator lists with their specified vertex pairs.

* Add identity disks and perform elementary shears, signs and permutations and invertible changes over one factor with a fixed vertex in the other. Require a reduction to identity disks.

In §3 we give a convenient version of this test and in §4 we check it for the actual graph matrices. All identities in H⁰ used by a construction are supplied with their defining relation expressions.

**Output.** There is a finite A–B bimodule K with

    DₖM ⊗ᴸ_A K ≃ DₖN,           K ⊗ᴸ_B N ≃ M.                           (2)

In particular the right adjoint of its tensor functor takes M to N, and the actual counit is invertible on M by the split epimorphism and finite cohomology argument.

First make the following right cut of C. Use exactly the B rows in X[1]. In Y take sufficiently large finite right lists Dᵢ on the generators. For every differential term u y v of x include v Dₓ in D_y. For the terms coming from X[1] it suffices to include the right coefficients of β. Process in reverse attachment order, closing each list before using it further. Write Y₁ for the resulting finite A–B complex in the Y part before extending A to S. This gives a complex over S–B

    Z₀ = cone(X₀ → S ⊗_A Y₁),              Y₁ ⊗ᴸ_B N ≃ M.                (3)

The last assertion follows by (1) on each generator. Each right cut is a true subcomplex on the given basis, with the entire left S column still present.

We will obtain a chain equivalence over S–B

    Z₀ → U

where U has a finite graded-split filtration with factors S e ⊗ₖ T, for finite right B-complexes T satisfying T ⊗ᴸ_B N = 0. All equivalences in this assertion are homotopy equivalences on the indicated complexes. This is the only extra part of the construction, proved in §2.

Compose the arrow from S ⊗_A Y₁ in (3) with this equivalence. Cut U in the left variable, using one left list for each of its factors. Include all left coefficients occurring in the images of a finite A generating set for Y₁, then propagate the differential requirements through the strictly triangular attachments as above, using the opposite rule. On a factor the differential of T is internal, so no enlargement is needed there. In case the T's have differentials of their own use finite homogeneous bases at the underlying vertices for the propagation. This gives a finite U₁ and a map Y₁ → U₁. After tensor with N, U₁ vanishes by its filtration. After left testing with DₖM, inclusion into U gives precisely the S test on U, by (1) applied to the graded pieces. These identifications carry the map to the one in (3) followed by the equivalence. This follows directly by multiplication of the left coefficients on DₖM, or by using the left resolution before evaluation. Therefore

    K = fib(Y₁ → U₁)

has the two tests (2).

## 2. A matrix of changes of path lists

First we recall how to use only strict elementary changes at the dg level, as in the [refiltration argument](2026-12-08-172928-refiltering-the-elementary-pivots-gives-the-unstabilized-adjunction-on-the-full-leaf.md). An ordinary change by an invertible matrix V over a single ring can be combined with the inverse change on one end of a newly added identity disk. The block diag(V,V⁻¹), with the lists exchanged if necessary, is a product of shears and signed permutations. For example three shears with off-diagonal entries V, −V⁻¹, V in alternating positions give the antidiagonal with entries V,−V⁻¹. Leave the other end of the new disk untouched. The extra isolated disk then carries a single-ring isomorphism. In this way the entire reduction can be performed using just elementary changes with isolated single-ring disks allowed at the end. All added identity disks can be present from the start. On Z₀ use matched right B rows for the two ends of each such disk, which changes (3) only by a contractible summand.

Lift every shear coefficient by degree-zero paths. Its inverse is strict by changing the sign. After these changes, the differential components between generator degrees j and j+1 agree in H⁰ with those of the prescribed disks. Choose pure representatives for their isomorphisms. Correct all boundary discrepancies by triangular changes with degree −1 coefficients from the degree-j cells to degree j+1. Indeed conjugation by 1 plus such an entry changes the adjacent component by its internal differential up to sign, and affects otherwise only components with a larger jump. All these triangular changes are invertible by finite sums.

The pure disk differential d₀ including internal differentials has a contraction h. On each pure disk use the chosen inverse modulo boundaries and the finite contraction formula over that factor. Explicitly correct the degree-zero errors of the lifted contraction by primitives and sum the finite geometric series for the remaining strictly triangular error. If d is the actual differential, the map

    d h + h d₀ = 1 + (d−d₀)h

is a chain isomorphism from d₀ to d. Indeed the correction strictly raises generator degree, and the chain identity follows by squaring the two differentials. Its inverse is triangular as well. We have obtained a finite sequence of actual isomorphisms of cell complexes over S–Q ending in pure disks, each isomorphism an elementary shear in one degree, a relabeling, or a unitriangular map by degree. The assumption of nonpositive coefficients ensures that every generator differential, apart from the internal differential of its column, strictly raises generator degree.

Starting with Z₀ take right cuts of these successive complexes. In a new cut include every right coefficient of the comparison on the preceding cut, then propagate differential requirements. Write

    Z₀ → Z₁ → ⋯ → Zᵣ,             with arrows Fᵢ:Zᵢ → Zᵢ₊₁.

The arrows need no longer be invertible on the cuts. Each cone of Fᵢ, however, has a finite graded-split filtration by S e ⊗ T with T killed on N. Filter by descending generator degrees. In a degree with an elementary shear put the receiving generator first. Up to signs and relabeling the successive quotients are the cones of the inclusions of the right lists on each generator times its S column. Apply (1). Use the same list on both ends of each terminal pure S disk by taking the union of their requirements. This is possible since its differential is only internal and a pure S entry. That disk remains contractible over S–B. Each terminal pure Q disk is itself a factor S e ⊗ T with T killed by tensoring N. Indeed (1) identifies its test with that of the pure isomorphism on Q vertices.

Here is one simultaneous matrix assembling the cones. Take the fiber

    V = fib( ⊕_(i=0)^r Zᵢ → ⊕_(i=0)^(r−1) Zᵢ₊₁ ),
                       (zᵢ) ↦ (Fᵢ zᵢ − zᵢ₊₁).

There is a homotopy equivalence Z₀ → V by the successive composites and zero on the shifted target. In fact the displayed map is split surjective as complexes by forward substitution with z₀ = 0, and this gives its kernel. Filter V by the successive fibers of Fᵢ, then the last summand Zᵣ. Indeed the −1 entries land in earlier factors. Keep the terminal pure Q disks and remove the terminal pure S disks. More explicitly this is a subcomplex U with contractible quotient, split on graded objects. If σ is a graded section of the quotient and h contracts it, then σ+(dσ−σd)h is a chain section. Project away that contractible summand. This gives the desired map Z₀ → U and proves the assertion of §1. In particular the construction does not introduce an auxiliary complex to realize a summand of a supported object.

## 3. Checking the ordinary test after expanding vertices

We give the details to avoid an implicit assumption about bases on a summand. Work with finite direct sums of the ordinary vertex-pair projectives. Call an isomorphism admissible if, after adding an identity on some vertex list, it is a product of the allowed elementary, sign, permutation and one-sided isomorphisms. This property is closed under compositions, inverses, direct sums and removal of identity blocks. A block sum with an admissible isomorphism is admissible exactly when the other summand is. These assertions follow by adding the required identities and reordering the blocks.

For a bounded contractible based complex with differential d and contraction h consider

    d+h : even list → odd list.

It is invertible because its square on the combined list is 1+h² with h² nilpotent. Admissibility is equivalent to the disk test. Here is an elementary proof. If the first differential f:U → V is split by g, add an identity disk on U in the next two degrees. On V ⊕ U the two shears

    (v,u) ↦ (v,u+gv) ↦ (v−f(u+gv),u+gv)

carry (fx,0) to (0,x). This removes the first disk by basis changes. Continue until the only possible remaining change is a single isomorphism between the last two degrees. On any direct sum of disks, d+h is triangular when sorted by the lower degree of each disk. The diagonal entries are its disk matrices or their inverses, since dh+hd = 1. Thus the property is independent of the contraction and is exactly admissibility of the last isomorphism. Stabilizing that last isomorphism uses only additional identity disks. This proves both implications.

We use the corresponding rule for a comparison whose cone passes the test. Homotopic comparisons have isomorphic cones by an elementary block shear. For two composable equivalences the rule holds for the composite if it holds for the two factors, and for either factor when it holds for the other and the composite. Indeed form the cone of the map cone(f) → cone(gf) using identity and g. The common identity disk cancels by triangular operations, leaving cone(g). Alternatively split the triangular attachment between the two contractible cones by a contraction, giving their direct sum with the source shifted. All changes are triangular shears. The preceding criterion gives the assertion. A filtered comparison with graded pieces passing the test passes by the same triangular splitting. Tensoring with another based complex on an independent factor, inducing along a vertex inclusion, dualizing and exchanging factors preserve the test. In the tensor case filter by the cells in the other complex, and in the dual case transpose the operations.

Now suppose we check the test after applying fully faithful ordinary functors on the two lists of vertices into a common ordinary category R₀. Suppose every R₀ vertex on the left has a chosen preimage vertex, with duplicates in the original list allowed. On the right suppose for each R₀ vertex r there are right lists Tᵣ⁺,Tᵣ⁻ of original vertices with a specified isomorphism of images

    Tᵣ⁺ ≃ r ⊕ Tᵣ⁻.

This is exactly what successive subtraction of available summands gives, by moving negative terms to the other side. All comparisons here concern the additive categories, with right lists interpreted contravariantly where appropriate. Then a successful disk test after expansion implies a successful test on the original complex.

To prove this take any isomorphism G:U → V of expanded vertex-pair lists. Apply the subtraction formulas in the second coordinate, with chosen preimages in the first. The resulting isomorphism

    G♯ : U⁺ ⊕ V⁻ → V⁺ ⊕ U⁻

acts by G on U and by the identity on the two complements, with the prescribed identifications. It exists on original lists by full faithfulness on both factors. For composable isomorphisms the product of these lifts gives the lift of the product with one extra identity on the negative list of the intermediate object, up to reordering. The lift of an elementary change is a block shear on the plus terms and identities on the rest, after permutation. Lifts of signs and permutations also use only reordering and changes on a single side. For a right change with common left vertex the lift is a right change. For a left change H at the vertex r, apply H on the entire Tᵣ⁺. Interchange its copy of the Tᵣ⁻ summands with the extra output-type complement and apply H⁻¹ to the displaced summands. The interchange within these sums uses a right isomorphism at each fixed left vertex, by full faithfulness. This gives exactly the required lift. Thus admissibility is preserved on lifting. If G itself came from an original isomorphism, G♯ is that isomorphism stabilized by identities up to pure changes. Indeed regroup the right labels of each original summand, using its given expansion and the plus-minus formulas. Each regrouping has fixed left vertex. Duplicate left labels are identified by left isomorphisms. Apply this to the even-to-odd map above to prove descent of the test.

All these steps preserve access to ordinary relation witnesses. In the application the expansions are induced by dg functors with linear contractions on the cones of maps on Hom spaces. One may lift the required degree-zero maps on individual factors using those contractions. If an identity on a product of factors has been verified after expansion with a specified primitive, apply the linear homotopy inverses on both factors and their homotopies to obtain a primitive for the original difference. These tensor identities are integral. No injectivity assertion for a tensor product of nonsplit inclusions is required.

## 4. The two graphs for the signed diagram

Use the [raw 42-vertex diagrams and coefficient rings](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#3-the-two-diagrams-for-arc), so A = B. We verify that the **actual** graph comparison has the required ordinary matrix property. Use the notation of the [graph recipe](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#1-the-graph-recipe). We have f:Q → add(S) with graph D and opposite graph D′. On both sides there are comparisons u:S → R and v:Q → add(R) into the six-type coefficient presentation with u f homotopic to v. In this section write R₀ = H⁰R. The two cell complexes are

    X = D ⊗_B Δ_B ⊗_B Q,        Y = S ⊗_A Δ_A ⊗_A P.

Here Δ denotes the symbol diagonal, and P is the matrix of right Q-cell models of the missing vertices. The comparison α:Y → X was chosen commuting with the two augmentations to D. Use the inverse up to homotopy β:X → Y read off from the cone contraction in that recipe. The single tests are exactly those of §1. It suffices to check α since taking an inverse preserves the disk test.

First extend the right coefficients by D′, writing a plus superscript for this operation. There are maps

    a:X⁺ → Δ_S,          b:Y⁺ → Δ_S

over S on both sides. The first is the derivative for B → Q → add(S), on both vertices and symbols. We detail the second to justify the use of the chosen right vertex lifts in the based calculation.

Put P′ = P ⊗_Q D′. Its individual components have equivalences θₛ:P′ₛ → eₛ S as right modules. These come with the homotopies of left action from the triples in the graph recipe. On the original A symbols there is thus an augmentation ω:Δ_A ⊗_A P′ → S, equal to θ on vertex terms and to the negative action homotopy on a letter. There is a filtered lift

    Δ_A ⊗_A P′ → Δ_A ⊗_A S,

with diagonal components given by θ. In fact send the vertex term to the vertex term by θ. For a symbol [x] with a basis element p of P′ start with [x] ⊗ θ(p) plus the target vertex cut of ω([x] ⊗ p). Its differential error lies in the kernel of the augmentation on the target. Moreover it uses only earlier A letters on the left and earlier symbols. The term x times the vertex cut cancels on the two sides, and the [x] terms coming from the differential of p cancel by the chain identity for θ. The other contributions use dx and the preceding corrections. Induct on symbols and then the cell order of p. The contraction of this kernel moves the left word one letter at a time to the right, so fills the error with the same earlier-symbol restriction. This proves the filtered lift. Extend on the left to S and compare the original A diagonal to Δ_S to obtain b. Each generator of the diagonal contributes just a right comparison θ at a fixed left vertex on the graded pieces of the filtered lift. On ordinary reduction such a comparison passes the test by §3, since its cone contracts over that single factor.

The two maps a α⁺ and b agree up to homotopy. Their composites to S are the same, by the construction of α and of the two augmentations. The target diagonal has contractible augmentation kernel on underlying complexes by word cutting. Since the source is finite cell, the difference is filled by that contraction on generators, correcting for the earlier generators as in the graph recipe. Thus the assertion applies to the based complexes, with a triangular homotopy correction.

It remains to check a and b on ordinary coefficients after applying u to both variables. The comparison of Δ_S to Δ_R is supplied by the folding u. The resulting comparison for b uses the pure θ maps and the derivative of u restricted to A. For a it is the derivative of u f restricted to B. This may be replaced by the derivative of v there. Indeed if two substitutions are joined by a derivation homotopy H, differentiate that identity and reduce the coefficients on both sides to H⁰. The extra terms with an undifferentiated H as a coefficient vanish by its strictly negative degree on every letter. With the sign of the symbol shift, the derivative of H is then a chain homotopy of the two symbol comparisons, zero on vertices. This is also seen by differentiating the cylinder relation d(sx) = f₁(x)−f₀(x)−s(dx).

For precision, in this check the [ordinary calculations for the folded maps](2026-12-12-135210-the-bounded-path-construction-on-the-leaf-and-square-diagram.md#4-the-common-target) give the disk test in addition to contractibility.

* On the leaf the differences of the layer variables and the named definitions are unit pivots. Inverse blocks have pivots on a single side. Passing from the normalized to the original defect multiplies by a one-sided matrix. The [four root pivots](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-same-four-root-entries-split-the-relative-complex) for insertion use frame changes over one side, elementary additions, signs and the finite unitriangular correction on the remaining comparison entries. The old blocks of the insertion map are identified by the same coordinates. Thus all basis changes used on the formal endpoints are permitted. This holds also before adding the slice inverses, with coefficients already in the tested target, since the inverse slots remove by the two pure pivots.
* On the square take tensor comparisons one factor at a time. Removing the last mixed symbol removes an identity disk. For the crossings use the filtered leaf comparison and its exchanged inverse dual, together with root identities and the extra root disk in the change of layers. All other attachments are triangular. The maps of the crossing on ordinary coefficients are the maps of these complexes, since a remaining crossing coefficient has negative degree. No basis change on a two-sided unit is being assumed here.
* The comparison for S itself follows from the one on A by removing the pure inverse disks, and similarly on the other diagram. These are precisely the closure operations of §3. This is the [based calculation for the one-leaf crossing](2026-12-12-114851-a-leaf-and-a-square-give-the-signed-orbit-on-42-vertices.md#the-based-comparison-and-the-finite-field-conclusion) in the folded coordinates.

Consequently the comparison α passes the disk test after expansion to R₀ on both sides. On the left the expansion u only identifies isomorphic copies. On the right v expands each state as state plus root in each coordinate. The root is already present, and on the square the single states are obtained before subtracting the three available summands from the double state. This supplies the plus-minus formulas of §3. The test descends and proves the hypothesis on C.

## 5. Result for ARC

Apply §§1–2 to these data. The only coefficients retained in the kernel outside the two original finite diagrams come from the finite path lists and the matrix of changes. All path and cell operations have finite stopping rules supplied by the ordinary formulas. In particular the stabilization in §3 uses just the specified row operations. The finite matrix of §2 can use integral lists throughout. In each of its filtered pieces the right module is a cone of finite free path spans over the integers, or a pure right disk cut by such spans. On the left the same word spans and finite triangular operations are used. Thus a single integral free kernel has (2) on all field fibers.

For the length-i mark Uᵢ take M restricting to Uᵢ and N restricting to Uᵢ₊₁ as in the graph recipe. These dg diagrams include the shift of the square component made before the line construction. Equation (2) gives F Uᵢ ≃ Uᵢ₊₁ and G F Uᵢ → Uᵢ invertible for G tensor by the kernel and F its right adjoint. The six-vertex leaf and its 36-vertex square suffice. The marks are mutually orthogonal for distinct i and their endomorphism cohomology is k in degrees 0 and −1. There is no further factor in this self-map algebra.

Take the right adjoint by finite directed resolutions. The [single ordinary line](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) gives one finite free integral algebra and module refuting ARC over all fields. Over a given field one may alternatively use the [source and shortening](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#1-why-an-orbit-gives-the-ordinary-module) for a one-dimensional witness. The reduction to 42 vertices is on the dg base. The path lists for many successive elementary operations may be larger than for the two-arrow version. No claim of a reduction of the total final rank, or of a small ordinary presentation, is made.
