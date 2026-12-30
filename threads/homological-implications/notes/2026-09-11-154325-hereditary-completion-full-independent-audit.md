# Independent audit of the hereditary-completion conjecture proof

Date: 2026-09-11T15:43:25+09:00
Original audit completed: 2026-09-11T15:34:57+09:00
Agent: /root/last_layer_audit
Status: PASS, proved/agent; mathematical audit of the root's construction.
Scope: algebraically closed fields, every d≥3, every finite-dimensional A
with gldim A≤d and ν_d-finiteness. No triangularity assumption remains.
No canonical state, Git operation, computation, or literature-novelty verdict
is part of this scratch audit.

## Verdict and precise theorem

The proposed argument proves the following instance of the exact formal
Hanihara–Iyama conjecture, with a permitted field assumption:

Let k be algebraically closed, d≥3, and A a finite-dimensional k-algebra
with gldim A≤d. Assume that A is ν_d-finite. Its undeformed
(d+1)-Calabi–Yau completion Π is F-liftable if and only if A is hereditary.

The original formal statement is in Hanihara–Iyama,
*Silting correspondences and Calabi–Yau dg algebras*,
arXiv:2508.12836v2, local source
`references/items/arxiv/2508.12836v2/source/correspondence.tex`,
lines 2225–2228. The hereditary implication is already in the source,
lines 2020–2022. The argument audited here proves the converse throughout
the stated field scope. It proves no assertion about arbitrary liftability
without the fundamental-domain condition.

I independently checked the relative-CY computation, the finite projective
tower, its module side, the tensor quotient, the presentation of its
relations, the second-Ext comparison, and the final two-cycle contradiction.
One correction is essential: for right dg modules, Hom_R(P,H) has projective
LEFT H terms. This gives finite injective dimension of the RIGHT regular
H-module. That one-sided conclusion is sufficient for the full proof.

Throughout, ordinary module Ext means right-module Ext unless a left side is
written explicitly. Shifts satisfy H^i(X[s])=H^(i+s)(X). For the elementary
quiver calculation, paths are written in traversal order, with a:i→j and
b:j→i, so aba starts at i and ends at j.

## 1. The one-sided homological lemma

Let R be a connective, H^0-finite, smooth n-Calabi–Yau dg algebra, with
n≥3. Write H=H^0R and N=τ^≤−1R, regarded as RIGHT R-modules. If N is
presilting, then

    pd(_H DH) = id(H_H) ≤ n−2.                    (1)

Only presilting is used in this one-sided assertion. In particular (1)
holds when R is F-liftable: Hanihara–Iyama, source lines 1678–1684,
shows that every negative truncation is then silting. Smoothness puts H
and all finite H-modules in per R. Relative CY duality is available with
one finite-dimensional argument; it is not being asserted for two
arbitrary infinite-dimensional modules. The definition of smooth CY and
the ambient setting are at source lines 846–855. A literal relative-duality
statement is also in Guo, arXiv:1201.1822v1,
`references/items/arxiv/1201.1822v1/source/arxiv-source.tex`, lines 343–374.

### 1.1. All the self-Ext groups of H

The triangle N→R→H→N[1] gives, for each t>0,

    Hom_R(N,N[t]) ≅ Hom_R(H,N[t+1]),

since H^tN=H^(t+1)N=0. Relative n-CY duality therefore gives

    Hom_R(N,H[v])=0 for every v≤n−2,

where v=n−t−1. For v≥1 the same truncation triangle gives

    Hom_R(N,H[v]) ≅ Ext_R^(v+1)(H,H).

Consequently Ext_R^r(H,H)=0 for 2≤r≤n−1. The heart of the standard
t-structure is mod H, so Ext_R^1(H,H)=Ext_H^1(H,H)=0. Relative CY and
t-structure orthogonality give vanishing above n and identify degree n.
Thus

    Ext_R^r(H,H) = H       if r=0,
                    DH    if r=n,
                    0     otherwise.             (2)

In degree zero we use ordinary composition, hence End_R(H_R)=H by left
multiplication. The CY isomorphism in degree n is natural and identifies
the postcomposition LEFT H-action with the usual left action on DH:
(aφ)(x)=φ(xa). Thus (2) has the correct left module structure for (1).

### 1.2. A finite tower, without a hidden strict-model hypothesis

Here is a construction avoiding an unsupported assertion that the original
dg algebra itself has strictly liftable primitive idempotents. The
idempotent-complete category add R maps equivalently to proj H under H^0.
Put M_0=H. Inductively choose P_i∈add R and a map P_i→M_i whose map on
H^0 is a projective cover, and complete it to

    M_(i+1) → P_i → M_i → M_(i+1)[1].             (3)

Every M_i is perfect, locally finite, and in D^≤0(R). For any simple
right H-module S, minimality implies that

    Hom_R(P_i,S) → Hom_R(M_(i+1),S)

is zero: on H^0 the image of M_(i+1)→P_i is contained in the radical
of the projective cover. The long exact sequence and
Hom_R(P_i,S[j])=0 for j≠0 yield

    Hom_R(M_i,S) ≅ Ext_R^i(H,S)       (i≥1),
    Ext_R^j(M_i,S) ≅ Ext_R^(i+j)(H,S) (j≥1).      (4)

Relative CY gives Ext_R^r(H,S)=D Ext_R^(n−r)(S,H)=0 for r>n.
Thus every Hom_R(M_(n+1),S[j]), j≥0, vanishes. These tests detect a
bounded-above locally finite object: if its highest nonzero cohomology is
in degree −a, its nonzero finite H-module H^−a has a simple quotient and
there is a nonzero map to that simple shifted by a. Therefore
M_(n+1)=0. The construction is genuinely finite.

Moreover P_0=R can be chosen, since H^0(R→H) is the identity. Then
M_1=N has H^0=0, so P_1=0. The finite tower realizes H by projective
cells P_i[i], i=0,…,n, with this missing degree-one cell.

Apply RHom_R(−,H), using H as an (H,R)-bimodule. Each P_i goes to a
finite projective LEFT H-module in degree zero. Successive triangles in
D(H-left) therefore realize RHom_R(H,H) by a bounded ordinary complex C
of finite projective left H-modules, with

    C^0=H,  C^1=0,  C^i=0 outside 0,…,n.

This may be obtained by realizing the finite tower in K^b(proj H); its
fully faithful embedding in D(H) ensures that no strict-cell assumption
on R is needed. The gap in degree one splits C^0 off as an actual
complex summand. By (2), the remaining complex gives an exact sequence

    0 → C^2 → C^3 → … → C^n → DH → 0.

This proves pd(_H DH)≤n−2, equivalently id(H_H)≤n−2.

### 1.3. Optional two-sided strengthening under full F-liftability

The stronger statement proposed by the root also passes: if R is
F-liftable, then H is (n−2)-Iwanaga–Gorenstein. Indeed,
RHom_R(−,R):per R→per(R^op) is a contravariant equivalence and preserves
the finite-dimensional subcategories, since there it identifies with
D[−n]. It therefore induces an anti-equivalence of cluster categories.
After shifting by n−2, it takes

    add R * add R[1] * … * add R[n−2]

onto the corresponding fundamental domain of R^op, reversing extension
order. It preserves silting and cluster-tilting objects. Hence
F-liftability is invariant under taking the opposite dg algebra, and
(1) applied on both sides proves the stated Iwanaga–Gorenstein bound.

This audit does NOT infer both sides from N presilting alone. That stronger
one-hypothesis assertion has not been needed or established here. No
Gorenstein-symmetry conjecture is used.

## 2. The degree-zero completion and its arrows

Replace A by a basic Morita equivalent algebra; this does not alter the
conclusion or the completion/liftability condition. Set

    E=Ext_A^d(DA,A),       H=H^0Π=T_A E.

The equality follows because the shifted inverse dualizing bimodule is
connective when gldim A≤d, and H^0 of derived tensors of connective
objects is the ordinary tensor of their H^0 modules. Finite-dimensional
H is precisely the hypothesis supplied by ν_d-finiteness in this setting.

Let J=rad A and l=A/J. The quotient by the two-sided ideal generated by J
is

    H/(H J H) = T_l(E/(JE+EJ)).

This is a free path algebra, and it is finite-dimensional. Its quiver,
the quiver of new arrows, is therefore acyclic. In particular it has
neither loops nor pairs of opposite arrows. The fact that finite
ν_d-finiteness excludes cycles made only from degree-d Ext is already
visible in Tomonaga, arXiv:2510.26206v2,
`source/On_silting_mutations_preserving_global_dimension.tex`,
lines 754–774; no novelty for that sublemma is asserted.

The radical of H is J⊕H_(positive tensor degree). Its square has degree
zero J^2, degree one JE+EJ, and contains every component of tensor degree
at least two. Thus the arrows of H are exactly the old arrows of A
and these new arrows. Finite global dimension gives no loops in A;
there are no new loops either, so H has no loops.

## 3. Vanishing of diagonal second extensions

For any vertex v of H, delete all other vertices by a derived idempotent
quotient R_v of Π. Hanihara–Iyama's corollary at lines 1876–1883 says
that this quotient is again F-liftable and (d+1)-CY. It is connective,
and H^0(R_v) is the ordinary quotient of H. Since the quiver of H has
no loops, this one-vertex ordinary quotient is k.

The source theorem at lines 1900–1915 identifies R_v with k[t], |t|=−d.
Its simple module has derived self-Ext only in degrees 0 and d+1;
in particular its degree-two self-Ext vanishes. Restriction from a
derived idempotent quotient is fully faithful and contains the surviving
simple. Therefore every vertex simple satisfies

    Ext_Π^2(S_v,S_v)=0.                            (5)

The augmentation Π→A and inclusion A→Π split the inflation map on all
ordinary Ext groups, so Ext_A^2(S_v,S_v)=0 as well.

Geiss–Leclerc–Schröer, *Rigid modules over preprojective algebras*,
arXiv:math/0503324v3,
`references/items/arxiv/math-0503324v3/source/arxiv-source.tex`,
lines 1279–1342, proves that a finite-global-dimension bound-quiver
algebra with an oriented two-cycle has nonzero Ext^2(S,S) for some
simple S. Its setup is an arbitrary bound-quiver algebra, at lines
1224–1234; no preprojective hypothesis is imposed in this result.
Consequently the old arrows have no two-cycles. Combined with §2, the
only possible two-cycle in H is mixed: an old arrow in one direction
and a new arrow in the other.

## 4. The mixed two-cycle quotient

Suppose such a cycle exists, with old arrows a:i→j and new arrows b:j→i.
There may be several arrows in either indicated direction. Let e delete
all other vertices, and put

    R'=Π//e,       H'=H/HeH,
    B=A/AeA,      E'=B⊗_A E⊗_A B.

As before R' is connective, H^0-finite, CY and F-liftable. Ordinary tensor
algebra base change, or its universal property, gives the exact equality

    H'=T_B E'.                                    (6)

The ordinary quiver of A has neither loops nor an old–old two-cycle.
Thus B is the path algebra of the generalized Kronecker quiver consisting
of the old arrows a:i→j. No length-two old path survives, so B has no
relations. The top of the B-bimodule E' is the retained part of
E/(JE+EJ). New-arrow acyclicity therefore says that its minimal
bimodule generators are precisely arrows b:j→i; no new generator occurs
in the other direction or at either vertex.

Let V be their vector space and take the minimal free B-bimodule cover
F→E', with kernel K. Its basis paths contain exactly one new generator.
Since the old arrows point only i→j, the possibilities are exactly

    b,        ab,        ba,        aba.           (7)

These four components have endpoints respectively (j,i), (i,i), (j,j),
(i,j). Minimality of the cover gives no kernel in the b component.
The tensor algebra T_B F is the free path algebra on a and b, and
the kernel of T_B F→T_B E' is the ideal generated by K. This is an
ordinary presentation, not a replacement of R' by its H^0 for derived
calculations.

The diagonal second Ext groups of H' vanish. In detail, restriction from
R' to Π identifies their simples' derived Ext groups with (5). For the
heart of any t-structure, the realization map on Yoneda Ext^2 is
injective. Hence

    Ext_H'^2(S_i,S_i)=Ext_H'^2(S_j,S_j)=0.          (8)

For clarity, this injectivity requires no realization equivalence:
factor a two-extension through its middle image K. If its composite
connecting morphism vanishes in the ambient category, the first
degree-one connecting morphism lifts across the second short exact
sequence. The lifted morphism corresponds to a heart extension because
Ext^1 of the heart equals ambient Hom[1]. Pulling that extension back
gives exactly the Yoneda null-equivalence of the original two-extension.

Any nonzero element of K in the ab or ba component is a nonzero
quadratic minimal relation. It cannot be generated by longer relations,
and no linear b relation exists. The bound-quiver description of simple
Ext^2 would therefore make one group in (8) nonzero. Thus these two
components of K are zero. Equation (7) now gives

    K ⊆ span{aba}.                                (9)

This proves the claimed presentation: every relation is generated by
relations starting at i and ending at j. In particular no minimal
relation starts at j or ends at i. There is no hidden assumption that
the relations are monomial, or that there is only one a or b.

## 5. Finite global dimension and contradiction

For right modules over the presentation in §4, the absence of minimal
relations starting at j gives pd S_j≤1. The absence of minimal relations
ending at i gives id S_i≤1. Equivalently, on the left side,

    pd(DS_i)≤1,       id(DS_j)≤1.

Apply the one-sided lemma of §1 to R'. It gives pd(_H' DH')≤d−1,
so every finite left injective has finite projective dimension. A
length-one left injective resolution of DS_j consequently shows that
DS_j has finite projective dimension too. Both left simple H'-modules
therefore have finite projective dimension, and H' has finite global
dimension. This step does not assume the general Gorenstein-symmetry
conjecture and does not need §1.3.

But the arrows a and b survive as the ordinary quiver of H', so that
quiver has a two-cycle. Geiss–Leclerc–Schröer's result now contradicts
(8). Therefore no mixed two-cycle exists.

We have proved that the whole ordinary quiver of H=H^0Π has neither loops
nor oriented two-cycles. The already independently audited two-vertex
criterion HI154 then applies: each two-vertex quotient has hereditary
H^0; F-liftability gives the source's negative-cohomology gap; that gap
annihilates Ext_A^2 between the retained simples. Running through all
pairs gives Ext_A^2(S_i,S_j)=0 for all simples, hence gldim A≤1.

For the precise earlier proof, see
`threads/homological-implications/notes/2026-09-11-114819-two-vertex-detection-for-calabi-yau-completion-liftability.md`,
sections “A low-degree dg lemma”, “Reduction to two vertices”, and
“Returning to the original algebra”. Its relevant source input is the
Hanihara–Iyama hereditary-H^0 theorem, lines 2002–2016. None of the
earlier note's historical open-status sentences is used as current
mathematical state in this audit.

Thus A is hereditary. Together with the source's converse, this proves
the theorem in the first section, including the gldim A=d boundary and
algebras whose original quiver is not acyclic.

## Limits of this audit

This is a complete independent mathematical proof audit within the stated
algebraically closed field scope. It is not owner verification and does
not certify publication novelty or absence of an earlier resolution.
The proof is purely structural; no finite computation is invoked. The
root remains responsible for source-currentness checks, canonical
promotion, and the campaign checkpoint.

## Written-proof integration check

The lead requested a bounded delta-read of the complete proof draft against
this frozen audit. /root/last_layer_audit returned PASS, specifically
checking finite-cover existence, the left DH action, ordinary Morita
reduction and the one-sided bound in the mixed-cycle argument. Its one
wording refinement was incorporated: Ext finiteness uses a perfect
source and a target with finite-dimensional total cohomology. This
paragraph records that later return; it does not change the audited proof.
