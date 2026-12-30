# Deleting arbitrary vertices supported in the right class

Date: 2026-12-26T12:46:37+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary cotorsion pair in finite left
modules over a basic finite-dimensional algebra A over a field.
Write T for its basic core. Let e be the sum of the retained primitive
idempotents. Put B=eAe, Q=A/AeA and d=s(Q). Assume only

    mod Q ⊆ V.                                                (1)

Equivalently every deleted simple belongs to V. No higher vanishing
condition is imposed. Write L=Ae⊗_B eA as a left A-module. Let L→H be
a minimal left V-approximation and let n count the distinct indecomposable
summands of H outside add T. Put N=Hom_B(eA,−).

**Theorem.** The full image eV is functorially finite in mod B.
Give eV the short exact sequences preserved by N. It has a
contravariantly finite resolving realization, with the following
projective and injective counts, always ignoring multiplicity.

    p(eV) = |eT| = |T| + n − d,
    i(eV) = s(B) + n.

The discrepancy of eV is therefore that of V. The opposite exact
category retains the discrepancy of C. When e=0 use the zero category.

The proof uses the
[dualizing realization](2026-10-08-201702-dualizing-exact-equivalences.md),
the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
and the [proper structure construction](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md#relative-injective-tests).
All apply to V via its dualizing realization, since V is functorially
finite with projective generator T. In particular imposing properness
with respect to Hom(H,−) on V adds the n projective labels from H
and the same number of injective labels, by relative AR duality.

## Restriction and the two exact structures

The restriction Y↦eY has fully faithful right adjoint N. The unit

    η_Y : Y → NeY

has kernel and cokernel killed by e. Its kernel tY is the largest
submodule killed by e. If Y belongs to V, the image Y/tY still belongs
to V by cokernel closure since tY lies in mod Q. The cokernel of η_Y
also lies in mod Q, so NeY belongs to V by extension closure.

The unit is invertible precisely when

    Hom_A(Q,Y)=Ext¹_A(Q,Y)=0.

Indeed N-objects admit no maps from modules killed by e. An extension
of Q by an N-object splits since the identity of the N-object extends
to a retraction by adjunction. Conversely the Hom condition makes
the unit injective and the Ext condition annihilates Ext¹_A(W,Y)
for all W in mod Q, using a Q-projective presentation and the Hom
condition. The unit then splits and has zero cokernel.

Thus eV identifies under N with

    F=V∩{Y : Hom_A(Q,Y)=Ext¹_A(Q,Y)=0}.

This is extension closed. The inherited exact structure on F corresponds
to the one in the theorem. Restriction preserves functorial finiteness
here. For a right approximation of X in mod B restrict a right
V-approximation of NX. Use Ae⊗_B X and a left V-approximation for
the dual assertion.

Write V' for V with the exact structure of short exact sequences
preserved by Ne. This is precisely properness tested by Hom_A(H,−).
Indeed Ne is naturally Hom_A(L,−) as a vector space functor by
adjunction. For any Y in V the map Ext¹_A(H,Y)→Ext¹_A(L,Y) is
injective. If an extension of H splits over L, lift L→H to the
middle term in V, factor that lift over L→H, and use left minimality
to obtain a section. Thus surjectivity on Hom from L along a V-deflation
gives surjectivity on Hom from H by pullback. The reverse follows
directly by the approximation property.

The inclusion F→V' is exact and has exact left adjoint Ne. The
projectives of F are add NeT. Indeed Hom_A(NeT,Y)=Hom_A(T,Y)
on F by adjunction. For Y in F take an ordinary V-deflation T₀→Y
with kernel K and T₀ in add T. The map NeT₀→Y remains epic since
the original map factors through it, and its kernel is NeK by left
exactness. This proves the generator assertion. Hence F has a
dualizing realization by functorial finiteness of eV.

## Grothendieck groups and injectives

Both exact sequences associated with the unit,

    0 → tY → Y → Y/tY → 0,
    0 → Y/tY → NeY → coker η_Y → 0,

are conflations in V'. Applying Ne kills the terms supported on
deleted vertices and identifies the two remaining terms. They give

    K₀(V') ≅ K₀(F) ⊕ K₀(mod Q).                             (2)

The maps from right to left are the inclusions. For the inverse
use [Y]↦[NeY] in K₀(F) together with the ordinary class
[Y]−[NeY] in K₀(mod A). This difference lies in K₀(mod Q), identified
with the subgroup on the deleted simple classes by composition
multiplicities. Both components are additive on V'-conflations.

An injective of F is injective in V' by the exact left adjoint. For
the converse take any indecomposable V'-injective I. We have

    Ext¹_A(Q,I)=0,

since every extension of Q by I lies in V by extension closure and
is automatically preserved by Ne. If tI≠0, take a simple S in tI.
The ambient injective envelope S→I_S is an inflation in V', since
its cokernel belongs to V and restriction identifies eI_S with
e(I_S/S). The embedding S→I extends over I_S. By essentiality this
extension is monic, so it splits by ambient injectivity of I_S.
Thus I≅I_S. Conversely all d of these envelopes are V'-injective
and have nonzero t. Every other indecomposable V'-injective belongs
to F by the two vanishings, hence is injective there. This proves

    i(F)=i(V')−d=s(A)+n−d.

Using (2) and twice the exact rank theorem, p(F)=p(V')−d follows.
This proves both formulas.

## Relation to ordinary deletion

The [ordinary deletion criterion](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
in opposite orientation assumes additional higher Ext vanishing
and gives a coresolving image over the corner. Here the price for
removing that assumption is the possibly smaller exact structure
and n additional injective labels. If n=0, the injective generator
of eV is the ordinary DB, since these s(B) injectives already belong
to eV and are injective there. Dualizing realization then shows
that eV is coresolving with the ordinary structure.

The dual formulation for mod Q ⊆ C retains the discrepancy of C
directly on eC, with the short exact sequences preserved by
Ae⊗_B−. This follows by applying the theorem over the opposite
algebra and vector-space dualizing. No induction on the ambient
simple count follows without control on n.

## Canonical implications

One can delete all simples in the right class while retaining its
discrepancy. The number n measures the additional injectives in the
proper exact structure above the ordinary count over the corner.
