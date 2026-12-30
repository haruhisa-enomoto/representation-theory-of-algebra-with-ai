# Ordinary join-irreducibles and canonical semibricks including infinite labels

Date: 2026-12-22T03:52:00+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over **any** field k.
Write n for its number of ordinary simple types. All torsion
classes in this note are in mod A. For an arbitrary module E put

    j(E) = tors{finite quotients of E},     m(E) = {}^⊥E∩mod A.

Use 𝔐 for the maximal intervals I=[u_I,s_I] containing
no functorially finite class. For each choose just **one**
infinite almost torsion module G_I working simultaneously
at every t∈I. Such choices exist by
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md). Use the label set

    Ω = {all finite brick types} ⊔ {G_I : I∈𝔐}.

A semibrick in Ω uses ordinary Hom in Mod A. Write F(t)
for the intervals in 𝔐 through t. Let P(t) and N(t) be
the finite module types B for which respectively B and
B[1] are simple in the heart t^⊥[1]∗t.

## The result

1. The assignments j,m identify Ω bijectively with the
   **ordinary** join-irreducibles and meet-irreducibles.
   The completely irreducible ones on each side are precisely
   the finite brick labels. The remaining pairs are

       j(G_I)=u_I,                 m(G_I)=s_I.

   Each pair is recovered from **any** nonzero module in
   the common core of I. In particular this gives a description
   by infinite bricks as in
   [ENO-021](../../enomoto-questions/QUESTIONS.md#eno-021)
   in E-finite type. No pure-injectivity is imposed.
2. The two assignments

       Σ₊(t)=P(t) ∪ {G_I : I∈F(t)},
       Σ₋(t)=N(t) ∪ {G_I : I∈F(t)}

   are bijections from tors A onto the **same** collection
   of semibricks in Ω. Their inverses are respectively

       J(Σ)=⋁_{E∈Σ} j(E),        M(Σ)=⋀_{E∈Σ} m(E).

   These formulas are the canonical join and meet among
   irredundant representations, in the convention of
   [Barnard–Carroll–Zhu](https://arxiv.org/abs/1710.08837v1).
   They refine every finite representation. Either formula
   refines *all* representations, the convention of
   [Enomoto](https://arxiv.org/abs/2201.00595v1), exactly
   at the functorially finite classes.
3. The common canonical complex is flag. Its full subcomplex
   on the infinite labels indexes the Hasse components. For a
   face of infinite labels the finite part of its link is the
   semibrick complex of its finite Hom-perpendicular W_F.
   Each face with r infinite labels has at most n−3r finite
   labels. More precisely the maximum with **those** infinite
   labels is the rank of W_F.
4. The order on all torsion classes is given by

       t⊆v  ⇔  all finite-rank maps Σ₊(t) → Σ₋(v) vanish.

   Equivalently all ordinary maps vanish except possibly
   endomorphisms of common infinite labels. The permutation
   t↦M(Σ₊(t)) preserves each Hasse component. It restricts
   to the usual extended kappa map on the functorially finite
   classes. On each component it is that same map in W_F.

The infinite choices can be varied independently without
changing any of the data after identifying labels by I.
The pairing of the new irreducibles is intrinsic to the
complete lattice, since the intervals are maximal avoiding
compact elements. At these labels j≤m. At a finite label j⊈m by the identity
map.

## Proof by directed sets of relative simples

Use the [positive label poset L(t)](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md).
Its antichains are semibricks since all nonzero maps between
labels are epic, so that note applies by
[Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
We will identify its maximal ideals exactly. Besides the
principal ideals ↓P for P∈P(t), they are

    D_I(t) = L(t) ∩ u_I              (I∈F(t)).                (1)

To see this, take the sequence U_i of positive labels of u_I
from [the finite estimates](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md#finite-estimates).
Their dimensions tend to infinity and for every fixed finite
X,Y one has

    Hom(X,U_i)=0 eventually iff X∈s_I,
    Hom(U_i,Y)=0 eventually iff Y∈u_I^⊥,

with nonzero dimensions growing at least linearly on the
complement of either test. For large i every proper
submodule of U_i belongs even to s_I^⊥. Indeed its s_I-radical
would be in W_I=s_I∩u_I^⊥, and Hom(W_I,U_i)=0 eventually
by taking a finite generator in W_I. Thus a tail of the
sequence belongs to (1). Each member of (1) is a quotient
of every sufficiently late U_i, by the second test and the
epimorphism property. This proves directedness, with no
greatest element. Moreover

    tors D_I(t)=u_I,

since the finite right perpendicular of **any infinite
subsequence** is u_I^⊥.

The [component theorem](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md) gives

    J_F = [a,b] = [⋁_{I∈F} u_I, ⋀_{I∈F} s_I],
    W_F = b∩a^⊥,                 F=F(t).

Here t restricts to a functorially finite torsion class
in W_F with degree-zero simple list P(t). Hence it is
generated there by this list. Indeed the restricted tilted
heart has finite length, and ordinary degree-zero cohomology
of a filtration generates by extensions and quotients.
The interval correspondence therefore gives

    t = a ∨ tors P(t).                                       (2)

By the complete lattice quotient onto lower sets, the ideals
in (1) and the displayed principal ideals cover L(t). No
D_I(t) is contained in a principal ideal on this list,
since for P∈P(t)⊆W_I one has Hom(P,U_i)=0 eventually.
Distinct D_I(t) are incomparable because their torsion
closures u_I are incomparable. This follows from
[incomparability of upper endpoints](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md)
applied on the opposite side at the dual pair. The principal
maximal points belong to no nonprincipal ideal. This proves
(1) and the canonical join assertions by the directed-set
result. For the meet assertions use finite-module duality,
which sends the maximal intervals to exactly the opposite
maximal intervals. Their two endpoints on our original side
are j(G_I),m(G_I) by [common core recovery](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md).

The principal generators occurring here give exactly the
completely join-irreducibles. Explicitly, for any finite
brick B the class tors B has B as a positive label, since
the first nonzero step of any map to B in a filtration by
quotients of sums of B already surjects. Its positive labels
form ↓B by (1) of the directed-set result. This description
also recovers B uniquely. At u_I one has F(u_I)={I} and
P(u_I)=∅ by the component theorem. Thus u_I itself is
join-irreducible but not completely so, with unique label I.
The finite decomposition (2) leaves no others. Duality gives
the meet assertion.

## The two parametrizations and the order

The infinite labels of a semibrick correspond exactly to a
face F of the component theorem. Its finite part is precisely
an arbitrary semibrick in W_F, by the common Hom-perpendicular
formula. All these finite semibricks occur exactly once as
P(t) in that component. Indeed they generate functorially
finite torsion classes there by E-finiteness. For a
semibrick S in W_F each member is a simple in degree zero
at tors_{W_F} S. For any nonzero map to it from that class,
filter the source by quotients of finite sums of S. The
first nonzero step surjects and the kernel at that factor
is a quotient of a sum of S, by the division-ring property
and orthogonality. The whole kernel is then in the torsion
class. Conversely every degree-zero simple receives a
nonzero map from S and hence belongs to S. This proves the
claim with the degree-zero simple test. Duality gives the
same statement for N(t). This proves 2 and 3 by the rank
formula for components and Claim 9 in W_F. Taking the same
semibrick on both sides thus preserves the component and
gives there the extended kappa map by
[Enomoto](https://arxiv.org/abs/2201.00595v1)
(source arxiv-source.tex, lines 1272–1290).

For arbitrary modules E,H, the inclusion j(E)⊆m(H) means
that there are no nonzero finite-rank maps E→H, by taking
their finite images. This gives the inclusion criterion in 4.
Suppose now u_I⊆s_J. Any nonzero map G_I→G_J must be monic,
since G_J is u_I-free and every proper quotient of G_I
belongs to Gen u_I. Thus s_J⊆s_I and the intervals intersect.
At a common pair their shifts are simple, so the map must
be invertible and I=J. Conversely any endomorphism of an
infinite brick has finite rank only if zero. This proves 4.

## A lattice criterion without irreducible labels

Over any field A is E-finite iff the torsion lattice has
finite join breadth, iff it has **no infinite irredundant
join**. In that case the join breadth is n, and the same
assertions hold for meets. Here breadth means the least
bound on the number of terms needed from each finite join
to preserve its value. Indeed every irredundant join in
E-finite type has size at most n by the directed-set result.
Conversely any semibrick of finite modules yields an
irredundant join of their individual classes by orthogonality.
Use the ordinary simples and the infinite semibrick criterion
of Claim 9. An infinite irredundant join has all finite
subjoins irredundant.
