# A recursive atom ordering for wide subcategories and sincere semibricks

Date: 2026-12-22T12:39:37+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

## Theorem

For any finite-dimensional E-finite algebra over any field and
any positive integer m, take the wide subcategories whose
simple objects have ordinary composition length at most m.
The resulting finite lattice, ordered by inclusion, is
**CL-shellable**. In particular this applies to the entire
lattice of wide subcategories of any brick-finite algebra.

More generally use the finite list D and lattice ℒ_D of
[the local theorem](2026-12-22-123830-finite-lattices-of-wide-subcategories-under-a-section-bound.md). For W⊊V in ℒ_D let

    d = r(V)−r(W),
    b_D(W,V) = #{ T : S_W⊆T⊆D∩V, T a semibrick sincere in V }.

Here S_W is the simple list of W, r(W)=|S_W| and sincerity
requires every V-simple to occur in the members of T. Then
the order complex of (W,V) is homotopy equivalent to a wedge
of b_D(W,V) spheres of dimension d−2, and

    μ(W,V) = (−1)^d b_D(W,V).

For d=1 use the empty complex as a single sphere of dimension
−1. At d=2 the assertion means b_D(W,V)+1 points. In fact an
explicit chain labeling puts the descending maximal chains in
bijection with the indicated T.

For context, [Barnard–Hanson, Theorem A and lines 1039–1046](https://arxiv.org/abs/2209.11734v1)
give an EL-labeling for representation-directed algebras, and
[Hanson, Section on shellability, lines 1863–1869](https://arxiv.org/abs/2303.11517v2)
discusses the type A shard case and the question about the
labeling by brick τ-exceptional sequences. The labeling here
uses a root chain. It leaves that specific EL-labeling
question open. We use Björner and Wachs's recursive atom
orderings, as recalled by
[Hersh–Stadnyk, lines 1223–1245](https://arxiv.org/abs/2212.03949v2).
We include the chain and shelling arguments.

## Ordering the covers

Fix an order of D by increasing ordinary length with ties
chosen arbitrarily. We only need every proper brick section
to come earlier. In any rooted interval with current bottom
W and top V, order the atoms by the two lists of the
[local theorem](2026-12-22-123830-finite-lattices-of-wide-subcategories-under-a-section-bound.md#covers), in this order.

1. **Refine.** These are the vertices of the polytope for
   ℱ(W,V), the wides in which W is sincere. Order by a
   generic linear height from lowest to highest. When there
   are none, skip this step.
2. **Adjoin.** These are W+B=Filt(S_W∪{B}) for all B in
   D∩V Hom-orthogonal to S_W. Use the order of B.

After refining to a vertex A, use its vertex figure as the
next refinement polytope. It works because ℱ(A,V) is the
upper interval at A of ℱ(W,V). Choose the next height with
the edges to lower vertices first, then those to higher ones.
Indeed use a small section near A, restrict the original
height, then perturb slightly for distinctness. The case of
a single vertex has no further refinements. After adjoining
a brick, use any realization and any generic height for
the next refinement polytope. These choices are made for
each root chain. In particular the ordering after refining
is allowed to depend on the path taken.

We verify both recursive atom conditions. At a chosen atom
A, call a cover Z of A old if it lies above some earlier
atom of [W,V]. We need that all old covers come first at A,
and that whenever Y≥A lies above an earlier atom there is
an old cover of A below Y.

**Refinement A.** The earlier atoms are refinements. If
Z is old, R_Z(W) contains A and another atom, hence equals
Z by the cover property. Thus old covers correspond exactly
to edges at A leading to a lower vertex. They come first.
For the second condition take the face corresponding to
R_Y(W). It contains A and a lower vertex, hence contains
an edge at A to a lower vertex. This uses the elementary
fact that the edge directions at a vertex generate the
tangent cone of a polytope, also in any face.

**Adjunction A=W+B.** Every refinement Z of A is old.
Indeed if W is not Serre in Z then R_Z(W)>W and Z is above
a refinement of W. If W is Serre there, Z has simple list
S_W∪{C,E}. The two extra simples must both occur in B by
sincerity of A in Z. Thus they are proper sections of B,
and W+C is earlier.

A cover Z=A+C by adjunction is old exactly when C comes
before B. The sufficiency is immediate. For necessity W
is Serre in Z, so an earlier atom below Z is W+E for some
E preceding B. This E must use C in Z since otherwise it
belongs to A, impossible for distinct atoms. Hence C is
equal to E or precedes it.

This proves the initial segment condition. Finally suppose
Y≥A lies above an earlier atom. If A is not Serre in Y,
there is a refinement cover of A below Y. Otherwise W too
is Serre in Y and the earlier atom is W+E. Some Y-simple
C outside S_W∪{B} occurs in E since E∉A. Again C precedes
B. The old cover A+C is below Y, as required.

## The labeling and its descending chains

Choose distinct increasing rational labels on the outgoing
edges in their specified order, for each rooted occurrence
of a bottom. After a step with label λ, put labels less than
λ on the old covers and greater than λ on the others. This
is possible by the first condition. The labels define a
CL-labeling, meaning there is a unique rising saturated chain
in every rooted subinterval and it is lexicographically
first. Indeed greedily take the first atom under the desired
endpoint at each stage. This gives rises. Conversely at any
step skipping such an atom, the second condition makes an
old cover available at the next step. The unique rising tail,
by induction on the remaining distance, must start with an
old cover, creating a descent.

On a descending maximal chain, once a refinement occurs,
every remaining step is a refinement, by the description of
old covers. The initial block of adjunctions adds pairwise
orthogonal bricks in **decreasing** order, all orthogonal
to S_W. Let T be the resulting simple list, allowing the
initial block to be empty. The rest of the chain lies in
ℱ(Filt T,V), so T is sincere in V.

Conversely take such a T, adjoin the additional bricks in
decreasing order and finish by refinements. The transition
from adjunction to refinement always descends, and there
is exactly one descending refinement flag to V. Indeed in
a face lattice ordered as above the descending flag must
start at the highest vertex. Induct on the polytope dimension.
In the vertex figure the tail starts at its highest vertex.
The first comparison is descending exactly if that edge
leads to a lower vertex, hence by the ordering exactly if
**every** edge at the initial vertex leads down. This
characterizes the maximum. For a single vertex the flag is
unique, and when already at V the tail is empty. This proves
the bijection. There is always at least one T, by adding
the V-simple types absent from the support of W.

## Topology

Order maximal chains lexicographically by the labels and
omit the two endpoints in the simplices. At each facet
the intersection with earlier facets is precisely the union
of the codimension-one faces obtained by deleting a descent
position. Indeed each such two-step segment can be replaced
by the earlier rising segment. Conversely compare with any
earlier chain from the first divergence until the first
reunion. The later segment cannot be rising in that rooted
interval. Some descent therefore occurs at a position outside
the common face. This proves the shelling assertion.

After the initial simplex a nonempty proper selection of
boundary facets gives an elementary collapsible attachment,
since a simplex retracts onto that union by elementary
collapses. A full boundary attachment contributes a sphere
in top dimension. Inductively the preceding space is a
wedge of spheres of that dimension, so the attaching map
is null for positive dimension, with the graph case using
connectedness. In dimension zero a new point contributes
one zero-sphere. The full boundary attachments are exactly
the descending chains. Reduced Euler characteristic gives
the Möbius formula, also directly by the alternating sum
over chains. This proves the theorem.

## Without a length bound

For E-finite A every open interval of the full wide poset has
the same wedge description, counting **all** the indicated
semibricks. Indeed take all sufficiently large length bounds
containing the endpoint lists. The dimensions are fixed and
every finite subcomplex is contained at some stage. The
inclusions induce injections on top homology because there
are no chains in the next dimension. For d≥3 the union is
(d−3)-connected, by cellular approximation on finite
subcomplexes, and its top reduced integral homology is free
as a subgroup of the chains. Its rank is the supremum of
the finite ranks, with a countably infinite value allowed.
For d=3 use a spanning tree. In higher dimensions choose
sphere representatives of a basis by Hurewicz and apply
the homology Whitehead theorem for simply connected CW
complexes. The cases d=1,2 follow directly. In particular
the homotopy assertion uses no finiteness conjecture.
