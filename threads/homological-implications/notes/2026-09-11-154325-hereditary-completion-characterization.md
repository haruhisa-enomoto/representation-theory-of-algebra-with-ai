# The hereditary-completion characterization

Date: 2026-09-11T15:43:25+09:00
Agent: /root; independent proof audit by /root/last_layer_audit
Status: proved/agent. The complete argument and its written integration
passed independent proof audit; no owner verification is claimed.

## Statement and pre-existing target

Let k be an algebraically closed field, let d≥3, and let A be a
finite-dimensional k-algebra of global dimension at most d. Suppose A
is ν_d-finite. Then its undeformed (d+1)-Calabi–Yau completion

    Π=Π_(d+1)(A)

is F-liftable if and only if A is hereditary.

Here Π=T_A(Θ), where Θ is a cofibrant representative of
RHom_(A^e)(A,A^e)[d]. Put C(Π)=per Π/pvd Π, where pvd denotes the
objects with finite-dimensional total cohomology, and put

    F=add Π * add Π[1] * ... * add Π[d−1].

The star denotes extension closure in the triangulated category.
F-liftability means that every d-cluster-tilting object of C(Π) has
a silting lift belonging to F. In the stated global-dimension range,
Π is connective and ν_d-finiteness means that H^0Π is finite-dimensional.
We use right modules, H^r(X[s])=H^(r+s)(X), and D=Hom_k(−,k).
Products of paths are written in traversal order.

This is Hanihara–Iyama's formally labelled conjecture in
*Silting correspondences and Calabi–Yau dg algebras*,
[arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`references/items/arxiv/2508.12836v2/source/correspondence.tex`,
lines 2225–2228. The exact target was already recorded in claim 154 and
the [11:48 note](2026-09-11-114819-two-vertex-detection-for-calabi-yau-completion-liftability.md)
before the owner's existing-pool restriction and the free goal at 14:04.
The theorem covers the entire global-dimension range, including d,
over the permitted algebraically closed field. It imposes no quiver
or pairwise-extension hypothesis. No assertion of descent to arbitrary
non-split fields is needed or made.

The converse is Hanihara–Iyama's proposition at source lines 2020–2022.
We prove the forward implication. Ordinary Morita equivalence permits
replacing A by a basic algebra: Calabi–Yau completion is Morita
equivariant, and this equivalence identifies the additive categories of
canonical projectives, hence their fundamental domains and liftability.
Keller's *Deformed Calabi–Yau completions*, arXiv:0908.3499v5,
`source/arxiv-source.tex`, lines 1685–1696, supplies the completion
equivariance. We henceforth assume A basic.

## 1. An injective-dimension bound from a presilting truncation

Let R be a homologically smooth connective n-Calabi–Yau dg algebra,
with n≥3 and finite-dimensional H=H^0R. Write N=τ_≤−1R. If N is
presilting as a right R-module, then

    pd(_H DH)≤n−2, equivalently id(H_H)≤n−2.       (1)

This is a one-sided conclusion with its side specified. It will suffice
for the proof; no Gorenstein-symmetry conjecture is being used.

There is a triangle N→R→H→N[1]. For t>0, the vanishing of positive
cohomology of N and relative Calabi–Yau duality give

    Hom_R(N,N[t]) ≅ Hom_R(H,N[t+1])
                  ≅ D Hom_R(N,H[n−1−t]).

When s=n−1−t≥1, the same triangle gives

    Hom_R(N,H[s]) ≅ Ext_R^(s+1)(H,H).

Consequently presiltingness forces Ext_R^r(H,H)=0 for 2≤r≤n−1.
Degree one vanishes because the heart is mod H and H is projective
there. Negative degrees vanish by the standard t-structure. Relative
Calabi–Yau duality kills degrees above n. Thus C=RHom_R(H,H), viewed as
a complex of left H-modules by postcomposition on its target, has

    H^0(C)=H,  H^n(C)=DH,  H^r(C)=0 otherwise.   (2)

The left action on the top group in (2) is the usual left action on DH:
naturality of the duality turns postcomposition on Ext^n into the dual
of right multiplication on End_R(H)=H.

We need more than the cohomology description. The following resolution
construction gives the required finite projective complex without
assuming that R has a chosen strict minimal semifree model.

Start with M_0=H. Inductively choose P_i in add R and a morphism
P_i→M_i inducing the projective cover of H^0M_i. Complete it to a triangle

    M_(i+1) → P_i → M_i → M_(i+1)[1].           (3)

All M_i are connective. For every simple H-module S, minimality and
dimension shifting give

    Hom_R(M_i,S)=Ext_R^i(H,S),
    Hom_R(M_i,S[r])=Ext_R^(i+r)(H,S) for r≥1.  (4)

For completeness, Hom_R(M_i,S)=Hom_H(H^0M_i,S), and a projective cover
induces an isomorphism Hom_R(M_i,S)→Hom_R(P_i,S). Apply Hom_R(−,S[r])
to (3), using Hom_R(P_i,S[r])=0 for r≠0, to obtain the induction.
The required covers are finite: smoothness makes H perfect, and S has
finite-dimensional total cohomology, so the groups on the right of (4)
are finite-dimensional. Finite-dimensional maps to the finitely many
simples imply a finite-dimensional top of
H^0M_i. Since rad H is nilpotent, a finite top generates the whole
module and gives a finite projective cover.

Relative Calabi–Yau duality and t-structure orthogonality imply

    Ext_R^r(H,S)=0 for r>n.

Hence (4) shows that Hom_R(M_(n+1),S[r])=0 for all r≥0 and all simples.
A nonzero connective object has a highest nonzero cohomology module;
projecting to that cohomology and then to a simple quotient produces
a nonzero map to some S[r], r≥0. It follows that M_(n+1)=0.
Also P_0=R and P_1=0, since H^0M_1=H^0N=0.

Apply RHom_R(−,H) to the finite tower (3). Every
Q_i=Hom_R(P_i,H) is a finitely generated projective left H-module.
Backward induction from M_n=P_n expresses C as a bounded complex

    Q_0 → Q_1 → Q_2 → ... → Q_n

in degrees 0 through n. Indeed, each contravariant triangle is a
shifted cone of a map from the projective module Q_i to the complex
already constructed for M_(i+1), so its map is represented by an
ordinary chain map. Here Q_0=H and Q_1=0. The degree-zero copy of H
therefore splits as an ordinary complex. By (2), the remaining complex
gives an exact sequence

    0 → Q_2 → Q_3 → ... → Q_n → DH → 0.

This proves (1). In particular, Hanihara–Iyama's truncation proposition
at source lines 1678–1684 implies that every F-liftable R in the
(d+1)-Calabi–Yau setting satisfies id(H_H)≤d−1.

## 2. The tensor grading and one-vertex reductions

Put J=rad A and E=Ext_A^d(DA,A). Since Θ is connective, taking
degree-zero cohomology in each tensor length gives an algebra isomorphism

    H=H^0Π=T_A E.                               (5)

The reason is that degree-zero cohomology of a derived tensor product
of connective complexes over an ordinary algebra is the ordinary
tensor product of their degree-zero cohomologies.

The positive tensor-weight ideal is nilpotent, because H is finite-dimensional.
Thus rad H=J⊕H_(>0). The arrow space of H consists of the old arrows
J/J² and the new arrows E/(JE+EJ). Moreover, the tensor universal property
gives

    H/(HJH)=T_(A/J)(E/(JE+EJ)).                  (6)

Since A is split basic, the right side is the free path algebra of the
new-arrow quiver. Its finite-dimensionality forces that quiver to be
acyclic. In particular there are no new loops or new–new two-cycles.
Finite global dimension excludes old loops, so H has no loops.

Suppose Π is F-liftable. Deleting every vertex except i by the derived
idempotent quotient gives

    R_i=Π//(1−e_i),  H^0R_i=k.

The quotient is again connective, smooth, (d+1)-Calabi–Yau and F-liftable
by Hanihara–Iyama's corollary at source lines 1876–1883. Their local
classification at 1905–1920 gives R_i≃k[t], |t|=−d. The augmentation
module over this dg algebra has self-Ext only in degrees 0 and d+1.

Restriction along a derived idempotent quotient is fully faithful, and
its image consists of the modules on which the deleted projectives act
acyclically. In particular it contains the surviving simple S_i. Hence

    Hom_D(Π)(S_i,S_i[r])=0 for r≠0,d+1.          (7)

The actual dg algebra maps A→Π→A compose to the identity. Inflation
along the augmentation, followed by restriction along the inclusion,
is the identity on D(A). Therefore Ext_A^r(S_i,S_j) injects into
Hom_D(Π)(S_i,S_j[r]) for every i,j,r. In particular (7) and gldim A≤d
make every simple A-module exceptional.

We use the following general bound-quiver theorem of Geiß–Leclerc–Schröer:
a finite-dimensional algebra of finite global dimension with an oriented
two-cycle has a simple S with Ext²(S,S)≠0. Its exact source is
*Rigid modules over preprojective algebras*,
[arXiv:math/0503324v3](https://arxiv.org/abs/math/0503324v3),
`source/arxiv-source.tex`, Proposition `2cycleresult`, lines 1279–1286,
proof 1289–1342. The result concerns arbitrary bound-quiver algebras;
it does not assume the algebra is preprojective.

Apply this theorem to A. Equation (7) excludes old–old two-cycles.
By (6), any two-cycle remaining in H must contain one old and one new
arrow. We next exclude these mixed cycles.

## 3. Excluding a mixed cycle

Assume there is a mixed two-cycle on vertices i,j. Label them so that
the old arrows are a_1,...,a_m:i→j, with m≥1, and the new arrows are
b_1,...,b_q:j→i, with q≥1. There are no old arrows in the reverse
direction and no new arrows in the forward direction, by the preceding
exclusions. Delete all other vertices, with their sum denoted by e:

    R'=Π//e,  H'=H/HeH.

The quotient R' is again F-liftable and satisfies the hypotheses of (1).
Thus

    pd(_H' DH')≤d−1.                            (8)

The surviving old algebra is

    B=A/AeA=k(a_1,...,a_m:i→j).

It has radical square zero and no relations. Applying the tensor
universal property to (5) yields

    H'=T_B E',  E'=B⊗_A E⊗_A B.                (9)

Passing to this quotient does not create Gabriel arrows: modulo the
radical square it retains exactly the arrows whose two endpoints survive.
Consequently E' has a minimal B-bimodule generating space consisting
exactly of the b_β. Choose a projective B-bimodule cover F_B→E', and
write its kernel as K. Its basis consists of the paths with exactly
one b and at most one a on each side:

    b_β,  a_α b_β,  b_β a_γ,  a_α b_β a_γ.    (10)

This follows from rad²B=0 and the source and target of b. Minimality
means that the b-component of K is zero. Equivalently K is contained in
(rad B)F_B+F_B(rad B). There is no mixing of the four displayed lengths
within an endpoint component: their endpoints are respectively (j,i),
(i,i), (j,j), and (i,j).

Both simples of H' have vanishing second self-extension in mod H'.
To see this, a further derived quotient to one vertex gives k[t] as
above, so their second self-extensions in D(R') vanish. For any heart
of a t-structure, the natural map

    Ext²_heart(U,V) → Hom_triangulated(U,V[2])   (11)

is injective. A direct verification is useful here. Represent a
two-extension as the Yoneda product of 0→V→E→W→0 with a class in
Ext¹(U,W). If its triangulated product is zero, the triangle associated
to the first sequence lifts the morphism U→W[1] to U→E[1]. The
bijection for Ext¹ realizes that lift as an extension in the heart.
The exact Yoneda sequence then makes the two-extension zero. This
proves (11), without assuming that all higher heart extensions agree
with derived Hom.

Since T_B F_B is the path algebra of the quiver with arrows a and b,
equation (9) gives the presentation

    H'=kQ'/(K).                                 (12)

There are no coefficient-algebra relations in B. Any nonzero component
of K in the span of ab or ba is a quadratic relation, necessarily
minimal: the ideal has no linear relation and its product with the
arrow ideal has path length at least three. Such a relation forces
Ext²_(H')(S_i,S_i)≠0 or Ext²_(H')(S_j,S_j)≠0. Therefore both quadratic
components of K are zero. All defining relations in (12) belong to

    span{a_α b_β a_γ}.                          (13)

In particular every minimal relation starts at i and ends at j.
It follows from the degree-two terms of minimal projective resolutions
that, for right modules,

    pd S_j≤1,  id S_i≤1.                        (14)

For the second inequality apply the same statement to the opposite
algebra: there is no minimal relation ending at i. Notice that we do
not conclude that H' has finite global dimension merely from its
presentation or from (14).

Pass instead to left modules. Equation (14) says pd DS_i≤1 and
id DS_j≤1. By (8), every finite injective left H'-module has finite
projective dimension, since it is a summand of a finite sum of DH'.
A length-one injective resolution of DS_j therefore puts DS_j in
per H', so it also has finite projective dimension. Both left simples
have finite projective dimension, and hence H' has finite global
dimension.

We may now apply the Geiß–Leclerc–Schröer theorem to H'. Its two-cycle
forces a second self-extension of a simple, contradicting (11).
This excludes every mixed old/new two-cycle in H.

## 4. From two-vertex vanishing to heredity

The quiver of H now has neither loops nor two-cycles. Retain any two
vertices by a derived quotient R of Π. Its H^0 is hereditary: its
quiver has at most two vertices, no loops, and arrows in at most one
direction, so it has no paths of length two and no admissible relations.
F-liftability descends. Hanihara–Iyama's hereditary-H^0 classification,
source lines 2002–2016, gives

    H^(−a)(R)=0 for 1≤a≤d−2.                    (15)

Here is the required low-degree consequence, including its truncation
bound. Given finite H^0R-modules U,V, lift a length-one projective
presentation of U to a morphism Q_1→Q_0 in add R, and let P be its
cone. The presentation induces a map P→U, an isomorphism on H^0.
Injectivity of the original presentation and (15) show that
H^(−a)(P)=0 for 1≤a≤d−2. Thus the triangle K→P→U has
K in D^≤−(d−1)(R). For 2≤r≤d−1, the t-structure gives
Hom_R(K,V[r−1])=0, while the two-term construction gives
Hom_R(P,V[r])=0. Hence

    Hom_R(U,V[r])=0 for 2≤r≤d−1.

Fully faithful restriction from R to Π, followed by the split
inflation from A, yields Ext_A²(S_i,S_j)=0 for every pair of distinct
simples; the diagonal case is already in (7). Since d≥3, degree two
is included. In a minimal projective resolution of a simple, a nonzero
degree-two projective term would map nontrivially to some simple.
Therefore all simples have projective dimension at most one and A
is hereditary. This completes the proof.

## Evidence, source comparison and campaign completion

The new part of the proof is the truncation bound (1), followed by the
mixed-cycle argument (8)–(14). The strict-range and earlier two-vertex
arguments had already passed an independent audit, and were rechecked
as dependencies of the full argument. The [complete independent audit](2026-09-11-154325-hereditary-completion-full-independent-audit.md) by
/root/last_layer_audit includes a second pass over the written proof. The lead checked its
returns, including module sides, tensor quotient, minimal relations,
heart Ext² comparison, and the finite resolution tower.

No bounded computation enters this proof. A scratch search among
small cyclic Nakayama algebras supplied motivation, but none of its
output is needed to certify the theorem.

The exact source and the local catalog were checked before selection.
The current-goal forward-citation command

    uv run python tools/reference_citations.py arxiv:2508.12836v2 --json

has preserved output at
`data/homological-implications/hanihara-iyama-existing-pool-forward-citations.json`.
Both providers identified the correct source and completed pagination.
Semantic Scholar returned Tomonaga's arXiv:2510.26206; OpenAlex returned
no entries. Tomonaga's source was checked and does not resolve the
conjecture. It does already prove the top-Ext/new-arrow acyclicity
ingredient, so that ingredient is not claimed as a new theorem.
The current arXiv record and a further exact-terminology search at this
checkpoint supplied no matching full resolution. This is a source and
selection check, not certification of publication novelty.

The result meets the current goal: the exact formal conjecture was in
the thread before the cutoff; the proof is produced in this campaign;
the algebraically closed field assumption is permitted and leaves the
full nontrivial range intact; and all load-bearing steps have passed
independent proof audit. Evidence remains proved/agent, with no owner
verification or publication-novelty certification.

At the repository checkpoint, local evidence links and the whitespace
check pass. The strict catalog audit reports pre-existing metadata and
entry-length diagnostics in older claims. Comparing its full diagnostic
list against the pre-edit HEAD confirms no new diagnostics; claim 154
and consecutive numbering pass. Those unrelated older entries were not
rewritten as part of this mathematical resolution.

## Canonical implications

Claim 154 now records the full hereditary-completion characterization
over algebraically closed fields. The previous strict and triangular
strata are subsumed. The boundary gldim A=d is closed, and this exact
conjecture is excluded from fresh selection at the permitted field
scope. The current free goal is achieved.

The broadened campaign count becomes six: FAC, Li 3.16, Enomoto 4.8,
universal silting liftability, Guo 7.10, and this hereditary-completion
characterization. The count includes Guo's separately documented new
selection and is not a count of six from a single frozen old list.
The classical count remains one. No other open conjecture is declared
resolved, and no new thread or manuscript is created.
