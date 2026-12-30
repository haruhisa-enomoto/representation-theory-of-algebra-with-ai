# Dualizing exact categories and resolving counting

Date: 2026-10-08T20:17:02+09:00
Agent: /root

Status: proved/agent using the source-matched inputs below; not independently
audited or owner-checked. This establishes equivalence of counting statements,
not their validity. No novelty claim is made.

The owner asked whether resolving PIC implies counting for extension-closed,
summand-closed functorially finite module subcategories with a progenerator
and injective cogenerator, and for exact categories which are dualizing
k-varieties with such generators. Both statements are equivalent to resolving
PIC in the following scope.

## Conventions

Fix a field k. Algebras are finite-dimensional and modules finite left modules.
Exact categories are skeletally small, Hom-finite, k-linear and idempotent
complete. A projective generator P is an exact-category progenerator: every
object has a deflation from an object of add P. Injective cogenerators use
inflations dually. Ordinary generation without admissibility is insufficient.

A dualizing k-variety is a Hom-finite Krull–Schmidt additive category E
whose pointwise k-duality exchanges finitely presented contravariant and
covariant functors. This concerns the underlying additive category, not
the exact structure, and includes idempotent completeness.

## Dualizingness supplies approximations

**Lemma.** If Y is a full additive subcategory of mod B containing B and
is a dualizing k-variety, then Y is contravariantly finite in mod B.

**Proof.** For M in mod B define H_M=Hom_B(-,M)|Y. Its pointwise dual is
the covariant functor DM tensor_B -. Choose a finite presentation of right
B-modules B_B^a → B_B^b → DM → 0. Tensoring gives a presentation

  Hom_B(B^a,-)|Y → Hom_B(B^b,-)|Y → D H_M → 0.

The first terms are representable because B belongs to Y. Thus D H_M is
finitely presented. Dualizingness makes H_M finitely presented, hence
finitely generated. A surjection Hom_Y(-,Y_0) → H_M corresponds by
Yoneda to a right Y-approximation Y_0 → M. QED.

The tensor identity follows by dualizing
D(DM tensor_B Y)=Hom_B(Y,DDM)=Hom_B(Y,M); all spaces are finite.
No exact structure is needed for this lemma.

**Theorem.** Let E have a projective generator P and satisfy the exact
category conventions above. Put B=End_E(P)^op. Its Morita embedding
F=Hom_E(P,-) is an exact equivalence onto a resolving subcategory of mod B.
Furthermore, E is a dualizing k-variety if and only if F(E) is
contravariantly finite, equivalently functorially finite, in mod B.

**Proof.** Enomoto's Morita embedding result gives the exact equivalence
onto a resolving image, using idempotent completeness. P maps to the
regular left B-module. If E is dualizing, its equivalent image is dualizing,
and the lemma gives contravariant finiteness. Krause–Solberg then gives
functorial finiteness. Conversely, a functorially finite subcategory of
mod B is dualizing, and this transports to E. QED.

The theorem concerns the particular Morita embedding, not arbitrary exact
embeddings. In the lemma the regular-module hypothesis is essential to the
given proof; no claim is made for an arbitrary dualizing subcategory.

By resolving-pic:2, the equivalent conditions also supply a finite injective
cogenerator of E. Thus its separate existence assumption is redundant at
the evidence level of that earlier agent proof. No counting conjecture is
needed for this existence statement.

## Equivalent exact counting formulations

Quantify the following over the fixed field k:

1. Resolving PIC for all finite-dimensional k-algebras.
2. Every full additive extension-closed, summand-closed functorially finite
   E in mod A, with inherited exact structure, projective generator P and
   injective cogenerator I, satisfies |P|=|I|.
3. Every exact category E whose underlying additive category is a dualizing
   k-variety, with projective generator P and injective cogenerator I,
   satisfies |P|=|I|.

All counts mean nonisomorphic indecomposable summand types.

**(1) implies (3).** The theorem realizes E as a contravariantly finite
resolving subcategory of mod B for B=End_E(P)^op. Exact equivalence
preserves projectives, injectives and indecomposable types. Resolving PIC
for B gives |I|=|P|=s(B).

**(3) implies (2).** mod A is dualizing, and its functorially finite
subcategory E is dualizing. Apply (3).

**(2) implies (1).** A contravariantly finite resolving category is
functorially finite by Krause–Solberg, has projective generator A, and
has a finite injective cogenerator by resolving-pic:2. Apply (2).

Combining this equivalence with resolving-pic:4 gives equivalence with the
good Wakamatsu module rank statement over k. In the forward reduction the
original ambient algebra A is generally replaced by End_E(P)^op; resolving
PIC for the original fixed A alone is not the hypothesis being used.

This identifies the owner's progenerator/cogenerator version of
[AUS-037](../../auslander-questions/status/AUS-037.md). It does not remove
these hypotheses from the more general question about relative-projective
counts, or infer enough projectives merely from an ordinary generator.

## Intrinsic consequences and boundary

One can formulate the target intrinsically as projective–injective counting
for dualizing exact categories with a projective generator. Keeping the
injective-cogenerator hypothesis explicit is harmless and makes its symmetry
visible.

Under this conjecture, comparable projective and injective classes coincide,
so E is Frobenius. This transports the preceding outgoing-implications note
to the intrinsic setting.

If an idempotent-complete Hom-finite exact category has both generators but
unequal counts, resolving PIC would force its underlying additive category
not to be dualizing. Hom-finiteness and Krull–Schmidt decomposition alone
do not imply dualizingness. Consequently this argument does not recover
unrestricted exact-category PIC or assert that known Wakamatsu rank-defect
categories satisfy the added hypothesis.

## Source matches

- Enomoto, *Classifying exact categories via Wakamatsu tilting*,
  https://arxiv.org/abs/1610.07589v3, local
  `references/items/arxiv/1610.07589v3/source/arxiv-source.tex`,
  Proposition `preresol`, lines 419–448: exact Morita equivalence and the
  idempotent-complete/resolving criterion. Specialize the projective category
  to add P and take the opposite endomorphism algebra for left modules.
- Darpö–Iyama, *d-Representation-finite self-injective algebras*,
  https://arxiv.org/abs/1702.01866v3, local
  `references/items/arxiv/1702.01866v3/source/arxiv-source.tex`,
  lines 1641–1667: dualizing-variety definition, passage to finitely
  presented functors, and inheritance by functorially finite subcategories.
  They credit the last fact to Iyama, *Auslander correspondence*,
  Adv. Math. 210 (2007), 51–82, Proposition 1.2. Only these general
  additive facts are used, not the paper's higher cluster-tilting results.
- Krause–Solberg and the earlier finite-cogenerator construction are already
  matched in resolving-pic:1–2. The tensor/functor proof above records the
  additional approximation mechanism explicitly.

Catalog lookup preceded source selection. This is an equivalence reduction
for the existing target, not a new conjecture-resolution allocation.

## Canonical implications

Extend the existing equivalence claim to the two exact formulations over
a fixed field, and record the intrinsic approximation criterion separately.
Keep numerical counting open and the new arguments at proved/agent level.
