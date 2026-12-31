# The exchanges in a poset of hereditary subcategories

Date: 2026-12-30T22:13:26+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There are two different questions about Hasse diagrams. One can
ask whether reachability orders the vertices already drawn.
Alternatively, can one recognize the edges in the Hasse diagram
of some natural poset of subcategories, even when there are cycles
in the original graph? For the latter question there is a uniform
answer, including infinite extriangulated categories.

## 1. The order by restriction

Use the [graph of hereditary subcategories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
in an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Work with full additive replete families
closed under summands. Fix a finite size n.

Consider all the hereditary categories H used in drawing this
graph. Thus each is a subcategory of C with a subbifunctor of its
extensions and the inherited realization. It has enough injectives
and projectives, each with n indecomposable types. Include the
split structures. Set

    G ⊑ H  iff  G ⊆ H on objects and E_G = E_H on pairs in G.

In particular G is extension-closed in H. This is a partial
order on the structures. There is no choice of a closed end,
and passing to the opposite category preserves the order.

**Theorem.** The principal lower set of H is naturally the
poset of nonempty closed intervals of its silting poset,
ordered by inclusion. Here a closed interval means [X,Y]
for a comparable pair, including X=Y. In particular the
following procedure recovers precisely the single exchanges.

1. Take the minimal elements of the order ⊑. They are the
   original vertices, each with the split structure.
2. Keep the elements covering a minimal element. Each covers
   exactly two minimal elements, its injectives and its projectives.
3. Draw an arrow from the injectives to the projectives for each
   such element.

Thus the bottom part of the Hasse diagram, with one additional
vertex for each exchange, gives the graph of exchanges with
each edge subdivided once. To restore directions use the two
boundaries in step 3. Even a pair of opposite arrows is allowed.
There is a separate element of the poset for each of them.

For the proof write A,B for the injectives and projectives of H.
Its silting poset L(A,B) consists of its rigid families of size
n, with X ≤ Y when E_H(Y,X)=0. See [rigid completion](2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md)
and [agreement on subintervals](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories).
For G ⊑ H let X,Y be its boundaries. They are rigid in H,
and E_H(Y,X)=0 by restriction. Conversely for any such pair
the category

    {z in H | E_H(z,X)=0=E_H(Y,z)}

with the restricted structure has boundaries X,Y. These
assignments are inverse by uniqueness of the category for
two prescribed boundaries. Its full-size rigid families
form exactly [X,Y] with the induced order. Restriction
therefore gives inclusion of intervals. Conversely inclusion
puts both new endpoints in the old interval, so applying the
same construction inside the old category proves restriction.

In L(A,B), A is least and B greatest. Hence H is minimal
precisely when A=B. For distinct endpoints H covers a minimal
element exactly when L(A,B) has two elements. Indeed given an
interior vertex V, the two endpoints belong to the proper
nonsingleton intervals [A,V] and [V,B], respectively. Any
interior vertex W belongs to [A,W]. Now use the [one-summand
criterion](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md).

## 2. Two more cases for reachability on the original vertices

In an acyclic component the reachability covers must be single
exchanges. Here are two sufficient conditions for the converse
which do not require a closed vertex.

* Suppose any finite list of conflations and objects of C lies
  in a full summand-closed extriangulated subcategory of finite
  type with some substructure of C containing those conflations.
  It suffices to require this for the rows witnessing the arrows
  of a finite diagram in the component. Then the result holds.
  More precisely, across any arrow every directed path lies in
  its local interval and respects its order.

  Indeed take the direct arrow and the path and include all
  their witnessing rows in such a subcategory. Fullness
  preserves the arrow tests. A cycle in the resulting component
  would give a cycle in C. Apply the [finite component theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md)
  there. By uniqueness for two boundaries all the local interval
  categories computed there are unchanged in C. For example this
  applies to unions of nested full finite-type exact categories
  when every short exact sequence occurs at a finite stage.

* At an individual exchange A → B it suffices that A have only
  one outgoing single exchange, or dually that B have only one
  incoming one. Indeed every nonidentity arrow from A starts
  with some single exchange by the existence theorem in its
  hereditary category. That first exchange must be A → B, so
  a path from A back to B with a third vertex would give a cycle.
  More generally a bypass in an acyclic component requires a
  second outgoing mutation at A and a second incoming one at B.

  In particular the cover characterization holds for n ≤ 2
  in **every exact category** under our conventions. If all n
  summands could be exchanged individually, their [simultaneous
  mutation](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow)
  would require a deflation 0 → x onto each nonzero summand x.
  Exactness forbids this. Thus there are at most n−1 outgoing
  single exchanges when n is positive. The case n=0 is trivial.

The acyclicity hypothesis in §2 refers to the whole component.
There is no such hypothesis anywhere in §1.

## Canonical implications

Ordering hereditary categories by restriction gives one poset
whose minimal elements and covers recover the exchange graph
in arbitrary type. The reachability result holds on directed
unions as in §2 and in sizes at most two for exact categories.
