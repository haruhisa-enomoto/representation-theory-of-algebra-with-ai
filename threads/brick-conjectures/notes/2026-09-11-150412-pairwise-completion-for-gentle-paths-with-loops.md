# Pairwise completion for gentle paths with loops

Date: 2026-09-11T15:04:12+09:00
Agent: /root
Status: proved/agent, using checked literature and the certified local obstructions

## Exact classification

Let A=kQ/I be a tau-tilting finite gentle algebra over any field. Suppose
Q is obtained by orienting the edges of a path and adding at most one
loop at each chosen vertex. In particular, there are no oriented two-cycles.
Call a vertex internal if it has two distinct neighbours on the path.

Then A has pairwise 2-simple minded completion if and only if the following
local condition holds:

> For every internal vertex v with a loop, each internal neighbour u of v
> is loopless, has one incoming and one outgoing arrow, and the composition
> of those two arrows is zero in A.

There is no extra condition at a neighbouring endpoint. Equivalently,
every internal neighbour of an internal loop is a separating zero node
of the kind covered by Claim 37. In rank at most three the condition is
empty and every algebra in the stated finite gentle family has the property.

The criterion is valid in arbitrary rank and over every field. It closes
the path-without-two-cycles part of the recorded Hanson–Igusa classification,
allocation 50. The full problem also includes two-cycles and underlying
cycles. It remains open, so this theorem does not complete the campaign goal.

## Completion is determined by the finite torsion lattice

We first record the transport used for the endpoint-loop family. If A and B
are tau-tilting finite finite-dimensional algebras, an isomorphism
tors A -> tors B identifies their simplicial complexes of completable
signed brick sets. The algebras may be over different fields.

Indeed, brick labels of Hasse edges are intrinsic to the lattice.
Demonet–Iyama–Reading–Reiten–Thomas, *Lattice theory of torsion classes*,
arXiv:1711.01785v2, `source/arxiv-source.tex`, lines 1534–1543, identify
brick labelling with join-irreducible labelling; equivalently, two edges
have the same brick label precisely when they are forcing equivalent.
A lattice isomorphism therefore gives a bijection of brick labels and
preserves each labelled cover. At any torsion class the incoming labels
and shifted outgoing labels form its 2-simple minded collection, by the
finite torsion/collection correspondence used in Claims 30–31. Thus the
isomorphism preserves all full collections and all their subsets.
Pairwise completion, or flagness of this complex, follows on one side
exactly when it holds on the other. An order anti-isomorphism also
preserves the property, after interchanging the two signs.

This argument uses the labelled finite torsion lattice, recovered
intrinsically from its order. An undirected exchange-graph isomorphism
alone would not establish the assertion.

## The endpoint-loop family

An arbitrarily oriented path with one loop x at an endpoint and only the
relation x²=0 has pairwise completion, in every rank and over every field.
Here is a literature-based proof supplying the base family for the new
classification.

For n>=2, take the finite Dynkin Cartan matrix with diagonal entries 2,
first off-diagonal pair C_12=-1, C_21=-2, and all other neighbouring
off-diagonal entries -1. Its symmetrizer is D=diag(2,1,...,1). Choose the
orientation of its path to agree with Q. The GLS algebra H(C,D,orientation)
is exactly the displayed endpoint-loop algebra. In the defining relations,
all loops except the first vanish; the remaining loop squares to zero.
The commutation relation on the first edge contains x² on one side and
a vanishing loop on the other, so imposes no additional relation.
The commutation relations on the other edges also vanish identically.

The checked source is Yasuaki Gyoda, *Lattice structure in cluster algebra
of finite type and non-simply-laced Ingalls-Thomas bijection*,
[arXiv:2211.08935v6](https://arxiv.org/abs/2211.08935v6), revised August 14,
2024. Exact local source: `references/items/arxiv/2211.08935v6/source/main.tex`.
Lines 757–769 give the GLS presentation, 824–827 give tau-tilting finiteness,
and 1561–1564 identify its torsion lattice with the corresponding Cambrian
lattice. The field/right-module convention is at line 684. The lattice
conclusion, rather than only the earlier exchange-graph statement, is used.

That Cambrian lattice is also the torsion lattice of a representation-finite
hereditary species of the same oriented Dynkin type. For an exact primary
source locator in the local collection, Markus Kleinau, *Cambrian lattices
are fractionally Calabi-Yau via 2-cluster combinatorics*,
arXiv:2603.23354v1, `source/main.tex`, lines 240–241 and 405–411, explicitly
uses arbitrary representation-finite hereditary algebras and states this
identification. The non-simply-laced scope matters here; an ADE-only
path-algebra assertion would not suffice.

Representation-finite hereditary algebras have pairwise completion by
Hanson–Igusa, arXiv:1904.03166v5,
`Pairwise_Compatibility_for_2-Simple_Minded_Collections.tex`, lines 540–548.
The torsion-lattice transport therefore gives the endpoint-loop assertion.
One can apply the cited GLS theorem over C and then use Claim 31 to transfer
to every field: this endpoint-loop presentation is representation finite,
because a string can visit the sole loop at most once and its two path
segments have bounded length. This also avoids relying on an unproved
change-of-field assertion for arbitrary GLS algebras. Rank one is immediate
from the two-element torsion lattice of k[x]/(x²).

These are checked literature ingredients and their corollary, not a new
standalone campaign resolution. The neighboring sources' questions have
not been added to the pool. Geiß–Leclerc–Schröer's *Rigid modules and Schur
roots*, arXiv:1812.09663v2, was also fetched during the check. Its Theorem
1.1 describes exchange graphs; the proof here uses Gyoda's lattice theorem
to retain the orientation information that completion needs.

## The local obstruction

The complete rank-four finite gentle catalog from Claim 31 contains 22
presentations whose simple underlying graph is a path and which have no
two-cycles. Twenty pass and two fail, up to vertex permutation and opposite.
For all 22 presentations, the criterion in the theorem agrees exactly with
the certified completion outcome.

The two failed representatives are as follows; all unlisted composable
paths of length two survive unless forced by the displayed relations.

1. Case 96: arrows u->v->w->z and a loop x at v, with x²=0 and the path
   u->v->w zero. The path v->w->z is nonzero. The offending neighbour is w.
2. Case 106: arrows z<-u->v->w and a loop x at v, with x²=0 and the path
   u->v->w zero. The offending neighbour u is a source rather than a zero node.

The original certificate supplies a pairwise-completable noncompletable
triple in each case. Claim 31 transfers these witnesses to every field.
The [local verification](../../../results/brick-conjectures/gentle-path-completion.md)
checks the criterion and the complete finite scope. In a passing rank-four
case, an internal loop with an internal neighbour occurs only in source
cases 70 and 95, after the catalog's identifications; in each incidence
the neighbour is a separating zero node. The computation checks the
condition invariantly, rather than relying on a particular drawing or
choice of labels.

Suppose now that A has pairwise completion, and v is an internal loop
with an internal neighbour u. Keep v, its two neighbours, and the other
neighbour of u. These are four consecutive vertices. Vertex deletion
gives another tau-tilting finite gentle algebra whose completion property
follows from Claim 30. Gentle tau-tilting finiteness is representation
finiteness, so it belongs to the checked rank-four catalog. The finite
criterion forces u to be a loopless zero node. This proves necessity in
arbitrary rank. A violation supplies one of the local failed quotients,
and its triple remains a failure in A by wide transport.

## Sufficiency by cutting the path

Assume the stated local condition. We use induction on the number n of
vertices. For n<=3, adjoining isolated vertices produces a disconnected
rank-four finite gentle algebra. Every such presentation passes the
all-field census of Claim 31, and Claim 30 gives the assertion for A.

Suppose n>=4 and there is an internal loop at v. At least one neighbour u
of v is internal. By the condition, u is loopless with one incoming and
one outgoing arrow and their product is zero. Cut the path at u, keeping
u as an endpoint on both sides. The two restricted algebras reconstruct
A by the gluing in Claim 37. Each is tau-tilting finite by vertex deletion.
The local condition is inherited by both smaller paths: internal loop
vertices and their internal neighbours there were internal before the
cut, and the relevant relations are unchanged. Induction and Claim 37
prove pairwise completion for A.

It remains to treat paths with loops only at endpoints. If a quadratic
zero relation involves two nonloop arrows, its middle vertex is a
separating zero node. Cutting there again reduces to smaller paths and
the induction applies.

Otherwise there are no zero relations except loop squares. Indeed the
gentle conditions prevent an additional zero composition between an
endpoint loop and its incident arrow: that loop already has its square
as its unique forbidden continuation or predecessor. With no loops,
A is hereditary of type A. With one loop, it is the endpoint-loop
family proved above.

Two endpoint loops with no intervening zero relation are impossible under
tau-tilting finiteness. If x and y are the loops and p is the signed string
along the path from the first endpoint to the second, then

    x p y p^{-1}

and all its powers are legal strings. Neither cancellation nor a loop
square occurs at a join, and all other quadratic compositions are
permitted. The word is cyclic, so yields arbitrarily long strings and
representation infiniteness, contrary to finite gentle type. This
exhausts the remaining cases and completes the induction.

## Audit and campaign boundary

The proof separates the lattice isomorphism from an undirected exchange
graph, uses hereditary species rather than only split Dynkin quivers,
checks the GLS endpoint-loop presentation explicitly, and retains
representation finiteness for the all-field string transfer. The local
finite classification is used only on the four consecutive vertices in
the necessity argument. The sufficiency argument has no rank cutoff.
The proof audit is by the authoring agent, not the owner. No publication
priority is asserted for this criterion or its literature-based ingredients.

The source catalog was checked before fetching the versioned sources.
All downloaded material remains in the ignored reference workspace and
was catalogued by the repository helper. No PDF extraction or new QPA
calculation was needed. The replay's output is
`data/brick-conjectures/gentle-path-completion.verification.json`.

## Canonical implications

Record the exact all-rank path criterion as Claim 38. Keep Claims 30,
31 and 37 as independent transport and reduction results. Allocation 50
remains open for paths with two-cycles and for underlying cycles with
loops or two-cycles. The owner retains free pivots among the recorded
Auslander, ARS and brick pools, with all exclusions intact. No new
allocation or full resolution is counted, and the goal remains active.
