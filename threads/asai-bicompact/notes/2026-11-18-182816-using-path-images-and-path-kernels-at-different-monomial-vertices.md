# Using path images and path kernels at different monomial vertices

Date: 2026-11-18T18:28:16+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a geometric monomial algebra with admissible ideal. Assign a sign to each vertex. At a plus vertex v use the continuation sets L(p)={q | pq survives}, for surviving p ending at v. At a minus vertex v use the preceding sets H(q)={p | pq survives}, for surviving q starting at v. At each vertex include the empty set and the largest set, belonging to the trivial path. Use the following conditions.

- At each vertex its sets are covered by two inclusion chains or there are at most four distinct nonempty proper sets. Call a vertex of the first kind a two-flag vertex.
- On the internal vertices of each minimal zero path, all plus signs precede all minus signs. Either block may be empty; the signs at the endpoints are unrestricted.
- If an arrow goes from plus to minus and neither end is a two-flag vertex, no minimal zero path traverses that arrow with both its ends internal to the path.

**Theorem.** Under these conditions every-field Asai holds. If all vertices are two-flag vertices there is uniform arithmetic openness for every dimension. With the four-set alternative the same openness holds on oriented trees. In particular the signs may be chosen independently for quadratic monomial presentations: a minimal quadratic zero path has just one internal vertex. The extension to longer relations only constrains signs along those specific paths.

## The arrow conditions

Use the subspaces Fᵥ,L of sums of path images at a plus vertex, as in the [continuation set theorem](2026-11-18-182649-path-continuation-sets-and-four-subspaces-at-a-monomial-vertex.md). They increase with L, with bottom zero and top Xᵥ. At a minus vertex use decreasing subspaces Kᵥ,H, with Kᵥ,∅=Xᵥ and Kᵥ,H(eᵥ)=0. For an actual representation set Kᵥ,H to the intersection of ker X_q over all surviving q with H(q)⊆H. In subscripts use the empty set for a zero path. For a:v→w impose the following linear conditions on its map.

| Signs at v,w | Constraints |
| --- | --- |
| plus, plus | X_a Fᵥ,L(p) ⊆ F_w,L(pa) for every surviving p ending at v |
| minus, minus | X_a Kᵥ,H(aq) ⊆ K_w,H(q) for every surviving q starting at w |
| minus, plus | X_a Kᵥ,H(a)=0 and im X_a ⊆ F_w,L(a) |
| plus, minus | X_a Fᵥ,L(p) ⊆ K_w,H(q) whenever p,q survive and paq=0 |

All hold on the subspaces from any actual representation. For the last entry take any p′,q′ with L(p′)⊆L(p) and H(q′)⊆H(q). From paq=0 one gets p′aq=0 by the first containment of sets, and then p′aq′=0 by the second. The image sum for p and the kernel intersection for q therefore give the required containment. The minus-to-minus condition is the dual path image argument.

Conversely the given subspaces and arrow conditions force every minimal zero path to act as zero. A surviving prefix whose internal and final vertices are plus carries the full initial space into the flag subspace for that prefix. This follows by the plus rule and the initial image constraint, regardless of the initial sign. Dually a surviving suffix whose initial and internal vertices are minus kills the kernel subspace for that suffix, regardless of the final sign. If both internal blocks occur, apply these statements up to the unique arrow between them and use its mixed constraint at the two surviving pieces. If all internal signs are plus, reach the final arrow: a final plus gives the zero continuation, and a final minus gives the mixed constraint with the trivial suffix, whose kernel subspace is zero. With all internal signs minus the initial arrow gives the dual argument, using the full initial space. Minimal zero paths have length at least two. This proves that the construction covers all actual modules and introduces no violation of the monomial relations.

## Lifting mixed arrows

Fix the relative positions at the two-flag vertices, giving coordinate flags in local frames. An arrow with such a source imposes independently on each basis vector membership in an intersection of specified target subspaces. With such a target it imposes independently on each coordinate functional annihilation on a sum of source subspaces. The required intersection and sum dimensions at four-set vertices are controlled by the fixed four-star probes in the [tree proof](2026-11-18-182649-path-continuation-sets-and-four-subspaces-at-a-monomial-vertex.md#the-four-subspace-vertices-on-a-tree). When all vertices use two flags, every matrix in adapted frames has only prescribed zero-coordinate conditions. This gives uniform openness on any quiver directly.

Between four-set vertices of the same sign use the four-subspace bundles of that proof, or their duals for two minus signs. At minus vertices the actual labelled subspaces in Xᵥ are the K spaces. A fixed Hom probe on their annihilators in Xᵥ* is equivalently a fixed dual probe in the reverse Hom direction on the K configuration: transpose of the ambient map exchanges preservation of subspaces with preservation of annihilators. For a permutation of all four nontrivial labels the original arrow map itself preserves the correspondingly relabelled subspaces at its ends, also for two minus signs. The permutation arrows on a tree can therefore all be made ordinary four-star Hom tests by relabelling along the forest they form. These observations give simultaneous charts with the needed ranks regardless of the signs elsewhere.

A minus-to-plus arrow factors through Xᵥ/Kᵥ,H(a) into F_w,L(a), so its matrix space is free in those quotient and subspace dimensions. For a plus-to-minus arrow between four-set vertices, if paq=0 with p,q surviving then pa=0 or aq=0. Otherwise a minimal forbidden subpath inside paq would have to use an arrow before a and an arrow after a. This is excluded by the third hypothesis. Thus the arrow factors through the quotient by the sum of Fᵥ,L(p) for pa=0, and into the intersection of K_w,H(q) for aq=0. The two extreme constraints, using a trivial suffix or prefix, give this factorization and it suffices for all the mixed constraints. The dimensions are again fixed by the four-star probes. All these spaces of arrow matrices form independent kernel bundles in the same reduced charts.

Finally, under cyclic graded covers the two kinds of set data lift uniquely with the paths. Upon deletion of vertices the sets at a retained vertex intersect the retained path set, so the local bounds persist. Every minimal zero path in the induced subquiver was already a minimal zero path of the lifted presentation; its subpaths remain inside the induced subquiver. The signs and both conditions on minimal zero paths therefore descend to the finite tree quotients of the [monomial cover reduction](2026-11-18-142216-bounded-supports-on-finite-covers-and-twisted-diagrams-over-trees.md). The tree openness result and reflection of functorial finiteness give the assertion over every field.

## Canonical implications

Image flags and kernel flags can be chosen at different vertices in the long monomial relation test. Only internal signs on minimal zero paths and the stated mixed arrows between four-subspace sites enter the compatibility conditions.
