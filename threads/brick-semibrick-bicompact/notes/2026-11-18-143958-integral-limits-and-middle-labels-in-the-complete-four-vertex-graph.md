# Integral limits and middle labels in the complete four-vertex graph

Date: 2026-11-18T14:39:58+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Consider a compatible Dynkin first-layer list in a sign orthant with
semisimple cross radical over an algebraically closed field. Suppose
all integral vectors of the orthant lie in the ordinary two-term fan.
For a complete residual component on four labels there is a unique
total order 1,2,3,4 for which every arrow is increasing. Write V_i
for their multiplicity spaces. A change between labels i,j can affect
only arrow pairs at a common source below both or a common sink above
both. Use the following names for the six matrices:

    E:1→2,   P:1→3,   H:1→4,   G:2→3,   J:2→4,   F:3→4.

**Theorem.** The component has finitely many indecomposable presilting
lifts if changes between labels 2,3 are ineffective, or if one change
between labels 1,2 acts at both 3,4 and one between 3,4 acts at both
1,2. In the latter case unbounded lifts would force the explicit signed
vector g₁+g₂+g₃+g₄ outside the fan. If the original algebra has four
simples, a complete residual component is impossible on a disconnected
first-layer quiver.

## A full row change and a full column change

Form the rectangle with columns 1,2, rows 3,4 and entries P,H,G,J.
An operation between the two column labels that is effective in both
rows combines the two domain spaces into one space with one distinguished
subspace. Rescale individual arrow bases to normalize its action in both
rows. If there is any nonzero row operation, it then has the same
coefficient at both columns: multiplication on the left and on the right
of the residual bimodule commute, and the indicated column operation
identifies the two column lines in each row. Normalize that coefficient
as well. The dual assertion holds when starting with a full row change.
The rectangle is now an unrestricted matrix between two vector spaces
each with a two-step flag, with full parabolic basis changes. E and F
are arbitrary maps between the two graded pieces on their respective
sides. Neither chosen change affects these two maps.

In an open orbit choose E and F both of maximal rank. On each side the
group preserving the map on its graded pieces has a flag with at most
three stripes, just as in the [two-triangle computation](2026-11-18-143629-the-two-triangles-sharing-an-edge-in-a-presilting-lift.md).
Use im E in the target when E is injective, or ker E in the domain
when E is surjective, and the corresponding refinement for F. All
strictly triangular off-diagonal changes are available. The two stripes
measuring rank have identical diagonal bases. The surplus stripe, if
nonzero, has independent bases. These assertions hold for either
direction of the original parabolic. Changing bases independently in
the two refinements gives exactly these allowed changes of the rectangle.

This is a usual bunch of chains in the sense of Bondarenko: one row
chain, one column chain, one tied pair of distinct stripes on each side,
and at most one untied stripe on each side. The string and band theorem
applies to the whole matrix space under this subgroup. See the ordinary
field-valued matrix formulation and classification in [Drozd–Greuel,
Definitions B.1–B.2 and Theorem B.6](https://imath.kiev.ua/~drozd/vb.pdf)
and the ordinary specialization in [Burban–Drozd, version 3](https://arxiv.org/abs/1002.3042v3),
source lines 3406–3429, 3550–3604, 3644–3661, 3755–3818 and 3963–3969.
A string word alternates tie steps and steps across the rectangle.
Every internal occurrence traverses a tied pair; untied stripes occur
only at the two ends. Each traversal gives one unit of multiplicity
on the two tied stripes of that side. Row and column traversals
alternate, so the two rank multiplicities differ by at most one.
All untied multiplicities together are at most two. A band uses
only tied stripes, traverses each side equally often and repeats
the resulting multiplicities by the band rank.

An indecomposable lift must be indecomposable for this smaller problem:
its decompositions reconstruct independent graded spaces and their maps
E,F by matching the two copies of each rank stripe. Thus in every
indecomposable presilting lift the four original multiplicities are
equal up to bounded differences. At unbounded sizes their signed class
approaches the rational direction g₁+g₂+g₃+g₄. It is nonzero by the
common sign orthant and is excluded under integral coverage by the
[presilting neighborhood lemma](2026-11-18-142833-missing-null-root-directions-and-posets-at-branching-vertices.md).
At bounded multiplicities there are only finitely many presilting classes
by uniqueness of the open orbit at each g-vector.

## The two middle labels act by zero

On the triangle 1,2,3 there must be a change between 1,2 at 3,
and on 2,3,4 one between 3,4 at 2. If either acts on the whole
rectangle, so does the other, by the commuting multiplications above.
Otherwise the column operation acts only at 3 and the row operation
only at 2. Indeed maps between two distinct indecomposables of a
Dynkin quiver run in at most one direction, and over an infinite field
two coefficient vectors nonzero at different positions have a
linear combination nonzero at both. On triangles 1,2,4 and 1,3,4
there must then be changes between 2,4 at 1 and between 1,3 at 4.
These four operations can be used independently; each acts at a
single position. A morphism between 1,4 cannot act.

The first two operations either both add G to P,J or both add P,J
to G. Opposite behavior would compose through G in one order and
vanish in the other order on the rectangle. The last two operations
either both add H to E,F or both add E,F to H. A nonzero two-step
product through H in one order would factor through the absent
residual arrow 3→2 in the other order. These observations give
four cases. If H and G both receive additions, only two coordinates
can change off the three-dimensional torus orbit at all ones. This
does not give an open orbit among the six entries.

Suppose H adds to E,F and G receives from P,J. Dualize and reverse
the total order if necessary so the maximal-rank H is injective.
Identify V₁⊆V₄ and put Q=V₄/V₁. E disappears and F reduces to V₃→Q.
The residue of G is a map ker J→V₃/im P. Use maximal ranks for P,J.
If this residue is zero, the remaining edges are V₁→V₃→Q and
J:V₂→V₄. A splitting of V₄ and the available Hom(Q,V₁) changes
turn J into a map from the kernel of its projection to Q into V₁,
and a pendant inclusion into Q. These are the two ends of a Dynkin
path A₅. If the residue is nonzero, J is surjective and P injective.
Use V₂=ker J⊕V₄, V₃=V₁⊕R and V₄=V₁⊕Q. F gives two ordinary maps
V₁→Q and R→Q, and the residue of G gives ker J→R. The underlying
graph is A₄. Independent changes at these four spaces lift to the
chosen splittings, so this smaller group already bounds the types.

If G adds to P,J and H receives from E,F, take the maximal-rank G
injective by the same duality. Now V₂⊂V₃ with quotient Q, J disappears,
P reduces to V₁→Q, and H survives on ker E→V₄/im F. If this last
matrix space is zero, one only has V₁→V₂, V₁→Q and F:V₃→V₄.
The unipotents Hom(Q,V₂) reduce F to the epimorphism from V₂ onto
its image and the map from Q to the quotient of V₄ by that image.
This gives an A₅ path again. In the other case E is surjective and
F injective. Put V₁=ker E⊕V₂ and V₄=V₃⊕R. The remaining maps go
from ker E and V₂ to Q and from ker E to R, again on an A₄ path.

Finally if both H and G add to their two other arrows, their four
parameters are independent. What remains is

    ker H→V₂,    V₃→coker H,    V₁→coker G,    ker G→V₄.

Each of H,G has maximal rank. Write its two spaces as a common rank
space plus a surplus on the larger side. If H,G are injective, the
nonzero maps run from the rank and surplus of G to the surplus of H,
and from the rank of H to the surplus of G. If H is injective and G
surjective they run from the rank of G to the surplus of H and
from the surplus of G to both constituents of V₄. Both graphs are
paths on at most four vertices. The two other cases are their duals.
All normalizations reconstruct the original spaces and preserve direct
sums. This proves finiteness when the middle-label action is zero.

## An isolated first-layer vertex cannot occur at rank four

A four-object compatible list on four labels is a full hereditary
tilting list. It has as many members on each first-layer component as
that component has vertices, by the partial tilting bound on each
component and equality of the totals. Morphisms between distinct
components vanish. If there are three or more components, a triple
from distinct components would have no effective change. For the
partition 2+2 each component is A₂, with at most one off-diagonal
morphism parameter between its two tilting summands. The all-ones
orbit has dimension at most 3+2<6.

For a partition 3+1 use duality to assume the isolated first-layer
vertex z is negative. Its simple S_z has only outgoing residual arrows.
On each of the three triangles containing S_z the two other types
must compare at S_z, since neither has a first-layer morphism to or
from S_z. On their three residual lines the resulting order is total.
A composition through the three types thus acts nontrivially on
a residual line out of S_z. The construction of the residual quotient
shows that the composite is nonzero at some original positive vertex i:
postcomposition on these entries is induced by the vertex maps on
positive spaces. Thus all three A₃ intervals contain i and their two
successive morphisms compose nontrivially there.

These intervals include the sink injective I(i). If i is an endpoint,
there are exactly three intervals containing it, including I(i). If
i is the middle vertex, it is a sink, and the four intervals containing
it are indexed by the subsets of its two source neighbors. A morphism
nonzero at i goes only from a subset into a superset, by the commuting
equations on the incoming arrows. A chain of three distinct subsets
contains the full subset, giving I(i) again.

In fact the residual line from S_z to I(i) is zero. To see this, write
U=(rad B)H+H(rad C) for the radical of the original cross bimodule.
Every entry of H from z is already in U since z has no first-layer
arrows. Hence its product with rad C is zero by the semisimple radical
hypothesis. The entries of U from z to i are consequently spanned
by products of a diagonal radical element with a first-layer arrow
from some p to i. The injective I(i) has only i on the positive side,
and at p it has the dual of the space of those incoming arrows, with
the arrow maps the coordinate evaluations. A radical change on the
negative term from the isolated copy to its p-space therefore supplies
every individual product in that span, using the coordinate of the
chosen arrow. These translations fill the entire possible residual
block to I(i). This contradicts the complete graph. The positive
isolated vertex case is obtained by reversing sides and taking duals.
