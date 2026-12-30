# Counting degree equations at a single source

Date: 2026-12-16T00:27:47+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner check.

Work with a finite basic algebra A over an algebraically closed field. Use left modules, maps i→j in e_j A e_i and ordinary composition. Say A is discrete if it has finitely many indecomposables up to isomorphism in each dimension. Krull–Schmidt gives the same finiteness for all modules in bounded dimension.

## The grading lemma

Suppose A has a basis in its individual map spaces consisting of the primitive identities and radical elements, with these two properties.

1. Every nonzero product of basis elements is proportional to a basis element.
2. One may cancel a common factor on either side in a proportionality of nonzero products of two basis elements with parallel factors. The other two basis elements must be equal.

Assume A is discrete **or** every proper quotient is representation-finite. If every integer grading homogeneous on the chosen basis is a vertex grading (degrees h_j−h_i on maps i→j), then A is triangular and satisfies the separation condition.

Here is the proof. Write products of basis elements ignoring nonzero scalars. At a vertex x order all radical basis maps out of x by p<q if q=a p for a radical basis map a. The comparison label a is unique by cancellation. Nilpotence and composition give a strict partial order. Labels multiply along chains.

**The comparability graph is chordal.** Otherwise an induced cycle of length at least four alternates between lower and upper elements by transitivity. Map the alternating polygon into A by taking the target of each element and the label of each comparison. The two labels at a source cannot factor through each other by a basis map, since this would compare the upper elements. At a sink write a p=b q. If a=b c then cancellation gives c p=q, again impossible. The same reasoning excludes proportional labels and handles repeated underlying vertices.

In the proper-quotient hypothesis one may first kill a single radical basis map of maximal product length. It spans an ideal, and every comparison label survives since it can be precomposed nontrivially with a radical map. The surviving basis still has the two properties, and the label nonfactorizations persist. Thus in either case the polygon maps into a discrete algebra B.

For clarity, let D be the path category of this polygon and F its functor to B. The D-bimodule map D→B(F−,F−) splits by taking residue coefficients at identities, label coefficients at arrows and zero elsewhere. Products involving arrows are radical. To contribute to an arrow slot one must use the same arrow and the scalar part of its endpoint map, since a competing arrow would give the excluded factorization and a radical factor cannot reproduce the same arrow by nilpotence. This checks the two bimodule actions. Tensoring with a D-module V makes V a summand of the restriction of its induction along F. The dimensions of the inductions are bounded in terms of dim V. Thin polygon modules with all arrows 1 except one varying nonzero scalar are pairwise nonisomorphic bricks by the alternating product. They cannot all be summands of restrictions of finitely many modules. This proves chordality. The dual proof works for incoming maps.

**Counting equations.** Write N for the total number of radical basis elements, and c_x for the number of components of the outgoing comparability graph at x, zero for the empty graph. The space of rational degrees satisfying

    d(q) = d(a) + d(p)      when q=a p

has dimension at least Σ c_x. Here the degrees are variables on the N radical basis elements. To see this, assign each basis element its depth, the maximum length of a product of radical basis elements giving it up to scalar. Depth strictly increases under a nonzero extension on either side.

Insert vertices of each graph by increasing depth, breaking ties arbitrarily. For each new q, retain just one comparison to each connected component of its earlier neighbors. Two such components cannot already be connected in the earlier graph. Otherwise a shortest earlier path between distinct neighbor components has no interior neighbor and together with q gives an induced cycle. Thus the retained edges form a spanning forest, and their total number is N−Σ c_x.

The retained equations imply all others by induction on depth of q. Indeed for earlier neighbors p<r<q write r=b p and q=a r. Then q=(a b)p. The equations for r=b p and for the product a b already hold, since both outputs have smaller depth than q. Thus the equations at q for p and r are equivalent. Follow paths among the earlier neighbors. This proves the dimension estimate without assuming independence of the retained equations.

If no vertex is a sink, the dimension is at least the number of vertices. Vertex gradings have dimension at most that number minus one for a nonempty category. Clearing denominators gives a nonvertex integer grading.

**Peeling.** At a sink the diagonal is scalar. Every basis grading of the remaining full subcategory extends by putting potentials on the incoming graph. The degrees on comparison labels add on triangles. Every closed walk has signed sum zero by chordality, so potentials exist and give the degrees of the incoming maps with the sign fixed by the product equations. There are no mixed products through the sink. The dual assertion holds for sources. The remaining category is a vertex quotient and inherits the hypotheses. Successively deleting sinks therefore proves triangularity.

**Separation.** There are no parallel basis maps in this triangular category. Indeed, a space of dimension ≥2 gives a two-arrow Kronecker quotient of the full corner on the two endpoints x,y. This contradicts discreteness, since induction from a full corner followed by restriction gives the identity and induction is bounded in each dimension. Under the other hypothesis, x must be a source and y a sink, since deleting a strict predecessor of x or a strict successor of y would preserve the space in a proper quotient. Every maximal outgoing element at x must end at y. Otherwise its span is an ideal whose deletion preserves the parallel maps. Two distinct maximal elements cannot share a strict lower bound p, since their labels out of the target of p would give parallel maps surviving deletion of x. Hence each outgoing component contains just one maximal element (extend comparable elements to maximal ones). Grading one component in degree one and all other maps in degree zero now separates the two parallel elements, contradicting the vertex hypothesis.

For any x delete its strict predecessors in source order. All basis gradings on what remains are still vertex gradings. The projective radical at x is unchanged. It has one indecomposable summand for each outgoing component, since each target space is at most one-dimensional and the nonzero actions connect exactly the comparable elements. At this source give one outgoing component degree one, the others zero, all old maps zero. This is a basis grading. Hence each connected component after removing x contains targets of at most one outgoing component. This is separation.

## Correction to the full-corner extension argument

The unrestricted extension assertion in [the Schurian note](../../no-gap-indecomposable-lengths/notes/2026-12-16-000019-corners-integer-gradings-and-schurian-accessibility.md), Section 3, and [the reattachment criterion](../../no-gap-indecomposable-lengths/notes/2026-12-16-002416-extending-gradings-beyond-schurian-algebras.md), Section 1, are false. Consider

    u → x → y → w
          ↘ z ↗

where the two paths from x to w are equal and the path from u to w is zero. The full corner omitting x is the radical-square-zero diamond on u,y,z,w. It has finite type. Indeed splitting off complements to radicals in each vertex space separates any module into the two three-vertex forks and simple summands. Give only u→y degree one. The equal paths from x to w would force equal total degrees for the two walks from u to w, impossible. In the comparison graph used there the mixed comparison from u to y followed by the outgoing comparison from y to w has zero composite. Thus the claimed transitivity fails. The example is also the full-corner phenomenon discussed by Bongartz, *Treue einfach zusammenhängende Algebren I*, §2.1, pp. 287–288.

For the extremal argument of those notes, apply the grading lemma directly to the **whole** algebra. Schurian algebras have the required basis automatically. With one-dimensional off-diagonal spaces and truncated polynomial diagonals, take powers and the individual off-diagonal maps as in Section 2 of the second note. In its second case use the basis constructed in Sections 3–4 there, before the final grading step. The count replaces all successive reattachments of arbitrary vertices. The conclusion is triangularity and separation, so the preprojective argument in the first note applies unchanged. This repair uses the constructing agent's existing basis and extremal results at their recorded status.

## Canonical implications

The unrestricted grading extension is refuted. The accessibility conclusions of no-gap Claim 40 retain a proof with the replacement above. For BT2 the lemma gives a way to force a grading without a universal cover when a cancellative basis is available. It gives no uniform bound yet on the support of indecomposables in grading covers.
