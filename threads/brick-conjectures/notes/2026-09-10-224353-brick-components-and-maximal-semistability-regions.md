# Brick components and maximal semistability regions

Date: 2026-09-10T22:43:53+09:00
Agent: /root
Status: proved/agent for the geometric lemma; source questions unresolved

## Two source questions

Sota Asai, Osamu Iyama, Kaveh Mousavand and Charles Paquette,
*Brick-splitting torsion pairs and left modularity*,
[arXiv:2506.13602v2](https://arxiv.org/abs/2506.13602v2), ask two
questions relevant to the freely selectable brick pool. A brick-directed
algebra has no cycle of nonzero noninvertible maps between bricks;
the composite of the maps is not required to be nonzero.

1. If X and Y are bricks with the same class in K_0(mod A), must
   there be a brick Z with that class such that both Theta_X and
   Theta_Y are contained in Theta_Z? Here Theta_M is the set of real
   weights making M semistable. The source's standing field hypothesis
   is arbitrary; this question is not silently restricted to an
   algebraically closed field.
2. Over an algebraically closed field, does each dimension vector
   have at most one brick component for a brick-directed algebra?
   A brick component means an irreducible component of the module
   variety that contains a brick.

Exact local source:
`references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex`.
Lines 236–238 give title and authors; 437–440 give the field and
left-module conventions; 913–925 define brick-directedness;
1202–1204 define semistability and Theta_M; 1370–1373 ask question 1;
1430–1444 ask question 2. The source proves uniqueness of individual
brick dimension vectors only in the brick-finite case, lines 1361–1368.

These questions concern arbitrary brick-directed algebras. They do
not assume representation-finiteness or tameness, and they are not
preprojective-specific targets. Neither question is allocated as a
completed or independently resolved target here.

## Generic semistability regions dominate a component

Let A be a basic finite-dimensional algebra over an algebraically
closed field, alpha a dimension vector, and C an irreducible component
of rep(A,alpha). Suppose C contains a brick.

**Lemma.** There is a nonempty open subset U of C consisting of bricks
such that, for every Z in U and every M in C,

    Theta_M is contained in Theta_Z.

In particular, if two bricks belong to a common irreducible component,
question 1 has an affirmative answer for them. No brick-directedness
assumption is needed for this assertion.

**Proof.** For each integral e with 0<=e<=alpha, let C_e be the set
of M in C admitting a submodule of dimension vector e. The incidence
variety of pairs (M,(U_i)) with each U_i a subspace of dimension e_i
preserved by all arrow maps is closed in

    C times product_i Gr(e_i,alpha_i).

The Grassmannian product is projective. Projection to C is therefore
proper, so C_e is closed. There are only finitely many possible e.
For each C_e that is not all of C, remove C_e. Intersect the resulting
open subset with the open brick locus. Irreducibility and existence
of a brick imply that the intersection U is nonempty.

For Z in U, the submodule dimension vectors of Z are precisely those
that occur for every M in C. Hence every inequality theta(e)<=0
required for Z is also required for M. Their total dimension vector
is the same, so theta(alpha)=0 is the same equality. This proves
Theta_M subset Theta_Z simultaneously for every M in C. Since the
field is algebraically closed, U contains a module defined over k.
The last assertion follows by choosing Z in U. QED.

This also proves that all Z in U have the same semistability region.
It does not assert that this region contains a stability weight.
It can have smaller dimension than a wall, and it always contains zero.

## A finite comparison at each dimension vector

List the brick components C_1,...,C_r at alpha and choose generic
bricks Z_i as in the lemma. These form a finite set of candidate
semistability regions. Every brick M of dimension alpha lies in
at least one C_i, so its region is contained in some Theta_(Z_i).

Consequently X and Y admit a common enlarging brick of dimension
alpha if and only if one of the finitely many Theta_(Z_i) contains
both Theta_X and Theta_Y. For the nontrivial implication, any
witness brick belongs to a brick component; replace that witness
by its generic brick. This is a finite reduction once the components
and their submodule dimension sets are known, not an algorithm that
has already determined those data for arbitrary A.

Thus question 2, if proved, implies the algebraically closed-field
case of question 1. The converse has not been proved: different
components can have equal or comparable semistability regions.
The unresolved issue for this route is the comparison between
different brick components, using brick-directedness. Repeating the
generic-point argument within each component cannot settle it.

## Discovery and exclusion checks

The local catalog was queried by the source title before discovery.
The official arXiv page still lists v2 as the latest version on
September 10, 2026. Searches of the current brick records and the
paper-conjecture claim catalog found no existing allocation or
resolution of these two questions.

The forward-citation helper was run with `arxiv:2506.13602v2`.
Semantic Scholar completed its pagination and returned two citing
works: *Left modularity and extremality for (some) infinite lattices*
(arXiv:2604.20947) and *Detecting derived equivalences with the CHZ
criterion* (arXiv:2509.12983). Targeted local searches found no
settlement of either geometric question. The former paper's final
question instead concerns cardinalities of maximal chains in the
torsion lattice, source lines 1292–1303.

OpenAlex did not resolve the source title; retrying the former title
*Brick-splitting Torsion Pairs and Trim Lattices* also failed. The
combined citation check is therefore incomplete. Its two diagnostic
JSON outputs remain in scratch. No claim of exhaustive literature
coverage or publication priority is made.

## Canonical implications

Add the two questions to the source and status maps, with the common
component lemma as a partial result. No new numbered allocation or
full resolution is counted. The campaign remains active and may
pivot freely. The earlier Sentieri route still lacks control of
bricks with unbounded top and socle supports; Serre-quotient descent
and finite simple-support detectors do not yet supply it.

No new claim-catalog entry is needed for this elementary geometric
reduction. No computation or data output was produced.
