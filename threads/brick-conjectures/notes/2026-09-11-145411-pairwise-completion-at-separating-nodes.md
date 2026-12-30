# Pairwise completion at separating nodes

Date: 2026-09-11T14:54:11+09:00
Agent: /root
Status: proved/agent; authoring-agent proof audit, not owner-checked

## The gluing theorem

Let k be any field. Let B=kQ_B/I_B and C=kQ_C/I_C be finite-dimensional
bound-quiver algebras with a chosen sink v_B of Q_B and source v_C of Q_C.
Identify those vertices as v, leaving all other vertices and arrows disjoint.
Define A by retaining the relations of B and C and imposing ab=0 for every
arrow a ending at v from B and every arrow b starting at v into C.
Paths are composed in traversal order and modules are right modules.

Then A is tau-tilting finite if and only if B and C are. In this finite
case, A has the pairwise 2-simple minded completion property if and only
if both B and C have it. No gentleness or representation-finiteness
assumption is needed for the theorem.

Thus one can cut a separating vertex with these zero relations and test
the two smaller algebras independently. This is a structural reduction
for the recorded gentle classification, allocation 50, not a new campaign
target or a full resolution of that classification.

## Modules and torsion classes

Write S for the simple at v, or for the corresponding simple on either
side. A representation M has the images of all incoming maps at v inside
the common kernel K of all outgoing maps. Choose a vector-space complement
R_v to K in M_v. The representation splits as the sum of its B-side
restriction with v-component K and its C-side restriction with
v-component R_v. All relations are respected: incoming maps land in K,
outgoing maps kill K, and there are no other cross-side arrows.

Consequently every indecomposable A-module comes from B or C, and S is
the only common indecomposable class. Inflation from each side is fully
faithful, so the same assertion holds for bricks. In particular the
brick count is the sum of the two side counts minus one, including the
corresponding finiteness equivalence. The brick criterion for tau-tilting
finiteness proves the first assertion of the theorem.

Every morphism between modules on opposite sides factors through a finite
sum of copies of S. Indeed it is supported only at v; the morphism
equations say that it kills all incoming images in the source and lands
in the common outgoing kernel of the target. This gives its factorization
through a representation supported only at v.

There is an order isomorphism

    tors A = {(T_B,T_C) : T_B in tors B, T_C in tors C,
                         S in T_B if and only if S in T_C},            (1)

where the right side has componentwise inclusion. Restriction supplies
the displayed pair from every torsion class of A. Conversely, for a pair
with matching S-membership take the additive union T of T_B and T_C.
Let F_B=T_B-perpendicular and F_C=T_C-perpendicular. A map from T on
one side to F on the other is zero: factor it through S; if its first
factor is nonzero, S is a quotient of an object of that side's torsion
class, hence lies in both torsion classes. The second factor is then
zero. Within either side the vanishing follows from its torsion pair.

It follows that the additive union F of F_B and F_C is contained in
T-perpendicular. Equality holds because any indecomposable outside F
lies on one side and is detected by that side's torsion class. Likewise
left-perpendicular(F)=T: an indecomposable outside its side's torsion
class has a nonzero torsion-free quotient on that side. Thus (T,F) is
a torsion pair and T is a torsion class, proving (1).

The two levels in (1) refer to absence or presence of S. A cover staying
in one level changes exactly one coordinate by a cover on that side.
A cover changing level changes both coordinates by covers changing level.
To see the latter necessity, an intermediate element in either coordinate
can be paired with the lower other coordinate if it is on level zero,
and with the upper other coordinate if it is on level one. Conversely,
when both coordinate intervals are covers, the matching condition leaves
no intermediate pair.

A cover U<T changes S-membership exactly when its brick label is S.
For the forward implication, S lies in T and Hom(U,S)=0, since any
nonzero map to the missing simple S would be an epimorphism. Hence S
is the unique brick label in T intersect U-perpendicular. The converse
follows from the same description of a cover label. Within-level covers
keep their side's brick label: the additional cross-side Hom vanishing
follows from the factorization through S and matching membership, exactly
as in the torsion-pair argument above.

## Removing a positive simple projective from a completion

For a tau-tilting finite algebra D, let Delta_D denote the simplicial
complex whose facets are its 2-simple minded collections. The vertices
are signed bricks, with X+ denoting X and X- denoting X[1]. A face is
a completable signed brick set. Pairwise completion is equivalent to
Delta_D being flag: every clique in its one-skeleton is a face.

Suppose S is a simple projective at a sink of D. Every torsion class T
containing S has S as an incoming brick label. Indeed,

    T-minus = T intersect left-perpendicular(S)

removes precisely the indecomposable S: any epimorphism to the projective
simple splits. It is a torsion class and T-minus<T is a cover labelled S.
Thus every facet at a torsion class containing S includes S+.

In such a facet, every other underlying module has zero component at
the vertex of S. For positive bricks this follows from semibrick
orthogonality, and for negative bricks from Hom(S,X)=0 in the definition
of a semibrick pair. Since S is the simple projective, Hom(S,X) is that
vertex component.

Delete S+ from the facet. The remaining n-1 objects belong to the
vertex-deletion algebra D'=D/De_vD. By wide-embedding reflection of
completion, Claim 30, they complete over D'. Having n-1 objects, they
already form a full collection there. Take its corresponding torsion
class T' in mod D'. Viewed inside mod D, T' is still a torsion class.
Every cover into T' or between T' and a larger torsion class in mod D'
is still a cover in mod D: an intermediate class is contained in its
upper endpoint and therefore remains supported on D'. The brick labels
also agree. Hence the ambient collection at T' contains all the given
n-1 objects. As S is absent from T', this completion omits S+.

Consequently every face of Delta_D that omits S+ has a completion at a
torsion class not containing S. The subcomplex generated by such facets
is the vertex deletion Delta_D\{S+}, and it contains link_Delta_D(S+).
By duality, for a simple injective S the facets at torsion classes
containing S generate Delta_D\{S-}, and this subcomplex contains
link_Delta_D(S-).

This argument does not assume that arbitrary full-rank semibrick pairs
complete. It uses Claim 30 to certify completion before using the rank.

## The completion complex of the glued algebra

On the B side S is simple projective, and on the C side it is simple
injective. Put

    L = Delta_B\{S+},       E = link_Delta_B(S+),
    R = Delta_C\{S-},       F = link_Delta_C(S-).

The preceding lemma gives E contained in L and F contained in R. Regard
the vertex sets of L and R as disjoint: S- belongs only to L and S+
only to R. The non-S bricks on the two sides are distinct.

The torsion description and cover labels give the exact formula

    Delta_A = (L * F) union (E * R),                                (2)

where * is simplicial join. Explicitly, at a level-zero pair (T_B,T_C),
the collection is the collection at T_B together with the collection
at T_C with S- deleted. The C-side collection contains S- because S
is simple injective and is absent from T_C. A cross-level outgoing
S-cover occurs exactly when the B-side has one. At a level-one pair,
the collection is the B-side collection with S+ deleted together with
the C-side collection. The incoming S-cover occurs exactly when the
C-side has one. All other incoming and outgoing labels come unchanged
from the appropriate coordinate. These observations prove (2).

Suppose Delta_B and Delta_C are flag. Vertex deletions and links of flag
complexes are flag. Moreover E is the induced subcomplex of L on the
vertices adjacent to S+, and F is the induced subcomplex of R on the
vertices adjacent to S-. A vertex of L outside E and a vertex of R
outside F do not form an edge in (2).

Now let X be a clique in Delta_A. Its L-part and R-part are faces of
L and R, respectively, since both complexes are flag. If its L-part
contains a vertex outside E, every vertex of its R-part lies in F;
because F is induced and flag, that part is a face of F. Thus X lies
in L*F. Otherwise the L-part is a face of E and X lies in E*R.
So Delta_A is flag and A has pairwise completion.

Conversely mod B and mod C are wide vertex-deletion subcategories of
mod A. Claim 30 shows that pairwise completion for A implies the
property for each side. This completes the proof of the theorem.

## Verification and effect on the gentle classification

The proof is analytic. As a check of the collection and level formulas,
the replay program reconstructs both side torsion lattices from their
submatrices of the existing QPA Hom tables. All 36 admissible separating
node cuts in the 268-case gentle rank-four catalog satisfy (1) and (2).
It also checks the simple-projective deletion assertion on all 3,178
applicable facets. The [verification manifest](../../../results/brick-conjectures/completion-gluing.md)
retains the command and finite scope. These checks do not substitute for
the proof in arbitrary rank.

The theorem permits recursive cuts without any rank bound. It gives a
positive structural criterion whenever all remaining pieces are already
known to have pairwise completion, and a negative conclusion whenever
one piece is a known obstruction. In particular, the all-field rank-four
classification of Claim 31 supplies nontrivial pieces with loops and
two-cycles. The source's Nakayama-like theorem supplies further pieces
of arbitrary rank without loops or two-cycles.

A disposable implementation of this reduction on the previously retained
larger candidate lists reduces 87 of the 122 rank-five candidates and
255 of the 359 rank-six candidates to these known pieces. These are
screens of those lists, not complete larger-rank catalogs or a new QPA
search. The files are
`.research-scratch/brick-conjectures/completion-gluing/reduce.py` and
`reduction-results.json`. Their remaining cases include paths with endpoint
loops or two-cycles and cycles with loops. No sufficiency theorem for all
those remaining pieces has been established.

## Source and campaign boundaries

The selected question remains Hanson–Igusa, *Pairwise Compatibility for
2-Simple Minded Collections*, arXiv:1904.03166v5, source lines 1522–1528.
The same source defines semibrick pairs and completion at lines 225–241,
and its Nakayama-like theorem is in Section 3. The standard finite torsion
and brick-label correspondences are the ingredients already checked for
Claims 30–31. The new contribution here is the gluing and deletion
argument; no exactness beyond the stated bound-quiver construction is
silently assumed. In particular, the theorem does not cover identifying
two vertices already joined by a path on one side, or a shared vertex
with a loop, or a nonzero cross-side composition.

Local source-catalog and focused public searches did not identify a matching
node-gluing completion theorem. This is not an exhaustive priority audit.
The endpoint-loop screen identified Yasuaki Gyoda's
*Lattice structure in cluster algebra of finite type and non-simply-laced
Ingalls-Thomas bijection*, arXiv:2211.08935v6, as a possible next ingredient:
its GLS/Cambrian identification may supply a missing family of pieces.
The versioned source was fetched and its relevant definition and theorem
located, but no new completion claim is based on it at this checkpoint.

## Canonical implications

Record the gluing theorem as Claim 37. Claims 30 and 31 retain their
independently useful embedding and field/branching conclusions. Allocation
50 remains open, with separating nodes now removable by an exact reduction.
The free Auslander + ARS + recorded-brick goal remains active, and every
exclusion persists. No allocation or full resolution is added. All jobs
from this continuation have finished.
