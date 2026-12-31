Date: 2026-12-31T18:37:56+09:00
Agent: Codex (lead, constructing argument)
Status: proved/agent. No independent audit or owner check.

# Quotient-minimal obstructions to supersolvability without loops

The lollipop quotient converse in Claim 36 is false. In fact there
are quotient-minimal obstructions with arbitrarily many vertices and
radical cube zero. The argument extends the uniserial description in
[trace-top-peck:15–16](../../trace-top-peck/notes/2026-12-31-180926-lollipop-symmetric-chains.md).

## An exact classification in the family

Work over any field with right modules and paths in travel order. Start
with a consistently oriented path or an oriented cycle of c vertices
(including the loop case), with an admissible monomial ideal. At each
member e of a set B of marked vertices add one new source x_e with one
arrow a_e : x_e → e. Kill every length-two path starting with a_e.
Write L_e for the greatest number of vertices counted with repetitions
in a surviving path of the original algebra ending at e. Thus a path
of length j counts j+1. These algebras are representation-finite.

On a path, or with B empty, the quotient-closure lattice is supersolvable.
On a cycle with B nonempty write d_e for the positive forward distance
from the previous mark to e, using c for a single mark. Then

    L_Q is nonsupersolvable  ⇔  L_e ≥ d_e + 2 for every mark e.       (1)

For example, on a two-cycle with both vertices marked take all cyclic
paths of length three zero, with the two new arrows killed on continuation.
Then L_e = 3 at both marks and (1) applies. This algebra has no loops
and no lollipop quotient. Indeed the Ext quiver of any quotient is a
subquiver on surviving simples with possibly fewer arrows, since
inflation injects Ext¹ between simples. This argument even excludes
quotients Morita equivalent to a lollipop.

## Indecomposables and dependencies

The old indecomposables are the uniserial intervals J(s,e) running along
a surviving path. Use integer coordinates upstairs on a cycle, identifying
simultaneous translations of the endpoints by c. In particular length
is e−s+1. These are all old indecomposables by the serial decomposition,
or directly by homogeneous Jordan chains for the nilpotent sum of the
arrows. For the latter construction, filter its kernel by intersection
with successive images. Take a homogeneous basis adapted to this flag,
lift each vector as far back as its filtration degree permits and take
the resulting chains. The chains are independent by applying the highest
remaining power to a relation and exhaust the dimension by rank-nullity.
The monomial relations exclude precisely the nonsurviving intervals.

There are also the new source simples and, for every interval ending at
a mark e, W(s,e) obtained by adjoining a one-dimensional space at x_e
mapping onto the socle. Each has simple socle and is indecomposable.
To prove completeness, split off the kernels of the new arrows and
restrict to the old algebra. At each e the image of a_e is a subspace
of the socle there. Automorphisms induce the entire stabilizer of the
length flag on this socle. Indeed a shorter interval with this endpoint
embeds as the terminal segment of a longer one, giving every permitted
matrix entry. An endomorphism lifting an invertible socle map has zero
kernel, and different endpoints may be treated independently. Bases
adapted to the flag and the subspace diagonalize all new images into
individual block socles. This proves the list and finiteness.

Use edges from members of a minimal generating set **to** its absent
target, as in [the criterion](2026-07-13-0455-claude-uc-circ-and-ss-characterization.md)
with the order reversed and singleton implications included. Acyclicity
is equivalent to supersolvability, since the reverse of a topological
order places every target before every member, giving closed compatible
prefixes. Conversely a maximal chain of compatible prefixes has exactly
these precedences.

Generation can be tested on tops. The source simples are sinks and the
length-one W's are projective, hence have no incoming edges from other
objects. A map hitting the old top of an interval must be epic on its
old part, so its source has the same start and at least the target
length. From a W to an old J it must kill the socle, so the inequality
is strict. From a W to a distinct W it is also strict, since equality
would identify the intervals and their unique marks. A map to W hitting
the new source must come from another W with the same endpoint, nonzero
on the old socle, hence strictly shorter for distinct objects. These
conditions are attained by interval projections and suffix inclusions.
Every team member must contribute on the top by minimality.

Thus, ignoring the source simples, an edge either moves the end strictly
left with fixed start, keeps both endpoints when J maps to W, or moves
the start strictly left with fixed end between W's. Every directed
cycle must include the third kind, and a path admits no such cycle.
Between W's of lengths at least two every strict prefix shortening
ending at a mark gives a genuine edge to the shorter W, with the
length-one W at the target end supplying its source top. Every strict
suffix extension at a common mark gives an edge to the longer W with
the corresponding old J supplying its old top. Each two-member team
is minimal, since the two different top components are needed and one
member alone cannot hit both.

## The gap condition

If all inequalities in (1) hold, start at the length-two W ending at e.
Extend it to the W of length d_e+2 ending at e, then shorten to its
length-two prefix ending at the preceding mark. These two edges repeated
around the cycle give a directed cycle.

Conversely lift a directed cycle to the integer line. Both endpoints
are nonincreasing and must return translated by the same strictly
negative multiple of c. Read just the W's in this cycle, all of length
at least two. Between successive W's a decreasing end has fixed start,
possibly passing through old J's. Such a step from end e to end b<e
exhibits a surviving interval containing [b−1,e]. Consequently for
every pair of consecutive marks t<u between b and e inclusive the
interval [t−1,u] survives. The decreasing steps cover a whole period.
This proves every required inequality.

## Minimal quotients

For a cycle and nonempty B retain precisely the cyclic subpaths of
[t−1,u] for consecutive lifted marks t<u, as well as all new arrows
and trivial paths. This defines an admissible quotient of every member
satisfying (1). The indicated paths are exactly the maximal cyclic
paths, with distinct endpoints modulo c. They cover all old arrows.
At a mark u the longest interval ending there has length d_u+2, since
a later maximal path starts at u−1 or later. Thus (1) holds.

Every nonzero ideal of this smaller algebra contains a maximal path
or a new arrow. Indeed choose a nonzero element of the ideal killed
on both sides by the radical by taking a last nonzero product of radical
powers with the ideal. In a monomial algebra it is a combination of
unextendible paths, since concatenation by a fixed arrow has no collisions
among surviving paths. Here these are exactly the listed maximal paths
and the new arrows. Multiplying by endpoint idempotents isolates one,
since the ordered endpoint pairs are distinct.

Killing a maximal path breaks the corresponding inequality. Killing a
new arrow isolates its source and removes its mark, either leaving none
or strictly increasing the required gap at the next mark without changing
the available length there. The isolated simple adds an independent
one-point factor and no dependency cycle. Each single deletion therefore
gives a supersolvable lattice, and all further quotients do so by
[Claim 33](2026-07-13-0430-claude-theorem-qf-quotient-functoriality.md).
This proves quotient minimality. With all vertices marked and c ≥ 2
one obtains the asserted unbounded family of loopless radical-cube-zero
obstructions.

## Canonical implications

The lollipop implication survives. Its converse fails even within the
family (1), whose obstructions include the ordinary length-three
lollipop at c = 1. No finite list of fixed quotient algebras detects
nonsupersolvability for all representation-finite algebras.
