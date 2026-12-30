# Matchings force repeated same-sign extensions at weight removals

Date: 2026-12-29T15:53:17+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [changes of the cutoff](2026-12-16-143237-changing-the-cutoff-one-label-at-a-time.md)
at the strict separator in arbitrary rank. For each pair of lists
draw the bipartite graph G of nonzero maps from a negative to a
positive. Write α(G) for the largest size of an independent set and
ν(G) for the largest matching size. An independent set is a semibrick,
so α(G)≤n−1. By the bipartite matching theorem α(G)+ν(G)=|G|,
with |G| counting vertices.

Suppose the next removal is negative U and

    Ext¹(A,U)=0     for every other current negative A.         (1)

At a step with more than one new vertex suppose in addition

    Ext¹(U,U)=0.                                                 (2)

Use the dual convention at a positive removal.

**Theorem.** Conditions (1) and (2), with (2) required only at
branchings, cannot hold at every sufficiently late step. Thus at
infinitely many removals either there is a first extension in
the indicated direction with a different current generator of the
same sign or the removal creates several new vertices and the
removed label has a self-extension.

## The local rule

For each new negative V there is an extension

    0 → U → V → Q → 0,

where Q is a current positive generator and no other current
negative A maps to Q. Indeed Q is a retained positive label
by the change-of-cutoff theorem. If Q is not a generator its
filtration in the new list starts with a negative A, since
it has no nonzero proper positive subobject. Then Ext¹(A,U)≠0
by the injection of Hom(A,Q) into this group since A and V
are different new-list members, by dimension. Thus A cannot
be a surviving negative. Nor can this happen with just one
new negative.

For several new negatives argue by induction over the dimensions
of V. Any such new A is shorter, so is itself an extension
of a generator by U. Consequently Ext¹(A,U) injects into
Ext¹(U,U): the endomorphisms of U already account for the full
one-dimensional extension group from the generator. This contradicts
(2), proving the assertion. The last condition on Q follows again
from (1) by the same injection.

The Q belonging to different V are distinct by uniqueness of the
extension. If there are several V, each Q is isolated in the old
graph. Indeed (2) excludes Hom(U,Q)≠0 by the injective mixed
pullback for the extension from Q to U, or directly by hom(U,V)=1
in the [least-weight theorem](2026-12-29-150802-branches-at-a-predecessor-of-least-weight.md).
This last theorem applies because after the removal V has no proper
retained negative sublabel and U is a proper sublabel of greatest
retained weight immediately before the removal.

## Matchings

Let m count the new negatives, allowing zero. Then

    ν(G_new) = ν(G−U) + m.

Indeed each Q in the local rule is isolated in G−U. Thus a maximum
matching there together with all the edges V→Q attains this size,
and deleting the m new vertices gives the reverse inequality.
Therefore

    α(G_new) = α(G)−1 + ν(G)−ν(G−U).

In particular α cannot increase. If (1) and the stated version of
(2) hold on a tail, α eventually stabilizes. Then each removed
vertex is covered by every maximum matching at the step of its
removal. In particular a vertex isolated at some step must acquire
a neighbor before it is removed. Its first such acquisition comes
when it is the Q in a birth on the opposite side: all maps from a
new V to an old positive P≠Q inject by restriction into Hom(U,P).

## Following an unmatched vertex

Suppose (1) and (2) on a tail as in the theorem and take that tail
shorter so α is constant. Then every maximum matching is perfect.
For a contradiction choose a positive P omitted from a maximum
matching M. Follow an omitted positive through subsequent maximum
matchings, allowing P to change, requiring its future removal
index never to increase.

In fact P cannot itself be removed at the next step because the
removed vertex always occurs in M. Delete from M the edge of the
removed vertex and add all m edges of the new vertices to their
indicated partners. This is a matching since the partners are
isolated after deletion of the old vertex. It is maximum by the
formula for ν. At a positive removal it still omits P, and at a
negative removal U this holds too unless P is the partner for some
new V in

    0 → U → V → P → 0.

In this exceptional case write U→R for the edge deleted from M.
The new matching omits R. Indeed R differs from P, and if there
are several partners they were all isolated before removal of U,
whereas R had the edge from U. If R is removed before P, replace P
by R and continue. Otherwise Ext¹(P,R)=0 by (1) at the future
positive removal of P, since R is still a generator then. Thus
U→R extends to a map V→R, so replace the edge V→P in the new
matching by V→R. This restores the omission of P.

This construction cannot continue indefinitely, since the future
removal index of the omitted vertex stays bounded. It excludes an
omitted positive. The dual proof excludes an omitted negative.

## Perfect matchings

Both sides now have equal size before and after every step.
Thus each removal creates exactly one new vertex. Its partner
has degree one before the removal by the local rule and
perfectness. The removed vertex is therefore matched to this
partner in every maximum matching. Follow a fixed perfect matching
through all subsequent replacements, matching the new vertex to
the same partner. The new vertex is always an extension of the
two previous members of its matched pair. In particular all future
members of each pair have ordinary filtrations by that pair's
two present labels.

There are at least two pairs, by rank n≥3 and generation of the
lattice by the cutoff lists. At some negative removal take a
negative A from another pair. It has no maps to either member of
the pair being changed: this uses the negative semibrick and
the degree-one property of the partner. Thus A has no maps to
any future member of that pair. The dimensions there tend to
infinity since their absolute weights tend to zero. This contradicts
the [fixed-label growth test](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md),
proving the theorem.
