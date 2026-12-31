# A lattice over every component of the graph of hereditary subcategories

Date: 2026-12-30T21:10:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Assume C is an idempotent complete extriangulated category of
**finite type**, Hom-finite over a commutative Artinian ring
with bilinear extensions. Use the graph on all basic objects
from the [two approximation tests](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#1-the-arrows-and-the-two-approximation-sequences).
Equivalently each full hereditary subcategory with a structure
inherited from C contributes the arrow from its injectives to
its projectives. Here one allows subfunctors of the extensions
with the given realizations, and takes full additive families
closed under summands. The boundaries determine that subcategory
including its structure. Denote it by H(A,B) for an arrow A → B.
Include A → A as an identity, ignored when discussing sources,
sinks and cycles. Components use undirected connectivity.

**Theorem.** Each component has exactly one of the following forms.

* It is acyclic. Reachability on its vertices is a finite lattice.
  Its covers are exactly the arrows given by one exchange. The
  source and sink are its bottom and top.
* It has a directed cycle. It has neither a source nor a sink.
  It is covered by an infinite, locally finite lattice in which
  the same description of covers holds. This covering is obtained
  just by distinguishing paths modulo the substitutions in §3.

In either case the lattice has two order-preserving maps q and s.
At any lift a of A the upper neighbours in the original graph
lift bijectively to [a,s(a)], the lower ones to [q(a),a]. More
precisely, for lifts a,b,

    q(b) ≤ a   ⇔   b ≤ s(a),
    a → b      ⇔   a ≤ b ≤ s(a)   ⇔   q(b) ≤ a ≤ b.

Thus one arrow includes every comparison in its interval.
That interval is the lattice of rigid families of full size in
H(A,B). The distance from a to b ≥ a by directed arrows is the
least j with b ≤ sʲ(a). All arrows factor into single exchanges.
The lattice is canonical up to a unique isomorphism over the
graph once a lift of one vertex is prescribed.

A component of the first kind can still lack both closed vertices.
Section 6 gives a criterion for this and an effective test from
one vertex. The proof of the lattice theorem uses no closed
vertex of C and no classification of the components giving the
matching. In particular it applies to the two-vertex example
[without either closure](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#3-three-small-examples-over-any-field).

## 2. The lattice at one vertex

Recall the [boundary theorem and its proof](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#2-one-family-and-one-direction).
For any A let H⁺(A) consist of objects z with a conflation

    z → a₀ → a₁,           a₀,a₁ in A,

whose first map is a left A-approximation. Retain the extensions
annihilated by pushing to A. This is hereditary with injectives A.
It has enough projectives by finite type. Indeed starting at a
nonprojective indecomposable, take a nonsplit deflation onto it,
repeat for the nonprojective summands and compose. The entries on
the remaining nonprojectives eventually vanish by nilpotence of
the radical. Cancel the zero components. Dually there are enough
injectives in any such finite subcategory. In a hereditary category
with enough of both, injectives and projectives have the same
number of types by [Schanuel's argument](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md#the-two-bases).

Write sA for the projectives of H⁺(A), so H⁺(A) = H(A,sA).
Dually H⁻(B) = H(qB,B). These definitions of s and q are made
on **all** vertices. At a vertex satisfying H⁺(A) = Sub A they
agree with the earlier approximation operations. The boundary
theorem identifies all outgoing neighbours of A with the rigid
families of size n = |A| in H⁺(A), and dually all incoming ones
at B with the full-size rigid families in H⁻(B). Rigid means
vanishing of the retained extensions within the family.

Here are the local order and the reason it is a lattice. In a
finite hereditary H with injectives I and projectives P, order
the rigid families of size n = |I| by

    X ≤ Y    ⇔    E(Y,X) = 0,

where E denotes the extensions of H. Put D_X = {z | E(z,X)=0}.
By the boundary theorem applied **in H**, H(X,P) has precisely
these objects and the restricted structure, since H⁻(P) = H.
In particular D_X = Sub_H X. For the latter equality use its
enough injectives X in one direction, and heredity in the other.
Thus X ≤ Y is equivalent to D_Y ⊆ D_X, and X is recovered as
the injectives in D_X.

The D_X are exactly the full summand-closed additive subcategories
of H containing P and closed under extensions and inflation
sources in H. For the converse, such a subcategory has the
inherited structure and has enough projectives exactly P.
Indeed a projective deflation in H has its first term in the
subcategory by closure. Its resolutions have length at most
one, so it is hereditary and has enough injectives by finiteness.
Calling them X, we have |X| = n and the subcategory is
H(X,P) by uniqueness. Intersections now give joins and finiteness
gives meets. The bottom is I and the top is P.

There is a useful consistency property. In this lattice, if
X ≤ Y, there is an arrow X → Y and the interval [X,Y] is the
full-size rigid lattice of H(X,Y), with precisely the same order.
Indeed inside H(X,P) the family Y is rigid of full size and
hence an outgoing neighbour of X. Its category H(X,Y) consists
of z in D_X with E(Y,z)=0 by the first-row description of the
boundary theorem. Its extensions are the restrictions, since
the structure on H(X,P) already has X injective. This proves
the assertion about the interval. All these substructures are
also structures in C, hence unique there for their boundaries.

Write O(A) for the local lattice of outgoing neighbours, J(B)
for that of incoming neighbours, both ordered in the direction
of the arrows. For each arrow A → B we have therefore proved

    [A,B] in O(A)  =  [A,B] in J(B)  =  rigid lattice of H(A,B).

Write L(A,B) for this common ordered interval. Every subinterval
with ends X,Y is L(X,Y). In particular for B in O(A), the part
of O(A) above B is the interval [B,sA] in O(B). The dual holds
for J. When there are cycles, two vertices in O(A) may be joined
by additional arrows in C. Only the specified local order is used
in these interval identifications.

A nonidentity L(A,B) has two elements precisely when A → B
exchanges one summand. Indeed every member must contain the
projective-injectives A ∩ B by the rigid bound. If only one
summand is free, every member other than A would exchange that
same summand of A, with unique result B by the
[mutation rule](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands).
Conversely if more than one changes, apply the
[existence of a single exchange](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#4-detecting-a-missing-subobject-by-exchanging-one-summand)
inside H(A,B) at its injectives. It gives a strict intermediate
member because the projectives differ by more than one type.
This also shows every arrow can be subdivided into single
exchanges, by taking a maximal chain of its finite interval.

## 3. Comparing paths by joins

Form a category of directed paths. Write products in **travel
order**. Identify the identity arrows with empty paths and allow
the reversible substitution

    (A → B → D)  ↔  (A → D)         if B belongs to L(A,D).        (1)

In particular a cycle passing through the same vertices as a
local interval does not by itself give a relation. A path with
a nonidentity arrow cannot become an empty path.

We prove cancellation on both sides and existence of least
common right multiples. Here are details so that the passage
from the local lattices to a global one requires no assumptions
about a presentation by paths.

Given two arrows with common source A, complete a square by
taking the join W in O(A).

    A ───→ Z
    │      │
    ↓      ↓
    Y ───→ W,                  W = Y ∨ Z.

Its two boundary paths agree by (1). Given paths P and Q
with common source, place P down the left of a rectangle
and Q across its top. Fill the grid with these squares, using
identities when needed. Denote the bottom path by P\Q.
The right edge is Q\P. Thus

    P (P\Q)  =  Q (Q\P).                                         (2)

**The outputs are well defined on path classes.** First take
one arrow A → Y down the left. Subdivide the arrow A → Z
on top through V in L(A,Z). The new first join is Y ∨ V.
The second join is computed at V between Y ∨ V and Z.
Both lie in the interval [V,sA] common to O(A) and O(V).
Hence the second join is exactly Y ∨ Z. The new bottom path
subdivides the old one by (1), and the outgoing vertical arrow
is unchanged. This works inside any row of squares and hence
propagates through all rows. Transposing the grid verifies the
same assertion for a subdivision on the left. Identities insert
identity rows or columns. This proves the assertion.

Sliding P against itself gives identity arrows on both outputs,
as one sees successively on the diagonal. Consequently

    P\(P R) = R.

This proves left cancellation. Apply the same proof in the
opposite graph, using the reversed orders of the J(B), to get
right cancellation. Moreover (2) is a least common extension.
If P R = Q S, then R = P\(Q S) starts with P\Q by construction,
as required.

Fix A. Order all path classes starting there by the prefix
relation, allowing a prefix after substitutions. This is a
partial order by cancellation and the observation after (1).
Equation (2) gives its joins. Every principal lower set is
finite. Indeed if P R = W and W has a representative with m
arrows, use the opposite grid to remove the suffix R from that
representative. The remaining P has a representative with at
most m arrows. There are only finitely many such words. Since
there is a bottom, the join of all common lower bounds gives
each meet. We have constructed a locally finite lattice.

The order on the one-arrow paths, including the identity, is
exactly O(A), by the one-square join formula. They form a
lower set by the preceding bound with m = 1. The filter above
any path ending at B is the path lattice starting at B, by
left cancellation. Thus covers everywhere in this lattice are
exactly the extensions by single exchanges.

## 4. Making room for paths in both directions

To retain all incoming arrows as well, choose a vertex A₀ and
successively take A₋₁ = qA₀, A₋₂ = qA₋₁ and so on. Embed the
path lattice at each vertex into the next by prepending the
arrow from its predecessor. Each image is a principal filter,
so this preserves meets and joins. Take the increasing union
with these identifications, calling it L. Every interval is
already an interval at a finite stage. Thus L is again a locally
finite lattice. Projection π to the last vertex is well defined.

In L draw an arrow for extension by a one-arrow path. For a
given starting lift there is exactly one lift of each outgoing
arrow, since the one-arrow paths have precisely the order O(A)
and all the embeddings are filters. Distinct vertices in O(A)
are distinguished by their endpoints.

Here is the incoming assertion. Suppose P from A to B represents
a lift of B and e is an arrow C → B. Use the opposite grid on
e and P. It gives an arrow D → A such that (D → A) P ends,
up to (1), in e. Since D lies in J(A), the arrow qA → A
factors through D by (1). Thus after one embedding we can
remove e from the right. Right cancellation gives uniqueness.
In particular every vertex of the component occurs and the
lifted graph is connected. Two successive steps through a local
interval lift to the same result as the direct step.

The principal filter at any a over A is the path lattice at A.
The dual statement holds for principal ideals. Indeed paths ending
at a lift uniquely backwards. Two such paths with the same
starting lift agree as path classes by taking a common stage
and cancelling a common prefix. Every element below a occurs
this way. Thus the outgoing and incoming sets including the
vertex itself are precisely the intervals [a,s(a)] and [q(a),a]
promised in §1.

This also proves the assertion of canonicity. With any choice
of a lift of A₀ in a second such lattice, lift the chosen sequence
of predecessors backwards. Map each stage of L to the principal
filter of the corresponding predecessor by lifting paths.
These filter isomorphisms agree on overlaps. Their union is
injective and closed under all lifted outgoing and incoming
arrows, so surjective by connectivity. Its inverse preserves
order since order is generated by the arrows. Uniqueness follows
by unique lifting in the two directions. In particular any two
lifts of the same vertex differ by a unique order automorphism
preserving the projection and the arrows.

## 5. Order, cycles and distances

If a → b then b → s(a) by the interval rule. Hence
s(a) ≤ s(b), and s is order-preserving since the arrows generate
the order. Dually q is order-preserving. The inequalities

    q(s(a)) ≤ a,                 b ≤ s(q(b))

give the adjunction. Along a path of j steps from a to b one
has b ≤ sʲ(a). Conversely if a ≤ b ≤ sʲ(a) and j > 0, set
c = a ∨ q(b). Then a ≤ c ≤ sʲ⁻¹(a) by adjunction and c → b.
Induction proves the distance formula.

A sink in the original graph gives a maximal element upstairs,
hence a greatest element by existence of joins. It has only one
lift. Every automorphism over the graph preserving arrows fixes
that lift, hence is the identity. By §4 there is just one lift
of **every** vertex. The projection therefore identifies the
component with the graph on the finite lattice L. The same proof
works with a source. Conversely a finite acyclic component has
a sink and a source. A directed cycle with a nonidentity step
lifts on repetition to an infinite increasing chain. This proves
the dichotomy in §1.

The argument also proves a directed path statement downstairs.
In an acyclic component **all paths with the same endpoints
agree under (1)**, since the principal filter at any lift is
the path lattice. In a cyclic component a path class is determined
by its endpoint upstairs once its starting lift is fixed. For
a single directed cycle of omissions the lattice is the integer
chain, with translation by the period identifying the lifts.

## 6. Reading the two closures

Write Q A and Sub A for all deflation targets from A and inflation
sources into A, respectively. In the module case these are the
quotients and submodules of arbitrary finite sums.

A Q-closed vertex T is a source, since any A → T forces A ⊆ Q T
and the sizes coincide. A Sub-closed vertex U is dually a sink.
By the [path to the opposite closed family](2026-12-30-163936-reaching-the-other-end-by-making-injectives-projective.md)
and its dual, the presence of either implies the presence of both
in finite type. Indeed all hulls here have enough of both
boundaries by finite type. Thus either there are both, necessarily
the unique source and sink, or there is neither.

Here are three equivalent tests that the component of A contains
**neither**.

1. Repeatedly take **any** outgoing single exchange. One can
   continue indefinitely, or one stops at a family that misses
   an inflation source. Every choice gives the same verdict.
2. For n = |A|, sⁿA misses an inflation source.
3. Dually, qⁿA misses a deflation target.

In the first test use §5 and the factorization into exchanges.
For the second, the forward implication is immediate. Conversely
in a component containing both closed vertices, the approximation
condition H⁺(X) = Sub X holds at every vertex by
[transport from a closed end](2026-12-30-171229-intersect-the-object-ideals-in-a-component.md#5-a-short-proof-that-the-approximation-test-propagates).
Here the projectives of H⁺(X) give exactly the earlier s operation,
since their lifting property is tested on injective copresentations.
The [bound on iterations](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#1-finding-the-two-ends-from-anywhere)
gives sⁿA = U. The third test follows by taking opposites.
The bound n in these tests does not assert stabilization within
n steps in a component without closed vertices.

For a finite acyclic component with source T and sink U the
obstruction can be stated as a single approximation condition
on T. At that vertex H⁻(T) = T by the absence of incoming
exchanges. Hence T is Q-closed precisely if every deflation
from T which is a right T-approximation has first term in T.
Dually one can test U. Testing just the degrees in the graph
cannot decide this. For example the two-vertex component with
neither closure in §1 has the same directed graph as the one
from {1,12} to {2,12} on 1 → 2, which has both closures.

## Canonical implications

All finite-type components admit a lattice of lifts, unique with
a base lift specified. The acyclic ones are themselves lattices
under reachability, with covers detected by a single sequence.
The cyclic ones admit neither sources nor sinks. This separates
the issue of order from the issue of the two ambient closures.
