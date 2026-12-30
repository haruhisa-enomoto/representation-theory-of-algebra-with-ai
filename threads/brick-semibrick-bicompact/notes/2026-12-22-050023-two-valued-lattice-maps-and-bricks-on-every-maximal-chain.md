# Two-valued lattice maps and bricks on every maximal chain

Date: 2026-12-22T05:00:23+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let J=[a,b] be any interval in tors A for a finite-dimensional
algebra. Write P(J) here for the set of **nonconstant**
lattice maps J→{0,1}, with the topology of pointwise
convergence. It is a compact Hausdorff space by the equations
for lattice maps and the two endpoint values. We use D(J)
for the finite poset of endpoint differences in the
[cover quotient theorem](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md), when A is E-finite.

## The finite brick part for arbitrary A

Call B a label common to all maximal chains when every
maximal chain in J contains a cover labeled B. These are
exactly the bricks B∈b∩a^⊥ with

    for every x∈J,     B∈x  or  B∈x^⊥.                          (1)

Equivalently there is no nonzero proper torsion part of
B at any x∈J. For these B the map h_B(x)=[B∈x] preserves
arbitrary joins and meets, since the zero fiber is cut out
by x⊆{}^⊥B and the one fiber by tors B⊆x. On a maximal
chain the supremum of the zero portion and infimum of
the one portion are in the chain and have the indicated
opposite values. They form a cover with label B by
[DIRRT, lines 1427–1454](https://arxiv.org/abs/1711.01785v4).
Conversely extend any x to a maximal chain. A B-cover
on it puts B on one of the two sides at x.

In fact **every** h∈P(J) changing across a cover v⋖w is
h_B for its label B. If h(z)=1 then v∨(w∧z)=w since the
join lies in [v,w] and maps to 1. Hence some object of
w∧z maps nontrivially to B, since w is not contained in
{}^⊥B and v is. Its image in B belongs to w∩v^⊥=Filt B,
so is all of B. Therefore B∈z. By finite-module duality
applied to the opposite interval with the complementary
map, h(z)=0 gives B∈z^⊥. This proves the assertion, and
specifying the two values at v,w isolates h_B.

Order the common labels by B≤C iff Hom(C,B)≠0. This is
precisely implication h_C=1 ⇒ h_B=1. Indeed implication
puts B in a∨tors C, so Hom(C,B) cannot vanish since
a⊆{}^⊥B. The reverse follows by (1). In particular this
Hom relation is transitive here and antisymmetric by
uniqueness of the label at a crossing. Antichains are
exactly semibricks among these labels. There is a complete
surjection

    J → Lower(common labels),         x ↦ {B : B∈x}.

For a lower set L take a∨tors L and apply the Hom test to
each label outside L.

## The entire space in E-finite type

Assume A E-finite. Then P(J) consists of the isolated h_B
and exactly **one additional point per element of D(J)**,
where D(J) has vertex set F(a)△F(b). Here F(x) is the
set of maximal intervals avoiding functorially finite
classes through x. The additional points are the tests
of entry and exit in the cover quotient theorem. Indeed
any remaining map contracts all covers so factors through
that finite distributive quotient and is a coordinate.

Each such point is a limit of a sequence of distinct
h_B. For an entry I∈F(b)∖F(a) take an increasing cofinal
chain in the directed set

    L(b)∩u_I,

where L(b) denotes the nonzero members of b having no
nonzero proper b-subobject, ordered by reversed
epimorphisms. Existence and generation of u_I follow from
[Claim 196](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md). These are bricks. On a tail
they lie in a^⊥. Indeed if any nonzero map from a were
present it would be epic, and membership in a for a
cofinal subsequence would give u_I⊆a. At every x∈J their
torsion parts are zero or the whole brick, by the
b-subobject test. Their maps h_B decrease pointwise to
the entry coordinate. The exit case is dual with increasing
maps. The whole space is countable by bounded-endolength
finiteness. Its derived set has size

    |F(a)△F(b)| ≤ 2⌊n/3⌋.

The total set of common labels is finite iff a,b are
in the same Hasse component, by compactness and
[Claim 192](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md). In that case one maximal
chain can be chosen finite.

The complete surjection onto the lower sets of common
labels is the **largest distributive quotient in the
ordinary lattice sense**. All two-valued maps factor
through it by the limit description. Any two distinct
points in a distributive lattice are separated by a
two-valued lattice map, by the prime ideal theorem.
Thus every map to a distributive lattice factors uniquely
through this surjection. In the special interval [0,b], all
members of L(b) are common labels. The complete quotient
of [Claim 195](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md) uses these labels.

## A test with all intervals

Conversely if A is E-infinite, some interval has a space
of two-valued maps containing the whole ultrafilter space
of an infinite set as a closed subspace. Indeed take an
infinite semibrick S and b=tors S. Every member of S
belongs to L(b) by the quotient filtration test
in Claim 196, which for this elementary assertion does
not require E-finiteness. The complete map from [0,b]
to the power set of S recording membership is onto by
orthogonality. Compose it with ultrafilter tests to get
the asserted closed embedding by compactness. Infinitely
many of these maps contract every cover. For instance a
nonprincipal ultrafilter test does so, as a cover in
[0,b] can change membership of at most one S by the
crossing criterion above. Thus even finite derived set
for the two-valued maps on every lower interval characterizes
E-finiteness.
