# The first meeting of the two deletion families in type D

Date: 2026-12-31T17:54:11+09:00
Agent: Codex (constructing agent)
Status: proved/agent, not independently audited or owner-checked

This settles enumeration O2 and the Dynkin tree corank-four problem O1.
Use ordinary Dynkin quivers over any field, with projectives supported
along outgoing paths. Write N for the number of indecomposables, b_r
for the number of image-closed supports of size N−r and P for the
Weyl group length polynomial.

For every orientation of D_n, n≥4, let d count the directed paths
of length n−2 in the quiver. Then

    b_r = [t^r] P(t)²                        (0 ≤ r < n−1),
    b_(n−1) = [t^(n−1)] P(t)² − (n−1)d.                         (1)

Here P is the product of [2i]_t for i=1,...,n−1 and [n]_t, with
[m]_t=1+...+t^(m−1). For E_6,E_7,E_8 one has b_r=[t^r]P² through
r=4. The companion transfer below in Claim 28 gives all coefficients
for arbitrary Dynkin trees, including A.

In particular for D_n

    b_1 = 2n,
    b_2 = binom(2n,2)+2(n−1),
    b_3 = binom(2n,3)+4n(n−1) − (3d if n=4, else 0),
    b_4 = binom(2n+3,4) − 2 binom(2n+1,2) − 1 − (4d if n=5, else 0)
          for n≥5.

For n=4 the fourth coefficient is 249 for the source or sink star
and 210 otherwise, by [the complete GF(2) table](../../../results/enumeration/dynkin_d_li_census_v1.md)
and the field transfer below. Thus the old 604,600,596 in rank five
correspond exactly to zero, one, two directed diameters. In particular
the variation at corank four stops in rank six.

## Where the families meet

Use the [join of missing sets](../../image-closed/notes/2026-07-20-195957-two-sorting-antimatroid-join-and-frontier.md)
(image-closed:55–56). Write Q- and S-feasible for complements of
quotient- and submodule-closed supports. Their size enumerators are both
P by the Dynkin sorting theorem. Image-feasible sets U are the unions
of one of each. The largest possible Q-part D and S-part E in U are
obtained by taking the union on each side.

These inputs hold over every field. Indeed the ordinary Dynkin AR graph
with unit valuations and marked boundaries is independent of the field
(the projective slice and the reflection construction use ordinary
simple reflections). The [factor-ladder theorem](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md),
op-invariance:32, determines both closure operators from this graph,
so the matched finite-field sorting statement suffices throughout.

Every X of a Q-feasible set lies at the end of a directed AR path
in the set starting at a projective. Otherwise the almost split
epimorphism has all its summands retained at the first failure in AR
order. Dually each member of an S-feasible set begins such a path to
an injective. Thus D and E are disjoint unless U contains a directed
projective-to-injective path. When disjoint, they are the unique
decomposition, since any other parts are subsets of them.

Suppose such paths use at least L vertices. At r<L, all pairs of total
size r are disjoint and their unions are uniquely decomposed. At r=L,
pairs of total size L are still disjoint (an intersection would give a
path in fewer vertices). Nonunique or missing decompositions of total
size L can arise only on the vertex set of a shortest path.

For each L-vertex path encountered below, the projection to the
underlying tree is simple. Its vertex set has just consecutive AR
arrows within it. Every prefix is Q-feasible. Indeed in the factor
by the complement of the prefix, the predecessor ladder at any member
runs straight back to the projective with multiplicity one, since no
translate is present to subtract. Thus the member is outside the Fac
of the complement by op-invariance:32, formulas (1)–(2) of its evidence.
Dually every suffix is S-feasible. Only prefixes and suffixes can occur,
by path necessity and minimal length (no internal boundary marks).
There are L+1 disjoint cuts and just one union. Distinct such paths have
distinct vertex sets. Hence each costs exactly L from [t^L] P².

## Deriving the required orbit lengths

We give the missing bound directly. In the usual hereditary AR
coordinates (i,t)=τ^(−t)P_i, let l_i be the number of vertices of
orbit i, starting at t=0. The last vertex is I_{π(i)}. Recall why the
slice rules suffice. The radical of P_i is the sum of P_j for i→j,
and each translation mesh reflects its incoming arrows into outgoing
ones at the translate. Equivalently one can propagate backwards an
arrow Y→X with X nonprojective to τX→Y. If Y is also nonprojective
this gives τY→τX. At a projective target the source is projective.
Thus the arrows over i→j are

    (j,t) → (i,t),       (i,t) → (j,t+1)

where both ends exist. Conversely these arrows propagate from the
projective slice by the same mesh rule. The injective slice has arrows
I_j→I_i over i→j by the socle quotient. Consequently π is a diagram
automorphism (the slice has all n−1 edges).

Give P_i height h_i with h_i=h_j+1 on i→j. Every AR arrow raises
height h_i+2t by one. Hence heights on the connected injective slice
differ from h at the corresponding labels by a constant. Summing and
using Σ l_i=N gives

    l_i = N/n + (h_{π(i)}−h_i)/2.                                (2)

Here we use the basic Dynkin facts that all orbits go from projective to
injective and N counts positive roots. They also follow by sink
reflections, which remove a simple projective, permute the other
positive roots by the simple reflection and preserve the ordinary
valuations. A full admissible sweep realizes τ on the survivors. No
infinite positive orbit is possible since the sum of the powers of
a Coxeter element over a period vanishes (no eigenvalue 1).

For D_n we have N/n=n−1. To determine which π occurs, use the inverse
Coxeter action C on dimension vectors, so C takes a noninjective to
its inverse translate and I_j to −P_j. In fact for Euler matrix
B with B_ij=δ_ij−#(i→j), C=−B^(−T)B, by hereditary AR duality,
and the columns of B^−1 and B^−T are injectives and projectives.
This is a Coxeter element, also seen by updating simple coordinates
in source order, replacing each by the sum of its neighbours minus its
old value. In particular C^l_i applied to P_i gives −P_{π(i)}.

In the usual D_n coordinates the simple reflections are adjacent swaps
and the signed swap of the last two coordinates. Every Coxeter element
has one negative (n−1)-cycle and a negative singleton. For the product
in the listed order this follows by composing the last swap and signed
swap first. All orders are conjugate by commutations and cyclic moves:
they encode orientations of a tree, related by source and sink flips.
For the latter fact induct on deleting a leaf, flipping it when needed
to allow its neighbour's prescribed flip, and adjusting it finally.
Thus for even n, C^(n−1)=−I, forcing l_i≤n−1 for all i by positivity,
and equality by the sum. For odd n, π cannot be the identity as −I is
not an even signed permutation. It swaps the two short fork leaves.
By (2), all l_i=n−1 except when n is odd and the two fork edges are
mixed. Then the source leaf has length n−2 and the sink leaf length n.

## Counting the shortest paths

To end at level n−2 requires at least n−2 arrows. With equality all
steps increase level, so the projection is a directed path in the
original orientation. In the uniform case all such paths lift uniquely
from the projective slice, giving d paths of n−1 vertices.

In the exceptional mixed case the long orbit cannot be reached this
soon. The short orbit ends at level n−3 but is at a source leaf, so
its last step must be flat from the branch. Equality in the same bound
requires n−3 increasing steps ending at the branch, then that flat step.
Since n≥5 the increasing segment has length at least two and must come
from the long arm. This path projects simply and replaces precisely
the directed diameter ending at the sink leaf, if present. The other
directed diameters end on the long arm and lift normally. Thus in all
cases there are exactly d shortest candidates and none shorter.
Taking L=n−1 proves (1).

For E_7,E_8 the diagram is rigid and N/n=9,15 respectively. In E_6
the diameter is four and N/n=6, so (2) gives l_i≥4. Equality requires
height drop four across a diameter, making i a source. The last step
into this orbit is then flat, so even this case needs at least four
arrows. No path with at most four vertices contributes in type E.

## Canonical implications

This supersedes the need for the orbit and coincidence hypotheses in
the [July assembly](2026-07-13-1500-claude-degree-identity-d-series-law.md).
Orbit lengths alone do not exclude a common translate in a three-object
orbit. The relevant test is a path between the two boundaries inside
the omitted support.
