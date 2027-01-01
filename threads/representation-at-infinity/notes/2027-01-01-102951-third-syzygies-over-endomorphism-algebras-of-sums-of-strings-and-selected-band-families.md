# Third syzygies over endomorphism algebras of arbitrary sums of strings

Date: 2027-01-01T10:29:51+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be special biserial over an algebraically closed
field k. Let G be a finite sum of string modules in the
usual monomial quotient, with no band or exceptional
projective-injective summands. Count a string by its
number of positions. Put L=maximal size of a string in
G and E=End_A(G). Then **every third syzygy over E**
is a summand of a sum of modules

    Hom_A(G,Z),   Z a string with at most 2L−1 positions.         (1)

In particular E is syzygy-finite. For d=dimₖ G we have

    findim E ≤ 2+2d+4d² L.                                        (2)

Here d is taken in the basic presentation and modules
are right modules. There is the same bound on the left.
All Ext series have a common denominator of degree
at most 2d+4d² L on either side. No generator
assumption on G is needed. This gives effective tests
for finite projective dimension and finite global
dimension by ordinary resolutions. It is stronger in
the indicated case than qualitative finiteness from
[cofinal completion](2027-01-01-102108-prescribing-every-summand-in-an-auslander-generator-over-a-special-biserial-algebra.md).

The proof uses only the monomial string quotient since
the indicated Hom spaces are unchanged there. Recall
the winding and map conventions of the linked note.
We give the direct argument for every indecomposable
string or band target.

## Approximations by string labels

We prove that a target X has a right add G approximation
whose kernel is a sum of strings as in (1). No assumption
that the approximation is an epimorphism is used.

Use its line of positions, periodically repeated for a
band. The spaces have common dimension r with invertible
edge maps, r=1 for a string. A component of a map from a
string label W of G matches an interval in W to an interval
I=[a,b] in this line, allowing either order of reading W.
The source projection is injective since it follows a
path without backtracking. The target interval can wrap
around the band. Its positions need not be distinct
downstairs. As in the linked note the target interval
is closed under outgoing arrows, the matched source
interval is closed under incoming arrows, and these
conditions suffice for the transported blocks to define
a map. Thus W consists of a middle copy of the interval
with a possible tail at each end. The edges to those
tails point out from the middle. For every such occurrence
include r copies of W mapping onto the full interval
with its spaces, zero on the tails, and then into X
by insertion and summation. Choose a frame at one
position and transport it along the interval. These
maps span all maps of the given component by transport.
In a band use one representative for each orbit of
occurrences under the period. There are finitely many
terms since every matched interval has size at most L.

At a fixed left endpoint all possible left tails start,
when nonempty, with the same arrow. Indeed if the
matched interval has a right neighbor at this position
then a rightward arrow already occupies one outgoing
label and there is at most one other. For an incoming
arrow from the right, unique continuation gives the
same bound. Use the corresponding rule at right
endpoints. There is a choice of how to place the tails
at a singleton interval. Such a target position has
only incoming edges, if any. At this position assign
the outgoing labels to left and right, at most one
per side, as follows. Reserve on the left the possible
continuation of the incoming edge from the right and
on the right that of the edge from the left. These
are distinct if both exist by unique predecessor.
Distribute the remaining labels in vacant places.
Thus all singleton occurrences can be placed consistently
with the rules for larger intervals. Empty tails are
allowed throughout.

There is a total preorder on the tails for either fixed
endpoint. Say one tail dominates another when there
is a morphism from the first tail to the second taking
the attaching vector to the attaching vector. Here a
tail starts just beyond the matched interval, the
attaching vector is its first basis vector, and for an
empty tail use zero. Thus every tail dominates the empty
one. For two nonempty tails the first attaching arrow
agrees. Follow the tails from that arrow as long as
they match. At the first discrepancy, treating an end
as a possibility, at most one continuation goes out
and at most one comes in, because the preceding edge
occupies one slot on one side and allows at most one
continuation on the other. If the two continuations
are distinct, one is outgoing and one incoming, unless
one tail has ended. Match the common initial portion
and put the rest equal to zero, mapping from the tail
with outgoing continuation to the one with incoming
continuation, putting an end between those choices.
This gives a morphism as required. Transitivity follows
from composition. Copies with r-dimensional frames
use the same maps tensored with the identity in aligned
frames.

## Ordering the terms to be kept

Order the starts of occurrences first by increasing
position and among equal starts by increasing dominance
of their left tails, weaker first. Order the ends first
by increasing position and among equal ends by decreasing
dominance of their right tails, stronger first. Use
the preorder classes for ties.

Suppose occurrence i starts no earlier and ends no
later than occurrence j in these orders. Then the map
for i factors through the map for j. Indeed its middle
interval lies inside the one for j. Insert it there
in the target frames. At a strictly interior cut kill
the extra source tail. This works because the inserted
interval is closed under outgoing arrows. At coincident
ends extend to the tails by their comparison maps, which
have exactly the direction needed to preserve the
attaching vector. The singleton convention gives the
same assertion for a one-position interval.

Retain just the maximal occurrences for this containment,
taking one representative for equality in the two
preorders. Choices can be made periodically, using
one decision per orbit. Every occurrence is contained
in a maximal one since all have bounded size and there
are finitely many through a position. The retained
sum is still a right approximation. Order it upstairs
by starts, so its ends also strictly increase in the
refined order. In particular the ordinary endpoints
aᵢ,bᵢ of the retained intervals Iᵢ are nondecreasing.
The empty list has zero kernel and needs no further
argument.

## The kernel

On the middle parts alone the kernel of the sum map
is the sum of the intervals Oᵢ=Iᵢ∩Iᵢ₊₁ with their
full target spaces, inserted by successive differences.
Indeed the indices at each position form a consecutive
segment, as in the exactness argument for (4) of the
linked note. This step does not require all positions
to be covered. In the periodic case take orbit
representatives of intervals and intersections and
use all occurrences at one lift of a position, also
as in that proof.

To include the tails write this vector space description
of the kernel as the differences on the Oᵢ together
with all the separate left and right tails. All edges
within the middle parts act as on those differences,
since the interval inclusions are morphisms. The only
additional terms are the attachments to the tails.
Use the convention that the difference on Oᵢ has
sign + on interval i+1 and sign − on interval i.

For every nonempty Oᵢ the left attachment at aᵢ₊₁
goes to the left tail of i+1 and, if aᵢ=aᵢ₊₁,
with opposite sign to the left tail of i. In the
latter case the tail of i+1 dominates the tail of i.
Thus take as the new copy of the left tail of i+1
its graph with the negative of the comparison map
to the previous left tail. Use the identity inclusion
when the starts differ. These copies together are a
direct sum giving back all left tails, by triangularity
within each group of equal starts. Such a group is
finite even on the periodic line. Transport the
r-dimensional factors at the common start to identify
their frames as needed. This makes the left attachment
from Oᵢ exactly the one to the new copy of the left
tail of i+1. No other left attachments arise from this
difference. On the right take the graph of the negative
comparison from tail i to tail i+1 when bᵢ=bᵢ₊₁,
using the opposite ordering there. The right attachment
then goes just to the new right tail of i, up to sign.
These changes are simultaneous since all the left and
right tails are separate summands before attachment.
The changes are periodic, using the repeated frames
and choices in the band case.

Consequently each nonempty Oᵢ yields its own summand,
with left tail from i+1 and right tail from i. All
unused tails are separate. A joined summand has the
form of copies of a string. For at least two positions
in Oᵢ all the local junctions already occur in the
respective source strings. At a singleton overlap
both attachments point out, and if both are present
their labels are distinct by our assignment at that
position. No new directed relation crossing both
attachments is possible since they point outwards.
All invertible frame changes and signs can be removed
on an interval. In particular an overlap that wraps
around the target still gives a finite string, with
no identification of its two ends.

The number of positions uses at most the sizes of the
two source strings less one copy of their nonempty
overlap. It is at most 2L−1, and unused tails are even
shorter. This proves the approximation assertion.

## Syzygies

A second syzygy over E is Hom_A(G,X) by taking the
kernel between labels representing the first differential.
Apply Hom_A(G,−) to the right approximation above, using
sums for decomposable X. It gives an epimorphism from
a projective with kernel in the additive closure of
(1), and the minimal syzygy is a summand of that kernel.
This proves (1) for minimal third syzygies and adding
projectives does not affect it.

For the sharper count keep only the possible output
strings of the kernel construction. Each unused tail
is specified by one of the d positions in G and a
direction towards an end. Each joined string is
specified by the first position of the overlap in
source i+1 with its reading direction, the last
position in source i with its direction, and the
overlap length. Indeed the tails are then the whole
remaining portions on the corresponding sides. Thus
at most

    t=2d+4d² L

string labels are needed. Write H=Hom_A(G,−).
For H(X) of positive finite projective dimension h
the constructed presentation has kernel of projective
dimension h−1, even when nonminimal, by Schanuel's lemma.
Some whole label H(Z) in that kernel attains h−1.
Iterate, starting at a second syzygy, to get the distinct
dimensions h−1 through 0 among the t possibilities.
This proves (2).

For each of the output labels choose its presentation
as above once and for all. Write C for the nonnegative
integral matrix of multiplicities in the resulting
kernels, using the labels H(Z) without decomposing them
further. For any E-module Y and n≥2 the column of
dimensions of Extⁿ_E(H(Z),Y) is C times the preceding
column by dimension shifting. A third syzygy is a sum
of these labels up to projective summands on either
side of an isomorphism, by the same presentations and
Schanuel's lemma. Thus det(1−zC) is a common denominator
for all ordinary Ext series, including Betti series by
testing simples. The opposite side follows by duality
of the string descriptions.

## Adding bands through finite sets of intervals

We give a version with bands. Allow G to be any finite
sum of strings and bands. Write 𝒲 for the set of primitive
band cycles in G, taking one copy of each type without
its fiber data. As before work in a basic presentation
of the string quotient. Use the notation of
[the completion proof](2027-01-01-102108-prescribing-every-summand-in-an-auslander-generator-over-a-special-biserial-algebra.md)
for cycle quivers and for alignment with their periodic
lines. Take L≥1 such that

* all string labels in G have at most L positions,
* more than L positions determine at most one alignment
  with a selected cycle, up to period translation,
* for every selected cycle w∈𝒲, the push-downs of all
  intervals of at most L positions in its periodic line
  belong to add G.

For any given sum of strings and bands one can achieve
these hypotheses by adding finitely many **strings
only**. For example take L at least the largest given
string size and the square of the largest selected
period, as agreement on a full common period suffices
for the second condition. Thus the number of strings
added can be taken at most L times the sum of the
selected periods.

Under these hypotheses E is again third-syzygy-finite
on both sides. More explicitly for d=dim G replace
2d+4d²L in (2) and in the denominator bound by

    3d+4d² L+d(2L+d²).                                           (3)

### Approximations on one cycle

Fix w∈𝒲 of period p. Over the Euclidean quiver S_w
take H to be the sum of all intervals up to size L
and all the given band labels on this cycle in their
cycle coordinates. For any indecomposable target on
this quiver take a right add H approximation, using
the identity on add H. Its kernel belongs to a finite
list up to sums and summands, consisting of

* intervals of at most 2L+d² positions,
* bands for the given Jordan eigenvalues with sizes
  up to the largest given Jordan size at that eigenvalue.

Here and below one convention for going around w fixes
the monodromy parameter.

To prove the assertion, call an interval positive if
the two edges just outside it in the periodic line
both point out of it. Any map from a positive interval
to an indecomposable target can be nonzero only for
a positive interval target of no greater size. Indeed
a matched support is an interval of intersection on
the line after aligning the two walks over S_w. The
alignment over the cycle quiver preserves positions,
so when the two intervals continue on the same side
of a matched pair the corresponding next edges agree.
The overlap extends until one of the intervals ends.
At a boundary where the target continues and the
source ends, target closure would require the outside
edge to point inwards. This is impossible for a
positive source. Thus the whole target must be matched
and at either end its outside edge must point outwards
by the source condition or the positivity of a common
end. The same argument works for a singleton by using
the two distinct incident edges of S_w.

It follows that for an indecomposable outside add H
there are no positive intervals in a right approximation
formed from bases of maps. Consider a submodule of
a sum of the remaining labels, and an indecomposable
summand Z of this submodule. If Z is a band, the
same boundary calculation shows there are no maps
to any of the remaining interval labels. Thus Z embeds
in sums of the given bands. Their maps are precisely
intertwiners of monodromy, so the asserted eigenvalue
and Jordan bounds follow.

If Z is an interval, every component mapping it to a
nonpositive interval must meet at least one end of Z.
Otherwise the target would have to end on both sides
with its two outside arrows pointing outwards. Thus
these maps all vanish on the part beyond the first
and last L positions of Z. For maps into a band of
fiber size r the matching must involve the whole
source, again since at each cut at least one interval
ends. The map is determined by one initial vector,
so the Hom dimension is at most r. For joint
injectivity on the remaining middle portion of Z
one can use just a basis of maps to each of the
given bands. Hence the size of that portion is at
most Σ p r²≤d². This proves the list assertion.
It applies to all kernels above since the sources
of the nonidentity approximations are sums of the
remaining labels.

### Combining with arbitrary strings

Call a finite interval in a target line short for the
present construction if it has at most L positions.
Call an interval residual if it contains no subinterval
of more than L positions aligned with a selected cycle.
The subinterval test here ignores arrow directions at
the cuts but of course retains the signed labels along
the subinterval itself.

For a band target on a selected cycle use H as above
and push down its approximation. The proof that this
is a right add G approximation is exactly the selected
cycle argument of the completion proof. A short
component lifts through its whole interval, a longer
one uses the unique alignment, and a cycle component
already comes from S_w. Only properness and the
presence of the short intervals are needed there.
For a target whose entire line is residual, use just
the string labels of G and the approximation of the
first part of this note. Indeed any map from a band
label has only short path components in this case.
Each factors through a short string along a selected
cycle, so it lifts as well.

For all remaining targets consider maximal intervals
closed under outgoing arrows which either align with
a selected cycle or are residual. Use the order by
their starts as in (4) of the completion proof.
There is a bound on the sizes of these intervals for
the given target. For a band its cycle is not selected,
so matches are bounded by periodicity, and the line is
not residual, so translates of a forbidden stretch
give a bound on the residual intervals as well.
As in the string-only case it does not matter if some
positions are uncovered.

Two successive maximal intervals intersect, if at
all, in a short interval aligned with a selected
cycle. For two aligned intervals this follows by
uniqueness on long overlaps. For one aligned and one
residual it follows by the residual condition. For
two residual intervals their union cannot be residual
by maximality. A forbidden stretch in that union
must extend past the intersection on both sides,
since neither interval contains such a stretch. Hence
the intersection lies in an aligned stretch, and is
short by residuality.

On each long aligned interval use the pushed-down
approximation over S_w for its interval representation
with full target fibers. On the residual intervals
use the string-only approximation from this note.
These suffice for a right approximation of X. For
a map component supported on U choose a maximal
interval containing U. Such an interval exists
because every string source has size at most L and
every band source gives an alignment. If the maximal
interval is residual, a band component factors via
the short string on U and a string component lifts
directly. On a long aligned interval use the lifting
argument for the selected cycle. A short aligned
interval is also residual.

Finally the kernel is again the sum of local kernels
and short overlap strings. In fact the kernel on
the middle intervals before inserting the local
approximations consists of the successive differences
of the overlaps, just as in the completion proof.
These differences lift through the local approximations
on both sides, since each short overlap is one of
the selected strings by the third hypothesis and it
belongs to add H in the coordinates of each adjacent
long alignment. Thus the map of the actual kernel
onto the sum of the overlaps is surjective and has
a section, regardless of whether the local maps are
epimorphisms. Its kernel is the sum of the local
kernels. This proves the assertion.

For the count use the first part of the note on the
string labels. The additional interval outputs and
all short overlap strings use at most Σ_w p_w(2L+d²)
labels, since one start and the length suffice for
an interval on each periodic line. The additional
band outputs number at most d. As Σ_w p_w≤d, this
gives (3). The presentation and denominator arguments
are unchanged. For duality the cycle orientations are
reversed and the interval requirements carry over.

## Scalar extension

The syzygy-finiteness and the numerical conclusions
also hold over any ground field if their hypotheses
hold after passage to an algebraic closure, using the
bounds in the basic presentation there. In particular
the string-only result applies over every field to the
usual strings in a split string presentation.

Indeed extending scalars on finite modules commutes with
endomorphism algebras and with Ext. Thus projective
dimension agrees before and after extension, by testing
Ext against all modules on one side and extending a
resolution on the other. All the numerical and common
denominator assertions descend this way. For syzygy-
finiteness take a finite extension K defining all
members of the finite list of modules over the enlarged
endomorphism algebra, including projectives. A third
syzygy extended to the algebraic closure belongs to
their additive closure, allowing nonminimal resolutions.
It follows that its extension just to K belongs to the
same additive closure over K. Indeed the identity
factoring through sums of a fixed finite module means
that it belongs to the linear span of the corresponding
pairwise composites, a condition unchanged by field
extension. Restrict to the ground field and take
summands, since restriction after extension to K
gives a finite sum of copies. This proves the claim
without a separability hypothesis.

## Prescribing summands after separable descent

The completion theorem (not just finiteness of the
individual finitistic dimensions) has the following
ground field extension. Let A be a finite-dimensional
algebra over an arbitrary field k which becomes Morita
equivalent to a split special biserial bound quiver
algebra over a finite separable extension. Over k itself
any finite list is contained in add G for a generator-
cogenerator G with gl.dim End_A(G)≤3. This includes all
forms over perfect fields. In particular the cubic-
variable bound in the completion theorem still applies.

Take a finite Galois splitting extension K/k with group
Π. If k is finite we may enlarge K at the start, as
specified below. Use extension of scalars on the
prescribed list and include the regular and dual regular
modules. We require a Π-invariant additive closure of
the generator over K, for the natural semilinear action.
Here are the changes to the finite symmetry argument
in [the completion theorem](2027-01-01-102108-prescribing-every-summand-in-an-auslander-generator-over-a-special-biserial-algebra.md).

First the winding argument works over K with the
monodromy on a band any invertible indecomposable
linear operator. For existence of sufficient labels,
extend a target to an algebraic closure and use the
string and band classification there. A finite
extension of K defines its decomposition and all
the labels. On restricting to K, strings become sums
of strings, and a band becomes a winding with the
same cyclic word and invertible monodromy now viewed
over K. Splitting the monodromy gives the asserted
labels. The original target is a summand since
extension followed by restriction gives a sum of
copies. This suffices for the approximation arguments.
Over a cycle quiver itself the same argument identifies
all indecomposables, since the intervals are defined
over K and the representations with invertible edge
maps decompose by monodromy. For the special biserial
reduction, the exceptional projectives are defined
over K by the vertices and the reduction ideal
is invariant. Both assertions can be read after
extension to an algebraic closure, using individual
lifts of the automorphisms of K there and the intrinsic
description of the reduction. Restriction of scalars
again gives the decomposition into quotient labels
and exceptional projectives up to summands. The
Euclidean completion used over the cycle quivers
was proved over arbitrary fields.

Second, after transport to the basic algebra the
Π-action is by semilinear automorphisms up to inner
automorphisms, by the same argument with the regular
module. The associated graded retraction still applies.
At filtration step i the leading differences and
the subgroup from inner automorphisms are additive
subgroups stable under multiplication by tⁱ for
all t∈K, by grading dilation as before. They are
therefore vector spaces over the subfield F additively
generated by these powers. This is a field since
the subgroup is closed under multiplication and
x⁻¹=xⁱ⁻¹(x⁻¹)ⁱ for x≠0.

Write i=q m with q the characteristic-power part of
i and m prime to the characteristic, taking q=1
in characteristic zero. We have F=K^q when |F|>m.
Indeed F⊆K^q and for z∈K^q the polynomials (z+c)^m
take values in F at c∈F. Interpolating the coefficient
m z gives z∈F. The size condition holds over infinite
fields, and over finite fields can be arranged for all
the finitely many steps by enlarging K. The number
of nonzero i-th powers is at least (|K|−1)/i and the
steps needed are bounded by the Loewy length of the
split string quotient.

There exists d∈K with Π-trace 1 by separability.
Then d^q∈F also has trace 1. The leading discrepancy
c(g) is now a cocycle for a semilinear action over F.
In place of the average use

    a = Σ_{g∈Π} g(d^q) c(g).

The cocycle identity gives c(h)=a−h a exactly as in
the averaging argument. Thus graded reduction still
works. On the parallel arrow spaces one likewise
averages a projection to an invariant line using a
trace-one scalar over the fixed field of its stabilizer.
The possible scalar ambiguity of a lift again cancels
on projections. All other choices there are invariant
under semilinear equivalences too. In particular
taking a finite orbit of Euclidean labels and using
defect and predecessors or successors does not
require any division by the group order. This proves
the required existence over K.

Finally restrict the chosen generator U to A. Extending
it back to K gives a sum of all Galois twists of U,
hence has the same additive closure as U. The global
dimension bound descends by scalar extension of
projective dimensions, and the prescribed summands
descend by restriction and taking summands. Over a
perfect field a splitting field of the indicated kind
exists whenever the algebra over the algebraic closure
is special biserial, by taking a finite field of
definition of the basic presentation and the Morita
equivalence. For general k without the separable
splitting hypothesis, geometric special biseriality
still gives finite little finitistic dimension on
both sides of every endomorphism algebra, by simply
extending the modules and using the result over the
algebraic closure.
