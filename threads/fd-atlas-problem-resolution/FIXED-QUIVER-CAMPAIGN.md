# Fixed-quiver resolution campaign

Date: 2026-09-13T19:31:29+09:00
Agent: /root
Status: released after owner-directed pivot. Tang subsequently refuted [FDA23-042](status/FDA23-042.md).

The owner directed a pivot on 2026-09-13. The active target is maintained
under the [three-turn review mandate](PIVOT-CAMPAIGN.md).
The sections below preserve the fixed-quiver attack and its partial results;
they do not authorize continuing this target as the current campaign.

## Mandate and target

The owner authorized a new autonomous campaign on one precise FD Atlas
question, with an agent-set goal and exclusion of open-ended questions.
The completed FDA23-013 and FDA23-066 campaigns remain complete. No token
budget, manuscript work, or external correspondence was requested.

The initial target is FDA23-042, Atlas Conjecture 13.37, p. 246:
for every finite quiver Q, are the dimensions and finite global dimensions
of its finite-dimensional admissible quotients kQ/I bounded in terms of Q?
Both suprema g(Q) and d(Q) must be finite for a positive resolution.
A counterexample over one field on one fixed quiver suffices.

The goal requires a complete proof or certified refutation produced in
this campaign. A subclass theorem, bounded computation or literature-only
settlement does not complete it. Autonomous pivots to other nonclosed
precise Atlas questions are authorized. Preserve the source exclusion,
the parallel classical pool and separate assignments. Continue through
credible in-scope steps; report exact obstructions rather than treating
partial evidence as resolution.

## Source check and first attack

Happel–Zacharia, *Algebras of finite global dimension*,
arXiv:1209.2093v1, source `Happel-Zacharia-global.tex`, lines 803–836,
defines the bounds and asks the dimension-bound question. Lines
1000–1034 give the quasi-hereditary/global-dimension-two positive cases
and state the remaining monomial problem. Lines 1039–1090 give the
cyclic-rotation obstruction and explain why square-free words alone
do not settle the problem.

The September 13 citation retry obtained all 15 OpenAlex records,
13 after deduplication; Semantic Scholar returned HTTP 429. This is
partial provider coverage. The earlier same-day successful two-provider
query is recorded in the completed global-dimension campaign. The
screened leads do not identify a full settlement.

## First closed stratum

[Claim 18](CLAIMS.md#18-two-vertex-monomial-algebras-of-finite-global-dimension)
closes all two-vertex monomial quotients, allowing arbitrary parallel
arrows and arbitrary initial relation lengths. Finite global dimension
forces quadraticity. The global-dimension bound is the arrow count r;
the algebra-dimension bound is F_(r+3). The proof supplies an explicit
cycle of syzygy summands for every longer minimal relation.

The two-by-two-arrow verification has 14 labelled possibilities and
three symmetry classes, with (dimension,global dimension) equal to
(10,2), (12,3), (13,4). The [record](../../results/fd-atlas-problem-resolution/2026-09-13-two-vertex-monomial.md)
links its reproducible QPA certificate. The field-independent classification
is an agent proof.

The next monomial attack must use at least three vertices. The reversal
of adjacent arrows used in the proof is then no longer composable in
general, so it supplies a concrete boundary for the method. The full
goal remains active and unresolved.

## Three-vertex checkpoint and remaining obstruction

The [doubled-triangle note](notes/2026-09-13-200517-cubic-triangle-and-syzygy-obstructions.md)
closes the restricted cubic stratum with exactly one zero rotation per
basic triangle and no other relations. Over Q, 74 of its 140
finite-dimensional symmetry classes have finite global dimension, with
maximum dimension 149 and maximum global dimension seven. The other
classes are excluded by the graded Euler determinant or explicit syzygy
cycles, not by a resolution cutoff.

A longer-relation quotient on the same quiver has dimension 209, global
dimension six and Loewy length seventeen. It comes from completing an
infinite-dimensional cubic presentation by one relation of length six.
Replacing that relation by its higher powers violates the cyclic-rotation
obstruction. This does not yet supply an unbounded family.

The unresolved gap is a uniform bound on minimal monomial relation lengths
for a fixed quiver, or a family in which those lengths grow while global
dimension remains finite. The three-vertex method now requires interacting
cycles rather than a power of one surviving periodic word. Nonmonomial
quotients remain an independent direction. There is no current certified
unbounded family and no claimed full resolution; the agent-set goal remains
active. The computation manifest and focused 209-dimensional verifier are
linked from the note.

## Uniform bounds beyond two vertices

[Claims 19 and 20](CLAIMS.md#19-trace-bounds-for-cycles-with-one-multiple-edge)
replace the monomial restriction by a trace argument for cycles with only
one multiple edge. They give a field-independent radical-power bound for
arbitrary, possibly inhomogeneous relations, and extend it along the
strongly connected components. A separate graph argument bounds every
monomial quotient of the (2,2,1) directed triangle, with no relation-length
cutoff. These are proper classes of the full target.

The next unresolved local cases include nonmonomial relations on (2,2,1),
monomial relations on (2,3,1) or (2,2,2), and strongly connected quivers
whose underlying graph is not a cycle. The two-edge monomial proof relies
on the fact that a directed subgraph of K_(2,2) without opposite edges has
at most one cycle, which is then deterministic. Larger bipartite graphs
can have interacting cycles, so that argument does not supply a bound there.
The active goal is unchanged and no exact Atlas resolution is claimed.

## A uniform obstruction to the trace-only route

[Claim 21](CLAIMS.md#21-cyclic-trace-vanishing-does-not-bound-dimension-on-a-fixed-quiver)
constructs monomial algebras on one five-vertex ten-arrow quiver with
unbounded Loewy lengths and dimensions, all satisfying A/[A,A]≅k^5.
It uses Badkobeh–Ochem's infinite conjugacy-avoiding word and answers
the auxiliary sufficiency question in Happel–Zacharia negatively.
An explicit cycle of four principal-ideal syzygy summands excludes every
member with Loewy length at least four; separate short cycles exclude
the first two members. Thus no member has finite global dimension.

The trace-only route has a proved obstruction in the full fixed-quiver
scope. A finite-global-dimension construction must avoid this local
syzygy pattern. The [proof and verification](notes/2026-09-13-204815-unbounded-monomial-algebras-with-trivial-positive-trace.md)
record the exact pattern. At that checkpoint FDA23-042 was unresolved and the Atlas total was 13 of 70.

## Nonmonomial four-arrow closure

[Claim 22](CLAIMS.md#22-sharp-trace-bounds-for-the-two-vertex-four-arrow-quiver)
proves a sharp dimension bound 20 and radical-power bound seven for
all trace-trivial admissible quotients on the two-vertex quiver with
two arrows each way. The proof permits arbitrary inhomogeneous relations
and every field. Quadratic complementary relation spaces either force
dimension at most 16 or produce one periodic path algebra; in the latter
case a filtered trace argument forces a nonzero quartic initial relation.

This closes d(Q) and g(Q) for that entire quiver. The computation checks
all 802 complementary quadratic pairs over F₂ and the sharp witness
over Q; the field-independent statement has a separate proof. The
[note](notes/2026-09-13-210728-four-arrow-trace-bound.md) records both.
The unrestricted Atlas goal remains active. Further constructions must
use larger arrow spaces on two vertices or untreated larger quivers.
