# The kappa order as a lattice of wide subcategories of all modules

Date: 2026-12-22T03:55:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and E-finite over any field k,
with n simple types.
Use the [two semibrick parametrizations](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
Write K(t)=M(Σ₊(t)). Extend the order used by
[Enomoto](https://arxiv.org/abs/2201.00595v1)
(arxiv-source.tex, lines 1386–1404) to **every** torsion
class of finite modules by

    t ≤κ v    ⇔    t⊆v and K(t)⊇K(v).

Write 𝔐 for the maximal intervals I=[u_I,s_I] avoiding
functorially finite classes. Write W_I=s_I∩u_I^⊥ and
d_I=n−rank W_I. Write V_I for the [least wide support](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md)
of any nonzero module in the common core D(I). Thus W_I
is the finite category perpendicular in both directions
to such a module, and V_I is the least finite-module wide
category containing that module after Ind-extension.

## Description

The kappa order is a **complete lattice of height n**. Its
elements in bijection with tors A are the pairs

    (W,F),     F a face of 𝔐,    W wide in W_F = ⋂_{I∈F} W_I.

Here a face means pairwise intersecting, equivalently having a
common point. An empty intersection of categories means mod A.
The pair of t is

    W=Filt P(t)=t∩K(t)^⊥,         F={I : t∈I}.

Define L(W)={I∈𝔐 : V_I⊆W}. Then

    (W,F) ≤ (U,H)    ⇔    W⊆U and F⊆H∪L(U).                  (1)

This has a realization by **inclusion of coproduct-closed wide
subcategories of Mod A**. For each I choose a nonempty set
Λ_I of simultaneous infinite almost torsion types at I such
that

    Ext¹_A(B,G)=0=Ext¹_A(G,B)      (B∈W_I, G∈Λ_I).            (2)

One may take one per I, or canonically all such types, a
set of size |k|^ℵ₀ by [the two extension tests](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md)
at u_I and [transport](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).
Let C_I be the ordinary transfinite filtration category on
Λ_I. The realization is

    C(W,F) = Ind W × ∏_{I∈F} C_I,                              (3)

via the direct sum of the indicated modules. Equivalently use
ordinary transfinite filtrations by the simples of W and the
members of all the Λ_I for I∈F. The realization respects
**arbitrary intersections**. Its finite objects are exactly W.

The projection (W,F)↦W and the map
(W,F)↦wide(W, V_I for I∈F) are respectively the right and left
adjoints of U↦(U,∅). Thus the ordinary wide lattice embeds
preserving all meets and joins. This embedding is the usual
one by functorially finite classes. The lattice (1) is atomistic,
with one atom for each finite brick and one for each I.
The interval below (W,F) is the product of the analogous
lattice for W with the Boolean lattice on F.

## Recovering the order

The bijection is exactly the positive semibrick description:
take the finite simples of W and one infinite representative
per I∈F. Under the [component isomorphism](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md)
on J_F=[a,b]=⋂_{I∈F} I, the two points t,K(t) restrict in
W_F to tors_{W_F} W and {}^⊥_{W_F} W, respectively. Hence
t∩K(t)^⊥⊆W_F and this intersection is W. Indeed in W_F one
has tors W ∩ ({}^⊥W)^⊥=W by the [interval for W](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md#two-facts-on-finite-wide-categories).
Consequently the order implies W⊆U. When this holds the
comparisons on the finite generators of W are automatic.
For I∈F the required inequalities are

    u_I⊆v,       K(v)⊆s_I.                                   (4)

An I in H satisfies them. Otherwise (4) implies I meets
J_H, since both v and K(v) are in J_H. By the link theorem
I∩J_H gives a maximal interval in W_H, with the same D(I).
There (4) says its lower endpoint lies below tors U and its
upper endpoint above {}^⊥U. This implies D(I)⊆Ind U by the
[finite tests for Ind U](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md#testing-a-wide-category)
in W_H, using the wide interval [tors U∩{}^⊥U,tors U].
Thus V_I⊆U. Conversely if D(I)⊆Ind U then any nonzero
member witnesses u_I⊆tors_A U and {}^⊥_A U⊆s_I by finite
Hom tests, proving (4). This proves (1).

## The wide realization

Distinct compatible I,J satisfy V_I⊆W_J and V_J⊆W_I.
Conversely either inclusion implies compatibility by the
link theorem. There is no self-inclusion V_I⊆W_I. In
particular L(W) is disjoint from F for every pair (W,F).

Each C_I is wide by the [transfinite criterion](2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md).
Indeed every G∈Λ_I is u_I-free with all proper quotients
in Gen u_I. Moreover C_I⊆D(I) by extension closure and
closure under directed colimits. For the same reasons
C_I⊆Ind V_I, using that this is a wide category closed under
all colimits. Recall that Ind W_I is equivalent to modules
over a finite-dimensional algebra. In particular its objects
are unions of finite W_I-modules and have finite filtrations
by sums of simple objects of W_I.

We claim C_I and Ind W_I are orthogonal for Hom and Ext¹
in **both** directions. Hom follows by the finite generator
and cogenerator tests and D(I). For G∈Λ_I and Y∈Ind W_I
we get Ext¹_A(G,Y)=0 from (2), since a sum of copies of a
simple is a direct summand of their product and Ext¹ into
products is computed coordinatewise. Use the finite filtration
just noted. This vanishing passes to transfinite extensions
in the first argument. Indeed a splitting on an earlier stage
can be extended to the next by quotienting out its image
and splitting over the successive factor. At limits take
the union. For the other direction first fix a finite B∈W_I.
Then Ext¹_A(B,X)=0 for X∈C_I by (2), exact sequences and
commutation with filtered colimits. Pass to all Y∈Ind W_I
in the first argument as before.

For J distinct from I in F, C_J⊆Ind W_I. This proves all
cross vanishings in (3), so the indicated product is wide
and closed under coproducts. Each summand is generated by
transfinite filtrations by its indicated simple types. Hence
so is the product. Its finite part is W since no D(I)
contains a nonzero finite module.

Clearly (1) implies inclusion in (3). Conversely if C(W,F)
is contained in C(U,H), take finite objects and then each
G∈Λ_I for I∈F. It is indecomposable so lies in one factor
on the right. The possibilities give exactly (1), by least
wide support and recovery of the interval from any nonzero
common core member.

## Lattice operations

For the binary meet take

    R=W∩U,       B=((F∪L(W))∩(H∪L(U))) ∖ L(R).

Indeed L(R)=L(W)∩L(U). The remaining indices are in F∩H,
F∩L(U) or H∩L(W). They form a face by compatibility, since
a member of L(U) is compatible with every member of H.
Also R⊆W_B. This proves the meet formula by (1).

The meet is the actual intersection in (3). Take a common
object. All its direct summands lie in both categories.
A nonzero summand in a C_I for I∈F forces I∈H or V_I⊆U,
since decomposing it on the other side gives summands still
in C_I, hence in D(I). So these summands are allowed in the
meet. Decompose the remaining Ind W summand on the other
side. Its nonzero C_J parts similarly have V_J⊆W. What
remains belongs to Ind W∩Ind U=Ind R by the least wide
support theorem.

For the join of any family first let U be the ordinary wide
closure of its W's and D the union of its F's. Keep in B
the indices I∈D with U⊆W_I that are compatible with every
other index of D. The join is

    (wide(U, V_J for J∈D∖B), B).

Indeed the displayed pair is allowed by compatibility.
Every discarded index must be supported in the finite part
of any upper bound by (1), since even an absorbed index is
compatible with every retained one there. These joins are
taken **within the displayed poset**. No closure assertion
for joins in the class of all wide subcategories is needed.

The adjoints follow from (1), and the atoms are (Filt B,∅)
for finite bricks B and (0,{I}) for I∈𝔐. Every element is
the join of the atoms for its two lists of generators. For
the lower interval, any (R,D) below (W,F) has R⊆W and
D⊆F∪L(W). The indices in F impose no further conditions
on R or on the indices in L(W). Apply the restriction
theorem of the least wide support note inside W to the
indices in L(W). In this correspondence the perpendicular
is W∩W_I, by finite Hom tests, and the supports inside W
are still V_I. This proves the product assertion.

## Length of chains

Define h(W,F)=rank W+|F|. For (W,F)≤(U,H), put D=F∖H.
The conditions V_I⊆U and W⊆W_I for I∈D imply

    rank U − rank W ≥ Σ_{I∈D} d_I.

Indeed restrict these intervals to U and take their common
perpendicular there, of rank rank U−Σ d_I by the component
theorem and restriction. Thus

    h(U,H) − h(W,F) ≥ |H∖F| + Σ_{I∈D} (d_I−1).                (5)

When F=H a strict inclusion still increases h by strict
rank increase for wide inclusions. Thus the height is at
most n, and equality follows by successively adding ordinary
simples. Finite height also implies every intersection is
already a finite intersection, by minimizing h among finite
meets. This proves the arbitrary intersection assertion.

A chain from bottom to top through (W,F) has length at most

    n − Σ_{I∈F} (d_I−2),

by (5), since every one of these labels must be lost on
the way up. In particular a chain through any new atom has
length at most n−1 as d_I≥3. Thus the lattice is graded
**iff A is brick-finite**. Indeed if brick-infinite there
is such an atom and any maximal chain through it is short.
Otherwise only the ordinary wide lattice occurs. All its
inclusions refine to chains increasing rank by one. To see
this inside the larger wide category, the smaller one is
τ-perpendicular by the [finite wide theorem](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).
Remove the indecomposable summands of a defining support
τ-rigid pair one at a time and use the rank theorem cited
there. The same argument inside W shows h(W,F) is the exact
height below (W,F), also clear from the product formula.
