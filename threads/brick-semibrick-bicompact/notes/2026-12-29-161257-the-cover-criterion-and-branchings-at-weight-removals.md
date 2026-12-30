# Covers and branching at successive weight removals

Date: 2026-12-29T16:12:57+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [minimum model and its weight cutoffs](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md)
in arbitrary rank. At each step remove one retained label of greatest
absolute weight p, breaking ties arbitrarily. Write 𝒩 and 𝒫 for
the minimal retained negatives and positives in the two orders
by submodule and quotient, respectively. Every removal is of such
a generator. All other generators survive, and new ones have the
removed sign. Denote the upper and lower endpoints of the current
interval by

    g = t ∨ tors 𝒩,                d = t ∩ {}^⊥𝒫.

Use primes after the step. Then a negative removal keeps d fixed
and decreases g. Dually a positive removal keeps g fixed and
increases d.

**Theorem.** At a negative removal U,

    g′ = g ∩ {}^⊥U   ⇔    Ext¹(A,U)=0 for all A∈𝒩′.              (1)

At a positive removal P the dual cover criterion is
Ext¹(P,Q)=0 for all Q∈𝒫′. If all sufficiently late steps are covers,
then an infinite sequence of branchings is forced, as follows,
allowing the dual at positive removals. At a negative branching
each new negative is an extension of a distinct current positive
generator by U. At infinitely many steps, one of these partners
R receives a nonzero map a:U→R, and all others are isolated in the
old graph of maps between the two lists. For every other partner P,
writing η_R and η_P for the indicated classes, one has

    η_R a η_P ≠ 0   in Ext²(P,U).

The partner R is removed earlier than every other partner. At
infinitely many of these steps the removed vertex is matched to R
in a maximum matching of the old graph. There are also infinitely
many removals with no births on the same sign as these branchings
after passing to a fixed sign on a subsequence.

## The cover test

At a negative removal U the interval g∩(g′)^⊥ contains U. The
subclass g∩{}^⊥U gives the upper cover step because U is simple
in the finite tilted heart at g. Its difference inside g is
Filt U. Equivalently, every g-object has its torsion-free quotient
for this step filtered by U, by taking successive simple quotients
in the tilt. All these inclusions are among ordinary torsion classes.

If 0→U→Y→A→0 is nonsplit with A∈𝒩′, then Y belongs to
g∩(g′)^⊥. Indeed Y∈f and each new-list negative has zero Hom to U.
A nonzero map from such a negative to Y would then project to
an isomorphism onto A by the semibrick property, splitting the
extension. Also Hom(Y,U)=0 by nonsplitting and Hom(A,U)=0.
Thus Y witnesses strictness in (1).

Conversely if the change is larger than a cover, some exact
simple Y of g∩(g′)^⊥ is different from U. Here and throughout
exact simples use ordinary exact sequences. Existence follows by
filtration in the interval using ordinary length. There is a
monomorphism U→Y, since Y∈g∩f, the other generators have no
maps to Y and U is negative. By simplicity Y/U belongs to g′:
otherwise use the inverse image of its g′-radical and the nonzero
remaining quotient for a nontrivial decomposition in the interval.

In fact Y/U belongs to f as well. A nonzero t-submodule would have
inverse image in Y of absolute weight less than p(U), lying in f
and hence in g′ by the cutoff theorem. This contradicts
Y∈(g′)^⊥. Thus the nonzero Y/U receives a nonzero map from a
negative A∈𝒩′, which cannot lift to Y. This proves (1).
One can also use the [description of intervening simples](2026-12-29-150802-quotients-of-a-least-weight-difference-and-the-intervening-exact-simples.md)
when the weight has no tie.

## At most three obstructions per step

Without assuming any cover steps, there are at most three A in 𝒩′
with Ext¹(A,U) nonzero. Each such Ext space has dimension one.
The corresponding nonsplit middles Y form a semibrick of exact
simples of g∩(g′)^⊥ with hom(U,Y)=1. They are in f but are
not negative labels at t because of their nonzero proper
f-quotients A.

Indeed for a surviving A one has Hom(U,A)=0. For a newly born A
the [least-weight theorem](2026-12-29-150802-branches-at-a-predecessor-of-least-weight.md)
gives hom(U,A)=1 and ext¹(A/U,U)=1. Thus restriction along U→A
injects Ext¹(A,U) into Ext¹(U,U), since the connecting map on
End U already accounts for Ext¹(A/U,U). In either case any
nonzero class in Ext¹(A,U) detects Hom(U,A) by pullback, giving
hom(U,Y)=1. The [mixed products test](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md)
gives the dimension assertion and the corresponding pushout
injectivity. Now apply the
[four-line argument](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md)
at the semibrick of A in 𝒩′.

Every nonzero subobject of Y in this interval receives the unique
copy of U. An interval quotient by such a subobject therefore
receives a surjection from A and must vanish. This proves exact
simplicity. A map of two middles preserves the copies of U by
uniqueness, inducing a map between the two quotient labels.
If that map vanishes the original map factors through U and is
zero by Hom(Y,U)=0. This proves the semibrick assertion.

## The partners at a cover

Suppose every step on a tail is a cover.
At a negative removal U each new negative V gives

    0 → U → V → Q → 0

with Q a retained positive label, by
[the cutoff change calculation](2026-12-16-143237-changing-the-cutoff-one-label-at-a-time.md).
In fact Q is itself a positive generator. Otherwise an ordinary
filtration by the new lists begins with a negative A, since a
positive subobject would be all of Q. The map A→Q cannot lift to V
by the new negative semibrick and the shorter length of A, contrary
to (1). Likewise no surviving negative generator maps to Q. Different
V have different partners Q by uniqueness of the nonsplit extension
for the original two lists.

There is a restriction in case a partner R receives a map from U:
it must be removed **earlier than every other partner**. Indeed
let η_R∈Ext¹(R,U) give the birth with partner R, and let
a:U→R be nonzero. Pullback gives a nonzero element
ξ=η_R a of Ext¹(U,U) by the cutoff product test. For any other
partner Q the sequence giving V above and (1) imply injectivity of

    Ext¹(U,U) → Ext²(Q,U),                ζ ↦ ζ η_Q,

where η_Q gives the birth of V. Thus ξ η_Q=η_R(a η_Q)≠0.
In particular Ext¹(Q,R)≠0. If Q were removed earlier than R, this
would violate the dual of (1) at that positive removal since R
would still be on the positive list. This proves the restriction
also with weight ties.

## Maximum matchings

Put an edge between a negative and positive generator whenever
the former maps nontrivially to the latter. Let ν be the maximum
matching size and α the maximum size of an independent set in the
resulting bipartite graph G. Thus α+ν is the total number of
vertices by the bipartite matching theorem.

At the removal of U with m new negatives,

    ν(G′) = ν(G−U) + m.

Indeed the m partners are distinct isolated vertices in G−U by
the cover test. Thus the m new edges to these partners can be
added to any matching there. Deleting the new vertices gives the
reverse inequality. It follows that

    α(G′) = α(G)−1 + ν(G)−ν(G−U) ≤ α(G).

Use the dual assertion at positive removals. On a further tail
α stabilizes, so every removed vertex is covered by every maximum
matching at the moment of its removal.

Suppose there are only finitely many of the asserted branchings
with the matching condition, in both orientations, and discard
them by passing to a further tail.

Suppose a maximum matching omits a positive generator P. We follow
an omitted positive through subsequent maximum matchings so that
its future removal index never increases. Indeed P cannot itself
be removed at the next step since it is omitted. Delete the edge
of the removed vertex, then add all the new edges to the indicated
partners to obtain a new maximum matching. At a positive removal
P remains omitted. At a negative removal U it also remains omitted
unless P is the partner for some new V in

    0 → U → V → P → 0.

In that case let U→R be the deleted edge. The vertex R cannot
itself be a partner, as this would be one of the excluded
branchings with the matching condition. If R is removed earlier
than P follow R as the new omitted vertex.

When R is removed later than P, it is not a partner. By (1) at the
later positive step removing P one has Ext¹(P,R)=0. Therefore
U→R extends to V→R. Replacing the edge V→P by V→R restores
the omission of P.

This process cannot continue indefinitely, since the removal
index of the omitted vertex is bounded. Thus no positive is
omitted. The dual argument excludes an omitted negative.

Every maximum matching is therefore perfect. Both sides have
equal size before and after every step. Thus each removal creates
exactly one new vertex. Its partner has degree one before the
removal by the local rule and perfectness. The removed vertex is
therefore matched to this partner in every maximum matching.
Follow a fixed perfect matching through all subsequent replacements,
matching the new vertex to the same partner. The new vertex is
always an extension of the two previous members of its matched
pair. Thus all future members of each pair have ordinary filtrations
by its present labels.

There are at least two pairs, by rank n≥3 and generation of the
lattice by the cutoff lists. At some negative removal take a
negative A from another pair. It has no maps to either member of
the pair being changed, by the negative semibrick and the degree
of the partner. Thus A has no maps to any future member of that
pair. Their dimensions tend to infinity since their absolute
weights tend to zero. This contradicts the
[fixed-label growth test](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).

This proves the infinite branching assertion under the cover
hypothesis. Since the lists have bounded size, infinitely many
increases on one sign force infinitely many decreases there. This
proves the last assertion.
