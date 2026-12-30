# Field-independent completion and the branching obstruction

Date: 2026-09-11T14:38:07+09:00
Agent: /root
Status: proved/agent, using the certified rank-four computation

## Statements

For a fixed representation-finite string presentation (Q,I), the bijection
between indecomposable modules over different fields given by their strings
identifies the simplicial complexes of completable signed brick sets.
Consequently pairwise 2-simple minded completion is independent of the field.

Let A=kQ/I be a tau-tilting finite gentle algebra over any field. Form the
simple undirected graph G by deleting loops, forgetting arrow directions,
and retaining one edge between each pair of adjacent distinct vertices.
If A has pairwise 2-simple minded completion, every vertex of G has degree
at most two. More explicitly, any vertex with three distinct neighbours
gives a pairwise-completable, noncompletable triple supported on that vertex
and those three neighbours. Each connected component of G must therefore
be a path, a cycle, or an isolated vertex.

This is a necessary condition for the recorded Hanson–Igusa classification,
union allocation 50. It is not sufficient and does not complete the active
three-source goal. The field-independent rank-four census has 139 passing
and 129 failing presentation orbits; every failure has a triple witness.

## Field transfer

The [previous field-transfer proof](2026-09-11-142329-quadratic-string-wide-lattices-and-field-transfer.md#field-independence-of-finite-string-wide-lattices)
establishes that the complete string catalog and its Hom dimensions are
independent of the field. Its exact Butler–Ringel source and arbitrary-field
classification are retained there and in the linked g-fan note. For clarity,
the reason for Hom independence is the partial-permutation form of the
standard string arrow matrices: the scalar equations defining a morphism
only identify two unknowns or force an unknown to vanish. No arbitrary
integral-matrix rank assertion is involved. String modules are absolutely
indecomposable, so their endomorphism residue field is k. A string is a
brick precisely when its endomorphism space has dimension one. Thus the
brick sublist also transfers.

The Hom-zero matrix on all indecomposables determines the torsion classes
as the fixed subsets of X -> left-perpendicular(right-perpendicular(X)).
It also determines their inclusion order and every cover U<T. The unique
brick in T intersect U-perpendicular is the label of that cover. At each
torsion class, the incoming labels and the shifted outgoing labels give
its 2-simple minded collection. These are the same standard finite torsion
and brick-label correspondences used in the
[original census](2026-09-11-102953-gentle-completion-wide-embeddings-and-rank-four.md#complete-rank-four-computation-over-f5).
All the data in this construction are preserved by the string bijection.
It therefore identifies every full collection, and hence every signed
brick set contained in a collection. This proves the first statement.
It does not require transport of ordinary Ext groups or of a derived
category between the fields.

Vertex permutations plainly preserve completion. For the opposite
algebra, vector-space duality combined with the shift by one exchanges
positive and negative bricks and takes 2-simple minded collections to
2-simple minded collections. Thus passage to the opposite also preserves
the property and the size of a minimal noncompletable set. This justifies
the original presentation orbits under both operations in every field.

## The finite branching check

The original complete catalog covers 268 representation-finite gentle
presentations with four vertices, including loops and two-cycles.
The [original manifest](../../../results/brick-conjectures/gentle-rank-four-completion.md)
retains all connected presentations, their outcomes and witnesses.
It computed QPA Hom spaces over F5 and used the certified support-tau-tilting
fans to recover the torsion covers and full collections.

The present replay reconstructs every torsion class and full collection
directly from the saved complete Hom table, using perpendicular closure.
It agrees with the original facets in all 268 cases, and checks each
branching witness against the entire facet list. This is a different
reconstruction from the same certified Hom input, not an independent
algebra engine. Its exact degree counts are:

| Maximum degree in G | Passing | Failing |
|---|---:|---:|
| 0 | 5 | 0 |
| 1 | 31 | 0 |
| 2 | 103 | 49 |
| 3 | 0 | 80 |

For each of the eighty branching presentations the output retains a
three-object witness, a full collection containing each of its three
pairs, and verification that no full collection contains the triple.
The [replay manifest](../../../results/brick-conjectures/gentle-completion-branching.md)
gives the command, dependencies and machine-readable output. The finite
calculation remains a computation over F5; the preceding proof transfers
its outcomes and witnesses to every field.

## Reduction in arbitrary rank

Suppose v has distinct neighbours x,y,z in G. Delete every other vertex
and write B=A/AeA for the resulting four-vertex algebra. Its quiver is the
full subquiver on {v,x,y,z}, with the inherited quadratic zero relations.
It is gentle: deleting arrows preserves each of the defining upper bounds
on incoming/outgoing arrows and permitted/forbidden continuations.
It is tau-tilting finite since its bricks embed among those of A.

Gentle tau-tilting finiteness is equivalent to representation finiteness,
as stated in Hanson–Igusa, *Pairwise Compatibility for 2-Simple Minded
Collections*, arXiv:1904.03166v5, source
`Pairwise_Compatibility_for_2-Simple_Minded_Collections.tex`, lines 305–307,
citing Plamondon's Theorem 1.1. The same source's field convention is at
line 168. Hence B occurs in the complete rank-four finite gentle catalog,
up to vertex permutation and opposite. It has degree three at v, so it
is one of the eighty failures. Field transfer gives a failed triple over k.

The inclusion mod B -> mod A has a wide essential image: taking an
idempotent component is exact, so modules supported on these four vertices
are closed under kernels, cokernels and extensions. By
[Claim 30](../CLAIMS.md#30-wide-embeddings-preserve-and-reflect-semibrick-pair-completion),
it preserves and reflects completion and pairwise completion. Thus the
triple is still pairwise-completable and noncompletable over A. This proves
the necessary condition and the asserted support bound. The argument also
covers vertices with four distinct neighbours by choosing any three.

The necessary condition is strictly weaker than the classification: the
forty-nine failed rank-four cases of degree two remain obstructions.
In particular cases 9 and 10 have the same underlying path and the same
quiver, but adding the zero path 1->2->3 changes failure to success.
No sufficiency assertion follows from eliminating branching or even from
excluding every failed four-vertex deletion. The relation-dependent path
and cycle cases remain the next structural boundary.

## Campaign and source checks

This continuation first screened AUS-036 using the local Auslander–Smalø
source. No new allocation, theorem or resolution was obtained from that
screen. The existing gentle allocation then supplied the result above.
The exact Hanson–Igusa source was reread. A focused current public search
still returned the published no-loops/no-two-cycles theorem and the
previously seen follow-ups; this is not a publication-priority certificate.
The present proof audit is by the authoring agent, not the owner.

## Canonical implications

Strengthen Claim 31 to the field-independent completion complex, the
all-field rank-four census, and the arbitrary-rank branching obstruction.
Claim 30 remains an independent transport theorem. Allocation 50 remains
open; allocation 54 retains the preceding quadratic-string Boolean result.
The goal stays active with free pivots among the previously recorded
Auslander, ARS and brick questions. No allocation or resolution is added,
and no mathematical computation is left running.
