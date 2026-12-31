# The graph of hereditary subcategories

## What is settled?

Throughout, the ambient category is essentially small,
idempotent complete, extriangulated and Hom-finite over a
commutative Artinian ring, with bilinear extensions. Exact
categories are included. The vertex size n is finite. The
ambient category, a component and the set of neighbours of
one vertex can all be infinite. The results below are
`proved/agent` unless marked open. The proofs have not been
independently audited or checked by the owner.

## Does the directed graph already give the matching?

In finite type [yes, with the endpoint test](notes/2026-12-31-103017-which-sources-survive-the-approximation-test.md).
Keep the components containing a q-fixed or s-fixed family. These
are the same components, and each contains one of each. In the
full graph one can equivalently test the approximation condition
at sources or sinks. Deleting all vertices failing that condition
before looking for sources and sinks can create extra ones.

## Why does a missing end force infinitely many choices?

Assume enough projectives and injectives. If a component has
a deflation-closed T and no inflation-closed end, the hull of T
lacks enough projectives. That hull already contains arbitrarily
many inflation-closed families at every finite size above the
minimum. Over an algebraically closed field the
[categorical proof](notes/2026-12-31-121313-how-one-simple-object-supplies-the-closed-families-in-a-one-sided-hull.md)
explains the parameter by the endomorphism ring of a simple
object in a quotient of a tilted heart. The two-arrow example
gives the field k(t). Deduction from the arrows of the graph alone
remains open.

For a hereditary algebra of T/[Q(0)] or a quotient as in
[§6 of the perpendicular argument](notes/2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md#6-hereditary-quotients-and-the-counting-application),
there is a proof using neither generic matrices nor stability
theory. It retains numerical inequalities on submodules.
The hypothesis concerns the finite family inside the ambient
category, which may have infinite type.

For general algebras [two scalar parameters](notes/2026-12-31-174917-two-scalar-parameters-suffice-to-make-all-powers-split.md)
replace the matrix of independent indeterminates. The
[simultaneous inversion criterion](notes/2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md)
produces the initial tests using modules and maps between
projectives. The proof still uses the numerical inequalities
on submodules, the HRS tilt and specialization over k(s,t).
For splitting it now suffices to [move all the blocks together](notes/2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md).
This only requires one tensor functor detecting isomorphisms.
The determinant along the pencil distinguishes the resulting
modules.

The [proof by traces of cokernels](notes/2026-12-31-182128-finding-the-missing-end-by-evaluating-maps-between-projectives.md)
also replaces testing inequalities on all submodules. It constructs
the same torsion pairs from [optimal ranks](notes/2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md) and uses
the convexity of the possible multiplicities of projectives.
It applies to arbitrary finite algebras with relations over an
algebraically closed field.

For the semibrick S selected there one can [recognize the two
ends on a single category of maps](notes/2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md).
Its objects are two-term projective complexes inverted by S.
It has enough projectives exactly when Filt Sub S is functorially
finite, and enough injectives exactly when Filt Fac S is.
This part needs no numerical argument.

A [direct completion](notes/2026-12-31-185635-the-two-closures-of-a-category-defined-by-inverting-maps.md)
now gives both closures of that category in the ambient two-term
category. Every map evaluating injectively on S is a deflation
target, and dually for surjectivity and inflation sources. In
particular all of the left perpendicular to S is obtained by
taking quotients of cokernels, even in the case of a missing end.

For a [category of maps whose indices span a line](notes/2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md),
rigidity is equivalent to simultaneous inversion by every
module that inverts some nonzero object. If no nonzero map is
rigid, the blocks can be distinguished by minimizing the space
of chain maps between two of them. This step and the tensor
functor no longer require the pencil.

The [poset of categories defined by two inversion tests](notes/2026-12-31-191903-finitely-many-categories-of-inverted-maps-or-a-descending-chain.md)
has a dichotomy. For sincere S, add a second module whose
composition vector is that of a sum of copies of S. Either the
resulting categories are precisely a finite list from filtrations
of S, or they contain a strictly descending chain. A missing end
forces the second case. This gives the rank one obstruction
without passing pencils between different categories.

The step of transporting a perpendicular out of the smaller
category in this proof now has a [direct construction by
pushout](notes/2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md) followed by dividing out a trace.

[One cyclic shift](notes/2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md)
now suffices for simultaneous splitting. The ground-field proof
of the rank step in §5 uses the coefficient of degree one in a
linear system.

## A self-dual poset in finite type

The [definition and proof](notes/2026-12-31-002858-a-self-dual-poset-of-families-in-finite-type.md)
use only families in C. A presentation for A ≤ B is a
conflation b → v → w where b generates B, v,w belong to A,
every endomorphism of b extends to v, and v → w is rigid.
For each such presentation and every inflation x → bᵐ
which is a left add b-approximation, require that the cone
of the composite x → bᵐ → vᵐ lie in A. Keep A if it
passes for all these presentations. The opposite test gives
the same families. There is also a finite test using only
successive approximations into A and lifting through
their deflations.

On these families, existence of a presentation gives the
order. Its Hasse components are finite lattices, with exactly
the two desired closed ends. All families closed on either
side occur, so pairing the ends gives the bijection.

Alternatively form the [factorization order on pairs of ideals
for every input](notes/2026-12-31-004024-detecting-the-vertices-by-two-numerical-inequalities.md).
At size n either of two inequalities becomes an equality exactly
on the components above. The tests use self-extensions, tensor
products, traces and evaluation at the projectives and injectives
of C. The first equality in each sequence gives the corresponding
distance in full arrows. Away from these components distinct
families may define the same pair.

## The poset for components containing a deflation-closed vertex in arbitrary type

There is [one partial order on the original families](notes/2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md).
To test A ≼ B take the basic generator a of A and ask for a
conflation X ─g→ Y ─p→ a with X and Y in B such that

* every endomorphism of a lifts to an endomorphism of Y along p,
* every map X → Y is a sum u g + g v with u and v endomorphisms
  of Y and X respectively.

Take all B for which T ≼ B for some deflation-closed T of the
same size. This defines both the set and its order before drawing
any arrows. The families above T form its entire component.
The Hasse arrows are precisely the single exchanges. To recover
the full arrows strengthen the first condition to lifting every
map from B to a through p. This also works with only one closed end.

## Results by hypothesis

**For any arrow between distinct families, exchanging one
indecomposable is equivalent to having exactly one distinct
nonsplit minimal approximation row.** This answers the counting
question in every size and every representation type. A separate
question is whether a longer directed path can bypass this
exchange. That question concerns the whole component.

| Setting | What the graph tells us |
| --- | --- |
| Any arrow A → B | The single exchanges are exactly the covers in the order **inside the hereditary category of that arrow**. |
| Finite acyclic component | Reachability is a lattice. Keeping exactly the single exchanges gives its Hasse diagram. |
| Any component with at least one closed end | It is acyclic and its reachability covers are exactly the single exchanges. A join can fail to exist. |
| Any acyclic component with a presilting family | The same cover statement holds. |
| Arbitrary acyclic component | Every cover is a single exchange. **Open** whether every single exchange is a cover. A counterexample would require infinite paths in both directions. |
| Component containing a directed cycle | Reachability fails antisymmetry. Even after identifying mutually reachable vertices, an exchange can become a strict non-cover. |

The open case concerns the original vertices. There is a
[uniform poset of hereditary subcategories](#two-posets-that-work-with-infinite-neighbourhoods)
that recovers every single exchange regardless of cycles.
In an infinite poset, finite paths of covers need not recover
every comparison.

## How to read the graph

A vertex is the additive closure of n indecomposable types,
including direct summands. Write A → B when there is a full
hereditary subcategory with injectives A and projectives B.
It uses a subfunctor of the ambient extensions with the same
realizations. There is [exactly one such category H(A,B)](notes/2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
for each arrow. Components ignore direction. We omit identity
arrows when speaking of cycles, sources and sinks.

The rows displayed for A → B are the conflations

    y → a₀ → a₁      for y in B,       a₀,a₁ in A,
    b₁ → b₀ → x      for x in A,       b₁,b₀ in B.

Use indecomposable y and x. In each row every map from the
first term to A must extend and every map from B to the last
term must lift. Minimize the left A-approximation in the first
list and the right B-approximation in the second. Omit split
rows and count isomorphic rows once. In an exact category the
rows are short exact sequences with the outer zeros omitted.

For example, for right modules on 1 → 2 → 3 let ij be the
interval supported on i through j and i the simple at i. The
two vertices in this entire component have one row between them.

    {1,13}  →  {23,13},            0 → 23 → 13 → 1 → 0.

The source omits the quotient 12 of 13. The sink omits the
submodule 3 of 13. Thus even the smallest nontrivial chain
can have neither closed end.

The **local order** of A → B is the order on the size-n rigid
families in H(A,B). Here rigidity means vanishing of extensions
between their members in H(A,B), and X ≤ Y means E(Y,X)=0
in that category. Equivalently X belongs to the local interval
if A → X → B and all maps from B to A factor through X.
In contrast the **reachability order** in an acyclic component
allows arbitrary directed paths. A cover has no intermediate
vertex in that order.

## Answers

### 1. Counting sequences and recognizing a single exchange

If m indecomposable types change, there are between m and
2m distinct nonsplit minimal rows. There is exactly one iff
m=1, equivalently iff the local interval has two members.
Two arbitrary vertices sharing n−1 types need not have an
arrow, even if comparable. See the [four equivalent tests](notes/2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md)
and the [linear A₃ example with two changes and three rows](notes/2026-12-30-210808-one-exchange-as-a-relative-syzygy.md).

Counting **all** nonsplit indecomposable sequences in H(A,B)
gives a different test. Uniqueness then also requires a
[division ring condition](notes/2026-12-30-213511-one-minimal-row-versus-one-nonsplit-indecomposable-sequence.md).
A third number is the shortest path length by single exchanges.
It equals m exactly when the bipartite graph joining the old
and new types by nonzero extensions in H(A,B) has a
[unique perfect matching](notes/2026-12-30-213346-a-perfect-matching-detects-when-temporary-summands-are-needed.md).
Linear A₄ already gives 3 changed types, a shortest path of
4 single exchanges and 5 displayed rows.

### 2. Which poset gives the diagram?

In a finite acyclic component delete the arrows changing
several summands to obtain the Hasse diagram. This works
even in infinite representation type. If there are cycles,
one can distinguish paths modulo subdivisions in local
intervals and obtain a [lattice of lifts](notes/2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md)
for every finite component. At a chosen lift, every incoming
and outgoing arrow has exactly one lift there.
The [examples in A₄ and on a five-cycle](notes/2026-12-30-211940-two-limits-on-the-order-in-components-without-closed-vertices.md)
show that an acyclic component need not be semidistributive
and that collapsing mutually reachable vertices can lose joins.

### 3. How does mutation work?

To replace x while keeping R, take a minimal right
R-approximation r → x. Require it to be a deflation and
complete it to y → r → x. The first term must be indecomposable
outside R, the first map a left R-approximation and all maps
y → x must factor through R. These are necessary and sufficient.
The operation is a [relative syzygy](notes/2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands),
unique in either direction when it exists.

Choose several individually possible outgoing mutations.
Their join in the outgoing order uses minimal right approximations
by the remaining family. [Simultaneous mutations](notes/2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md)
are exactly the arrows with m rows. Two choices give a polygon
in a finite component, using the lattice of lifts if needed.
These polygons generate the relations between paths of single
exchanges with the same lifted ends.

The [local orders are silting orders](notes/2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md).
Simultaneous arrows have precisely the 0-Auslander categories.
For one exchange compare y with the AR translate of x **in
H(A,B)**. Over End(x) modulo factorizations through R, they
correspond to the regular module and the corresponding injective
module. [They agree exactly when this algebra is self-injective](notes/2026-12-30-214657-the-exchange-partner-and-the-auslander-reiten-translate.md).

### 4. When are both closed vertices absent?

In a finite component follow any outgoing single exchanges.
A repeat certifies that both are absent. Otherwise stop at the
sink and test closure under inflation sources. In any Artin
module category the [finite test from a single family](notes/2026-12-30-212846-recognizing-a-component-with-closed-ends-without-enumerating-it.md)
works even with an infinite component.

There is also a [symmetric criterion for a finite component](notes/2026-12-30-215158-the-two-closures-in-components-without-closed-vertices.md).
Intersect the quotient closures of the vertices, and separately
their subobject closures. Each intersection has at least n types.
Either has exactly n iff the component has both closed ends.
After identifying mutually reachable vertices there is always
a least and a greatest class in a finite component.

### 5. What are the sources and sinks?

A deflation-closed vertex, if present, is the unique source and
reaches every vertex. An inflation-closed vertex is dually the
unique sink. Each of those paths can be chosen to use at most
n arrows. In a finite component, or in an Artin module category,
both closed ends occur or neither occurs. The order restricted
to the closed vertices is a two-element chain or a singleton
when nonempty. A direct arrow between the ends need not exist.
In general exact categories one end alone can occur.

The [precise finiteness hypotheses](notes/2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md) concern
components and neighbourhoods. With both closed ends the
[intrinsic order](notes/2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md)
still has the single exchanges as covers. In the [Kronecker
component](notes/2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md#3-a-component-where-the-cover-graph-is-disconnected)
the graph consisting of the covers is disconnected.

## When the component itself is infinite

The [one-sided test](notes/2026-12-30-212846-recognizing-a-component-with-closed-ends-without-enumerating-it.md) detects each closed
end separately. For the inflation-closed end start at X.
Form H⁺(X) from rows z → x₀ → x₁ with x₀,x₁ in X and the
first map a left X-approximation. Keep the extensions killed
by pushing to X. Replace X by the projectives of H⁺(X),
requiring enough of them and exactly n types at each step.
After n steps test inflation closure. Failure at any step
means no such end occurs. Reverse the construction for the
deflation-closed end. These are mathematical criteria.
The general extriangulated case need not supply a finite
algorithm for each step.

The [triangle and its one-point extension](notes/2026-12-30-220422-two-vertices-without-a-join-and-two-without-any-common-upper-bound.md)
show that the reachability poset may have no join for a pair
even with both closed ends, and that an acyclic component with
a source can have two vertices without a common upper bound.

In any acyclic component a cover must be a single exchange.
The converse holds with a closed end, and also [if some vertex
is presilting](notes/2026-12-30-220246-the-order-in-a-presilting-component-without-any-finiteness-of-neighbourhoods.md). Here presilting means that all positive extensions between
members of the vertex vanish. What remains to decide
is whether a single exchange in an arbitrary acyclic component
can have a longer directed path between its ends via vertices
outside its local interval.

In all sizes such a detour [forces two infinite paths of
single exchanges](notes/2026-12-30-233150-a-detour-forces-infinite-paths-in-both-directions.md), one forward from
the target and one backward from the source of the arrow.
They stay inside the extension and summand closure of the
finite diagram. The forward path preserves the closure under
extensions and cones, and the backward one preserves the
closure under extensions and cocones. In particular an arrow
entering a sink or leaving a source has precisely its local
interval for reachability in an acyclic component.

The main argument takes the given path and places the direct
arrow under its first vertex. Complete squares successively
using any common upper bound in each outgoing order. If there
is no upper bound, one can already continue indefinitely by
single exchanges. If all the squares exist, the bottom path
must again go outside the interval of the last vertical arrow.
Otherwise reading the squares backwards puts the original
path in its local interval. Repeat and take opposites.

## Infinite intervals and the lattice of lifts

The [lattice of lifts](notes/2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md) still exists
when the local outgoing orders have binary joins and the
incoming ones binary meets. These conditions always hold
for families of size two, or after fixing all but two places.
A source or a sink then suffices for the component itself to
be a lattice. To [test the local joins and meets](notes/2026-12-30-231833-completing-the-outgoing-orders-and-passing-across-an-arrow.md)
use all extension- and deflation-closed subcategories in H⁺(A)
containing A. Their complete lattice computes every existing
join and meet of outgoing choices. Dually for incoming ones.

If two places are free and the component is acyclic,
[nonuniqueness of lifts forces a triangulated subcategory](notes/2026-12-30-232315-two-free-summands-and-the-triangulated-part-of-the-category.md)
after making the fixed family F projective-injective and
factoring it out. For exact categories the component itself
is a lattice if the endomorphism algebra of F has only finitely
many rigid indecomposable Gorenstein-projective modules.
In particular such an F cannot be the common part kept along
a detour that loses just one shared summand. Even in the
triangulated case, [eventual vanishing of positive self-extensions](notes/2026-12-30-232706-a-shift-bound-detects-the-order-when-two-summands-vary.md)
of one pair suffices for the lattice theorem.

## Two posets that work with infinite neighbourhoods

* [Order hereditary subcategories by restriction](notes/2026-12-30-221326-recovering-the-exchanges-from-a-poset-of-hereditary-subcategories.md).
  Its minimal elements are the original vertices. An element
  covering one of these covers exactly two, the two ends of a
  single exchange. This works in arbitrary extriangulated categories.
* [Lift the component to silting subcategories over one vertex](notes/2026-12-30-221531-lifting-the-entire-component-to-silting-subcategories-over-one-vertex.md).
  This works for every exact category here and more generally
  for extriangulated categories with a dg realization. Every
  incoming or outgoing arrow lifts uniquely once a lift of
  that endpoint is fixed. Reachability upstairs is a poset,
  with exactly the single exchanges as covers. The whole silting
  interval of an arrow projects isomorphically onto its local order.

The [return test](notes/2026-12-30-222201-how-a-summand-can-disappear-and-return-and-a-correction-to-the-degree-bound.md)
gives an additional obstruction on the original graph. A
detour across a single exchange has to lose a shared summand
and recover it. Each such summand forces positive extensions
at both ends, up to the number of arrows of the detour inclusive.
This upper bound is sharp.

## Moving several mutations across one exchange

The [join with the least completion of a rigid family](notes/2026-12-30-223204-carrying-a-rigid-family-along-a-path-and-two-obstructions-to-a-detour.md)
allows one to carry a given summand along a path, subject to
a factorization test. In an acyclic component the cover criterion
in particular holds when the entering object is projective or the
leaving one injective.

There is even an [isomorphism between two induced subgraphs](notes/2026-12-30-223419-isomorphic-subgraphs-on-the-two-sides-of-a-relative-syzygy.md).
For an exchange y → f → x keep f fixed. In the relative
structure making f projective-injective, take families V
containing f,x with E′(x,V)=0 and families U containing f,y
with E′(U,y)=0. One obtains U from V as the least outgoing
neighbour containing y. The inverse uses the greatest incoming
neighbour containing x. This carries all arrows in both directions.
The two neighbourhoods partition into disjoint intervals.

## How much acyclicity and how much finiteness?

A [single exchange for the preprojective algebra of type A₃](notes/2026-12-30-224102-a-single-exchange-with-an-acyclic-interval-and-a-six-step-detour.md)
admits a path of six exchanges with the same endpoints, even
though the whole eight-vertex interval is acyclic. The component
has cycles elsewhere. If neither endpoint lies on a cycle, every
such detour by single exchanges [requires at least five
steps](notes/2026-12-30-230654-how-short-can-a-detour-across-a-single-exchange-be.md). Whether five suffice is open. A detour by two arbitrary
arrows forces the class of the removed type to lie in the
rational span of the unchanged types in the Grothendieck group.

For an acyclic **component** a detour requires an
[infinite intersection of two defect supports](notes/2026-12-30-224208-two-defect-supports-and-a-sufficient-condition-for-finite-components.md).
Take the rows of the exchange and of the proposed detour.
Infinitely many indecomposables must have some map to the last
term of a row failing to lift and some map from the first term
of a possibly different row failing to extend. If that intersection
is finite, restriction gives a finite component and rules out
the detour.

## Two more cases with a complete order description

If at every vertex any maps between two individually removable
types factor through the remaining types, the choices commute.
Then each acyclic component of single exchanges is a [locally
finite distributive lattice](notes/2026-12-30-224901-when-pairs-of-mutations-commute-acyclicity-gives-a-distributive-lattice.md). If all
middle terms of exchanges are permanently fixed, this works
on the full component and every arrow interval is Boolean.

If E(x,y)≠0 gives at most one partner in each direction on
indecomposables, one can [draw every component in every size](notes/2026-12-30-225037-placing-marks-on-the-chains-and-cycles-of-the-extension-relation.md)
by marking sites on paths and cycles. Exchange means moving
one mark to the immediately following site when it is empty.
The diagram also gives the two closure tests, both extremum
tests and the order after identifying mutually reachable vertices.
For example Dᵇ(k) gives increasing tuples on an infinite line.

## Original questions and scope

Owner direction, 2026-12-30, after exploring AR Atlas

> Good. And obviously it is interesting. so I have some questions. Record them and pursue them!
> - Obviously the graph looks like: adjacent relation (one arrow) corresponds to one short exact seq, while non-Hasse arrow corresponds to two ore more. is it true?
> - In the first place is this graph a kind of hasse diagram of some poset of subcategories? I can see no poset structure but obviously it is a kind of familiar mutation, extending AR translation
> - Are there any "mutation" like result?
> - When a connected component contains none of quot or sub-closed? When restricted to them, do they form some nice poset etc?
> - Is it alwasy the case that in graph (quiver) of subcat quot-closed is unique source and sub-closed is unique sink?

Interpretation (agent) — use the [hereditary arrows](notes/2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
at fixed size, as in the app. Suppress loops and take connected components
after forgetting direction. Count distinct nonsplit minimal approximation
sequences at indecomposable arguments. Direct sums could package several
sequences as one. Distinguish an arrow, a cover in the reachability order
when it exists, and the replacement of one indecomposable summand.

Owner direction, 2026-12-30, follow-up on recognizing adjacency

> Also one more (maybe already settled): it seems that adacent arrow literally corresponds to exchange one indecomposable modules, so it should be one of characterization of adjacent arrow. continue

Interpretation (agent) — characterize the adjacent arrows among
the arrows of the graph and distinguish this from testing two
arbitrary vertices for adjacency.

Owner direction, 2026-12-30, clarification after the finite-component results

> I mean scope includes (possibly infinite) extri / exact cat.

Interpretation (agent) — keep finite vertex size n as in the
equidistribution question. Allow the ambient extriangulated or exact
category, the component and the neighbourhoods all to be infinite.
Keep the Hom-finite idempotent-complete conventions of the thread.

Owner direction, 2026-12-30, on the Hasse quiver question

> Actually I am not interested in components not containing quot-closed. So you may consider question variant which exclude it, and so pursue it.

Interpretation (agent) — answer the restricted question on all
families of the specified size in components with a deflation-closed
vertex. Distinguish the single exchanges from the complete arrow set.

Owner direction, 2026-12-31, on defining a poset before either end

> Actually it is I think not still satisfactory: the poset is not symmetric: it begins and defined using defl-closed. Ideally, a kind of the following is what I want:
> - From extri cat C, we can naturally consider some poset P (ideally not using any defl-closed or infl-closed)
> - Then consider it's Hasse quiver. Then connected component.
> - Every connected component has a unique source, which is defl-closed, and a unique sink, which is infl-closed
> - And this pairing gives bijection between defl-closed and infl-closed!
> so pursue this direction. You actually may include previous component without defl-closed or infl-closed vertex if it makes construction more natural, but in that case also then I want a kind of characterization of what element of this poset belongs to connected component of defl-closed or infl-closed.

> first it is enough to consider finite case

Interpretation (agent) — prioritize ambient finite type, including
extriangulated categories. Seek an intrinsic vertex condition and
an order reversed on passage to the opposite category.

Owner direction, 2026-12-31, on the missing end in infinite type

> Good, so just pursue "conceptually simpler proof" for this still difficult ingredient.

Interpretation (agent) — seek a conceptual proof that one
deflation-closed input whose hull lacks enough projectives forces
infinitely many inflation-closed families. Categorical arguments
are welcome even when they use tilted hearts.

Owner direction, 2026-12-31, on the same proof

> Actually I deally want to avoid generic matrix or stability materials. so simplify further

Interpretation (agent) — seek an argument avoiding both generic
matrices and stability theory, and distinguish remaining numerical
conditions from their categorical consequences.

Owner direction, 2026-12-31, on the scope of the simplification

> Of course we don't want to assume any hereditary assumption

Interpretation (agent) — retain arbitrary finite algebras on
the given family, including those with relations.
