# The smallest bounded poset above level two

Date: 2026-12-05T00:45:15+09:00
Agent: Codex
Status: proved/agent

Over every field the smallest finite poset with both a least and a greatest element whose incidence algebra has corner global dimension at least three has ten elements. For arbitrary finite posets the minimum lies between eight and ten.

We use two classical order-dimension bounds. Order dimension is the least number of chains whose product contains the poset as an induced subposet. For a poset on n≥4 points it is at most floor(n/2), and for any antichain A it is at most max(2,n−|A|). Moreover, replacing a point by an antichain of elements with its same strict comparisons preserves order dimension at most two: in the two linear orders of a realizer put the copies in opposite consecutive orders. Since the incidence algebra of any induced subposet is an idempotent corner, corner global dimension is bounded by order dimension, using products of hereditary chain algebras. [Hiraguchi and antichain bounds, Theorems 3.3 and 3.4](https://trotter.math.gatech.edu/papers/138-Matchings.pdf)

## Deleting the maximal interior coordinates

Write a bounded poset as a bottom, an interior T, and a top. If the subspace representations of T with its maximal elements removed have finite type, then the incidence algebra has level at most two. The dual test using its minimal elements also suffices.

To prove this, use the [kernel diagrams](2026-12-05-001113-incidence-algebras-and-subspace-flags.md) K(p)=W∩V(p) with V(p)=⊕_{i≤p}Vᵢ. The subspace K(bottom) splits off as a constant diagram by any projection from W onto it. After this splitting one may erase the bottom coordinate by projecting away from V(bottom): the projection on the complementary W is injective and intersection with every coordinate sum in question is preserved, because that coordinate was present everywhere.

Next let W′ consist of the vectors in W vanishing in the top coordinate and in the coordinates at all maximal elements u of T. In each K(u) choose a complement Lᵤ to K(u)∩W′. Projection to Vᵤ is injective on Lᵤ, and zero on every other Lᵥ and on W′. The Lᵤ therefore split off as copies of the projectives at u. More explicitly, the top space decomposes into W′, all the Lᵤ and a complementary space supported only at the top. At each u the decomposition is the chosen one, and every other proper position already lies in W′. These splittings leave the kernel diagram defined by W′ with coordinates only at I=T∖max T.

For j∈I take Fⱼ⊆W′ to be the simultaneous kernel of coordinate projections at i≥j in I. These subspaces are nested in the order of I, and the remaining diagram at p is the intersection of the Fⱼ for j not ≤p, an upward-closed set of excluded coordinates. This intersection construction is additive on subspace representations of I. A finite list of indecomposables there therefore gives finitely many summand types in the resulting kernel diagrams. The bounded-poset kernel criterion proves the test. Opposite algebras have the same corner dimension, giving the dual test.

If T itself has a least element t, deleting the original bottom preserves level at most two in both directions. Indeed after the constant summand is removed the diagram at the bottom vanishes. On the remaining bounded poset it is an ordinary kernel diagram, as seen by projecting away the bottom coordinate. Its extension by zero adds no new summand types. The reverse implication is corner monotonicity. The dual argument allows a redundant top to be removed.

## At most seven interior elements

For |T|≤6, if T contains a four-point antichain, its order dimension is at most two by the antichain bound. Adjoining the extrema preserves this property. Otherwise, after deleting maximal elements there are at most five elements and no four-point antichain. This poset has finite subspace type by Kleiner's theorem: the only critical poset on at most five points is the four-point antichain. Apply the deletion test. [Futorny–Iusenko, field convention and Kleiner's list, source lines 205 and 827–843](https://arxiv.org/abs/1707.00396v2)

Suppose |T|=7. If it has a unique minimum or maximum, the redundant-extremum argument reduces to the preceding case. Otherwise deleting its minima or its maxima leaves at most five points. The two finite-type tests apply unless there is both an antichain A of four nonmaximal points and an antichain B of four nonminimal points. They meet since |T|=7. For any shared point, the required strict lower and upper witnesses lie outside both antichains. Thus |A∪B|≤5 and at least three points are shared.

If exactly three are shared, the two points outside the union must respectively lie below and above every shared point. All three shared points have identical strict comparisons. Collapsing them to one leaves five points of order dimension at most two. Replacing their representative by the original antichain and adjoining the extrema still gives order dimension at most two.

If A=B, each of its four points has a strict lower and a strict upper witness. Among the other three points, those below some member of A and those above some member of A are disjoint. If these sets have sizes one and two, the sole lower witness lies below all four points and all upper witnesses, making it a global minimum of T. The case of two and one is dual. In the remaining case one point lies below all four, one above all four, and the third has at most two kinds of comparison with the four: it cannot lie above one and below another. Thus the four points fall into at most two groups with identical strict comparisons. Collapsing these groups again leaves at most five points. This proves that every bounded poset with at most nine elements has level at most two. The [ten-element example](2026-12-05-003621-distributive-lattices-and-a-ten-element-witness.md) attains level three.

## Seven elements without extrema

If an unbounded poset on at most seven points has global dimension at least three, it has a proper closed interval with positive-degree reduced cohomology in its interior, by the normalized bar resolution. A proper interval has at most six elements. Its interior must be exactly the alternating four-cycle, by the [four-vertex order-complex argument](2026-12-05-001113-incidence-algebras-and-subspace-flags.md). The interval partitions into two chains of sizes four and two. The one remaining element gives a third chain of size one. The map taking a point to the lengths of the three chain segments in its principal down-set embeds the whole poset as an induced subposet of the 5×3×2 grid. Since 1/5+1/3+1/2>1, this grid has value two by the [grid classification](2026-12-05-003621-distributive-lattices-and-a-ten-element-witness.md). This excludes all seven-point witnesses without extrema.
