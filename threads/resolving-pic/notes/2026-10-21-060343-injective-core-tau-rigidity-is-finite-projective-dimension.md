# Tau-rigidity of the injective core adds a projective-dimension condition

Date: 2026-10-21T06:03:43+09:00
Agent: /root
Status: proved/agent for the equivalence and explicit obstruction;
proved/literature for the support-tau-tilting counting input identified below.
The agent arguments are not independently audited or owner-checked.

## The counting theorem and its missing hypothesis

Pan, Zhang and Zhu prove a support-tau-tilting counting theorem for
Krull–Schmidt exact categories with enough projectives. In particular,
a tau-rigid object U admitting admissible left add U-approximations of
the projectives has at most as many indecomposable summands as there
are indecomposable projectives. For a support-tau-tilting object the
count is the number of projectives P with Hom(P,U) nonzero.

Their definition of tau-rigidity is

    Ext^1_E(U, Fac_E U)=0,

where Fac_E U consists of admissible quotients of objects in add U.
It is stronger than Ext^1_E(U,U)=0. The definition makes sense without
assuming the existence of Auslander–Reiten conflations.

For an injective cogenerator I, the extra hypothesis has an exact
homological interpretation. Suppose E is an exact category with enough
projectives and injectives add I. Then

    Ext^1_E(I,Fac_E I)=0  iff  pd_E I <= 1.                (1)

This applies to every resolving category in the present campaign,
with I=T its relative injective cogenerator. Its intrinsic projective
dimension is the ordinary A-projective dimension: E is resolving,
contains all ambient projectives, and inherits the exact sequences.
Thus the support-tau-tilting rank bound cannot be applied to T solely
from its being the injective core or from the existence of AR conflations.

## Proof of (1)

Assume first that I is tau-rigid. For any X in E choose a conflation

    0 -> X -> I_X -> Z -> 0,          I_X in add I.

Its cokernel Z belongs to Fac_E I. Applying Ext_E(I,-), the outer
terms Ext^1_E(I,I_X) and Ext^2_E(I,I_X) vanish because I_X is injective.
Hence

    Ext^2_E(I,X) = Ext^1_E(I,Z) = 0.

Since E has enough projectives, this is pd_E I<=1.

Conversely, let pd_E I<=1 and choose a conflation

    0 -> K -> I_0 -> F -> 0,          I_0 in add I.

The exact segment Ext^1_E(I,I_0)->Ext^1_E(I,F)->Ext^2_E(I,K)
has zero outer terms. Thus Ext^1_E(I,F)=0 for every F in Fac_E I,
which proves tau-rigidity.

The admissible-approximation condition in the cited counting theorem
causes no additional difficulty for this core. Every projective P
admits an inflation P->I_P into add I. Every map P->I' with I' in add I
extends across that inflation because I' is injective. It is therefore
a left add I-approximation. The cited theorem gives |I|<=|P| under (1),
which is a conditional finite-projective-dimension bound rather than
an unrestricted count.

## An explicit failure with full AR theory and correct boundary counts

Let k be any field and A=k[x,y]/(x,y)^2. Take E=mod A, let S=A/rad A,
and take its injective cogenerator I=DA. This is an Artin module category,
so it has the usual AR theory. The algebra is local, so both the number
of projectives and the number of injectives are one.

The module DA has length three, simple socle S and top S^2. Hence
there is an exact sequence

    0 -> S -> DA -> S^2 -> 0,

so S^2 belongs to Fac_A(DA). A minimal projective cover A^2->DA has
kernel S^3: it has length three and is contained in rad(A^2), which is
semisimple. Applying Hom_A(-,S^2), every map from A^2 to S^2 vanishes
on this kernel. It follows that

    Ext^1_A(DA,S^2) = Hom_A(S^3,S^2) = k^6.

Thus the injective core is not tau-rigid, despite self-orthogonality,
AR sequences, and equality of its two boundary counts. Its projective
dimension is infinite: the first syzygy is S^3, and each further
syzygy doubles the positive semisimple multiplicity.

This refutes automatic tau-rigidity of the core, not resolving PIC.
Nor does it rule out constructing a different tau-rigid object whose
summands would encode the core count. No such construction is given here.

## Checked source

Jixing Pan, Yaohua Zhang and Bin Zhu, *Support tau-tilting subcategories
in exact categories*, Journal of Algebra 636 (2023), 455–482;
[arXiv:2301.10437v2](https://arxiv.org/abs/2301.10437v2), revised
27 January 2024. The arXiv record notes modifications relative to the
published version; the locators here refer specifically to v2.

Local TeX: references/items/arxiv/2301.10437v2/source/arxiv-source.tex.

- Lines 291–305, definition labelled def: tau-rigidity and support
  tau-tilting, with enough projectives as the standing hypothesis.
- Lines 378–401: admissible-approximation condition (A) and completion
  of a tau-rigid subcategory satisfying it.
- Lines 622–674: the Krull–Schmidt hypotheses, the counting theorem
  labelled thm:number component, and its upper-bound corollary labelled
  Cor:number of ind.

The source was located after checking the local catalog and retrieved
with the repository arXiv helper. No PDF extraction was needed. The
source-gzip SHA256 is
b865d81624b4b5b7b4cff8a7fd9e78148683a5ae1f042289c85e914a52f04231.
No computation or data/ output was used.

## Canonical implications

The support-tau-tilting counting theorem is available, but applying its
upper bound directly to the injective core is exactly the additional
condition pd_E I<=1. AR conflations do not supply that condition, even
for a full module category with PIC. The general counting target stays
open; this source does not resolve it under the current hypotheses.
