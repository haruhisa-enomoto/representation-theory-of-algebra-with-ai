# A four-vertex classification of gentle pairwise completion

Date: 2026-09-11T15:45:26+09:00
Agent: /root
Status: proved/agent; proof audited by the authoring agent, not owner-checked

## The classification

Let A=kQ/I be a tau-tilting finite gentle algebra over any field. Loops
and oriented two-cycles are allowed. Then A has pairwise 2-simple minded
completion if and only if every vertex-deletion quotient supported on at
most four vertices has that property. All such algebras on at most three
vertices have the property.

Equivalently, there is an explicit forbidden list F of 129 four-vertex
bound-quiver presentations: A has pairwise completion if and only if none
of its four-vertex quotients is isomorphic, up to vertex permutation and
opposite presentation, to a member of F. The list is the 129 failed
presentations in the complete 268-case rank-four certificate of Claim 31.
The [classification manifest](../../../results/brick-conjectures/gentle-four-vertex-classification.md)
and its machine-readable output give every arrow and zero relation in F.
Thus the test involves only finite patterns in the bound quiver of A;
it requires no module calculation in the rank of A.

The theorem is in arbitrary rank. Its sufficiency is an induction proved
below, not an extrapolation from the finite certificate. It answers the
full recorded Hanson–Igusa gentle classification question, allocation 50.

Pairwise completion means that a semibrick pair completes to a 2-simple
minded collection whenever each of its two-object subsets completes.
Equivalently the complex Delta_A of completable signed brick sets is flag.
We write X+ for X and X- for X[1], use right modules, and compose paths
in traversal order. Every assertion below is over the stated arbitrary
field, with no algebraic-closure assumption.

## Reduction at a zero node

Here is the new general reduction. Let A=kQ/I be a finite-dimensional
bound-quiver algebra and v a loopless vertex such that every length-two
path through v is zero in A. Let J_in and J_out be the ideals generated
by the arrows entering and leaving v, respectively, and put

    B=A/J_in,   C=A/J_out,   D=A/Ae_vA.

Then A is tau-tilting finite if and only if B and C are. In this finite
case A has pairwise completion if and only if B and C do. No gentleness,
representation-finiteness or separation assumption is needed. A source
or sink is allowed; for an inductive reduction we choose v with both an
incoming and an outgoing arrow, so both quotients delete an arrow.

This theorem strictly extends the separating-node and independent-node
gluing results. In particular, it applies to the leaf of an endpoint
two-cycle when the composition through that leaf is zero, even though
deleting the leaf does not separate the two incident arrows.

### Bricks and the two parts of the torsion lattice

Write S for the simple at v. For a representation M, let V be the sum
of the incoming images in M_v and K the common kernel of its outgoing
maps. We have V contained in K. Every linear map M_v/V -> K defines an
endomorphism of M supported only at v. If M is a brick other than S,
such an endomorphism must be zero: a nonzero one cannot be invertible
since M has a nonzero component elsewhere.

Consequently either V=M_v or K=0. In the first case all outgoing maps
are zero; in the second all incoming maps are zero. Every brick of A
therefore belongs to B or C. Conversely inflation preserves endomorphism
rings. The common bricks are the bricks of D and S, because killing
both sets of arrows isolates v. The brick-finiteness criterion now proves
the tau-tilting finiteness equivalence.

A torsion class is determined by its bricks. One direct argument is
induction on module length: if a module in a torsion class is not a brick,
a nonzero noninvertible endomorphism expresses it as an extension of its
image and cokernel, both shorter quotients in the same torsion class.
Continuing yields a filtration by bricks in that class.

There are order isomorphisms, given by restriction,

    {T in tors A: S in T}     -> {U in tors B: S in U},             (1)
    {T in tors A: S not in T} -> {W in tors C: S not in W}.         (2)

To prove (1), note that S is simple injective in B and simple projective
in C. Every C-module M has an exact sequence

    0 -> S^(dim M_v) -> M -> X -> 0,    X in mod D.

When S belongs to T, membership of M in T is equivalent to membership
of X. Thus the B-restriction determines every C-brick and hence T.
Conversely, any torsion class U of B lifts to Tors_A(U), and restriction
of this lift is exactly U. Indeed the ambient left perpendicular of the
B-torsion-free class U-perpendicular contains U and has B-restriction U.
This bounds the generated class from above. The lift contains S whenever
U does. The membership description also proves order preservation by
the inverse, establishing (1).

For (2), every B-module with nonzero v-component has S as a quotient,
since v is a source in B. A torsion class missing S therefore contains
no B-brick outside D. Its C-restriction determines it. The generated lift
Tors_A(W) of a C-torsion class missing S still misses S: all its generators
are left Hom-orthogonal to S, and that perpendicular is a torsion class.
The same restriction argument proves (2), including its order assertion.

### Covers and full collections

Covers that do not change S-membership correspond under (1) or (2).
They retain their brick labels. For the part containing S, a C-brick
outside B cannot label a cover: it has a nonzero submodule S, whereas S
already belongs to the lower torsion class. Thus the global label lies
in B and is its unique local cover label. For the part missing S, every
brick in the upper class belongs to C, giving the analogous conclusion.

We also check the covers changing S-membership; their label is S. Fix T
containing S and put T^-=T intersect left-perpendicular(S), the largest
torsion class inside T missing S. Its B-restriction is

    U^-=U intersect left-perpendicular(S),   U=T intersect mod B.

Restriction induces an isomorphism of intervals [T^-,T] -> [U^-,U].
Here is the needed boundary check. Every C-brick other than S has no
quotient S, so all such bricks of T already belong to T^-. A class U'
between U^- and U that contains S has the same D-restriction as U, since
all D-modules are left orthogonal to S. Its lift under (1) therefore
contains exactly the same C-bricks of T, and contains T^-. The only
class in either interval missing S is its lower endpoint. This proves
the interval assertion. In particular an incoming S-cover at T occurs
exactly when it occurs at U. Duality gives the corresponding statement
for outgoing S-covers in (2).

Under the standard finite torsion/collection correspondence, incoming
brick labels are positive and outgoing labels are shifted. We have proved:

- the full collection at T containing S is exactly the collection at
  its B-restriction in (1);
- the full collection at T missing S is exactly the collection at its
  C-restriction in (2).

### The completion complex and flagness

We use the simple deletion lemma proved independently in the
[independent-node note](2026-09-11-152631-completion-at-independent-nodes-and-gentle-cycles.md#changing-one-membership-without-changing-the-others).
For a simple projective P at a sink, every face omitting P+ completes at
a torsion class missing P; dually, for a simple injective I at a source,
every face omitting I- completes at a torsion class containing I.
The proof deletes the distinguished sign, reflects completion to the
vertex-deletion category by Claim 30, and inflates its full collection.
It does not assume that arbitrary full-rank semibrick pairs complete.

Since S is simple injective in B and simple projective in C, the facet
description gives the exact formula

    Delta_A = L union R,
    L = Delta_B with vertex S- deleted,
    R = Delta_C with vertex S+ deleted.                            (3)

The common vertex set consists of the signed bricks of D. Each complex
induces exactly Delta_D on this set, by Claim 30 for vertex deletion.
Thus if B and C have pairwise completion, L and R are flag, and their
union is flag: a clique cannot contain both a vertex exclusive to L and
a vertex exclusive to R, since there is no edge between them in (3).

Conversely, L and R are induced subcomplexes of Delta_A and so are flag
if Delta_A is. The link of S- in Delta_B is exactly Delta_D. To see this,
orthogonality forces every other module in that link to be zero at v.
Every full collection of D, together with S-, is a collection of B:
its torsion class lies in the vertex-deletion lower interval, whose covers
and labels persist, and S- is the automatic additional outgoing label.
Consequently

    Delta_B = L union (S- * Delta_D),

where * denotes a cone. The intersection is induced, so this union is
flag whenever L is flag. The dual argument gives flagness of Delta_C.
This proves both directions of the zero-node reduction theorem.

## The finite local ingredients involving two-cycles

Claim 31 gives a complete, field-independent classification of the 268
rank-four tau-tilting finite gentle presentations up to vertex permutation
and opposite. There are 139 passes and 129 failures; all 88 disconnected
cases pass. Padding by isolated vertices therefore gives pairwise
completion for every such algebra of rank at most three.

The same certificate gives the following two additional local facts for
connected rank-four presentations whose simple undirected graph is a
path or a cycle. A proper zero node is loopless, has incoming and outgoing
arrows, and has all compositions through it zero.

1. If a two-cycle joins two vertices that both have degree two in the
   simple graph, pairwise completion fails. The certificate has 35 such
   edge incidences in 32 presentations; every one fails.
2. Suppose the simple graph is a path p-q-r-s, the edge p-q is doubled,
   and p is not a proper zero node. If pairwise completion holds, r is a
   proper zero node. There are 16 such endpoint incidences in the catalog;
   all four passing ones have the required zero node.

These statements include any loops and all allowed relation choices.
The replay checks the stated universal quantifiers across the complete
catalog, and records every incidence. Claim 31 transfers the outcomes
to every field. They are finite proof ingredients, not conjectural
patterns inferred from selected larger examples.

## Sufficiency in every rank

Necessity of the four-vertex condition follows from Claim 30. For
sufficiency suppose every vertex quotient of A on at most four vertices
has pairwise completion. We induct on the sum of the numbers of vertices and arrows, working
componentwise when A is disconnected. Direct-product completion complexes
are joins, so the property holds exactly when it holds on every component.
Components of rank at most three have already been handled.

Suppose there is a proper zero node v. Apply the reduction theorem to B
and C above. Both are tau-tilting finite gentle algebras and both have
fewer arrows. Both inherit the four-vertex hypothesis. Indeed restricting
to a vertex set containing v commutes with deleting incoming or outgoing
arrows, and the reduction theorem applies to that quotient, even when v
has become a source or sink. If the vertex set omits v, the quotient is
unchanged. Thus induction gives pairwise completion for B and C, hence A.
The case of no arrows is semisimple and supplies the induction base.

It remains to handle a connected component of rank at least four with
no proper zero node. The all-rank branching obstruction in Claim 31 shows
that its simple undirected graph has maximum degree two: a branch would
produce a failing four-vertex quotient. Parallel arrows in the same
direction are impossible: retaining those two arrows and their endpoints
and killing all other arrows and vertices would give a Kronecker quotient.
The graph is therefore a path or a cycle.

There can be no two-cycle joining two degree-two vertices. Keep the two
vertices and their other neighbours. This is a four-vertex path quotient,
or a four-cycle when the whole component is a four-cycle, contradicting
local fact 1. On a cycle all edges are internal, so this excludes every
two-cycle there. On a path, only an endpoint edge could remain doubled.
Write its first four vertices as p-q-r-s. The leaf p is not a proper zero
node by assumption. Local fact 2 makes r a proper zero node in that
four-vertex quotient. All arrows and length-two paths through r already
occur in this quotient, so r is a proper zero node in A, a contradiction.

We have reduced to algebras without two-cycles. The independently proved
[classification without two-cycles](2026-09-11-152631-completion-at-independent-nodes-and-gentle-cycles.md#all-gentle-algebras-without-oriented-two-cycles)
applies. Its degree and internal-loop-neighbour conditions are exactly
the conditions forced by the four-vertex quotients, including the
four-cycle boundary. Thus A has pairwise completion. This closes the
induction and proves the full classification, with no rank cutoff.

The use of the earlier classification is acyclic: its separate proof
uses independent-node gluing, the endpoint-loop family and the rank-four
obstructions. It does not use the present zero-node reduction or the
four-vertex theorem. Replacing its catalog entry by this stronger theorem
does not change that proof dependency.

## Verification, source and campaign outcome

The replay checks the zero-node theorem at all 278 applicable vertices
of the saved rank-four catalog. It verifies the brick union, the facet
at each corresponding torsion class, formula (3), and the equivalence of
the three pairwise-completion outcomes. All checks passed. It also checks
both local two-cycle facts and emits the full forbidden list. These are
finite-set operations on existing QPA module and Hom data, with the exact
field and engine provenance in the manifest. No new algebra computation,
uncertified counterexample or extrapolation is used in the induction.

The resolved question is Eric J. Hanson and Kiyoshi Igusa, *Pairwise
Compatibility for 2-Simple Minded Collections*, J. Pure Appl. Algebra 225
(2021), no. 6, 106598, [arXiv:1904.03166v5](https://arxiv.org/abs/1904.03166v5).
The exact local source is `references/items/arxiv/1904.03166v5/source/`
followed by `Pairwise_Compatibility_for_2-Simple_Minded_Collections.tex`.
Lines 1522–1528 ask the full gentle classification, explicitly permitting
loops and two-cycles; 168 gives the field convention, 225–241 the relevant
objects, and 1169–1170 the earlier restricted classification. The
[allocation audit](2026-09-11-102953-gentle-completion-wide-embeddings-and-rank-four.md)
already fixed this exact scope and established eligibility in the recorded
pool. The finite-pattern condition here is a structural necessary-and-
sufficient criterion on bound quivers, as required there.

Focused additional source-catalog and public searches did not locate a
matching completion reduction or full classification. This is not an
exhaustive publication-priority audit. The analytic reduction and induction
were developed in this campaign; the existing literature supplies the
explicitly cited ingredients, not the completed classification.

## Canonical implications

Strengthen Claim 37 to the general zero-node reduction and Claim 38 to
the full four-vertex classification. The earlier gluing and partial
classification notes remain proof dependencies for the stronger results.
Allocation 50 is resolved at proved/agent status and is ineligible for
another allocation. This supplies a new complete resolution from the
owner's recorded Auslander + ARS + brick pool and completes the active
free-choice goal. No new target is allocated.

Record resolution 39 in the historical sequence: 55 allocations and 39
resolutions, 17 positive and 22 negative. That historical tally retains
the already qualified inclusion of cokernel allocation 55; excluding
that disputed inclusion leaves 54 allocations and 38 resolutions. This
checkpoint does not ratify it or re-audit the other historical counts.
Allocations 53 and 54 remain open. All exclusions remain in force.

All jobs are finished. The new output is
`data/brick-conjectures/gentle-four-vertex-classification.verification.json`.
The earlier output from this continuation is
`data/brick-conjectures/gentle-cycle-completion.verification.json`.
