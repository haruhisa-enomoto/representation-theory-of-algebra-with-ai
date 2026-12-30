# The actual AR equivalence has the predicted shifts

Date: 2026-12-16T12:44:21+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The theorem

Let C be as in the [categorical proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). Use any flag of
hull restrictions and costable deletions. The same proof permits
stable deletions, in any order among the costable ones, with their
corresponding relative structures. Keep the inherited grading, with
a principal restriction for either deletion. Write A for the
category reached, P and I for its own projectives and injectives.
Use

    C₁ = A/[P],           C₂ = A/[I],           τ : C₁ → C₂

for the stable category, the costable category and the equivalence
induced by defect duality followed by Artin duality. Filter all
morphisms in both quotients by the images F^d of J_C^d. Put
F^d = F⁰ for d ≤ 0. Here A and both quotients are full subcategories
of appropriate ideal quotients of C on the surviving objects. Write
n_y for the degree of the current pair τy → y. It is one more
than the Loewy length in C of the embedded simple defect at y.

**Theorem.** For every pair of nonprojective indecomposables y,z
of A and every integer d,

    τ(F^d C₁(y,z)) = F^{d+n_y−n_z} C₂(τy,τz).                       (1)

In particular the [matrix regrading](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#6-why-the-recursion-is-reversible)
is the regrading of the **actual additive equivalence**. The
whole Hom filtration is transported. Formula (1) holds for any
choice of identifications of the translated objects, since the
filtrations are invariant under automorphisms.

There is no condition on the original projective sinks. There is
also no assumption of linearity of the extension bifunctor. In
particular (1) is an equality of subgroups under an additive
equivalence.

## 2. A calculation for all defects

Write i : Def A → Def C for the composite embedding. Put
ν_A = D Δ_A and ν_C = D Δ_C, using Artin duality D and the
respective defect dualities Δ. For a contravariant defect H of A
define H_p by restricting rad_C^p iH to the labels of A. This is
a subfunctor of H and is again a defect. Use H_p = H for p ≤ 0.
On the other side, ν_C iH restricts to ν_A H by defect induction
and the fact that both defects vanish at each deleted boundary.
Set q_y = n_y−2.

The important identity, as subgroups of (ν_A H)(a) for a = τy, is

    (rad_C^j ν_C iH)(a) = (ν_A H_{j−q_y})(a).                       (2)

Indeed the occurrence of the original successor σ_C a in the
embedded simple at y is unique, with multiplicity one, in layer
q_y. It occurs in no other embedded simple at this stage. To see
this use the paired expansion of
[the flag theorem, §4](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#4-the-simple-objects-and-the-arrows).
The original column at σ_C a corresponds to the row at a. On
surviving labels the expanded row for the current pair has just
its initial unit, and all pair degrees in C are two. This proves
the assertion, also for empty middles.

The convolution of [§5 there](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#5-a-filtration-giving-the-convolution)
now says that the layer multiplicity at σ_C a in iH at degree
p+q_y equals the multiplicity at y in H_p/H_{p+1}. There are
no earlier layers at σ_C a. The equivalence ν_C transports radical
filtrations and sends this simple to the one at a. The radical
in each Serre subcategory is the ambient one. Consequently the
two sides of (2) have equal length over the endomorphism ring at
a, by summing layer multiplicities.

For equality of subgroups let p ≥ 0. We have iH_p ⊆ rad_C^p iH
by generation at the surviving labels, as in the proof of the
convolution. The vanishing of layers before q_y applies also to
iH_p. Hence

    (ν_A H_p)(a) = (rad_C^{q_y} ν_C iH_p)(a)
                 ⊆ (rad_C^{p+q_y} ν_C iH)(a).

Equal length gives equality. For j ≤ q_y the same early vanishing
gives (2) directly.

The use of both kinds of deletion here is justified by the same
flag proof. For a stable deletion use the costable construction in
the opposite category. Both defects inflate unchanged, with zero
values at the killed labels, and the equivalence ν restricts on
the surviving defect categories. The matrix is the corresponding
principal submatrix. The elimination proof for contravariant defects
uses the current projectives at a restriction and zero extension
at a deletion, and the covariant proof uses injectives and zero
extension. Thus induction on the steps, the paired expansion and
the convolution apply without choosing the same side each time.

## 3. The shift on morphisms

Take H = C₁(−,z), a projective in Def A. Under ν_A it becomes
C₂(−,b) with b = τz. We have

    H_p(y) = F^p C₁(y,z).

Indeed iH has simple top at z. The Hom tests on surviving
simples are unchanged by induction or inflation, by
[the flag theorem, §3](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#3-why-the-equations-survive-every-deletion).
There is no top at discarded labels. The identity at z in H(z)
is a generator of iH, as its image in this top is nonzero.
Evaluating the radical powers of this cyclic functor at y gives
the asserted identity. All actions between surviving objects are
the ones induced from C.

Use the identification of the equivalence on projectives with
τ. Yoneda identifies (ν_A H_p)(a) inside C₂(a,b) with τ(H_p(y)).
For clarity, a map C₁(−,y) → H lands in H_p exactly when the
corresponding map C₂(−,a) → ν_A H lands in ν_A H_p.
Equation (2) therefore gives

    (rad_C^j ν_C iH)(a) = τ(F^{j−q_y} C₁(y,z)).                       (3)

At a = b and j = q_z the left side contains the identity of b.
Act on that identity by a morphism from a to b of ambient
filtration degree at least e. This puts the morphism in the
left side of (3) at j = e+q_z. Consequently

    F^e C₂(a,b) ⊆ τ(F^{e+q_z−q_y} C₁(y,z)).                         (4)

The argument includes e < 0 by the convention on the filtration.

Apply (4) to the opposite flag, with nonprojective labels b,a
in that order. Their translates in the opposite are z,y and
their q-values are q_z,q_y since transposition preserves pair
degrees. Thus F^d C₁(y,z) embeds by the inverse of the opposite
equivalence into F^{d+q_y−q_z} C₂(a,b). To compare sizes one
need not identify the two equivalences on morphisms. For a filtered
subgroup of a nonzero Hom take its length divided by the length
of the entire Hom. One obtains the same ratio using the original
Artinian base or the module lengths over either endomorphism ring.
Indeed the endomorphism rings at the two indecomposables are local,
and for each of them all its simple factors have the same length
over the base. These ratios are preserved by additive equivalences.
The two inclusions therefore force equality of ratios and hence
equality in (4) with e = d+q_y−q_z. Zero Hom spaces are immediate.
This proves (1).

## 4. Consequences

The shift for a translation of an entire set of vertices is
diagonal. It persists on any full subcategory and on quotienting
by any further set of corresponding objects, with the image
filtrations, since equivalences preserve factorizations. Under
successive such identifications the shifts add at each object.

In particular after the hull step, deleting the projectives on
one side or the injectives on the other gives the same **filtered**
additive problem up to these shifts. The degrees record how far
each identity lies inside its coinduced functor. In a sequence
of steps, the shifts are differences of accumulated displacements
for the objects in that sequence. This assertion concerns the
parts transported by the translations. We make no equivalence assertion here
about the entire subcategories produced by equidistribution.

**Both directions at all stages.** After any first boundary
deletion the conclusion of
[the all-morphism theorem](2026-12-16-123951-all-morphisms-after-the-first-boundary-deletion.md) holds with both kinds
of deletions allowed, and its approximation and quotient statement
works in both directions at the current stage. In particular
right closed sets have strict left approximations with the R-matrix
degrees for the same inherited filtration.

Here are details. The stable and costable steps for a single
category have the corresponding pairs and regraded matrices by
the principal matrix identity. They also have the corresponding
closure systems, since the equivalence identifies their two
boundary sets and hence the boundary tests. An additive equivalence
with these properties and shifts on all Hom spaces can be carried
through a further hull restriction, since the restrictions are
full and diagonal conjugation by monomials commutes with Schur
complement. Its identification of the new pairs follows from the
matrices, even for empty middles. It can then be carried through
a deletion on the same side by passage to the quotient. To switch
the side of this deletion use (1) in the category just reached.
Thus any flag can be compared with an all-costable one and an
all-stable one by additive equivalences and diagonal shifts. No
claim that an arbitrary additive equivalence is extriangulated
is used here.

This transports the two approximation assertions, using the
opposite for the second. Indeed the filtration shift for a
factorization x → u → y is the sum of the two shifts, which is
the one for x → y. Consequently bases of approximation components
retain the indicated shifted degrees and the strictness equations
are preserved. The normalized layer lengths also agree under this
transport. For each bimodule layer the length divided by √(c_x c_y)
is the geometric mean of its two lengths over the local endomorphism
rings at x,y. This applies equally to approximation generators
because their defining ideals are stable under both rings.

For the full mesh realization in split type, one may avoid even
a linearity issue in comparing flags. If the first deletion is
costable, the identity M/[Z] on the surviving vertices with the
original associated graded, proved in (4) of the all-morphism
theorem, continues to hold. The factoring through deleted vertices
of all universal maps from the survivors to original injectives
was proved already at the first deletion and persists under
further deletions. Reconstruction in the quotient by I ∪ Z in
§2 there uses no condition on the later deletions. Full restrictions
and either boundary deletion on the universal mesh therefore still
give the graded presentation at every stage by the dg corner
theorem. For a first stable deletion dualize. Likewise the original
description by a full subcategory in a quotient of the costable
category uses only that first deletion, and has its stable dual.

## Canonical implications

The object-dependent shifts in the mesh argument are realized
by the actual stable-to-costable equivalence over the original
Artin base, throughout the filtration flags. Equation (2) gives
the corresponding comparison for arbitrary defects.
