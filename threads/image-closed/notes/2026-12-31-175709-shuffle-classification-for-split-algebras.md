# The shuffle property for split representation-finite algebras

Date: 2026-12-31T17:57:09+09:00
Agent: Codex (constructing agent)
Status: proved/agent, not independently audited or owner-checked.
The Dynkin input includes earlier certified GF(2) computations.

## Classification

For a representation-finite algebra, SH means that every full deletion
order preserving image closure can be colored Q and S so each colored
subword separately deletes from the original category preserving quotient
or submodule closure respectively. Over **any** field the split basic
connected algebras with SH are precisely

* k[t]/(t^m), m≥1,
* the path algebras of A₂, every orientation of A₃, alternating A₄,
  and source or sink D₄,
* the linearly oriented A₃ with its length-two path killed.

The property is categorical and componentwise. Thus use the basic
representative and take products for the general split case.

## Dynkin and general tests

All three closure operators are determined by the marked valued AR
graph by [op-invariance:32](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md),
since image closure is the intersection of Gen and Cogen. So are the
words, their feasible colorings, and all shortest obstruction lengths.
Ordinary Dynkin quivers have the same marked AR graph over every field
by the projective slice and ordinary reflection construction. Therefore
the [Dynkin classification and boundary certificates](2026-07-20-181407-quotient-descent-dynkin-shuffle.md)
of Claim 50 apply verbatim over every field. No extension of scalars
on arbitrary modules or preservation of matrix ranks is assumed.

Use quotient descent from the same note. To disprove SH we may kill
vertices, arrows and all paths of length two. In each such quotient
a simple S_v may be deleted on the Q side exactly when all nonsimples
having v in the top have been deleted on that side. The dual test uses
the socle. For an image deletion either test on the entire previous
history suffices. These tests follow from the fact that a single
nonzero map to or from a simple is epic or monic respectively. Every
image-feasible prefix extends to a full word by the finite convex
geometry property.

Write ab for the length-two arrow module on a→b. The following small
quotients use the [separated-quiver dictionary](2026-07-13-0100-claude-transport-theorem-rad2zero-classification.md).
Isolated edges give just the arrow modules as nonsimples. Two edges
sharing a head or tail give those two modules and the three-vertex
fork W, with both maps identity in separated coordinates. In these
quotients all nonsimples can be deleted in any order for image closure:
they are projective or injective on the separated side and simples
cannot help generate or cogenerate them. Here an isolated edge refers
to the separated graph.

## Obstructions

1. For a pair of opposite arrows a⇄b with radical square zero, delete
   ab, S_a, S_b, ba. The first simple needs Q because ba remains, the
   second needs S for the same reason. Thus ab needs both colors.
   This gives four indecomposables, correcting the earlier smallest
   known size of five. For a directed chain x→a→b→y with radical
   square zero, the same prefix ab, S_a, S_b works since xa and by
   remain. This includes the triangle x=y.
2. For u→v with a loop at v, the nonsimples are uv, the loop module L,
   and W with top u,v and socle v. Delete W, L, S_v. Since uv⊕L
   surjects onto W, W must be S. But S_v needs Q because uv is still
   present, and this requires W to have been Q. The opposite case
   follows by duality.
3. For a→b←d and b→c with distinct vertices, delete ab, db, W, S_b.
   The inclusion ab→W forces ab to be Q. But bc remains, so S_b
   needs S, requiring ab to have been S.
4. For a→b→c and a→d, with d distinct from a,b but possibly equal
   to c, delete W, ab, S_b. The embedding W→ab⊕ad forces W to be Q.
   Now bc remains, so S_b needs S, requiring W to have been S.

In each case the displayed simple deletions are legal in the whole
history by the top or socle test. In (3) and (4) the edge bc is
isolated after separation. Opposites give the reversed obstructions.

## Exhaustion and positive cases

A split basic representation-finite algebra has no parallel arrows,
including parallel loops: the radical-square-zero quotient would have a
Kronecker component after separation. A single vertex therefore gives
a truncated polynomial algebra. Its indecomposables form a chain under
both generation and cogeneration, so SH holds. Otherwise (2) excludes
loops and (1) excludes opposite arrows.

Suppose a→b→c occurs. An extra edge entering a or leaving c gives
(1), including the possible closing edge. A second edge entering or
leaving b gives (3) or its opposite, with repeated endpoints already
excluded by (1). A second edge leaving a or entering c gives (4) or
its opposite. By connectedness the whole quiver is the directed
three-vertex path. Either it is hereditary or the two-step path is
zero. In the latter case color S_a by S, S_c by Q, ab by S and bc
by Q. When S_b occurs, at least one of ab,bc has already appeared
or image closure fails. Use S if ab is earlier and Q otherwise.
Both arrow modules are projective-injective. This coloring works for
every word.

If no such path occurs, all vertices are sources or sinks. There are
no possible admissible relations and the algebra is hereditary of
Dynkin type. The Dynkin test above finishes the proof.

For clarity, four indecomposables are minimal even among arbitrary
representation-finite Artin algebras failing SH. At most three classes
leave only the following connected cases. With one simple, nonzero
modules have that simple as quotient and submodule. If there are
exactly two nonsimples X,Y, order them by length. Any proper
indecomposable nonsimple subquotient of Y must be the shorter X.
The first nonsimple deleted can always be colored on a legal side.
A simple cannot be deleted before both nonsimples, and the second
nonsimple can take the same color once the first has gone, as simples
cannot generate or cogenerate a nonsimple indecomposable. The simple
then takes that color too. With two simples and one nonsimple, the
latter is a length-two extension across the two vertices (there must
be a connecting arrow). Every object is projective or injective and
the head simple can always use S, the socle simple Q. The remaining
cases are semisimple or products of smaller blocks.
