# The homotopy class of a match

Date: 2026-12-16T18:46:05+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A path that is zero

The two matched omissions in the [boundary bijection](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md)
have more in common than their colours. **There is a canonical
homotopy class of forward walks from one to the other.** It can be
evaluated on any local system and it determines the matching on any
cover. Taking its length gives the displacement in the
[integer lift](2026-12-16-104941-what-the-reflections-remember-about-restriction.md). No positivity hypothesis on a real
evaluation of the mesh is needed here.

Here is a reason not to try to read this class off ordinary Hom.
Take the two pairs a → b and b → c, with paths

    a → x → b → z → c
        x → u → z.

These are all the ordinary arrows. The two mesh relations kill
a → x → b and b → z → c separately. All vertex weights one
satisfy the [strict inequalities](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md), so these are
realizable AR data.

Omit just a on the Q side. This is allowed since a is projective.
The hull is full because the injectives c,x,z,u are included.
Remove them. What remains is a → b as an empty pair. Again the
hull is full. Removing b leaves a alone, matched to itself at
that step. Returning up the recursion matches a first to b and
then to c. Its walk is the **first** path of length four. Its
composite is zero. The **only** nonzero path from a to c modulo
the mesh relations goes by u. The lengths agree, but the two
classes are different, since eliminating the two pair arrows
using their defining relations below just leaves the free walk
groupoid of the ordinary graph. For instance changing sheet
only on x → u gives a double cover distinguishing the two
paths. The matching stays on the original sheet.

## 2. The groupoid

Use the idea of [Bongartz and Gabriel, *Covering spaces in
representation-theory*](https://doi.org/10.1007/BF01396624),
Invent. Math. 65 (1982), 331–378, §§1.1–1.3
(text, lines 165–335).
For translation quivers without loops or multiple arrows this is
their fundamental groupoid, including their extra arrows of degree
two. Here we specify the conventions also for valued data, loops and
multiple arrows. For the general covering context see also the
[earlier literature record](../../op-invariance/notes/2026-07-25-101450-covering-literature-pin.md)
of Claude. The [earlier local sorting argument](../../op-invariance/notes/2026-07-25-182310-full-cover-local-sorting-and-faithful-one-wall-theorem.md#2-full-cover-local-sorting)
of Codex uses full covers in the locally representation-directed case.

Take finite valued mesh data as in
[the numerical realization theorem](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md#1-which-numerical-inputs-come-from-finite-categories),
without its strict conditions. Normally use one arrow of normalized
weight b for each nonzero space of irreducibles. One can also split
an arrow into several arrows whose weights add up to b, each with
integral valuations. In that case specify the bijections identifying
the outgoing arrows at a with the incoming ones at σa, with the same
weights. Here σ is inverse translation. Coverings will respect this
choice. There is no basis to choose for the usual unsplit version.

Form the groupoid Π on the given vertices by taking ordinary arrows e
and one extra arrow

    r_a : a → σa

per pair, even for an empty mesh. Invert all arrows and impose only

    e e^∨ = r_a      for e : a → x,  e^∨ : x → σa.                    (1)

Products of walks are in traversal order. Give ordinary arrows
degree one, extra arrows degree two, and inverses negative degree.
More generally any positive degrees respecting (1) define a length
function. In particular the positive classes, those represented
by forward walks, have no nonidentity elements of degree zero.
There are only finitely many in each degree.

A covering consists of a nonempty set of sheets at each vertex and
bijective transport along each generator respecting (1), equivalently
a functor Π → sets and bijections. Indeed one lifts each ordinary
arrow and pair by that bijection. The two slots in a lifted mesh
agree exactly by (1). Conversely unique lifting in both directions
and compatibility with the meshes give these bijections. For the
universal cover take all walks modulo (1) starting at a fixed base
vertex in each component and transport by concatenation. The
integer cover transports by addition of length.

## 3. The statement before specializing length

Use formal real linear combinations of positive classes with
coefficients finite in each degree. Matrix entries run from row
to column, and multiplication concatenates. The involution * on
finite sums reverses walks by inversion. It interchanges endpoints.
Put

    K = 1 − Σ_e b_e e + Σ_a r_a,

placing each term at its endpoints. Then

    K_{x,σa} = K_{a,x}^* r_a,                                       (2)
    K_{σa,σx} = r_a⁻¹ K_{a,x} r_x

where applicable. Thus entries in the second formula are positive
classes with signs on their coefficients, although the displayed
expression uses inverses. All elimination below takes place in
these fixed spaces of walks in Π, even after passing to a smaller
mesh. Sending g to t^{length(g)} recovers the usual graded matrix.

**Theorem.** Take any step of the boundary recursion. For a common
hull B with complement D use the same formulas as for ordinary series,

    G = K_DD⁻¹,   L = −K_BD G,   R = −G K_DB,
    C = K_BB − K_BD G K_DB.

Then G,L,R are nonnegative **at each class**. The matrix C satisfies
the same rule (2) with a new partial translation. Each new pair has
one positive class of coefficient one at its endpoints, followed
by no other term in that row or column in any positive grading.
All its middle terms are strictly intermediate. Its class r′ is the
one used in (2) for C. The weights on each remaining negative term
have integral valuations. The other operation in the recursion,
principal restriction, keeps exactly the data with surviving
endpoints.

In particular the entire recursion can be run without choosing a
length function beyond its use to ensure local finiteness. Every
positive grading has the same hulls, bijection and matched classes.
For every cover the choices and matches lift on full inverse images.
For a finite cover this is the actual bijection applied upstairs.
On the universal cover there is a reflection product identity for
every finite order-convex set. Details are given in §§5–6.

The statement allows infinitely many terms after restriction. Only
entries between unmatched rows and unmatched columns can have this
property. When treating a new mesh as input, combine identical
classes, regard distinct negative classes as separate arrows with
the indicated endpoints and use (2) for their rotation. In
particular the original groupoid need not be the fundamental
groupoid of the new mesh.

## 4. Why there is no hidden cancellation

First fix the ordinary length. At a common hull the length images
of G,L,R are nonnegative. This alone does not formally give
nonnegativity before specialization. We prove it.

Suppose first the multiplicities are integral. Use mesh tensors
pairing the indicated arrows. The ordinary paths, the relations
and the dg mesh differential are homogeneous in Π by (1) or (2).
Use a finite height interval of D-vertices. Its triangular inverse
takes values from the length coefficients of G. The same is true
with a B-vertex added just at the start, using L, or just at the
end, using R. The extra vertex can be the only vertex at its
endpoint height. Thus the whole inverse in each of these cases is
nonnegative.

By [the triangular dg calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#2-when-the-inverse-is-nonnegative),
there is no negative cohomology, and the inverse is the matrix of
dimensions of the ordinary path category. This holds on each class
separately. Indeed Euler characteristic on a class counts paths
with a minus for every extra arrow, the dg generator of degree −1.
It is exactly the coefficient at that class in the corresponding
inverse by the geometric series expansion. The vanishing for
the whole finite complex implies vanishing on each direct summand.
This proves nonnegativity term by term.

For valuations use the [cyclic copies](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md#6-valuations),
with each copied arrow given the same class. The ordinary
nonnegativity used in the previous paragraph holds **before**
compression, by the tagged ladder for the original boundary
test on these copies. Empty marks with unequal sizes are in B
at both ends, so play no part here. Compression to normalized
sums commutes with the three formulas coefficient by coefficient.

It remains to prove the pair rule on C. Fix a positive coefficient
of positive degree in C_{a,y}, at a class g. In the universal
cover take A over a, Y = A g over y. Order the cover by forward
reachability using all nonidentity terms of the current matrix.
This is a partial order by length. A nonzero coefficient in a
product always comes from such a walk. Take the finite set

    A,     D-occurrences strictly between A and Y,      Y.

It is finite since all intermediate walks have bounded length
relative to A. A row and its paired column agree literally on the
cover by (2). This rule is inherited on the finite set when both
endpoints are retained. Use the matrix of the lifted coefficients
in any compatible linear order. The interior inverse entries,
the inverse entries out of A into the interior and those from
the interior to Y are the entries of G,L,R at the corresponding
classes. Indeed all contributing walks lift uniquely and stay
between the endpoints of their entry. The remaining corner is
minus the chosen coefficient of C.

Apply the [two-endpoint lemma](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
That coefficient is one. The lemma supplies a combination of
matched rows starting with A, and the same combination of their
paired columns ending with Y. They agree on the **whole** lifted
mesh, and vanish off the interval because each contributing
pair has both endpoints inside it. They vanish on all
D-occurrences by the finite inverse equations. They are thus
exactly the full row and column elimination, by solving in
increasing length from A and decreasing length from Y.

Consequently, for every X over x the lifted entry C_{X,Y}
equals C_{A,X}. In walk notation this says

    C_{x,y} = C_{a,x}^* g.

All terms are confined to the interval. A second positive
nonidentity term out of A would also have to be its unique
last term by length and the identity coefficient at its other
endpoint. Thus there is just one, and dually for Y. This proves
the pair rule and uniqueness at the level of classes. Every term
strictly inside the interval has a positive path from A and a
positive path to Y. It stays strictly intermediate for every
positive grading. Both integral scalings by the vertex sizes
persist under products and sums as in the scalar proof. A
non-original positive term has both reciprocal scalings integral,
hence its endpoints have equal sizes. An original empty pair
is unchanged.

This proves the theorem at a single elimination. It proves a
little more about the new pair g. Every term in the eliminating
row out of a has a unique complementary class into y, with
translation at the cut, as given by (4) of the two-endpoint lemma.
The positive row and column combination, including its internal
paths, is already defined over Π.

## 5. Matching, local systems and covers

For a mesh labelled in Π, the ordinary path test for Q,S forgets
length. One can use the same perfect tensors on the same arrows
in all gradings, also after taking cyclic copies. Thus the hull
choices are independent of grading. The conclusion of §4 at
one step is again a mesh labelled in Π, with positive classes
for every generator. All nonzero terms expand in original
positive walks. Local finiteness in every positive grading follows
from the finiteness of the original graph. The principal step
uses the second identity of (2) to identify the two sides. On
sheets the change of coordinates is transport by r_a at a.
This gives the induction in §3.

Start with the Q omissions. Common omissions outside the chosen
hull are matched to themselves with the identity class. Inside,
if x goes recursively to z by class h, assign it the end σ_B z
and the class

    h r′_z.

These are the promised forward classes. They are natural under
isomorphisms of the specified data. Reversal undoes the matching,
reading each walk backwards in the opposite quiver. Indeed the
recursive walk h transported to the other principal matrix is
(r′_x)⁻¹ h r′_z by (2), which respects all elimination formulas
by diagonal conjugation. Reversing it and then taking the reversed
pair at x gives exactly the reverse of h r′_z. Length gives
the integer displacement in the reflection proof.

Let a local system be any functor on Π. We get a specified
isomorphism between its fibres at each pair of matched omissions
by evaluating this class. In particular, for modules, direct
sums over the two sets of omissions are naturally isomorphic as
functors of the local system. There is no need for abelian
monodromy. For sets the same statement matches the sheets.
Indeed the class can be recovered from these natural maps by
evaluating on walks out of x and the identity walk.

To verify compatibility with the actual closure tests in a
cover, lift the paths and mesh tensors uniquely from a specified
initial sheet, or dually from a terminal sheet. The space of
paths to a fixed terminal sheet from all lifts of a given source
is isomorphic, by forgetting sheets, to the space below. This
remains true after killing all lifts of a set of vertices,
since each inserted mesh lifts with fixed endpoints by (1).
The same proof on cyclic copies handles valuations. Thus both
closures of an inverse image are the inverse images of the
closures. Alternation gives the same for hulls. The matrices
lift by replacing each class with transport on sheets, an
operation preserving products and geometric series. The unique
last terms in §4 ensure that a lifted pair remains a pair even
if different classes have the same action on sheets. It follows
that the entire recursion lifts. For infinite covers this
statement concerns only the lifted finite sequence of choices
on inverse images.

In particular taking a finite cover and retaining only unions of
fibres commutes with the finite bijection, with precisely the
walk classes giving the permutation within the fibres. This
also holds for nonnormal covers.

## 6. Reflection products on the universal cover

Use the order by reachability of §4 on the original universal
cover. Give one letter to each translation chain. A pair joins
successive members of such a chain. The letters have the usual
unit simple roots, with inner products −b/2 for incident chains
and zero otherwise. Here b is the total weight connecting two
successive occurrences on these chains. To check consistency
order by the integer lengths of the walks from the chosen
base, breaking ties arbitrarily. A lifted edge e starting at
a with successor σa has

    a < end(e) < σa,

and there is the analogous constraint backwards. Rotating in
both directions gives the alternating order of the two chains
where they meet and the same total weight on each edge, as in
[the local reflection rule](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#2-local-data-for-reflections).
In particular an edge cannot be internal to a chain. The rule
only uses this two-chain order, with no finiteness assumption
on the entire height layer.

Take any finite order-convex subset J. Retain the lifted matches
of §5 with both endpoints in J. Then

    product of the reflections at their starts in start order
      = product of the reflections at their ends in end order.

Indeed [reflection transport](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#3-transport-through-the-eliminated-vertices)
uses precisely the combinations in §4 for pairs inside J.
Convexity contains their supports. The
[matching induction](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#5-a-matching-with-a-product-identity-on-every-interval)
applies because the successor identifies the two lifted principal
matrices, and every step of a lifted trajectory is comparable
in the original order by §4. This proves the identity, including
when the group of deck transformations is noncommutative and
no finite window can contain a full height layer.

## Canonical implications

The integer degree is an evaluation of a walk class. At the
level of that class we have the same elimination, a matching
on every covering and a product identity on the universal
cover. These statements concern the AR data. The example of
§1 cautions against interpreting the matching itself as a
nonvanishing assertion in a path category.
