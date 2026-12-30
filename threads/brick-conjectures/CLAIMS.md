# Durable claims: conjectures around bricks

Dated notes use the numbering current when written. For the catalog immediately before the November 26 curation, see Git revision `d95bfcfda`.

## Literature anchors

### 1. First brick Brauer-Thrall

Status: proved/literature

Statement: Let A be a finite-dimensional algebra over an algebraically
closed field k. If A has infinitely many isomorphism classes of
finite-dimensional bricks, their k-dimensions are unbounded.

Evidence:

- [MP-SURVEY](SOURCES.md#mp-survey): `Thm: 1st bBT`, TeX lines 523–535;
  the source credits Schroll–Treffinger and Mousavand–Paquette.
- [Initial source check](notes/2026-09-06-110323-initial-brick-conjecture-map.md)

Dependencies: none.

### 2. Almost all bricks tau-rigid forces brick-finiteness

Status: proved/literature

Statement: Let A be a finite-dimensional algebra over an algebraically
closed field k. Then A is brick-finite if and only if all but finitely
many of its finite-dimensional bricks B satisfy Hom_A(B,tau B)=0.
Equivalently, every brick-infinite A has infinitely many non-tau-rigid
bricks, up to isomorphism.

Evidence:

- [MP-TAU](SOURCES.md#mp-tau): `cor:main`, TeX lines 415–424, following
  `thm:main` and its proof at lines 369–412.
- [Initial source check](notes/2026-09-06-110323-initial-brick-conjecture-map.md)

Dependencies: none.

### 3. Stable brick Brauer-Thrall for non-degenerate Jacobian algebras

Status: proved/literature

Statement: Let k be algebraically closed and let (Q,W) be a
non-degenerate quiver with potential whose Jacobian algebra A is
finite-dimensional. If A is brick-infinite, there are a dimension
vector d and an integral weight theta in K_0(proj A) such that A has
infinitely many pairwise nonisomorphic theta-stable finite-dimensional
right modules of dimension vector d. In particular A satisfies the
second brick Brauer–Thrall conjecture.

Evidence:

- [HY-JACOBIAN](SOURCES.md#hy-jacobian): conventions at TeX lines 239–247,
  `cond:sBT` at lines 371–373, and `thm:conj` at lines 751–753.
- [Initial source check](notes/2026-09-06-110323-initial-brick-conjecture-map.md)

Dependencies: none.

### 4. Minimum images of maps to the Auslander--Reiten translate are stable bricks

Status: proved/literature

Statement: Let A be finite-dimensional and basic over an algebraically
closed field of arbitrary characteristic, and X a finite-dimensional
left module with Hom_A(X,tau X) nonzero. Choose a nonzero map X -> tau X
whose image B has minimum dimension. For a minimal projective presentation
P_1 -> P_0 -> X -> 0, put sigma=[P_0]-[P_1] and ell=[A]. Then B is a
brick stable for the integral weight
theta_B=(dim_k B)sigma-sigma(B)ell, with stability defined by negative
weight on every proper nonzero submodule.

Evidence:

- [MP-E-INFINITE](SOURCES.md#mp-e-infinite), TeX lines 310--355.
- [Proof audit](notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)

Dependencies: none.

### 5. E-infinitude is equivalent to a fixed-dimension infinite stable brick family

Status: proved/literature

Statement: Let A be finite-dimensional over an algebraically closed field
of arbitrary characteristic. The following are equivalent: A is E-infinite
(its tau-tilting fan misses an integral g-vector); A has infinitely many
pairwise nonisomorphic theta-stable modules of one dimension vector for
one integral weight theta; A is not stably-discrete (not multiplicity-free).
The stable family is an infinite semibrick. Thus Demonet's conjecture is
equivalent to stable second brick Brauer--Thrall, and cofinite ordinary
rigidity of bricks forces E-finiteness. These statements need no tameness.
More precisely, for basic A and a generically tau-regular component
Z in rep(A,d) with generic orbit codimension c(Z)>0, there is a nonzero
b<=d componentwise and a brick component W in rep(A,b) with c(W)>0
whose general points are stable for theta=(sum_i b_i)sigma-sigma(b)[A],
where sigma=[P_0]-[P_1] is the generic minimal presentation class of Z.

Evidence:

- [MP-E-INFINITE](SOURCES.md#mp-e-infinite), TeX lines 139--188, 363--411.
- [Proof audit and canonical consequences](notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)

Dependencies: 4; generic presentations and rigid-weight semistable
categories as identified in the audit.

## Brick-finiteness in families

### 6. Brick-finiteness in families and uniform bounds

Status: proved/agent

Statement: On the affine scheme over Z of associative split basic algebra
structures of rank d with fixed labelled primitive idempotents, fixed
radical blocks e_i J e_j and J^d=0, the brick-finite geometric locus is
Zariski open. Every brick-finite point has an open neighborhood on which
all geometric fibers' two-term silting g-fans coarsen its fan. For each
D, only finitely many labelled g-fans occur among basic brick-finite
algebras of dimension at most D over all algebraically closed fields.
There exist integers N(D), L(D) and H(D)>L(D) such that any algebra A
of dimension at most D over an algebraically closed field has at most
N(D) brick classes, each of composition length at most L(D), if it is
brick-finite; and A is brick-infinite exactly when it has a brick of
composition length in (L(D),H(D)]. Second brick Brauer–Thrall over all
algebraically closed fields is equivalent to existence, for each D,
of an integer B(D) such that every brick-infinite A of dimension at
most D has infinitely many bricks of a common composition length at
most B(D). For basic rank n ≥ 2, the upper endpoint relative to *any*
lower threshold L ≥ 1 can be taken to be D L^(n−1).

Evidence:

- [Deformation, compactness and numerical consequences](notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md)
- [Polynomial upper endpoint, brick-semibrick-bicompact Claim 28](../brick-semibrick-bicompact/CLAIMS.md#28-brick-length-gaps-and-transfer-in-bounded-dimension)

Dependencies: 1; DIJ's silting fan and brick correspondence, and the
geometric facts matched in the note.

### 7. Degeneration with the number of simples fixed

Status: proved/agent

Statement: Let A and B be basic finite-dimensional algebras over an
algebraically closed field, of the same dimension and with the same
number of simple classes. If B is in the algebra-structure orbit
closure of A and B is brick-finite, then A is brick-finite. For some
labelling of A's primitive idempotents, its two-term silting g-fan
coarsens that of B; its numbers of bricks and basic two-term silting
objects are therefore at most the respective numbers for B. The
converse implication fails for two-point algebras of dimension five
over every algebraically closed field.

Evidence:

- [Idempotent lifting, degeneration theorem and explicit converse counterexample](notes/2026-09-11-093817-bricks-under-rank-preserving-degeneration.md)

Dependencies: 6; 20 for brick-finiteness of the general fiber in the example.

## Mousavand--Paquette's rigid-semibrick question

### 8. An infinite Ext-orthogonal rigid semibrick in global dimension two

Status: proved/agent

Statement: Over every algebraically closed field k of characteristic
zero, there is a connected basic algebra A of dimension 21, Loewy
length three, and global dimension two admitting an infinite semibrick
of finite-dimensional left modules B_n, n>=0, with dimension vectors
(n+1,n+1,n+1), Ext^1_A(B_m,B_n)=0 for all m,n, and
dim_k Ext^2_A(B_m,B_n)=(m+1)(n+1)-delta_(m,n), where delta is the
Kronecker delta. In particular, finite Ext-one-orthogonal rigid
semibricks have unbounded cardinality over one fixed algebra, and the
Mousavand–Paquette finiteness question has a negative answer.

Evidence:

- [Explicit algebra and proof](notes/2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md)
- [MP-TAU](SOURCES.md#mp-tau), TeX lines 485–488, for the exact question.

Dependencies: none.

### 9. Wide and torsion subcategories generated by the infinite rigid semibrick

Status: proved/agent

Statement: For the algebra A and modules B_n of Claim 8, put
W_I=add{B_i:i in I} for I contained in N={0,1,...}, and let T_I
and F_I be their torsion and torsion-free closures. Each W_I is
semisimple wide and is functorially finite exactly when I is finite;
for infinite I it is neither covariantly nor contravariantly finite.
The wide interval [0,W_N] is the Boolean lattice P(N). The map
I -> T_I is a join-preserving order embedding that does not preserve
meets, and T_I intersection W_N=F_I intersection W_N=W_I.
T_I is compact exactly when I is finite; F_I is generated as a
torsion-free class by one finite module exactly when I is finite.
The map K_0(W_N)->K_0(mod A) has rank-one image, and
D^b(W_N)->D^b(mod A) is not full. Every object of W_N is both
Ext-projective and Ext-injective; W_N has infinitely many indecomposable
ones. Thus Enomoto–Sakai's IE-closed Ext-projective-finiteness question
has a negative answer.

Evidence:

- [Wide, torsion, and homological consequences](notes/2026-09-06-124145-wide-and-torsion-consequences.md)
- [Exact source crosswalk and duplication check](notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md)

Dependencies: 8.

## Sentieri's wide-generation question

### 10. Wide generation is equivalent to termination of brick chains

Status: proved/agent

Statement: An essentially small abelian length category is widely
co-determined if and only if no monobrick contains an infinite sequence
of proper monomorphisms B_1→B_2→... . Dually, it is widely determined
if and only if no epibrick contains proper epimorphisms B_1←B_2←... .
A monobrick (respectively epibrick) is a set of bricks whose nonzero
inter-member maps are all monic (respectively epic). WD and WCD each
descend along every fully faithful functor between abelian length
categories that preserves monomorphisms and epimorphisms, in particular
along exact full embeddings and to every Serre quotient. Local
brick-finiteness also descends to every Serre quotient. If both WD and
WCD hold, every finite-rank Serre subcategory and every finite-rank
Serre quotient is brick-finite. For any Serre subcategory S of a
length category C, C/S has a fully faithful lift into C whose image
consists of objects with no nonzero subobject or quotient in S; this
lift preserves and reflects monomorphisms and epimorphisms but need
not be exact.

Evidence:

- [Chain criterion and Serre inheritance](notes/2026-09-06-200110-wide-generation-and-infinite-quivers.md)
- [Descent along exact full embeddings](notes/2026-09-06-201700-wide-generation-radical-square-and-socle-reductions.md)
- [Serre-quotient lifts, descent and the limit of finite Serre tests](notes/2026-09-10-220400-serre-quotients-and-brick-chains.md)

Dependencies: [SENTIERI-WIDE](SOURCES.md#sentieri-wide) and
[ENOMOTO-MONOBRICK](SOURCES.md#enomoto-monobrick).

### 11. Local brick-finiteness characterizes both wide properties for two quiver classes

Status: proved/agent

Statement: For finite-total-dimension representations of any small
acyclic quiver over an algebraically closed field, the following are
equivalent: WD and WCD; local brick-finiteness; every connected component
is a finite Dynkin quiver. Over any field, WD and WCD are equivalent to
local brick-finiteness also for quivers whose components are finite,
one-sided infinite, or two-sided infinite paths, with arbitrary
orientations and an ideal generated by directed paths of length at
least two. Local brick-finiteness means finitely many bricks having
any fixed simple as a composition factor. On an unbound one-sided
ray indexed by positive integers, WCD holds exactly when only finitely
many arrows point left, and WD exactly when only finitely many point
right.

Evidence:

- [Quiver classifications](notes/2026-09-06-200110-wide-generation-and-infinite-quivers.md)

Dependencies: 10; [SENTIERI-WIDE](SOURCES.md#sentieri-wide);
classical finite hereditary and type-A interval classification as
specified in the evidence note.

### 12. Connected local brick-finiteness allows unbounded brick lengths in Loewy length two

Status: proved/agent

Statement: Over every field there is a connected abelian length
category of finite-total-dimension representations of a quiver modulo
its length-two paths which is locally brick-finite, WD, and WCD, and
has bricks of unbounded composition lengths. Every object has Loewy
length at most two. Connectedness is witnessed by the connected Ext
graph of its simple objects.

Evidence:

- [Connected radical-square-zero construction](notes/2026-09-06-200110-wide-generation-and-infinite-quivers.md)

Dependencies: type-A interval classification;
[SENTIERI-WIDE](SOURCES.md#sentieri-wide).

### 13. Radical-square-zero quivers satisfy Sentieri's equivalence

Status: proved/agent

Statement: Let k be algebraically closed and Q any small quiver, with
loops, parallel arrows, and infinitely many vertices or arrows allowed.
For A=rep_fd(kQ/J^2), where J is the arrow ideal and fd means finite
total dimension, the following are equivalent: A is WD and WCD; A is
locally brick-finite; for every assignment of signs to the vertices,
the quiver retaining exactly the arrows from positive to negative
vertices has only finite Dynkin connected components.

Evidence:

- [Sign embeddings and the alternating-ray argument](notes/2026-09-06-201700-wide-generation-radical-square-and-socle-reductions.md)

Dependencies: 10 and 11; [SENTIERI-WIDE](SOURCES.md#sentieri-wide).

### 14. Locally finite exceptional bricks permit quotient reduction

Status: proved/agent

Statement: Let K be a two-sided ideal of a k-algebra A, possibly with
enough idempotents, and consider finite-total-dimension right modules.
If for each simple S only finitely many bricks B with BK nonzero
contain S as a composition factor, then WD, WCD, and local
brick-finiteness are each separately equivalent for A and A/K.
Consequently, if k is algebraically closed, Q is locally finite,
J^3⊆I⊆J^2, and every indecomposable projective right module over
A=kQ/I is injective, then mod_fd A is WD and WCD if and only if it
is locally brick-finite. Each of these three properties is separately
equivalent for A and A/soc(A_A); this socle quotient has radical
square zero.

Evidence:

- [Quotient and locally bounded self-injective proofs](notes/2026-09-06-201700-wide-generation-radical-square-and-socle-reductions.md)

Dependencies: 10 and 13.

### 15. Local brick-length bounds characterize local brick-finiteness

Status: proved/agent

Statement: In an essentially small abelian length category, local
brick-finiteness is equivalent to having, for every simple S, a bound
on the lengths of bricks containing S as a composition factor. If the
category is WD and WCD, the undirected Ext adjacency graph of distinct
simples is locally finite, and only finitely many bricks of any bounded
length contain a fixed S. If infinitely many bricks contain S, their
supports escape every finite-radius ball and contain every finite prefix
of some infinite simple Ext path starting at S.

Evidence:

- [Ext stars, finite neighbourhoods, and the local length theorem](notes/2026-09-10-144003-local-brick-lengths-and-ext-neighbourhoods.md)

Dependencies: 10; Sentieri's finite-rank WD/WCD theorem in
[SENTIERI-WIDE](SOURCES.md#sentieri-wide).

### 16. Wide generation bounds bricks with few top or socle types

Status: proved/agent

Statement: Let C be an essentially small abelian length category. If C is
WCD, then for each simple S the objects with socle supported at S form
F(I(S)), where I(S) is a unique maximal relative-simple brick with socle
S and S multiplicity one; dually WD gives T(P(S)) for objects with top
supported at S. If C is both WD and WCD, then for every S and r there
are only finitely many bricks containing S with at most r distinct
simple types in their top, or with at most r such types in their socle.
The corresponding indecomposables have support in a fixed finite set.
Under WCD, Hom(X,I(S)) is nonzero exactly when S is a composition
factor of X, and Ext¹(N,I(S))=0 for objects N omitting S. Under WD,
Hom(P(S),X) detects the same condition and Ext¹(P(S),N)=0 for N omitting S.

Evidence:

- [Serre-complement generators and the finite support graph](notes/2026-09-10-151225-wide-generation-and-top-socle-supports.md)
- [Support detection and relative Ext vanishing](notes/2026-09-10-152642-simple-support-detectors-and-relative-ext-vanishing.md)

Dependencies: 10; Sentieri's relative-simple and finite-rank theorems
in [SENTIERI-WIDE](SOURCES.md#sentieri-wide).

## Geometry of brick-directed algebras

### 17. Brick-directed quotients of two consecutive Kronecker quivers

Status: proved/agent

Statement: Over an algebraically closed field of arbitrary characteristic,
let Q have arrows a,b:1→2 and c,d:2→3, and let R be any subspace of
its length-two path space. With paths written in traversal order,
kQ/(R) is brick-directed exactly when, up to arrow-basis changes,
R is either span(ac,ad,bc,bd) or span(ad,bc,ac−bd). In the first
case all bricks are supported on one of the two Kronecker subquivers.
In the second there is exactly one additional brick, the projective-
injective of dimension vector (1,2,1). Both algebras have at most
one brick component per dimension vector, and any two bricks of the
same dimension vector have a common enlarging semistability region
realized by a brick of that vector. The classification holds for
both left and right modules.

Evidence:

- [Classification and explicit quotient obstruction](notes/2026-09-10-225357-brick-directed-double-kronecker-relations.md)
- [Exact QPA checks of the canonical witnesses](../../results/brick-conjectures/double-kronecker-relations.md)

Dependencies: the Kronecker brick-directedness theorem and the
generic-component lemma identified in the evidence note.

### 18. Brick-directed geometry in radical square zero and under socle reductions

Status: proved/agent

Statement: Every brick-directed algebra A=kQ/J^2 satisfies the common
semistability-region assertion over every field. Over an algebraically
closed field it also has at most one brick component per dimension
vector. Its bricks involving at least three simple types are finite
in number and individually determined by their dimension vectors.
More generally, two equal-class bricks annihilated by (rad A)^2 over
any elementary brick-directed algebra have a common enlarging region.
If all bricks are annihilated by this ideal, component uniqueness also
holds over an algebraically closed field. For any brick-directed A,
the sum K of the socles of its indecomposable projective-injective
right summands is a two-sided ideal; the common-region assertion is
equivalent for A and A/K, as is component uniqueness over an
algebraically closed field.

Evidence:

- [Sign-quiver proof and projective-injective reduction](notes/2026-09-10-233209-radical-square-zero-brick-geometry.md)

Dependencies: the AIMP hereditary classification and finite-brick
dimension uniqueness, the two-simple-support result and the
brick-component quotient argument, identified in the evidence note.

### 19. Brick components on a directed tail

Status: proved/agent

Statement: Over an algebraically closed field of arbitrary characteristic,
let Q have m arrows 1→2 followed by single arrows 2→3→...→l,
and let I be any admissible ideal. Every dimension vector of kQ/I
has at most one brick component; equal-dimension bricks have a
common enlarging semistability region. The assertions also hold for
the opposite algebra, without requiring brick-directedness. The
seven-dimensional algebra with arrows a,b:1→2, c:2→3 and relation
ac=0 is brick-directed and has faithful rigid bricks of dimension
(n,n+1,1) and Loewy length three for every n>=1. It has no
indecomposable projective-injective module and no nonzero ideal
annihilating every brick. It also has infinitely many nonrigid bricks.

Evidence:

- [Vector-bundle proof and complete brick list for the example](notes/2026-09-10-234512-brick-components-on-a-directed-tail.md)

Dependencies: the generic-component lemma and the Kronecker brick
description identified in the evidence note.

## Wang's one-point extension conjecture

### 20. Brick-finiteness for one-point extensions of local Nakayama algebras

Status: proved/agent

Statement: Let k be algebraically closed, B=k[t]/(t^n), n≥1, and E a
finite-dimensional right B-module. The one-point extension B[E] is
brick-finite exactly when E=0 or E=B/(t^r) with 1≤r≤min(n,3).
Its number of bricks in these cases is respectively 2,3,4,6 for
E=0,r=1,r=2,r=3. In every remaining case it has an infinite family
of bricks stable for a common integral weight, of total dimension
at most six, realizing a strict admissible pair in Wang's sense.
The assertions hold in every characteristic.

Evidence:

- [Classification, stable family and source audit](notes/2026-09-11-084421-local-nakayama-one-point-extensions.md)
- [Finite QPA checks](../../results/brick-conjectures/local-nakayama-extensions.md)

Dependencies: none; the target's definitions are matched in the evidence note.

### 21. Corner and quotient restrictions in the absence of strict pairs

Status: proved/agent

Statement: Let k be algebraically closed, B a basic finite-dimensional
k-algebra, and E a finite-dimensional right B-module such that only
finitely many indecomposable B-modules X have Hom_B(E,X)≠0. For each
primitive vertex idempotent e with Ee≠0, eBe is k[t]/(t^n) for some n.
If B[E] has no realized strict pair in Wang's sense, then each such Ee
is indecomposable of length at most three over eBe; E has finitely many
actual submodules and multiplicity-free top of length at most three;
and every epimorphism q:E→N induces a vector-space isomorphism
End_B(N)→Hom_B(E,N), f↦fq. For every nonzero indecomposable quotient N
of E, End_B(N) is one of k, k[t]/(t²), k[t]/(t³), k[x,y]/(x,y)², or
k[x,y,z]/(x,y,z)². If its radical is square zero, its radical dimension
is at most the length of top N. Every decomposable nonzero quotient N
of E has dim End_B(N)≤3. These assertions hold in every characteristic.

Evidence:

- [Corner transport, two-plane construction and quotient proof](notes/2026-09-11-090347-corner-and-quotient-obstructions-for-wang.md)

Dependencies: 20; Wang's mixed-brick and critical-orbit criteria, with
exact source locators in the evidence note.

### 22. Liftable old-module extensions force strict pairs

Status: proved/agent

Statement: Let k be algebraically closed, B finite-dimensional, E a
finite-dimensional right B-module, and Λ=B[E]. Let a mixed brick have
old part N=X⊕Y and framing component η_X:W⊗E→X. Any nonzero
ξ∈Ext^1_B(X,Y) with η_X^*(ξ)=0 forces a realized strict pair whose
old part is the middle term of ξ and whose new dimension is dim W.
Thus, absent strict pairs, this pullback map is injective for every
old decomposition. Also, if N is a proper degeneration of N' and
Hom_B(E,N), Hom_B(E,N') have the same dimension, then N' is the
old part of a strict pair with the same new dimension.
When E is projective and no strict pair is realized, distinct old
indecomposable summands are Ext^1_B-orthogonal in both directions,
and every nonrigid type has multiplicity at most one. If additionally
B is E-visible finite, with visible indecomposables X_1,...,X_t, every
mixed brick M satisfies dim Ext^1_Λ(M,M)≤Σ_i dim Ext^1_B(X_i,X_i).
For a critical mixed brick with E projective, restriction induces
Ext^1_Λ(M,M)≅Ext^1_B(N,N); these spaces need not vanish.

Evidence:

- [Liftable extensions, constant-Hom degenerations and the nonliftable six-dimensional example](notes/2026-09-11-200112-liftable-framings-force-strict-pairs.md)
- [Projective corollaries and a nonrigid critical brick](notes/2026-09-11-194849-projective-framings-and-degenerations-in-wangs-question.md)

Dependencies: Wang's scalar-stabilizer criterion, admissibility inequality
and critical-pair uniqueness, arXiv:2608.00395v1, source lines 502–552,
645 and 770–786.

### 23. Faithful supports can have infinitely many unrealized critical pairs

Status: proved/agent; matrix fixtures verified-computationally over Q, F2 and F3

Statement: Over every algebraically closed field there is an
eight-dimensional representation-finite algebra B and an indecomposable
module E with End_B(E)≅k⊕k³, radical square zero, such that
Hom_B(E,−) is faithful on add(E). For old part E^m, every m≥1 gives
numerical critical pairs l=2m±1 and a numerical strict pair l=2m,
but the only realized mixed-brick pair on this support is m=l=1.
The fifteen-dimensional extension B[E] nevertheless has an infinite
family of pairwise Hom-orthogonal bricks of dimension vector (2,2,1,2),
all stable for one weight, so it satisfies Wang's conclusion on another
old support.

Evidence:

- [Free-module stabilizers and the explicit stable family](notes/2026-09-11-201924-faithful-supports-can-have-unrealized-critical-pairs.md)
- [Finite QPA matrix fixtures and certificate manifest](../../results/brick-conjectures/wang-faithful-support.md)

Dependencies: Wang's scalar-stabilizer criterion and admissibility
inequality, arXiv:2608.00395v1, source lines 502–552 and 645; the
separated-quiver finite-type criterion.

## Semibrick-pair completion

### 24. Pairwise completion fails for the commutative diamond

Status: proved/agent

Statement: Over every field k, the algebra A=kQ/(ab−cd), where
Q has arrows a:s→u, b:u→t, c:s→v and d:v→t, is representation finite
with eleven indecomposable modules. Let D_u and D_v be the thin arrow
modules on s→u and s→v, and P=e_s A. The semibrick pair
{D_u,D_v,P[1]} is not completable, although every two-object subset
is contained in a 2-simple minded collection. Thus Hanson–Igusa's
pairwise compatibility question for KQ_{i,j}/I has a negative answer,
already for i=j=2.

Evidence:

- [All-field counterexample and source audit](notes/2026-09-11-100805-commutative-diamond-pairwise-completion.md)
- [Certificate and finite QPA checks](../../results/brick-conjectures/commutative-diamond-completion.md)

Dependencies: the source's mutation and completion facts, with exact
locators in the proof note.

### 25. Wide embeddings preserve and reflect semibrick-pair completion

Status: proved/agent

Statement: Let A and B be finite-dimensional tau-tilting finite algebras,
and F:mod B→mod A an exact fully faithful functor with extension-closed
essential image. A semibrick pair over B is completable if and only if
its image is completable over A, with shifts retained. Pairwise
completability is also preserved and reflected. Consequently the
pairwise completion property for A implies that for B. In particular,
it descends to every vertex-deletion quotient A/AeA.

Evidence:

- [Mutation transport proof](notes/2026-09-11-102953-gentle-completion-wide-embeddings-and-rank-four.md#completion-is-invariant-under-a-wide-embedding)

Dependencies: Hanson–Igusa's mutation characterization of completion;
the brick criterion for tau-tilting finiteness for the quotient corollary.

### 26. Field independence and branching obstructions for semibrick completion

Status: proved/agent

Statement: The string bijection for a fixed representation-finite string
presentation over different fields identifies its complexes of completable
signed brick sets. For a tau-tilting finite gentle algebra kQ/I over any
field, pairwise 2-simple minded completion implies that the simple
undirected graph obtained from Q by deleting loops and merging opposite
arrows has maximum degree at most two. Any vertex with three distinct
neighbours supports, together with those neighbours, a pairwise-completable
noncompletable triple. The complete rank-four outcomes in the evidence
manifest hold over every field: 139 presentation orbits pass and 129 fail,
with a triple witness for each failure.

Evidence:

- [Field transfer and arbitrary-rank branching proof](notes/2026-09-11-143807-field-independent-completion-and-branching.md)
- [Original complete presentation table](../../results/brick-conjectures/gentle-rank-four-completion.md)
- [Hom-closure replay and branching verification](../../results/brick-conjectures/gentle-completion-branching.md)

Dependencies: 25; the certified finite gentle rank-four catalog and
string classification matched in the proof note.

### 27. Pairwise completion is preserved by zero-node reduction

Status: proved/agent

Statement: Let A=kQ/I be a finite-dimensional bound-quiver algebra over
any field. Let v be a loopless vertex through which every length-two
path is zero. Let B and C be the quotients obtained by killing all
incoming arrows at v and all outgoing arrows at v, respectively.
Then A is tau-tilting finite if and only if B and C are. In this finite
case, A has pairwise 2-simple minded completion if and only if both B
and C do. No gentleness, representation-finiteness or separation
assumption is required.

Evidence:

- [Brick, torsion-lattice and completion-complex proof](notes/2026-09-11-154526-four-vertex-classification-of-gentle-completion.md)
- [Exact finite checks](../../results/brick-conjectures/gentle-four-vertex-classification.md)
- [Simple deletion lemma and earlier gluing results](notes/2026-09-11-152631-completion-at-independent-nodes-and-gentle-cycles.md)

Dependencies: 25; the brick-finiteness criterion and the finite
torsion/collection correspondence matched in the proof notes.

### 28. Four-vertex classification of gentle pairwise completion

Status: proved/agent

Statement: Over every field, a tau-tilting finite gentle algebra A has
pairwise 2-simple minded completion if and only if every vertex-deletion
quotient supported on at most four vertices has the property. Every
such algebra on at most three vertices has the property. Equivalently,
A has the property exactly when no four-vertex quotient matches, up to
vertex permutation and opposite, a member of the explicit 129-presentation
forbidden list in the verification manifest. Loops and oriented two-cycles
are allowed, and there is no rank bound.

Evidence:

- [Full classification, reduction and induction](notes/2026-09-11-154526-four-vertex-classification-of-gentle-completion.md)
- [Explicit forbidden list and verified local inputs](../../results/brick-conjectures/gentle-four-vertex-classification.md)
- [Independent proof of the no-two-cycle base family](notes/2026-09-11-152631-completion-at-independent-nodes-and-gentle-cycles.md)

Dependencies: 25, 26 and 27; the endpoint-loop and no-two-cycle
classification proved separately in the linked notes.

## Torsion and wide lattices

### 29. Torsion posets do not determine faithfulness or classical tilting

Status: proved/agent

Statement: Over every field k, let A=k(0→1) and let B have the same
arrow a and a loop x at 1, with relations x²=ax=0. Their torsion-class
posets are isomorphic pentagons and every torsion class is functorially
finite, but A has two faithful torsion classes and B has one. Their
numbers of basic classical tilting modules are two and one. Thus neither
faithfulness nor the faithful functorially finite locus is determined
by the abstract torsion poset. Over an algebraically closed field this
also refutes reconstruction of the classical tilting subposet from the
support tau-tilting poset. For C=A×B, an automorphism of tors C fails
to preserve faithfulness.

Evidence:

- [All-field proof and source audit](notes/2026-09-11-105630-torsion-posets-do-not-detect-faithfulness.md)
- [Finite certificate and verification manifest](../../results/brick-conjectures/torsion-poset-faithfulness.md)

Dependencies: elementary module and torsion calculations; the checked
Adachi–Iyama–Reiten bijections for the support tau-tilting reformulation.

### 30. Finite wide lattices need not have realizable order-duals

Status: proved/agent

Statement: Every lower interval of the finite wide-subcategory lattice
of a finite-dimensional algebra has symmetric height counts. Over every
field there exists a representation-finite gentle algebra of dimension
14 whose wide-subcategory lattice is not order-dual to the wide-subcategory
lattice of any finite-dimensional algebra, even over a different field.
Thus wide-lattice dual realizability fails with τ-tilting finiteness required.

Evidence:

- [proof and source audit](notes/2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md)
- [Certificate and verification manifest](../../results/brick-conjectures/wide-lattice-dual.md)

Dependencies: the checked semibrick rank-symmetry and wide-reduction
theorems; string classification and the field-independent Hom argument.

### 31. Quadratic string wide lattices of rank four have symmetric Boolean decompositions

Status: proved/agent, with a complete finite verification over F5

Statement: Over every field, the wide-subcategory lattice of every
representation-finite quadratic string algebra with four simple modules
has a symmetric Boolean decomposition and is strongly Sperner.

Evidence:

- [Finite-family proof and field transfer](notes/2026-09-11-142329-quadratic-string-wide-lattices-and-field-transfer.md)
- [Additional quadratic-string certificate manifest](../../results/brick-conjectures/quadratic-string-rank-four-boolean.md)
- [Gentle subfamily certificate manifest](../../results/brick-conjectures/gentle-rank-four-boolean.md)

Dependencies: complete quadratic-string presentation enumeration;
Butler–Ringel string classification; field-independent string Hom spaces;
Asai–Pfeifer finite wide-heart reconstruction.

### 32. Finite wide-rank polynomials need not be real-rooted

Status: proved/agent

Statement: Let A = C Q / J², where Q has vertices 0,...,7 and arrows
0→1, 0→2, 0→3, 4→0, 4→5, 4→6 and 7→6. Then A is a 15-dimensional
representation-finite algebra with 31 indecomposable modules, all bricks.
Its polynomial counting wide subcategories by their number of simple objects
is 1+31x+231x²+689x³+980x⁴+689x⁵+231x⁶+31x⁷+x⁸, which has exactly
four real roots. Thus the real-rootedness assertion for all tau-tilting
finite algebras is false. This wide lattice nevertheless admits a
symmetric Boolean decomposition, hence is strongly Sperner; its h-vector
is strictly log-concave, its gamma-vector (1,23,65,28,4) is the face
vector of a three-dimensional balanced flag simplicial complex, and A is
not g-convex.

Evidence:

- [Proof, exact source and scalar extension](notes/2026-09-11-162327-finite-wide-rank-polynomials-need-not-be-real-rooted.md)
- [Certificate and verification manifest](../../results/brick-conjectures/nonreal-wide-polynomial.md)
- [Boolean decomposition and solver-free certificate check](notes/2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md)
- [Related positivity assertions, gamma realization and nonconvexity](notes/2026-09-11-195833-related-conjectures-for-the-nonreal-example.md)

Dependencies: Dynkin representation classification; the semibrick
interpretation of h-vectors and the g-convexity exchange criterion in
Aoki et al., arXiv:2203.15213v4, source lines 1370–1374 and 3073–3098.

### 33. Wide lattices glue at zero nodes

Status: proved/agent

Statement: Let A=kQ/I be tau-tilting finite over any field, and let v be
a loopless vertex through which all length-two paths vanish. Put
B=A/(incoming arrows at v), C=A/(outgoing arrows at v),
E=A/Ae_vA and D=A/(all arrows incident with v), so D is E times k.
The maps wide R → wide A sending W to Filt_A(W), for R=B,C,D,
are rank-preserving order embeddings. The B and C images cover wide A,
intersect in the D image, and have no comparisons between their exclusive
parts. The D image is wide E times the two-element chain. Consequently
W_A(x)=W_B(x)+W_C(x)−(1+x)W_E(x) for their wide-rank polynomials.
If symmetric Boolean decompositions of the B and C images contain the
common image as a union of whole blocks and agree there, their union
gives a symmetric Boolean decomposition of wide A.

Evidence:

- [Quotient transport, gluing proof and compatibility condition](notes/2026-09-11-175852-wide-lattice-gluing-at-zero-nodes.md)

Dependencies: 27 for the finite-quotient equivalence; the
semibrick–wide bijection in Asai, arXiv:1610.05860v5, source lines
1989–1995; the finite-wide rank fact checked in the evidence for 30.

### 34. Simultaneous zero-node compatibility can fail

Status: proved/agent over every field; verified-computationally over Q, F2 and F5

Statement: For A=k(1 ⇄ 0 ⇄ 2)/J², the wide lattice admits symmetric
Boolean decompositions compatible with either leaf's two quotient images
from Claim 33 separately, but no such decomposition is compatible with
both leaves simultaneously. Compatibility means each quotient image is a
union of whole blocks. The simultaneous failure persists for A times k^r
for every r≥0; these algebras are representation-finite.

Evidence:

- [All-field obstruction and scope](notes/2026-09-11-182930-simultaneous-zero-node-compatibility-can-fail.md)
- [Finite certificate and verifier](../../results/brick-conjectures/simultaneous-zero-node-obstruction.md)

Dependencies: 33; the semibrick–wide bijection.

### 35. Radical-square-zero gamma positivity and failure of gamma log-concavity

Status: proved/agent

Statement: Over every algebraically closed field, a tau-tilting finite
finite-dimensional algebra with radical square zero has a nonnegative
gamma-vector. In a basic presentation kQ/J², deleting arrows or vertices
cannot increase any gamma coefficient, with absent coefficients read as
zero. Loops, oriented cycles and representation-infinite algebras are
allowed. Nevertheless, a 23-dimensional representation-finite C-algebra
with radical square zero and twelve simples has gamma-vector
(1,67,485,1053,578,48,4), which is not log-concave; its h-vector is
strictly log-concave.

Evidence:

- [Positive edge expansion, all-rank proof and explicit gamma-log-concavity obstruction](notes/2026-09-11-202124-radical-square-zero-gamma-positivity.md)
- [Exact exceptional weights, finite screens and rational QPA certificate](../../results/brick-conjectures/radical-square-zero-positivity.md)

Dependencies: 33's zero-node polynomial identity; the Dynkin
wide-rank/Narayana dictionary and source formulas checked in the proof.

## Configuration spaces

### 36. Configuration u-equations are invertible mesh relations

Status: proved/agent

Statement: For a basic representation-finite C-algebra, the Laurent change
of coordinates y_i=u_(P_i[1]) product_X u_X^(-g(X)_i) and
t_M=product_X u_X^(-dim Hom(X,M)), with products over indecomposable
modules, identifies the u-equation scheme on its torus with the scheme
of invertible solutions of
t_X t_(tau X)=t_E+y^(dim X) for almost split sequences,
t_(P_i)=t_(rad P_i)+y^(dim P_i), and
t_(I_i)=1+y_i t_(I_i/S_i), with t multiplicative on direct sums.
Under this identification Fhat_M=F_M(y)/t_M. Original-coordinate fibers
obtained by fixing nonzero y and clearing parameter denominators already
have every u-coordinate invertible. For all representation-finite
C-algebras simultaneously, equality of the full u- and Fhat-schemes is
equivalent to equality on these tori. This is an equivalent-strength
reduction and does not assert either equality.

Evidence:

- [Coordinate, fiber, and boundary proofs](notes/2026-09-11-125803-configuration-equations-as-invertible-mesh-relations.md)

Dependencies: almost split dual bases and the source's compatibility
identity; its Jasso-stratum and Fhat-primality theorems for the full-scheme
reduction, with exact version and locators in the proof note.

### 37. Configuration equality for all Nakayama algebras

Status: proved/agent

Statement: The u-ideal and Fhat-ideal of Arkani-Hamed–Frost–Plamondon–
Salvatori–Thomas coincide for every representation-finite Nakayama
C-algebra, including arbitrary cyclic Kupisch series, disconnected
products, Morita equivalents, and the original boundary scheme structure.

Evidence:

- [Socle induction and closure under Jasso reduction](notes/2026-09-11-184701-projective-injective-socle-reduction-for-configuration-equations.md)

Dependencies: 38's torus socle reduction; 36's Laurent coordinate and
boundary ideal arguments.

### 38. Projective-injective socles localize configuration mesh rings

Status: proved/agent

Statement: Let A be a basic representation-finite C-algebra, P=e_iA a
nonsimple indecomposable projective-injective module, S=soc P and B=A/S.
Then S is a two-sided ideal, ind B=ind A minus {P}, and their universal
Laurent mesh rings satisfy
R_A ≅ R_B[(t_(rad P)+y^(dim P))^(-1)], fixing y and every t_M for M≠P.
Thus torus configuration equality transfers from B to A. If the full
configuration-space conjecture fails, a basic counterexample minimal
lexicographically in the number of simples and algebra dimension is
connected, has no projective-injective module, and has an oriented cycle
in its two-term AR quiver.

Evidence:

- [Module deletion, ring isomorphism and minimal-counterexample proof](notes/2026-09-11-184701-projective-injective-socle-reduction-for-configuration-equations.md)

Dependencies: 36's mesh presentation and boundary argument;
Auslander–Reiten–Smalø V.5, Proposition 5.5, printed p. 169; the source's
acyclic two-term AR theorem, arXiv:2512.24870v2, lines 938–972.

### 39. Configuration equality for radical-square-zero branching algebras

Status: proved/agent

Statement: The u-ideal and Fhat-ideal in the configuration-space conjecture
coincide for A=CQ/J² whenever each vertex has at most one incoming and
at most two outgoing arrows, including loops in both degrees. These
algebras are representation-finite. The same full scheme equality holds
for opposite algebras, finite products and Morita equivalents. Each of
the two degree classes is preserved by wide module-category realizations
and hence by Jasso reduction.

Evidence:

- [Fork identity, wide-subcategory closure and opposite transport](notes/2026-09-11-185404-configuration-equality-for-radical-square-zero-branching-algebras.md)

Dependencies: 36's Laurent and boundary arguments; 38's length-two
projective-injective identity; the separated-star module classification
in the proof.

### 40. Node splitting isolates the simple configuration discrepancies

Status: proved/agent

Statement: Let A=CQ/I be basic and representation-finite. Let i have
incoming and outgoing arrows, with every length-two path through i in I,
and let B split i into a source i+ and a sink i−. In the universal Laurent
mesh coordinates of Claim 36 there is an isomorphism
R_A/(t_(S_i)−1−y_i) ≅ R_B/(y_(i+)−y_(i−),t_(S+)−t_(S−)), fixing the
other module coordinates and parameters under the splitting bijection.
If B satisfies torus configuration equality, the F-polynomial evaluation
kernel in R_A is generated by t_(S_i)−1−y_i. For every representation-finite
radical-square-zero C-algebra, that kernel is generated by the simple
discrepancies t_(S_i)−1−y_i. These are scheme-level quotient identities;
they do not assert that the discrepancies vanish.

Evidence:

- [Node meshes, Grassmannian fibers and the radical-square-zero reduction](notes/2026-09-11-192349-node-splitting-and-simple-configuration-coordinates.md)

Dependencies: 36's Laurent presentation; the source's acyclic-AR
theorem, arXiv:2512.24870v2, source lines 938–972.

## Other refuted brick questions

### 41. Enomoto's root-sum exact-sequence conjecture fails in type A3

Status: proved/agent

Statement: Over every field k, the preprojective algebra Π of type A3
admits a brick sequence B_1,...,B_6 of mod Π and indices i<m<j with
dim B_m=dim B_i+dim B_j but no monomorphism B_i→B_m. The middle term
B_m can be indecomposable projective. Thus Enomoto's Conjecture 4.18
in arXiv:2002.09205v2 is false over every field.

Evidence:

- [Explicit ideal chain and all-field proof](notes/2026-09-06-174726-preprojective-a3-root-sum-counterexample.md)
- [Exact QPA certificate](../../results/brick-conjectures/preprojective-a3-root-sum-counterexample.md)
- [ENOMOTO-BRUHAT](SOURCES.md#enomoto-bruhat), `binv:conj1`, TeX lines 1452–1459.

Dependencies: none.

### 42. Hanson's interval-heart Hall morphism need not be injective

Status: proved/agent

Statement: For every finite field k, let Λ be the four-dimensional
right-module algebra with arrows a:1→2, b:2→1 and relations ab=ba=0.
The homomorphism from the interval-heart group of tors Λ to the units
of its completed finitary untwisted integral Ringel–Hall algebra,
sending each interval to the characteristic series of its heart,
is not injective. Thus Hanson's injectivity conjecture in the appendix
of arXiv:2508.01040v1 is refuted.

Evidence:

- [Proof, source audit and finite certificate](notes/2026-09-11-000156-hanson-hall-injectivity-counterexample.md)
- [QPA and group-relation verification](../../results/brick-conjectures/hanson-hall-kernel.md)

Dependencies: the source's interval-heart presentation and Hall morphism,
with exact locators in the evidence note.

### 43. Cokernel lifting from projective morphisms can fail

Status: proved/agent

Statement: Over every field k there is a basic 15-dimensional algebra Λ
and a sincere τ-rigid finite right module M such that, for its augmented
minimal projective presentation M̄=X_M⊕(Λ —id→ Λ),
`Cok(Cok_P(Λ) M̄)` is strictly contained in `Cok_mod-Λ M`.
Here P(Λ)=Mor(proj-Λ) has the componentwise exact structure,
Cok_P(Λ) uses admissible morphisms in add M̄, and the outer Cok is the
ordinary module cokernel. Thus the general equality question of
Hafezi–Nasr-Isfahani–Wei is false.

Evidence:

- [All-field proof and exact source audit](notes/2026-09-11-134004-cokernel-lifting-fails-for-a-cyclic-nakayama-algebra.md)
- [QPA certificate and verification manifest](../../results/brick-conjectures/rice-cokernel-counterexample.md)

Dependencies: none.

## Brick dimension no-gap

### 44. Restricted classes of bricks admit brick simple cuts

Status: proved/agent

Statement: Over a basic representation-finite algebra over an algebraically
closed field of arbitrary characteristic, every brick with simple top S_i
has dim e_iM≤3 and is recursively accessible through bricks; dually for
simple socle. Thus bricks exist in every smaller positive dimension.
The same recursive accessibility conclusion holds for thin bricks and
bricks of Loewy length at most two. If the algebra has at most two simple
modules, every brick has simple top or simple socle and dimension at most
five, so every brick is recursively accessible. Over an arbitrary distributive algebra,
a nonsimple brick with both simple top and simple socle, or simple top S_i
with dim e_iM≤3, has a brick simple cut; simple top and
length(soc M)>floor(dim e_iM/2) guarantee a brick simple-socle quotient.
These distributive statements have dual versions. Thin accessibility holds
over all basic finite-dimensional algebras, without representation-finiteness.

Evidence:

- [All simple-top and simple-socle bricks](notes/2026-10-04-163515-simple-top-bricks-have-no-dimension-gaps.md)
- [Other restricted classes](notes/2026-10-04-161543-brick-accessibility-in-restricted-classes.md)
- [All two-simple algebras](notes/2026-10-04-165628-two-simple-bricks-and-minimal-gap-quotients.md)
- [Faithful quotients with simple top](notes/2026-10-04-183811-restricted-faithful-cuts-and-decomposable-cuts.md)

Dependencies: Kupisch's distributive-algebra characterization,
Bongartz–Gabriel's complete two-point classification, and Bongartz's
finite-type accessibility theorem, with locators in the notes.

### 45. A local Hom and Ext inequality gives a brick simple cut

Status: proved/agent

Statement: Let M be a nonsimple brick over a basic representation-finite
algebra over an algebraically closed field, and let S be simple.
If dim Hom(S,M)>dim Ext¹(M,S), M has a brick quotient of codimension one.
If dim Hom(M,S)>dim Ext¹(S,M), M has a brick submodule of codimension one.
No rigidity assumption is required. More precisely, put r=dim Hom(S,M)>0,
e=dim Ext¹(M,S), and let ρ be the maximal rank of pushout
Ext¹(M,S)→Ext¹(M,M) over embeddings S→M. Then ρ≤e−r+1, and a general
simple quotient of this type is a brick exactly when ρ=e−r+1. The dual
pullback criterion holds for simple-quotient kernels. A rigid brick with
both projective and injective dimension at most one satisfies one of the
strict dimension inequalities above.

Evidence:

- [Local inequality and Euler consequences](notes/2026-10-04-161543-numerical-criterion-for-brick-simple-cuts.md)
- [Weighted presentation identities and further necessary conditions](notes/2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md)
- [Exact cut-stratum formulas and equality boundary](notes/2026-10-04-192927-generic-cut-strata-and-the-selection-gap.md)
- [Maximal-rank criterion and further homological reductions](notes/2026-10-04-194450-homological-selection-bounds-for-faithful-bricks.md)
- [Independent audit of the strict-inequality implication used for biserial accessibility](notes/2026-10-18-070943-biserial-brick-accessibility-independent-audit.md#the-finite-type-local-cut-criterion)

Dependencies: none.

### 46. Faithful finite-type bricks can have infinite projective dimension

Status: proved/agent

Statement: Over the algebraic closure of F₅ there is a basic connected
seven-dimensional representation-finite algebra with a faithful rigid
brick M satisfying pd M=∞, id M=1 and dim Hom(M,τM)=1. The algebra has
exactly 17 indecomposable classes and eight bricks, with brick dimensions
{1,2,3,4}. It therefore refutes universal faithful-brick τ-rigidity and
pd≤1 in finite representation type, but does not refute brick no-gap.

Evidence:

- [Construction and scalar-extension proof](notes/2026-10-04-161543-faithful-brick-with-infinite-projective-dimension-in-finite-type.md)
- [Exact computational manifest](../../results/brick-conjectures/loop-two-inputs-faithful-brick.md)

Dependencies: the F₅ AR-closure certificate and Auslander's finite-component
theorem identified in the note.

### 47. Split finite-type field transport preserves brick dimensions but not cuts

Status: proved/agent

Statement: For a split finite-dimensional representation-finite k-algebra,
every indecomposable has endomorphism residue field k and is absolutely
indecomposable. If k=F_q, extension to its algebraic closure bijects
indecomposable classes and preserves dimensions and endomorphism dimensions;
hence the brick dimension spectra agree. This transports existence of a
smaller brick, but not its realization as a submodule or quotient of a
given brick. Over F₂ the outward D₄ quiver has a faithful dimension-five
brick with no brick simple cut, although a dimension-four brick exists.
Here split means every ordinary simple has endomorphism ring k.

Evidence:

- [Field transport and the D₄ obstruction](notes/2026-10-04-163515-field-transport-and-finite-field-brick-cuts.md)

Dependencies: Ringel's arbitrary-field split covering statement and
Deng–Du's Frobenius-orbit theorem, identified with exact locators in the note.

### 48. Cartan bounds for faithful bricks and finite ray-category models

Status: proved/agent

Statement: Let A be a basic standard representation-finite algebra over an
algebraically closed field of arbitrary characteristic. If Z(A)=k, then
dim e_jAe_i≤3 for every pair of primitive vertices. In particular this
holds whenever A admits a faithful brick, and for A/ann(M) whenever M
is a brick over a basic representation-finite algebra. If there are r
simple modules, dim A≤3r². If (rad A)³=0, every Cartan entry is at most
two and dim A≤2r².

For each r, finitely many integral ray-category algebras with
zero-one structure constants contain models for all basic representation-finite
algebras with r simples admitting a faithful brick over any algebraically
closed field. Every brick over a basic representation-finite algebra with
r simples has dimension at most max{6r²,1000}. For each finite ray-category
that is representation-finite over one field, the brick dimension spectrum
of its linearization is the same over all algebraically closed fields.
Consequently the full finite-type brick no-gap question holds over one
algebraically closed field if and only if it holds over every such field.
No bound on r for a hypothetical counterexample is asserted.

Evidence:

- [Maximal corner socles and the complete two-point classification](notes/2026-10-04-165628-cartan-entries-of-faithful-brick-quotients.md)
- [Radical-cube-zero refinement](notes/2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md#the-radical-cube-zero-boundary)

- [Finite models, the AR Hom-matrix argument and characteristic transport](notes/2026-10-04-170407-finite-brick-models-and-characteristic-transport.md)

Dependencies: the distributive characterization, standardness theorem for
finite-type algebras with a faithful indecomposable, and Bongartz–Gabriel's
two-point classification, with locators in the note. The finite-model and transport statements also use Bongartz’s dimension bound, ray-category field independence and faithful-indecomposable standardness.

### 49. Preprojective quotients of types A and D have no gaps

Status: proved/agent

Statement: Let Π be a Dynkin preprojective algebra of type Aₙ or Dₙ over
any field, or of type E₆ over the algebraic closure of F₅. Every quotient
Π/I has no gaps in its brick dimensions, without a representation-type
assumption. For every Π-brick B, the algebra Π/ann(B) surjects onto the
hereditary path algebra of an orientation of supp(B). Equivalently, there
is a thin brick T on exactly that support with ann(B)⊆ann(T).
The smaller bricks need not be submodules or quotients of B.

Evidence:

- [All-rank A/D construction](notes/2026-10-04-174359-hereditary-quotients-of-type-a-and-d-faithful-bricks.md)
- [E₆ all-quotient argument](notes/2026-10-04-173340-no-gap-for-all-d6-and-e6-preprojective-quotients.md)
- [Exact certificate manifest](../../results/brick-conjectures/preprojective-quotient-no-gap.md)

Dependencies: Asai's explicit classification and IRRT's layer theorem;
the E₆ case additionally uses the exact QPA certificates.

### 50. A finite-type brick can have no brick simple cut

Status: proved/agent

Statement: Over every algebraically closed field there is a basic connected
ten-dimensional representation-finite algebra with radical cube zero and a
faithful rigid seven-dimensional brick having no six-dimensional brick
submodule or quotient. Every local Hom/Ext cut margin of this brick is zero.
It has faithful indecomposable six-dimensional submodules that are not
bricks. The same algebra has a faithful six-dimensional brick, and a simple
quotient of the seven-dimensional brick is a degeneration of such a brick.
Thus neither brick accessibility nor preservation of brickness under
faithful indecomposable simple cuts is necessary for dimension no-gap.

Evidence:

- [Construction, all cuts and deformation](notes/2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md)
- [Exact finite-type certificate](../../results/brick-conjectures/faithful-inaccessible-brick.md)

Dependencies: 47 for split-census scalar extension; 48 for transport of the
fixed standard ray category to every algebraically closed characteristic.

### 51. Graded companions preserve brick spectra and degeneration orders

Status: proved/agent

Statement: For every basic representation-finite algebra A over an
algebraically closed field, its projective companion A₀ reconstructed from
gr_rad ind(mod A) is representation-finite. The indecomposable-label
correspondence extends additively to a bijection on module isomorphism
classes preserving dimension vectors, all Hom dimensions and, for modules
of equal dimension vector, degeneration order. It therefore preserves the
complete brick-vector list and which module labels lie in a brick-orbit
closure. No exact functor between mod A and mod A₀, or preservation of
a specified simple-cut sequence, is asserted.

Evidence:

- [Companion transport and its application boundaries](notes/2026-10-04-192317-graded-companions-and-cleaving-boundaries-for-brick-no-gap.md)

Dependencies: multiplicative-basis-conceptual-proof:13 and the classical
mesh reconstruction at its recorded proved/agent status; Zwara's finite-type
Hom-order theorem identified in the note.

### 52. Brick-finite special-biserial algebras and central extensions have brick accessibility

Status: proved/agent

Statement: Over every algebraically closed field, every nonsimple brick M
over a basic finite-dimensional brick-finite special-biserial algebra A has
a brick submodule or quotient of dimension dim M−1. The same conclusion
holds whenever A/J is brick-finite special biserial, where J is the ideal
generated by Z(A)∩rad A. Consequently every brick is recursively accessible
through bricks, and every nonzero such algebra has brick dimension spectrum
{1,2,…,D} for some finite D. This includes every representation-finite
biserial algebra. The unrestricted representation-finite question remains open.

Evidence:

- [Brick-finite extension and central-quotient transport](notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md)
- [Proof through faithful gentle quotients and endpoint Hom/Ext identities](notes/2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md)
- [Independent agent audit accepting the proof and its dependencies](notes/2026-10-18-070943-biserial-brick-accessibility-independent-audit.md)
- [Independent audit accepting the brick-finite and central-quotient extensions](notes/2026-10-18-084938-brick-finite-special-biserial-independent-audit.md)

Dependencies: 45, 55; Plamondon's gentle finite-type theorem,
Schroll–Treffinger–Valdivieso's brick-band exclusion, Butler–Ringel,
Wald–Waschbüsch and Skowroński–Waschbüsch, at the linked source locators.
The finite-type biserial theorem and its brick-finite special-biserial and
central-quotient extensions passed independent agent audits; none is owner-checked.

### 55. Faithful quotients of brick string modules are gentle

Status: proved/agent

Statement: Let A be a finite-dimensional string algebra over any field and
let M be a brick string module. The algebra A/ann_A(M), in the presentation
induced after deleting unused vertices and arrows, is gentle. In particular
its defining ideal is monomial and generated by quadratic paths. No
representation-finiteness assumption is needed. If A is brick-finite over
an algebraically closed field, this faithful quotient is additionally
representation-finite.

Evidence:

- [Faithful-quotient lemma and full proof](notes/2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md#1-a-faithful-brick-string-has-a-gentle-acting-algebra)
- [Independent audit accepting the arbitrary-field statement](notes/2026-10-18-070943-biserial-brick-accessibility-independent-audit.md#faithful-quotient-claim-56)
- [Independent audit of the finite-type consequence under brick-finiteness](notes/2026-10-18-084938-brick-finite-special-biserial-independent-audit.md#why-brick-finiteness-suffices)
- [Finite-type consequence under brick-finiteness](notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md#1-brick-finite-string-algebras-have-finite-type-faithful-brick-quotients)

Dependencies: the standard string-module construction; Plamondon,
arXiv:1809.06313v3, Theorem 1.1, for the finite-type consequence.

## Minimal brick-infinite algebras and faithfulness

### 56. A nondistributive minimal brick-infinite algebra has exactly five unfaithful bricks

Status: proved/agent; the proposed implication from nondistributivity is refuted.

Statement: Over every algebraically closed field the algebra on two vertices
with square-zero loops x and y, a single arrow a from the first vertex to the
second, and no other relations is minimal brick-infinite. Its lattice of
two-sided ideals is nondistributive. Exactly five isomorphism classes of its
bricks are unfaithful, answering negatively the question after Theorem 5.4
of Mousavand–Paquette, *Minimal (τ-)tilting infinite algebras*.

Evidence:

- [The common socle ideal, a faithful family, and the five quotient bricks](notes/2026-11-18-094400-five-unfaithful-bricks-in-a-nondistributive-minimal-brick-infinite-algebra.md)

Dependencies: none in this catalog.

### 58. An elliptic family refutes Ringel’s brick-tame dichotomy

Status: proved/literature

Statement: There is a basic connected 16-dimensional ℚ-algebra whose scalar extension to every algebraically closed field of characteristic zero is neither brick-tame nor strictly wild. In each dimension vector finitely many algebraic curves and points cover the bricks up to isomorphism. In vector (2,6) an open of the elliptic curve Y²=X³−2X parametrizes distinct bricks, and every rational family meets only finitely many of their isoclasses.

Evidence: [Proof audit of hexagon:2612.00551v1, Part I](notes/2026-12-06-173257-six-negative-results-proof-audit.md#i-ringels-dichotomy).

Dependencies: none within this catalog.

### 59. Stable tameness does not imply brick-tameness

Status: proved/agent

Statement: Over each algebraically closed field of characteristic zero there is a basic connected finite-dimensional algebra for which every nonempty King stable moduli space of an irreducible representation component has dimension at most one, yet rational one-parameter families cannot cover almost all bricks in every dimension vector. Thus the four tameness notions in Mousavand–Paquette’s question do not all coincide.

Evidence: [Stable moduli as images of the parameter curves](notes/2026-12-06-173257-six-negative-results-proof-audit.md#consequences-for-the-brick-records).

Dependencies: Claim 58.

### 60. Spread-directedness on comparable pairs

Status: proved/agent

Statement: For any poset and any field, the connected spread modules are directed exactly when the graph on all a≤b with (a,b)→(c,d) iff c≤b and a≰d has no directed cycle. Failures use at most two sources and two targets per spread. The condition is hereditary on induced subposets and detected on finite ones, with minimal obstructions of unbounded size. The finite test takes O(n⁴) time. For nonempty products of chains, after deleting singleton factors, precisely the chains and the two-factor ladders with one factor of size two pass. A separate finiteness condition on the indicated intervals covers finite-support spreads.

Evidence: [Forbidden comparisons, two zigzags and the ladder classification](notes/2026-12-23-122202-spread-directedness-on-comparable-pairs.md)

Dependencies: none

### 61. Counting the two minimal infinite types of special biserial algebras

Status: proved/agent

Statement: For special biserial bound-quiver algebras over any field the three fixed-rank counts in Mousavand’s question are R_n−C_n−D_n, C_n+D_n and C_n+B_n in the explicit sums linked below. The first is asymptotic to K n! for an explicit K>0. The other two are each asymptotic to n² 2^n/32 and their difference to 3n 2^n/16. The proportion of minimal representation-infinite classes arising by gluing barbells with nonserial bars tends to one.

Evidence: [Isomorphism, field independence and short counts](notes/2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md), [node matching formula and asymptotics](notes/2026-12-23-155016-counting-node-gluings-of-cycles-barbells-and-wind-wheels.md). [Numerical values through rank 40](../../results/brick-conjectures/special-biserial-counts.md) are supplementary.

Dependencies: Ringel’s classification and primitive word theorem, Mousavand–Paquette’s minimal brick-infinite biserial classification, the brick criterion of Demonet–Iyama–Jasso and enomoto-questions:42.

### 62. A generic-brick criterion for rational brick-tameness

Status: proved/agent

Statement: For any finite-dimensional algebra over an algebraically closed field, brick-tameness through dimension D is equivalent to finiteness and rationality of the generic bricks with endomorphism field of transcendence degree one through endolength D, together with finiteness and rational descent of the two submodule and quotient tests S_G(d) for 2 endolength(G)≤d≤D. Dropping rationality gives coverage by arbitrary curves. In dimension d the curves of brick classes are counted by the generic bricks of this kind of endolength d plus the conjugacy orbits meeting the smaller-endolength tests.

Evidence: [The moduli field and a minimum-rank map between conjugates](notes/2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md)

Dependencies: The curve and endomorphism arguments of brick-semibrick-bicompact:12, Tsen's theorem and the free PGL quotient.

### 63. Generic-brick counts and endomorphism rings do not characterize brick-tameness

Status: proved/agent

Statement: Over every algebraically closed field k of characteristic zero a 12-dimensional square-zero extension of the Kronecker algebra has exactly the inflated rational generic brick, with endolength two and endomorphism field k(t). Nevertheless a family of bricks of vector (2,2) requires elliptic parameters. Finitely many curves and exceptions suffice in each dimension. The smaller-endolength tests in Claim 62 cannot be omitted.

Evidence: [The Kronecker bimodule, division-ring argument and residual path categories](notes/2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md)

Dependencies: The transform and regular-pencil analysis of hexagon:2612.00551v1 used for Claim 58, the indicated Dynkin results of Geiß–Leclerc–Schröer, Demonet–Iyama–Jasso and Sentieri.

### 64. Counting generic bricks and one-parameter families for tame algebras

Status: proved/agent

Statement: Over algebraically closed fields for tame finite-dimensional algebras the minimum number of rational families covering almost all bricks of dimension d is the number of generic bricks of endolength d, also vector by vector. Every finitely supported profile of nonnegative integers with value zero at one occurs for a connected gentle algebra. In particular a uniform bound of one allows arbitrarily large finite totals.

Evidence: [Counting the homogeneous mouths and realizing the profiles](notes/2026-12-23-160106-counting-brick-families-and-generic-bricks-for-tame-algebras.md)

Dependencies: Crawley-Boevey, Tame algebras and generic modules, §§4–5, Bautista–Pérez–Salmerón arXiv:2408.16127v2, string and band classification.

### 65. A cone of projective presentations for homogeneous brick families

Status: proved/agent

Statement: For basic finite-dimensional A over an algebraically closed field let C have projective columns and K consist of x∈ker(C+Cᵀ) with Σ_i x_i dim I e_i ≥ 0 for all ideals I. If every proper quotient is brick-finite, K is zero or a ray with strict inequalities at nonzero ideals and one-dimensional kernel. For tame A the integral points of K have unique decompositions into mutually generically Hom-orthogonal homogeneous brick families of projective and injective dimension at most one. If the alternating pairing xᵀCy is nonzero on span K for A or one of its quotients then the generic-brick counts per endolength are unbounded.

Evidence: [The projective embedding conditions, uniqueness and growth estimate](notes/2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md)

Dependencies: Claims 62 and 64, optimal projective embeddings in brick-semibrick-bicompact, the argument of brick-semibrick-bicompact:65 and regularity of matrix substitutions.

### 66. A tame minimal brick-infinite algebra has at most one generic brick

Status: proved/agent

Statement: Over any algebraically closed field a tame finite-dimensional algebra with no generic brick on any proper quotient has at most one generic brick. This includes all tame minimal brick-infinite algebras. In the basic case existence is equivalent to K≠0 in Claim 65 and the endolength vector is C times the primitive integral generator. For any tame algebra of dimension D and rank r, existence of an infinite family of bricks in one dimension implies one in composition length at most D(2D)^(r−1).

Evidence: [Collective faithfulness, uniqueness and the cofactor bound](notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md)

Dependencies: Claims 62, 64 and 65, Sentieri's theorem on infinite bricks.

### 67. An infinite rigid semibrick does not force strict wildness

Status: proved/agent

Statement: Over every algebraically closed field of characteristic zero there is a basic connected 16-dimensional wild but rationally brick-tame algebra with an infinite semibrick of vectors (4n+2,4n+2) for n≥1 and vanishing Ext¹ between every ordered pair including self-pairs. It is not strictly wild. It has just one generic brick of endolength two and the numbers of brick families are one in dimension two, two in every larger even dimension and zero in odd dimensions.

Evidence: [The two twists, the additional edge and the extension calculation](notes/2026-12-23-161630-an-infinite-rigid-semibrick-over-a-brick-tame-wild-algebra.md)

Dependencies: The Kronecker table, the division-ring pencil argument of Claim 63 and Sentieri’s theorem for the generic-brick count.
