# Active degree-eight companions for 919 old-leaf socles

Date: 2026-11-19T23:04:35+09:00
Agent: /root/dg (cycles and allocation), /root (eighth-degree lifts)
Status: proved/agent over ℚ using a verified finite-field minor. Unaudited.

The [complete seventh comparison](2026-11-19-225709-a-negative-unit-with-vanishing-relative-seventh-cyclic-homology.md) proves that all 919 lower-only directions lift in degree eight. The degree-nine cycles provide independent companions. The degree-eight allocation uses an exact finite minor of the verified relabeled single-quotient first face. Work over ℚ. The algebra here includes both degree-four compensations and may include the specified operation with an upper and a terminal lower as inputs.

## Degree-nine cycles with two opposite firsts

Fix old sites i<j. Let M consist of the ten satellite middles on the increasing detour and the three old sites other than i,j. Let N consist of the six decreasing satellite middles and the same three old sites. Consider

    i(first) → m(scalar) → j(first) → n(scalar) → i,     m∈M, n∈N.

Each lower contributes suspended degree two. The two old firsts and the cyclic degree shift give degree 2·4+2−1=9. Either middle can be old, and m=n is allowed. The marked sites i and j occur only once. Opening at i fixes the order, even in the repeated-middle case. Different old unordered pairs and different (m,n) give independent coordinates in the cyclic ordinary-cut homology of B with square-zero lowers.

At each old site take the two-dimensional space F of normalized first cycles, realized by differences of transverse evaluations on the three leaf-to-center arrows α₄,α₅,α₆. The transverse value of the center endomorphism cancels in a difference, so these are closed. The map induced by p_l:X→L_l in the normalized cut model sends a combination of these representatives to its coefficient at α_l times one fixed leaf-cut vector. On cohomology the corresponding coordinate is q_l=a_l p_l, where any two of q₄,q₅,q₆ are independent. Use a closed evaluation on an occupied single fiber of the corresponding brick as the scalar at each middle. These are the representatives of the [two-marked old-vertex calculation](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md).

A merger through m has four parallel brick outputs and three uncrossed left-leaf outputs. Its kernel T_i on F_i⊗ℚᴹ has dimension at least 2·13−2·4−3=15. Each brick imposes one middle row on both independent firsts. Each physical uncrossed copy contributes one scalar row because of the strict rank-one exterior quotient just described. The unaffected first at j is carried unchanged. Define T_j on F_j⊗ℚᴺ for the return. Its three bricks and four uncrossed copies give dim T_j≥2·9−2·3−4=8. Right leaves and crossings do not receive ordinary products. An old source-to-sink product is zero on these representatives. Products through i or j require a scalar interior cut and hence vanish. Thus T_i⊗T_j cancels both possible mergers on the indicated chains, with the other factor held fixed.

Every single-lower two-extension meets at most one adjoining ordinary degree. The initial degree-four operation needs an old second and a private second; the reverse degree-four operation needs an old second at the inside of a two-lower interval. The chosen chains have neither. The optional operation on an upper and a terminal lower has no upper input. These vanish before passing to homology. In the stamped normalized resolution comparison the ordinary exterior maps, the identities evaluated at scalar middles, and cup operations commute with the cut comparison. This gives the cancellation in the genuine bar complex, by the same filtered finite comparison as in the linked two-marked construction. For cyclic words the finite tagged comparisons permit cyclic rotation; characteristic zero makes cyclic coinvariants exact. Equivalently, root on either unique marked site and sum its rotations with the bar signs. Projection to B with square-zero lowers detects all nonzero tensors, so the sum over ten pairs gives at least **1,200 independent degree-nine cyclic classes**. This is a statement about the full compensated source before the two socle attachments.

## Independent readings at all fifteen leaves

The product coefficients can be chosen on a common rational open where dim T_i=15 and dim T_j=8 throughout. Indeed, for p brick rows and d choices of middle take their matrix of rank p. On the remaining d−p middle variables, choose the coefficient rows of the s uncrossed copies independently; d−p is nine on the forward arc and six on the reverse, whereas s is three and four respectively. Their restrictions to any specified one-dimensional old-first line, after ignoring the leaf rows that vanish there, are still independent. These rank conditions involve only the physical ordinary coefficients and are compatible with other nonempty rank opens.

For the old leaf l at one end of the detour, let U_l⊂T* be the linear readings obtainable by evaluation on q_l at the marked cut, with arbitrary weights on the scalar middles. If n_l is the number of uncrossed copies of that label, then

    dim U_l = dim T − [(d−p) − (s−n_l)].

The bracket is the dimension of T with its first confined to ker q_l. Consequently dim U_l=8 at the increasing end (one copy of each label), and dim U_l=6−n_l≥2 at the decreasing end. Any two distinct U_l span T*, since the corresponding q_l span F*. Opening at l in the E-relative bar, the old marked cut pairs with the two end cochains p_l and a_l, while the other sites may be evaluated on any cochains. Thus the accessible readings on T_i⊗T_j are U_l⊗T_j* at i and T_i*⊗U_l at j. They are realized by normalized cocycles pulled back from the square-zero lower quotient. Rooted word lists and their cyclic orbit embeddings do not mix different (i,j). The unique occurrence of the marked old site makes the cyclic norm have a single relevant split.

One can select 20 independent readings from each of the six endpoint/leaf positions for a fixed pair, jointly forming a basis of the 120-dimensional tensor dual. For Rado’s linear independent-transversal criterion repeat each position 20 times. A group containing two labels from the same end spans the full 120. A group containing just one label at one end has dimension at least min(8·8,15·2)=30. If it contains precisely one at each end its span has dimension at least 120−(15−8)(8−2)=78. These inequalities dominate the requested multiplicity for every subfamily. Taking the direct sum over pairs gives **80 independent readings per old leaf**, simultaneously at each of the fifteen site/label positions. Any smaller prescribed multiplicities can be selected from these families.

## A degree-eight allocation within these capacities

Use the 18,510 ordinary-cut inputs of the final lower-only degree-eight first face. At a marked old site the two first coordinates can be measured with any two of q₄,q₅,q₆. An old second y_l or z_l factors as a_l b_l or c_l p_l; the third d_l factors as c_l b_l. Thus a physical coordinate with at least one positive old cut is readable at a corresponding old leaf by the normalized bar split. The cochains on all other cuts may be chosen separately on the specified rooted lower word. On a reciprocal pair, three-letter word, or a word with a satellite, the rooting at the specified positive cut identifies that reading. On a four-letter word there is only one first mark. Even when the underlying old site word has period two the positive cut fixes the root, and a split required to see that first cannot read a second occurrence with a scalar cut.

The [verifier](../../../experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py) starts with the canonical relabeled checkerboard and chooses a deterministic pair of first covectors for each ordered site word and old marked position. It changes old first columns to the corresponding dual basis. The change at a first cut is unimodular over ℤ (with q₆=−q₄−q₅); modulo two its only nontrivial column is the sum of the two original old firsts. The [919 coordinate positions and assignments](../../../experiments/cartan-determinant-counterexample/relabeled_old_leaf_socles.json) have the following multiplicities.

| Old site | Leaf 4 | Leaf 5 | Leaf 6 |
|---|---:|---:|---:|
| 0 | 80 | 80 | 80 |
| 1 | 71 | 80 | 80 |
| 2 | 66 | 76 | 68 |
| 3 | 63 | 41 | 44 |
| 4 | 33 | 35 | 22 |

The program verifies that each reading has its stated old-leaf factorization and removes the corresponding input column. The remaining 17,591 columns are independent at the established GF(256) specialization. Hence augmenting the first face by these coordinate readings gives full rank **18,510**. The signed rational minor follows from the existing integer lift for this incidence matrix and the integral changes of basis. The readings are therefore an isomorphism from its 919-dimensional first-face kernel to ℚ⁹¹⁹ on the open where that kernel has dimension 919. Each multiplicity fits the degree-nine capacities proved above. This certificate gives a choice of distribution on old leaves; it is unnecessary to allocate any degree-seven simple summand at an ordinary or private satellite.

## Paired socles

Let W be the direct sum of the old simple diagonal bimodules in the table. Add copies W[7] and W[8], both annihilated by the positive augmentation ideal. Use the normalized bar readings f in suspended degree nine from the allocation and g in suspended degree ten from the two-marked classes. Both are pulled back from B with square-zero lowers, and both vanish on another new input. They define simultaneous strictly unital A∞ operations by the bar cocycle identity. The two equal Euler contributions have opposite signs, with multiplicity canceled separately at each primitive.

Use the [two-socle comparison](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-204953-two-socle-degrees-and-the-cyclic-norm.md) shifted up one degree. At the selected old primitives diagonal simple Tor₁ and Tor₂ vanish by the directed ordinary algebra and the minimum degree of a positive intercomponent return. New cycles through degree nine have at most one new letter. The connecting map from HC₉ to the new W[8] traces is onto by g, so the Euler companions add no degree-eight homology. Equivalently the chosen 1,200 cycles lift through the degree-seven attachment, since its kernel in degree eight is diagonal Tor₁ and hence zero; applying g after that lift gives the same evaluations.

The 919 lower-only first-face directions lift by the cited seventh comparison. Adding the old-to-old degree-five products described in the [return construction](2026-11-19-230435-products-on-the-private-high-initial-and-terminal-lower.md) also preserves surjectivity on HC₈, since its kernel has zero seventh homology. Hence f is onto, HC₇ remains zero and HC₈ decreases by exactly 919 on either model. The two-socle comparison also decreases HC₉ by exactly 919. All remaining classes in HC₈ project trivially onto the old lower-only graded piece. The existence and surjectivity of the degree-nine companion readings do not require this lifting hypothesis. They also do not give a bound on the other degree-eight or degree-nine homology of the starting algebra.

Run `uv run python experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py --socle-readings` from the repository root. The finite output gives the 15 multiplicities and full complementary rank.
