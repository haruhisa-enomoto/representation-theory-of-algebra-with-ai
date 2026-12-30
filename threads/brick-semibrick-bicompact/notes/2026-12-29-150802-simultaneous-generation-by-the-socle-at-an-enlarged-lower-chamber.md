# Simultaneous generation by the socle at an enlarged lower chamber

Date: 2026-12-29T15:08:02+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the algebraically closed minimum model B⊂F of [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Choose a sufficiently late finite stage S with negative simples Uᵢ,
positive simples Tₛ. Put J=ker(S⊗_B−), G=ker Hom_B(S,−) and
V={}^⊥G. Use [the stage filtrations](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md)
and [the signed filtrations](2026-12-29-130818-filtrations-by-labels-of-just-one-sign-at-every-stage.md).
Let 𝒫₀ be the list of positive labels admitting S but unfaithful
over it. It is finite by eventual faithfulness and the bound for
labels of bounded dimension. Take a functorially finite torsion
class d⊂t containing both J and 𝒫₀. Such a class exists, for
instance by taking the lower chamber attached to a sufficiently
later stage.

## Relative simple objects and annihilators

Every Uᵢ is a negative label at d. Indeed suppose a nonzero proper
ordinary quotient X lies in d^⊥. Then X∈t by the negative label
property at t. By the signed filtrations choose a filtration of
X by positive labels admitting S, with first term P. Then P is
faithful since P∈d^⊥. Work in H₋=J^⊥∗J[−1]. The map Uᵢ→X
is epic there by its kernel in f. Also P→X is monic there,
and every S-composition series of P remains a filtration there.
This gives a contradiction since Uᵢ occurs in such a series.

Let e⊆f be the dual choice, a functorially finite torsion-free
class containing G and all negative labels admitting S unfaithfully.
For any nonzero two-sided ideal I of S and S-module X one has

    X∈{}^⊥e  ⇒  X/IX∈d,                X∈d^⊥  ⇒  ann_X I∈e.

Indeed any S-module in t annihilated by I has an S-stable filtration
by positive labels annihilated by I. A shortest nonzero t-submodule
is S-stable by the stage tests and one continues on the quotient.
Dually any S-module in f annihilated by I belongs to e. An arbitrary
S-module killed by I has S-stable t-radical, so its ordinary
torsion sequence has terms in d and e. Apply this to the indicated
quotient and submodule.

## Simultaneous generation

Take a minimal nonzero two-sided ideal I≅Uᵢ⊗D Tₛ as bimodule.
Indeed the left socle of S has only negative simples and its
right socle only duals of positive simples, by the two regular
signs. Write IX≅Uᵢ^r and X/(ann_X I)≅Tₛ^r. The multiplicities
agree by taking the rank on X of a decomposable nonzero tensor
in I. For every S-module X in d^⊥∩{}^⊥e we obtain

    0 → (X/IX)[−1] → Uᵢ^r → X → 0     in H_d=d^⊥∗d[−1],
    0 → X → Tₛ^r → (ann_X I)[1] → 0   in H_e=e[1]∗{}^⊥e.

These tests hold for **every** such minimal ideal on the same
object. In particular they hold for modules admitting a sufficiently
late fixed larger stage, since its two kernels contain d,e.

For J or d as above the tilted heart is finite by the
[two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md)
and [change of heart](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md),
respectively. Write H_d=mod Λ. Let L be the annihilator in Λ of
the family of modules over a fixed sufficiently late stage. Then
**each** Uᵢ occurring on the left of a minimal ideal as above has
a faithful reduction Uᵢ/LUᵢ over Λ/L, by the displayed epimorphisms.
Every proper subobject W⊂Uᵢ in H_d belongs to d[−1]. In fact
its torsion radical in d^⊥ embeds in Uᵢ in H_d with quotient in
d^⊥, so yields an ordinary submodule with quotient in d^⊥.
The negative label property at d forces that radical to vanish.
