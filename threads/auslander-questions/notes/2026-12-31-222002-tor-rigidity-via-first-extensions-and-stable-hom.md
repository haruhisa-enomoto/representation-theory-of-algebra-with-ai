Date: 2026-12-31T22:20:02+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

# Classifying Tor-rigid modules by first extensions and maps through free modules

[AUS-066](../status/AUS-066.md) concerns finite modules over a
commutative Noetherian local ring (R,𝔪,k). These assumptions apply
throughout. A module M is Tor-rigid when vanishing of Torᵢ(M,N)
at any i ≥ 1 implies its vanishing in all higher degrees for every
finite N. Including degree zero gives the same condition by Nakayama.
Write X* = Hom(X,R) and write stable Hom for Hom modulo maps through
finite free modules.

## The classification

Form a fixed list of rows indexed by the indecomposable finite
modules V with Ext¹(V,R) = 0. For a finite module X record two
subsets of these rows

    E(X) = { V | Ext¹(V,X) ≠ 0 },
    H(X) = { V | stable Hom(V,X) ≠ 0 }.

Then M is Tor-rigid exactly when H(M) ⊆ E(M). Equivalently, its
first syzygy belongs to the right Ext¹-perpendicular of the left
Ext¹-perpendicular of R ⊕ M. These perpendiculars use only degree
one.

Both columns use only a presentation, maps and lifting. For a free
cover F of V, membership in E(X) means that some map ΩV → X fails
to extend to F. For a free cover G of X, membership in H(X) means
that some map V → X fails to lift to G. Thus the table uses neither
Tor nor tests on unbounded resolutions.

In terms of any indecomposable decomposition M = ⊕ Xᵢ, the allowed
finite lists of summands are precisely those for which

    ⋃ H(Xᵢ) ⊆ ⋃ E(Xᵢ).

Multiplicities are immaterial. In any fixed finite list, delete
every Xᵢ with H(Xᵢ) meeting the complement of the current union
of the E columns. Repeat until stationary. This gives the unique
largest subset of the list with rigid sum. Indeed none of the
deleted indices can occur in a rigid sublist of the current list.
Every finite module has an indecomposable decomposition by induction
on the minimal number of generators. Uniqueness of decomposition is
unnecessary for the criterion.

The row set can be infinite. An alternative uses one row for each
indecomposable nonfree torsionless module T, that is, a module
embeddable in a finite free module. This is a finite family of
tests whenever there are only finitely many such isomorphism types.

## Reduction to canonical witnesses

By dimension shift in N it suffices to check

    Tor₁(M,N) = 0  ⇒  Tor₂(M,N) = 0

for every N. For each torsionless T choose generators of T* and
use them as the coordinates of j:T → Rᵇ. It is injective because
some embedding of T into a finite free module factors through j.
Every map from T to a finite free module factors through j.
Consequently

    ker(j ⊗ M) = ker[T ⊗ M → Hom(T*,M)],

where evaluation sends t ⊗ m to (f ↦ f(t)m). Denote this kernel
by D(T,M).

The criterion is that D(T,M) = 0 implies Tor₁(T,M) = 0 for each
torsionless T. Necessity follows by taking N = coker j, for which
these two groups are respectively Tor₁(N,M) and Tor₂(N,M).
Conversely take any presentation 0 → T → F → N → 0 with F free.
If Tor₁(N,M) vanishes, the embedding stays injective upon tensoring
with M. Its factorization through j forces D(T,M) = 0. Therefore
Tor₂(N,M) = Tor₁(T,M) vanishes. Both D and Tor₁ are additive in T,
and free T need no test. Hence every failure has a witness of the
particular form coker j for one indecomposable nonfree T.

## Passage to the fixed rows

For a finite free presentation P₁ → P₀ → V → 0, put
T = coker(P₀* → P₁*), the transpose for this presentation. Then

    D(T,M) = Ext¹(V,M),
    Tor₁(T,M) = stable Hom(V,M).

Indeed T ⊗ M is Hom(P₁,M) modulo the image of Hom(P₀,M).
Also T* = ker(P₁ → P₀). The evaluation kernel therefore consists
of maps descending to im(P₁ → P₀), modulo those extending to P₀,
as asserted. For the second identity extend the dual presentation
to the left by a finite free module mapping onto V*. In the
tensor complex the kernel at P₀* ⊗ M is Hom(V,M), and the incoming
image equals that of V* ⊗ M, exactly the maps through finite
free modules.

In particular T is torsionless iff D(T,R) = Ext¹(V,R) = 0. Conversely
every torsionless T arises this way by dualizing any free presentation
of T and using the resulting presentation of its transpose V.
This proves the table criterion, initially with all V satisfying
Ext¹(V,R) = 0 and then by additivity with just the indecomposables.
For the perpendicular formulation apply Hom(V,−) to the free cover
of M. When Ext¹(V,R) = 0 the cokernel of the lifting map is
Ext¹(V,ΩM), proving the assertion.

## A numerical test in finite projective dimension

If M has finite projective dimension, one can replace the second test
in each torsionless row by depths. M is rigid iff for every
indecomposable nonfree torsionless T with D(T,M) = 0 one has

    pd Mₚ ≤ depth Tₚ   for every p ∈ Supp M ∩ Supp T.

Over a domain, when M is torsion-free, the condition D(T,M) = 0
simply means that T ⊗ M is torsion-free. Evaluation becomes an
isomorphism over the fraction field and its target is torsion-free.

Here are the details for the depth test. For a rigid M and such T,
the canonical cokernel witness gives Torᵢ(T,M) = 0 for every i > 0.
Localize at p in the common support, suppress p and put d = pd M,
t = depth T. For this Tor-independent pair, t ≥ d and
depth(M ⊗ T) = t − d. To see this, induct on d, the case d = 0
being immediate. For d = 1 tensor a minimal resolution with T.
If t = 0 the last differential kills a nonzero socle element,
a contradiction. For t > 0 the differential induces zero on
Extᵗ(k,−) because its entries are in the maximal ideal, so the
cokernel has depth t − 1. For d ≥ 2 apply induction to ΩM and T.
Their tensor product has depth t − d + 1 < t and embeds in a
sum of copies of T. That depth cannot be zero. The depth lemma
on its cokernel gives the formula.

Conversely, if there is nonzero positive Tor for this T, choose p
minimal in the union of those supports. The union is finite over
the degrees since pd M is finite. After localization all positive
homology of a minimal resolution of Mₚ tensored with Tₚ has finite
length. Each nonzero term has depth t ≥ d. Starting in degree d
and descending, the cokernel of the incoming differential in degree
i has depth at least i, with zero modules allowed. For i > 0 its
finite-length submodule given by homology must vanish. This embeds
that cokernel in the next term and the depth lemma supplies the
next bound. This contradicts the choice of p, proving sufficiency.

## Rings with square-zero maximal ideal

If 𝔪² = 0, the complete list is free modules and modules with
a residue field summand. The field case is immediate. Otherwise
any indecomposable nonfree torsionless T embeds in 𝔪Rᵇ, since a
unit entry in an embedding would split off R. Thus T = k is the
only row in the torsionless test. For a nonfree M the group
Tor₁(k,M) is nonzero by minimality of a free resolution. The
coordinates of j for T = k are a basis of soc R = 𝔪. Therefore

    D(k,M) = soc M / 𝔪M.

It is nonzero exactly when a copy of k splits off M. Indeed any
socle element outside 𝔪M admits a retraction via M/𝔪M. This proves
the stated list, with no residue-field restriction.

## Canonical implications

This gives an intrinsic characterization in the arbitrary-local
scope of AUS-066. The general table does not assert a uniform
finite decision bound. The regular-local classification is already
[all modules by Lichtenbaum](2026-12-31-222002-lichtenbaum-on-regular-local-tor-rigidity.md).
