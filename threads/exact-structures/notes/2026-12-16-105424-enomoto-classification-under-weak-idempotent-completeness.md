# Enomoto's classification under weak idempotent completeness

Date: 2026-12-16T10:54:24+09:00
Agent: Codex /root
Status: proved/agent for the extension and example, without independent audit or owner check.

The owner relayed a friend's suggestion on 2026-12-16, “榎本さんの完全圏構造の分類がそのまま弱冪等完備にも一般化できるはずで、そこから従うとも言えそうです”.
The proof follows that suggestion. No claim of priority is intended.

## Scope and source

Let A be a skeletally small weakly idempotent complete additive category.
The classification of [Enomoto, Classifications of exact structures and
Cohen-Macaulay-finite algebras](https://arxiv.org/abs/1705.02163v4),
Theorem 2.7, holds in this generality **with the representable resolution
definition** of C₂(A). It gives a greatest exact structure without using
either Crivei or Rump.

Source locators below refer to `references/items/arxiv/1705.02163v4/source/arxiv-source.tex`.
Lines 507, 519–524 and 568–575 give the conventions and precise definition,
630–641 the idempotent complete theorem. The shorthand by projective
dimension and grade at line 469 cannot simply be transferred.

Write P_X = A(−,X). Use mod A for finitely generated additive functors
Aᵒᵖ → Ab, with the pointwise exact structure. For a map d let F_d be
coker P_d. Define C₂(A) by the existence of a resolution

    0 → P_X → P_Y → P_Z → M → 0

and vanishing of Ext^i(M,P_U) for every U and i = 0,1. Put
TM(U) = Ext²(M,P_U). Call a full replete subcategory D of C₂(A)
bi-Serre if D is Serre in mod A and TD is Serre in mod(Aᵒᵖ).
Serre means containing zero and satisfying the condition that a middle
term belongs exactly when both ends belong in every short exact sequence
of the indicated exact category.

Exact structures correspond in inclusion order to these D, via their
contravariant defects. The inverse selects the kernel–cokernel pairs
whose defects belong to D.

## What the hypothesis does

The kernel–cokernel criterion (lines 532–549) is just Yoneda applied on
both sides. C₂ is extension-closed by horseshoe and the Ext sequence.
Reversing the three representables gives a resolution of TM by opposite
representables. Reversing again recovers the original, with naturality by
comparison of projective resolutions. Thus T is an exact duality between
the two C₂ categories. No assumption about arbitrary projectives is needed.

Suppose F_d ≅ M in C₂ for a **prescribed** d : B → C. In Lemma 2.2
(lines 553–562) the Schanuel isomorphism is

    ker P_d ⊕ P_(Y⊕C) ≅ P_(X⊕B⊕Z).

Projection onto P_(Y⊕C) is induced by a retraction in A. Its kernel exists
by weak idempotent completeness. Yoneda preserves that kernel, so ker P_d
is representable. By the criterion, d ends a kernel–cokernel pair.
The same argument works in Aᵒᵖ. In particular the proof never needs
every finitely generated projective to be representable.

## The two directions

Given D, any map with F_d in D ends a selected pair by the previous
paragraph. Split pairs qualify. For composable selected deflations d,e,
there is a pointwise exact sequence

    0 → F_d / im(P_(ker e) → F_d) → F_(ed) → F_e → 0.

The image is finitely generated, so the Serre condition puts F_(ed)
in D. For t : W → C, the image and cokernel of P_W → F_d lie in D.
The cokernel is the defect of [d,−t]. By the Schanuel argument this row
has a kernel, giving the desired pullback. The defect of the projection
to W is the indicated image by universality. This proves the deflation
axioms, as in lines 807–860. Apply the same proof to TD for inflations,
since T takes a pair's defect to that of the opposite pair.

Conversely let E be any exact structure. The direct proof in lines
743–805 applies. In detail, finitely generated subobjects of F_d are images
of P_W → F_d. Lift through P_C to obtain t, and use the E-pullback
for the image and [d,−t] for the quotient. This row is an E-deflation
by adding an identity and composing with a split projection up to
isomorphism. An extension of two defects has a horseshoe resolution
with last map of the form

    [ d₁  a  ]
    [ 0   d₂ ].

This is a deflation by composing d₁ ⊕ 1, an invertible shear, and
1 ⊕ d₂. Hence the defects are Serre. Apply this to Eᵒᵖ for the dual.
This step needs no assertion about summands of all C₂ objects.

Every member of D occurs by its defining resolution. To recover E,
let d end a kernel–cokernel pair with F_d isomorphic to the defect
of an E-deflation e. Lift P_C → F_d ≅ F_e to the representable
covering F_e. Pull e back along the resulting map. The projection
to C factors through d because its composite into F_d vanishes.
Since d has a kernel the ordinary obscure axiom gives d an E-deflation.
This bypasses the wider intermediate correspondence at lines 646–714.

## Why there is a greatest class

For any family of bi-Serre classes take all objects with finite filtrations
by members of their union, including zero. This class L is extension-closed,
lies in C₂, and TL is the analogous filtration class on the opposite
side by exact duality. To prove L Serre there is a finiteness issue since
mod A need not be abelian.

Induct on filtration length. For a last step 0 → U → V → W → 0 and
a finitely generated subobject N of V, its image J in W is finitely
generated. The class containing W also contains J and W/J. In particular
J is finitely presented. Thus N ∩ U = ker(N → J) is finitely generated.
Indeed take a representable surjecting onto N. The kernel of its composite
onto J is finitely generated by finite presentation and surjects onto
N ∩ U. Induction gives N ∩ U and U/(N ∩ U) in L. Their extensions
by J and W/J respectively give N and V/N in L. The opposite proof gives
the Serre property of TL. Thus L is the join. Taking all classes gives
the greatest one. The classes form a set up to a choice of skeleton
since defects are specified by maps in A.

## Why the proof cannot be carried over verbatim

Lemma 2.4 (lines 577–594) uses closure of C₂ under summands. For general
weakly idempotent complete A this fails. Over any field consider the
finite-dimensional representations of 1 → 2, with simples S at 1 and T
at 2 and P the identity k → k. Take A to be the full subcategory of
maps of even rank. It is weakly idempotent complete, since the rank of
the ambient kernel of a split epimorphism is the difference of two
even ranks. Its idempotent completion is the entire representation
category since every object doubled belongs to A.

Write H_U for the restriction of the ambient representable to A.
The sequence T → P → S gives

    0 → H_T → H_P → H_S → F → 0.

Here H_P is finitely generated projective, being a summand of H_(P⊕P).
The doubled sequence lies in A and is a kernel–cokernel pair, so F ⊕ F
is in C₂(A). But F cannot have a length-two representable resolution.
Comparing such a resolution with the displayed one by Schanuel would put
one copy of H_P plus representables on one side and only representables
on the other. Restricted Yoneda is fully faithful on the ambient category
by the retract property. This would identify a representation of odd rank
with one of even rank. In particular F has projective dimension and grade
two (the vanishings follow by doubling and the top Ext is nonzero since
T → P does not split), yet falls outside the required C₂.

This distinction even affects the proposed parameter classes. F is simple,
supported on S among the three ambient indecomposables, and TF is simple
supported on T by the dual resolution. Indeed restricted functors extend
uniquely up to isomorphism over the idempotent completion by taking images
of idempotents. The two resolutions give Ext¹(F,F) = Ext¹(TF,TF) = 0
by evaluating on P. Thus the finite sums of F and of TF are Serre
on their respective sides. Admitting arbitrary finite projectives in
place of representables would include this spurious parameter class.

## Canonical implications

The weakly idempotent complete maximum has a second proof from the
representable resolution classification. This argument gives existence
independently of the [Crivei audit](2026-12-16-105051-crivei-weak-idempotent-completeness-audit.md).
Crivei additionally identifies the maximum with all stable pairs.
