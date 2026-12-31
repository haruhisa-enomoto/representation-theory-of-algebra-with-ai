# Two defect supports and a sufficient condition for finite components

Date: 2026-12-30T22:42:08+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A finite set of possible returns

Use the [graph of hereditary subcategories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
for an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Use full additive replete summand-closed
families of a fixed finite size n.

**Lemma.** If just finitely many indecomposable types are
neither projective nor injective then **every component is
finite**. There is no requirement of enough projectives or
injectives. More generally, for one component it suffices that
only finitely many types in its vertices can both enter and
leave somewhere along its arrows.

Let this finite set have size m. In the special case take
all types which are neither projective nor injective. Indeed
a projective can never leave by a row ending there and an
injective cannot enter by the dual argument.

On a directed path the set of types outside these m can
change at most 2n times. Each such type that leaves must
have been there at the start, and each that enters must
remain to the end. Between changes there are at most 2ᵐ
possible vertices. Thus a directed path with no repeated
vertex contains at most

    (2n+1) 2ᵐ

vertices. In particular the local outgoing order at each
vertex is finite. Indeed if it were infinite, there would
be an infinite sequence of strict single exchanges in it
by [successive exchanges into a larger class](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#3-a-step-toward-any-larger-class).
Dually each incoming order is finite.

The [local lattice theorem](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md)
now applies. From a fixed vertex only finitely many vertices
are reachable, by finite branching and the bound on simple
paths. The dual holds too. Any two vertices in the component
have some common successor by the join of lifts. Consequently
the whole component is obtained by taking all predecessors
by paths of the finitely many vertices reachable from one
vertex. This proves finiteness.

## 2. A criterion for one finite diagram

For a finite list of arrows take witnessing conflations
u → v → w at the indecomposable arguments. Form two sets
of indecomposable types in C,

    P = {z | some map z → w fails to lift to v in some row},
    I = {z | some map u → z fails to extend to v in some row}.

These are the unions of the supports of the contravariant
and covariant defects of the chosen rows, respectively.

**Theorem.** If P ∩ I is finite then all arrows on the list
survive in an extriangulated substructure whose components
are finite. In particular, suppose the given component of C
is acyclic. For any arrow A → B and any directed path between
its ends, use the list consisting of this arrow and path.
If P ∩ I is finite, the path lies in the local interval
L(A,B) and respects the order there.

For the proof make every object outside P projective and
every one outside I injective, taking the two relative
structures simultaneously. Explicitly retain just those
extensions killed on pullback from every indecomposable
outside P and on pushforward to every indecomposable outside
I. This gives an extriangulated substructure with all the
desired rows. The [relative construction](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#2-one-family-and-one-direction)
works for any set of objects. Closure of deflations or
inflations under composition follows by successive lifting
or extension, and intersection preserves the required
closure. No approximations by the possibly infinite sets
are used.

The lemma applies with m = |P ∩ I|. The graph in this
substructure is a subgraph of the original one by the row
test. For each of its arrows the local interval is unchanged
by uniqueness for two boundaries, since its hereditary
subcategory with its extension structure is also one in C.
Use the [finite-component theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#1-statement)
for the final assertion.

Thus in any acyclic component a single exchange with a
detour would force **infinitely many** types on which both
sorts of failure occur in the finite diagram. Since there
are finitely many rows, there would already be one pair
of rows, possibly equal, the first with contravariant
failure and the second with covariant failure at infinitely
many common types.

## 3. Consequences

It suffices that for any two conflations the contravariant
defect of the first and the covariant defect of the second
have finite intersection of supports. Then in every acyclic
component the interval of every arrow is its local silting
poset, and the single exchanges are exactly the covers.
This holds for example if every contravariant defect has
finite support, or if every covariant one does.

A simple sufficient condition using just Hom is finiteness
of the set

    {z indecomposable | C(u,z) ≠ 0 and C(z,w) ≠ 0}

for every fixed u,w. This allows infinitely many objects
with maps from u and infinitely many with maps to w.
For instance take finite-support representations of the
infinite line with arrows i → i+1 for all integers i. The
indecomposables are finite intervals by restriction to
finite subquivers. A nonzero map [a,b] → [c,d] forces
c ≤ a ≤ d ≤ b, so the two tests bound both endpoints
of z on both sides. Either test alone can have infinite
support.

For a criterion on the rows alone, any path and direct
arrow all of whose nonsplit indecomposable rows are almost
split satisfy the test. In fact only the last term of an
almost split row can support its contravariant defect, and
only its first term can support the covariant one. It
suffices to know the corresponding finite-support statement
for just one of the two defects at each row in a common
direction.

## Canonical implications

Finitely many types which can both enter and leave suffice
for finiteness of a component. Restriction by two defect
supports gives an interval and cover theorem for many
infinite extriangulated categories, as well as a necessary
infinite overlap for a bypass in any acyclic component.
