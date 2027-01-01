# Prescribing every summand in an Auslander generator over a special biserial algebra

Date: 2027-01-01T10:21:08+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

**Theorem.** Let A be a finite-dimensional special
biserial algebra over an algebraically closed field k.
Every finite list of right A-modules is contained in add G
for some generator-cogenerator G with

    gl.dim End_A(G) ≤ 3.                                          (1)

Consequently every endomorphism algebra over A has
finite little finitistic dimension on both sides by the
Igusa–Todorov corner theorem, as in the
[Euclidean completion note](2027-01-01-091558-prescribing-summands-of-auslander-generators-in-finite-and-euclidean-type.md).
We also get

    rep.dim A⊗ₖ k[x]/(x³) ≤ 4

by the [cubic-variable theorem](../../corner-global-dimension/notes/2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md).

The prescribed summands may include arbitrary bands, with
arbitrary sizes of Jordan blocks. Even one such summand
can have maps into arbitrarily long periodic intervals
of strings. Cover a target by the largest intervals of
the selected periodic forms, supplemented by short
intervals. Intersections of successive members of the
cover are short. On each long interval make the
approximation over an acyclic quiver of Euclidean type.

## Conventions and input

First work with a string algebra A=kQ/I in the monomial
presentation. A string is represented by a finite path
of positions, including a single position, with arrows
oriented in either direction and labeled by arrows of Q.
A band uses a primitive cycle of positions. The maps of
these quivers to Q are windings. This means in particular
that at each position distinct incoming arrows have
distinct labels, and likewise for outgoing arrows. No
directed path in a winding has label in I. A primitive
cycle has no nonidentity label-preserving automorphism.
Count a path by its number of positions. Cycles are
taken up to isomorphism over Q, allowing either way of
reading the cycle.

Strings carry one-dimensional spaces and identity edge
maps. Bands carry a fixed space kʳ with identity maps
except for one invertible Jordan block. Push-down along
a winding sums the position spaces and maps over each
fiber. This is exact and gives modules over A by the
directed path condition. We use the classification into
strings and bands, with the passage to special biserial
algebras at the end. For the inputs see H. Krause,
[*Maps between tree and band modules*](https://doi.org/10.1016/0021-8693(91)90088-P),
pp. 187–189, and the source checks in
[the cyclic winding note](../../ringel-combinatorial-survey/notes/2026-11-06-143921-problem-12-band-control.md)
and [the special biserial reduction](../../ringel-combinatorial-survey/notes/2026-11-06-145452-problem-12-special-biserial.md).
We recall the needed block calculation below since both
projections of an overlap can wind around cycles.

For a primitive cycle w, write S_w for the oriented cycle
of its positions before labeling. This is an acyclic
quiver of Euclidean type, allowing the two-arrow
Kronecker case. Indeed I kills all sufficiently long
paths, so the arrows cannot form a directed cycle.
Write w_* for push-down from representations of S_w.
Intervals of the infinite periodic line above S_w
give representations of S_w by push-down, even for
intervals much longer than a period. Their images under
w_* are the corresponding strings. Every indecomposable
of S_w is either such an interval or an invertible band
on that cycle. This follows from the same classification
for its path algebra since a walk without backtracking
in S_w follows the circle and the only primitive cycle
goes around it once.

We use [the Euclidean completion](2027-01-01-091558-prescribing-summands-of-auslander-generators-in-finite-and-euclidean-type.md),
proved/agent, in the following form. Given any finite
list over S_w we can choose a finite module H_w containing
the list in its additive closure such that every Z has
a right add H_w approximation

    0 → H₁ → H₀ → Z → 0,            H₀,H₁∈add H_w.               (2)

In particular this is an ordinary epimorphism and every
map to Z from add H_w lifts.

## The prescribed finite category

Enlarge the list to include the regular module and its
vector-space dual on the appropriate sides. Take all
indecomposable summands. Let 𝒲 be the finite set of
primitive cycle types of the required bands, with all
parameters and sizes on one cycle grouped together.

Choose an integer L large enough to meet three conditions.

1. Every prescribed string has at most L positions.
2. For any string or periodic line of a band, every
   position lies in an interval of at most L positions
   closed under outgoing arrows of that line. Indeed
   the positions reachable by directed paths form such
   an interval, of bounded size by nilpotence of the
   arrow ideal of A.
3. Any interval of more than L positions admitting an
   alignment with the periodic line of some w∈𝒲 has
   just one such alignment, up to period translation.
   Here an alignment is a consecutive matching of the
   labeled oriented walk in either order. Take one
   doubly infinite sequence of signed arrow labels for
   each choice of w, initial position on S_w and reading
   direction. Distinct choices give distinct sequences
   by primitivity and our identification of cycles.
   They are periodic, so agreement on a full common
   period forces equality. There are finitely many
   choices. This proves that such an L exists.

For each w∈𝒲 take H_w in (2) including the given band
labels lifted to S_w. Also include there all intervals
with at most L positions in the line above S_w. This
is a finite extra list up to translation. Now use

    G = (sum of all strings with ≤L positions) ⊕ ⨁_{w∈𝒲} w_* H_w.

This is finite, contains the given list in add G and
is a generator-cogenerator. All its longer strings
come with a lift to some S_w, as do all its bands.
We will use this lift on long overlaps, without needing
any bound on lengths of the strings subsequently added
by (2).

## Map components

For a map between two string or band modules write its
blocks at pairs (i,j) of positions over the same vertex,
source first. As in §§3–4 of the
[cyclic winding argument](../../ringel-combinatorial-survey/notes/2026-11-06-143921-problem-12-band-control.md),
the equations for commuting with the arrows separate
over components of the graph on these pairs, with edges
the matching pairs of arrows. Indeed every equation has
at most one term on each side by local injectivity.
It either equates blocks after invertible edge
transports, or imposes a zero boundary condition, or
is void. Thus a map is a sum over components, and on
a nonzero component every block is nonzero.

The graph has degree at most two. At a pair, each
incident edge at either position can be matched to
at most one edge at the other. Thus a walk without
backtracking projects without backtracking on each
side. A cycle component forces two bands on the same
primitive cycle, with all positions aligned. Indeed
the two periodic signed sequences agree throughout,
so have equal minimal period, with the whole matching
determined up to period translation. The map on this
component comes from a map over the cycle quiver.

A path component, including an isolated pair, gives a
finite interval U in the target, using the periodic
line above it when it is a band. Fix one lift of the
initial position and follow the projected walk. The
interval is closed under outgoing arrows of the target
line. Otherwise an unmatched outgoing target arrow
would force the block there to vanish. Any incoming
arrow of a source position on the component must
likewise be matched. This also applies at both ends.

Put on U the full target spaces with their invertible
edge maps. Write X_U for their push-down to Q and
X for the target. The component map factors through

    X_U → X.                                                      (3)

The arrow in (3) inserts each space at the indicated
target position and sums if a position occurs several
times. This is a module map by the closure condition.
To obtain the map into X_U use exactly the component
blocks, indexed now by occurrences in U. At an internal
edge the commutation equation is the original one and
at an end the matching of all incoming source arrows
is the needed boundary condition. In particular this
construction still works when a source position has
several occurrences too. Each target occurrence in U
uses just one matched source occurrence. Distinct pairs
of the original component are not repeated.

A further observation is important. Suppose the source
is a label of G, U has more than L positions, and U
lies in a larger interval J already aligned with a
selected w, possibly J=U. Then the map to X_U followed
by X_U→X_J comes from a map over S_w out of the chosen
source lift. In fact the source is a band or a long
string coming from some H_v. The matching with the
source gives one alignment of U with v. By condition
3 it agrees with the restriction of the alignment
of J, so v=w and all matched pairs project to the
same positions on S_w. The very same block equations
therefore define a morphism over S_w. More explicitly
the blocks lie over equal vertices there, and every
matched edge lies over the same arrow. Unmatched
incoming source or outgoing target edges at a nonzero
block were already ruled out. The inclusion of U in J
is a module map since U is closed under outgoing arrows.
This reasoning also works if the target itself is a band
on w and J is replaced by the whole target, using its
cycle coordinates.

## Targets of a selected cycle type

For a band X on w∈𝒲 apply (2) to its representation of
S_w and push down. This gives an epimorphism with source
and kernel in add G. Every map to X from a label of G
lifts. A cycle component lifts by its description above.
A path component with a long target interval lifts by
the last observation. For an interval of at most L
positions the map (3) itself comes from S_w and X_U
there belongs to add H_w. Indeed the edge transports
on an interval can be trivialized, giving copies of the
interval representation. Thus (3) lifts, which suffices
for the original component map.

## Cover of the other targets

Take a string X or a band X of primitive type outside
𝒲. Use the path of positions of the string or the
infinite periodic line of the band. On the latter use
the periodic copies of the actual spaces and edge
matrices, including the Jordan block. Consider all
finite intervals closed under outgoing arrows which
either have at most L positions or align with some
w∈𝒲. They cover the line by condition 2.

There is a finite upper bound on the lengths of these
intervals for this X. For a string that is immediate.
For a band, arbitrarily long matches with a selected
cycle are impossible since the two signed sequences
would agree on a common period, contradicting the
choice of the band. Thus every interval under
consideration is contained in a maximal one. Order
the maximal intervals Jᵢ by increasing left endpoints.
Their right endpoints strictly increase as well. In
the periodic case there are finitely many orbits of
intervals, and the ordered list is bi-infinite with
period translation acting by an index shift.

Successive intersections Oᵢ=Jᵢ∩Jᵢ₊₁ have at most L
positions. Indeed a longer overlap forces the two
alignments to agree by condition 3. Their union is
then aligned and closed under outgoing arrows, against
maximality. The intersections are closed under outgoing
arrows as well. Use zero for an empty intersection.

There is a short exact sequence

    0 → ⨁ᵢ X_{Oᵢ} → ⨁ᵢ X_{Jᵢ} → X → 0,                           (4)

using one term for each orbit of intervals and adjacent
intersections in the periodic case. The second map
is the sum of (3). The first uses opposite inclusions
in the two neighbors, identifying periodic translates
using the actual repeated matrices. For exactness at
a fixed position upstairs the indices containing it
form a finite consecutive segment. The sequence there
is the usual successive differences of copies of its
space followed by summation. For a band choose one lift
of each position. Each interval containing this lift
corresponds to exactly one occurrence of that position
among the orbit representatives, even when an interval
wraps many times. The same holds for the intersections,
and the difference and sum formulas agree. This proves
(4) after push-down as well. All the X_{Oᵢ} belong to
add G by the length bound and trivialization of edge
maps on intervals.

For a short Jᵢ use the identity approximation. For a
long one regard X_{Jᵢ} as the push-down of the interval
with full fibers over S_w for its unique alignment.
Use (2) there and push down. Denote the resulting
maps by

    Rᵢ → X_{Jᵢ},                Rᵢ, ker(Rᵢ→X_{Jᵢ}) ∈ add G.

The composite of their sum with (4) is a right add G
approximation of X. To check this, take a component of
a map from a label of G. It is a path component since X
is not a selected band type. Its interval U in (3) is
among the intervals under consideration. If it is long,
the matching source supplies a selected alignment.
Take a maximal Jᵢ containing U, using translates if
needed. For short U, the inclusion into X_{Jᵢ} lifts
by (2) when Jᵢ is long, since the short interval
with its spaces belongs to add H_w in those coordinates.
For long U the whole source map to X_{Jᵢ} lifts by
the observation on long components. Either way we
obtain the required factorization.

Finally the kernel of this composite is in an exact
sequence with submodule ⨁ᵢ ker(Rᵢ→X_{Jᵢ}) and quotient
⨁ᵢ X_{Oᵢ}. It splits. Indeed each of the two inclusions
of each short overlap lifts to the corresponding Rᵢ
by (2) in precisely the same way as for a short U.
Their signed difference is a section into the kernel.
Thus the composite has its kernel in add G, as desired.

We have proved that every module admits a surjective
right add G approximation with kernel in add G, using
direct sums for decomposable targets. Applying Hom(G,−)
gives projective dimension at most one on all these
representable modules. Every second syzygy over End G
is of this form by taking the kernel between the two
labels representing a projective presentation. This
proves (1) for string algebras.

## Special biserial algebras

Pass to a basic presentation. By the
[special biserial reduction](../../ringel-combinatorial-survey/notes/2026-11-06-145452-problem-12-special-biserial.md),
proved/agent with the classification input above,
there is a single string quotient B of A supporting
every indecomposable except possibly non-uniserial
projective-injectives. Apply the theorem over B to
the given B-labels and include the B-labels from the
regular and dual regular A-modules as well as B itself.
To that generator add all remaining projective-injectives
over A. The approximations for B-modules still work,
since any map from an A-projective into a B-module lifts
along their epimorphisms. Other indecomposables have
identity approximations. This proves the theorem, since
Morita equivalence preserves the formulation.

## Finite symmetries and skew group algebras

In fact G can be chosen with add G invariant under any
finite group Π of k-linear autoequivalences of mod A,
taken up to natural isomorphism, provided |Π| is
invertible in k. Consequently (1) with arbitrary
prescriptions, the finitistic consequence and the
cubic-variable bound hold for **every skew group algebra**
of a special biserial algebra by a finite group of order
invertible in k.

### Passage to a graded action

We can work with a basic algebra. Every autoequivalence
preserves the regular module up to isomorphism since
that module is the sum of the different indecomposable
projectives once each. Choosing such an isomorphism
realizes the equivalence by an automorphism up to inner
automorphism, by applying it to endomorphisms of the
regular module and then using presentations. Thus we
can work with a finite subgroup of the outer automorphism
group.

In the special biserial reduction the string quotient
is invariant. Indeed its module category consists
exactly of sums of the indecomposables other than the
non-uniserial projective-injectives. To see that none
of those exceptions survives, any such survivor would
still be projective-injective over the string quotient.
In a string algebra an indecomposable projective which
is not uniserial has two nonzero path branches at the
start, with separate nonzero socles by monomiality and
unique continuation. It cannot be injective. Thus our
group acts on the quotient category, and at the end we
can add the whole invariant set of exceptions. It is
enough to treat a string algebra A.

This algebra is graded by path length, and the associated
graded for the radical filtration is A. We may conjugate
the given finite subgroup of Out A into the subgroup of
classes of graded automorphisms. Here are details. Taking
associated graded is a retraction onto that subgroup,
since the associated graded of an inner automorphism
is inner, given by the degree-zero part of its unit.
For i≥1 let Uᵢ be the image in Out A of automorphisms
differing from the identity in degree d only by terms
of degrees ≥d+i, for every d. The kernel of the
retraction is U₁, by removing a graded inner
automorphism first. This filtration terminates, is
normalized by graded automorphisms and satisfies
[Uᵢ,Uⱼ]⊆Uᵢ₊ⱼ by composing filtered linear maps.

Each Uᵢ/Uᵢ₊₁ is an additive k-vector space with linear
graded action. Before passing to outer classes take
the first difference in degrees d+i. Composition adds
these maps. Their image is closed under scaling since
conjugation by the grading dilation of ratio t scales
them by tⁱ, with all nonzero scalars obtained over k.
Passing to outer classes just quotients by the subspace
coming from inner automorphisms at this step, again
stable under all dilations. Graded conjugation acts
linearly on the differences.

Suppose the discrepancy between each element of Π and
its graded image lies in Uᵢ. Modulo Uᵢ₊₁ the discrepancies
form a 1-cocycle c on Π with values in that vector space,
using the discrepancy g times the inverse of its graded
image. If a is the average of the c(g), then c(g)=a−g a
by summing the cocycle identity. Conjugating by a lift
of −a removes this discrepancy. Induction proves the
assertion. Conjugating the action just transports the
list and the resulting generator by an equivalence.

### The arrow spaces

The graded action permutes vertices and hence the spaces
of parallel arrows. A graded inner automorphism acts on
each such space by a scalar, by taking its degree-zero
part. A pair of parallel arrows is the only possible
space of dimension greater than one.

Call an arrow isolated here if its products with all
arrows on either side vanish. For a vector in a parallel
pair consider the sum of the ranks of left and right
multiplication from degree one into degree two. This
number for a linear combination is the sum of the
numbers for the arrows with nonzero coefficients.
Indeed each arrow has at most one allowed continuation
and predecessor, distinct for the two arrows by unique
continuation in both directions. The nonzero paths in
degree two are linearly independent.

If neither arrow is isolated, the lines of the two
arrows are precisely the nonzero directions of less
than maximal rank sum. They are therefore permuted.
If just one is isolated its line is invariant under
the stabilizer. Choose an invariant complement by
averaging a projection to this line over the stabilizer.
Conjugation on projections is well-defined since the
ambiguity of lifts is scalar. Transport the complement
to the other spaces in the orbit. Replacing the active
arrow by a nonzero multiple plus an isolated arrow
preserves the monomial presentation, as all terms
involving the isolated arrow in a product of length
at least two are zero.

We have obtained an action by permutations and scalings
on all arrows except possibly pairs of isolated parallel
arrows. Any string with an edge in such a pair uses only
that pair. Indeed no directed path of length two uses
it and the pair exhausts the outgoing and incoming slots
at its start and end. A continuation at a change of
direction must therefore use the other member of the
pair. The same argument applies to bands.

### Invariant choices in the construction

On any Euclidean quiver S_w the completion (2) can be
made invariant under finite groups of quiver symmetries
and arrow-space isomorphisms, up to natural isomorphism.
Use the defect classes in the Euclidean proof, preserved
because the Euler form and its primitive null vector
are preserved. Start with the full orbit of the finite
list, projectives and injectives. The selected regular
subobjects of sums of the given regulars and the negative
indecomposables embedding in such sums are invariant and
finite by that proof. Among the negative indecomposables
take the closure under predecessors by nonzero maps of
the required finite set. This is finite by the sink
order used there. Among positives take the closure under
successors, finite by the source order. These closures
are invariant, and give exactly the two closure properties
needed in the proof of (2). This also works for the
two-arrow Kronecker quiver with arbitrary invertible
linear changes of the pair of arrows.

Now take the orbit of the prescribed A-labels first.
On the part away from the isolated parallel pairs, the
selected cycles are permuted. For representatives of
their orbits apply the invariant version of (2) using
the stabilizer, and then transport. Indeed a permutation
and scaling taking one primitive cycle to another
induces the corresponding identification of cycle
quivers with arrow scalings. It is unique on the
positions by primitivity. The only ambiguity from a
graded inner automorphism is vertex scaling, which
induces a natural isomorphism on the cycle as well.
Thus this is an action up to natural isomorphism of
exactly the kind just treated. All short strings in
this part are permuted, since arrow scalings can be
removed along a path.

For each isolated parallel pair use the two-arrow
Kronecker quiver itself, sending the two arrows to
the pair. This works also when both loops sit at one
vertex. Include in its invariant choice for (2) every
required lift and every short interval as before, even
if no band for that pair was prescribed. The whole
construction for that pair is now push-down of (2).
For a target with an edge in that pair, any component
of a map matching at least one edge comes from the
Kronecker quiver. The source and sink positions there
are forced by that edge and by continuation. A component
at a single position factors through a simple at the
target position as in (3), which lifts as well. Maps
between different parts have only single-position
components, so lifting them uses just the previously
included simples. A simple target has its identity
approximation. Thus the proof of (1) still applies,
and the construction for the isolated pairs is
equivariant since arrow-space changes commute with
this push-down, acting on the Kronecker pair.

### Passage to skew group algebras

Let B=A⋊Π for an actual finite group of automorphisms
of order invertible in k. Take an invariant G as above
over A prescribing the restrictions of the required
B-modules, including projectives and injectives. Use
induction F=−⊗_A B and restriction H. Then HF is the
sum of twists, and each Y over B is a summand of FHY.
For the latter use the section of multiplication

    y ↦ |Π|⁻¹ Σ_{g∈Π} y g⁻¹ ⊗ g,

which is B-linear by the skew group relations. Hence
FG contains all the required objects in its additive
closure. For any Y take a proper add G resolution of
HY of length at most one. Apply F, which is exact, and
then Hom_B(FG,−). The result is exact by adjunction
since HF is the sum of twists and add G is invariant.
This bounds the projective dimension of Hom_B(FG,FHY)
by one over End_B(FG). The same holds for its summand
Hom_B(FG,Y), proving (1) for B by the second syzygy
argument. This proves the finite symmetry assertions.
