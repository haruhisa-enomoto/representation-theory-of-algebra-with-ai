# Wide subcategories and the kappa order under lattice surjections

Date: 2026-12-22T07:37:29+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use q:tors A→tors B and the lifted labels i of the
[canonical semibrick theorem for surjections](2026-12-22-073659-surjections-of-torsion-lattices-and-canonical-semibricks.md).
Thus A,B are E-finite. Label sets and semibricks include
the infinite labels unless only finite modules are specified.
Write i⁻¹ for inverse image on sets, so it deletes all labels
not retained. Let V_I be the [least wide support](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md)
of the common core at I∈𝔐(A).

## The two adjunctions

For a wide subcategory W of finite A-modules write S(W)
for its simple types. Then

    πW = Filt_B i⁻¹ S(W),          λU = Filt_A i S(U)           (1)

give an adjunction λ⊣π on the two complete lattices of
wide subcategories, with πλ the identity. Thus λ embeds
preserving arbitrary joins, π preserves arbitrary meets,
and λ preserves rank. If J=[a,b] is any wide interval for
W then [qa,qb] is wide for πW. A finite brick X belongs to
πW iff iX belongs to W. For any K∈𝔐(B),

    V_{iK} ⊆ W   ⇔   V_K ⊆ πW,         λ V_K = V_{iK}.         (2)

In particular the rank of the least support is preserved.
The corank of iK is at most the corank of K.

On the [whole kappa order](2026-12-22-035506-the-kappa-order-as-a-lattice-of-wide-subcategories-of-all-modules.md)
represent a semibrick by the pair (W,F) of the filtration
category on its finite part and the face of its infinite
labels. Then

    (U,H) ↦ (λU,iH),        (W,F) ↦ (πW,i⁻¹F)                 (3)

are again a fully faithful left adjoint and its right adjoint.
The first map is the least lift for q in **canonical join**
coordinates. The second map deletes nonretained labels in
these coordinates. Its description as a right adjoint is
for the kappa order. For the ordinary torsion order the
right adjoint of the least lift is q.

## Images of wide intervals

For clarity, a family of upper covers of a torsion class a,
with brick labels S, generates a wide interval by taking the
join of their upper endpoints together with a. Its category
is Filt S. Indeed the cover categories are Filt B for B∈S,
and the labels are pairwise Hom-orthogonal. To see the
latter, for distinct covers with labels B,C a nonzero map
B→C has image in the upper class for B and in a^⊥,
and if it is not monic that image belongs to a by the
proper quotient test. Thus it is monic. But C/B belongs
to a in case of proper inclusion, forcing C into the
upper class for B and identifying the covers.

Each cover has upper class a∗Filt B by taking the
a-decomposition, where ∗ means extensions with the first
term as subobject. In particular B∗a⊆a∗Filt B. Moving
an a-term across one factor at a time gives

    Filt S ∗ a ⊆ a ∗ Filt S.

Thus a∗Filt S is extension closed. It is quotient closed
by the proper quotient test for the B and this same
formula. It is the desired join, and intersecting with
a^⊥ gives Filt S. Conversely in a wide interval the
bottom covers are indexed by the simples of its wide
category and generate the top, by identification with
the internal torsion lattice.

Apply q to the bottom covers of J. The surviving covers
have exactly the labels i⁻¹S(W). Thus [qa,qb] is the
claimed wide interval. A brick belongs to its category
iff it passes the two endpoint tests, which pull back
under i by adjunction. All wide W occur with functorially
finite endpoints by the least wide support theorem. This
proves the assertions on π. The adjunction follows by testing
the simples of U for membership in πW. The set i S(U) is
a semibrick so gives exactly the simples of λU, proving
πλ=id and the rank assertion.

For a choice of J with functorially finite endpoints one
has V_{iK}⊆W iff J meets iK. By the inverse image formula
this says qJ meets K. Since both its endpoints are still
functorially finite, this is equivalent to V_K⊆πW by
the same support theorem. Thus (2) follows by adjunction.
For the corank inequality use restriction to V_{iK} and
V_K, which preserves the two coranks by that theorem.
Their wide categories for the restricted intervals are

    V_{iK}∩W_{iK},       V_K∩W_K.

The second is the π-image of the first by meet
preservation and (2). Since π cannot increase wide rank
and the two support ranks agree, the inequality follows.

## The kappa order

The pairs in (3) are well-defined by Hom-orthogonality and
(1). In the formula for the kappa order, (U,H)≤(W,F) iff
U⊆W and every index K of H either belongs to F or satisfies
V_K⊆W. Apply (1) and (2) to these tests to obtain exactly
the second adjunction. Its unit is identity since the simple
sets correspond. This also proves the composition assertions
for chains of surjections.
