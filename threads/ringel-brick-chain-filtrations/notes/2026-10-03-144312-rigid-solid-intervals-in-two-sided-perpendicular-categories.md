# Rigid solid intervals in two-sided perpendicular categories

Date: 2026-10-03T14:43:12+09:00
Agent: Codex
Status: proved/agent; proposition proposed by a fresh research partner through
dot and independently checked here. This is a modest elementary consequence,
not a formal audit, owner check, or novelty certification.

## Question and answer

For a finite-dimensional hereditary algebra A over any field, let M be a
finite rigid right A-module. Write Sol(M) for actual submodules S of M
with Hom_A(S,M/S)=0. Given U<=V in Sol(M), put

    C=V/U, Q=M/V,
    W=U^{perp(0,1)} intersect ^{perp(0,1)}Q.

Both perpendicular symbols impose Hom and Ext^1 vanishing, in the displayed
argument order. Then W is a full wide abelian length subcategory of mod A,
C belongs to W and is rigid there, and

    [U,V] in Sol(M)  -->  Sol_W(C),    L |-> L/U

is an order isomorphism, hence an isomorphism of finite lattices.

Here a subobject B of C in W means an ambient submodule B<=C for which
B and C/B both belong to W. Solidity means Hom_W(B,C/B)=0. One must not
replace this target by the ambient Sol_A(C). The inverse is preimage under
V -> V/U. The assertion includes U=V, U=0 and V=M.

This answers the subcategory question at the fixed-module level: each
interval is again a solid-part poset, in a naturally specified exact
subcategory. It does not identify that interval with the entire torsion
lattice of W.

## 1. Inputs and the wide-category hypothesis

Geigle--Lenzing, *Perpendicular Categories with Applications to
Representations and Sheaves*, J. Algebra 144 (1991), 273--343,
Proposition 1.1, printed pp. 274--275, defines perpendicular categories
using Hom and Ext^1. A right perpendicular category is closed under kernels
and extensions; projective dimension at most one of the defining objects
makes it abelian with exact inclusion. The left-handed statement is dual.
The printed inequality is <=1, verified visually in the primary PDF.

All objects of mod A have projective and injective dimension at most one.
Consequently both perpendicular categories defining W are wide, as is
their intersection. The inclusion W -> mod A is full and exact.
Finite ambient length implies finite length in W. Also

    Ext^1_W(X,Y)=Ext^1_A(X,Y),  X,Y in W,

since every ambient extension of such objects has middle term in W.
No equivalence W=mod B, functorial finiteness, or count of simple objects
is required for this proposition.

For completeness, right-perpendicular cokernel closure can be checked
without additional structure. For f:X->Y between perpendicular objects,
write K=ker f, I=im f and Z=coker f. Hom(U,K)=Hom(U,I)=0 because these
are subobjects of X,Y. From X->I and Ext^2=0 obtain Ext^1(U,I)=0.
The sequences 0->K->X->I->0 and 0->I->Y->Z->0 then give
Ext^1(U,K)=Hom(U,Z)=Ext^1(U,Z)=0. Extension closure is immediate
from the long exact sequence. Apply the dual argument on the other side.

## 2. Rigidity and compatibility lemmas

These are the elementary ingredients of Claim 37, recalled to make the
interval check self-contained.

(a) If R is rigid, X is a submodule of R, and Y is a quotient of R, then
Ext^1(X,Y)=0. Indeed the maps

    Ext^1(R,R) -> Ext^1(R,Y) -> Ext^1(X,Y)

are surjective by hereditaryness, and their source is zero.

(b) If S is solid in rigid R, then S and R/S are rigid.
Apply Hom(S,-) to 0->S->R->R/S->0: Hom(S,R/S)=0 and
Ext^1(S,R)=0 from (a) force Ext^1(S,S)=0.
Apply Hom(-,R/S) to the same sequence, using
Ext^1(R,R/S)=0, to obtain Ext^1(R/S,R/S)=0.

(c) If S<=T are solid in M, then Hom(S,M/T)=0.
By (b), T is rigid, so Ext^1(S,T/S)=0 by (a).
Now apply Hom(S,-) to

    0 -> T/S -> M/S -> M/T -> 0

and use Hom(S,M/S)=0.

In particular U,V,M/U,M/V are rigid, and Hom(U,Q)=0.

## 3. C belongs to W and is rigid

Hom(U,C)=0 because C is a submodule of M/U.
Ext^1(U,C)=0 by (a), using the rigid module V.
Hom(C,Q)=0 because C is a quotient of V and Hom(V,Q)=0.
Ext^1(C,Q)=0 by (a), using the rigid module M/U.

Moreover C is solid in the rigid module M/U, since its quotient is Q.
Thus C is rigid by (b), and the equality of Ext^1 groups above gives
rigidity inside W as well.

## 4. Every intermediate solid cut gives an internal solid subobject

Let U<=L<=V with L solid in M. Set B=L/U and D=V/L.
Both B and D belong to W; the complete list of vanishings is:

| Group | Reason |
| --- | --- |
| Hom(U,B) | B embeds into M/U, and U is solid |
| Ext^1(U,B) | Apply (a) inside the rigid module L |
| Hom(U,D) | D embeds into M/L, and (c) applies to U<=L |
| Ext^1(U,D) | Apply (a) inside the rigid module V |
| Hom(B,Q) | B is a quotient of L, and (c) applies to L<=V |
| Ext^1(B,Q) | Apply (a) inside the rigid module M/U |
| Hom(D,Q) | D is a quotient of V, and V is solid |
| Ext^1(D,Q) | Apply (a) inside the rigid module M/L |

Hence 0->B->C->D->0 is a short exact sequence in W.
Precomposing with L->B and postcomposing with D->M/L embeds
Hom(B,D) into Hom(L,M/L)=0. Fullness of W gives Hom_W(B,D)=0.
Therefore B belongs to Sol_W(C).

## 5. The converse uses the two boundary Hom vanishings

Let B be solid as a subobject of C inside W, put D=C/B, and let
L be its preimage in V. Then B,D belong to W, and

    0 -> D -> M/L -> Q -> 0.

Hom(U,D)=0 follows from D in W, and Hom(U,Q)=0 from (c).
Thus Hom(U,M/L)=0. Every map f:L->M/L therefore kills U and
descends to g:B->M/L. Since Hom(B,Q)=0, g factors through D.
But Hom(B,D)=Hom_W(B,D)=0 by solidity. Consequently f=0,
and L belongs to Sol(M).

Ordinary submodule correspondence makes these two constructions mutually
inverse and order-preserving. Claim 37 gives finiteness and lattice
existence on the left, completing the stated conclusion.

## 6. The supplied A2 diagnostic and why Ext conditions matter

For Q:1->2, let P1=I[1,2], and M=P1 direct-sum S2.
This M is projective, hence rigid. Take U=0 and V=P1 as the indicated
summand. Hom(P1,S2)=0 makes V solid.

The ambient P1 has three solid submodules: 0,S2,P1; its proper
nonzero submodule S2 is solid there because Hom(S2,S1)=0.
But that same submodule is not solid in M: M/S2 has the external S2
summand, giving a nonzero map from S2. Thus [0,P1] in Sol(M) has
two elements.

Here W=^{perp(0,1)}S2=add(P1): S2 is excluded by its endomorphism,
and S1 by Ext^1(S1,S2)=k. P1 is simple inside W, so Sol_W(P1)
has exactly two elements, as required.

In contrast, ^{perp0}S2=add(P1,S1) is not wide: the epimorphism
P1->S1 has kernel S2 outside that category. This already diagnoses
the gap in replacing the Hom/Ext perpendicular category by a Hom-only
heart. This was the partner's supplied diagnostic, not a new example search.

## 7. Exact comparison with torsion intervals and the user's heart work

Asai--Pfeifer, *Wide subcategories and lattices of torsion classes*,
arXiv:1905.01148v2, Theorem 4.2, starts with an interval
[R,T] of TORSION CLASSES whose Hom-only heart H=R^{perp0} intersect T
is wide. It identifies that interval with tors H, by intersection with
R^{perp0}, with inverse X |-> T(R,X). That is an established theorem.
Its elements are classes of objects; the present interval's elements
are actual submodules of one fixed module. The present proposition
is neither a restatement of its conclusion nor a new wide-category theorem.

Enomoto--Sakai, *ICE-closed subcategories and wide tau-tilting modules*,
arXiv:2010.05433v2, introduces these interval hearts in its preliminaries,
including the dual torsion-free convention, and recalls Asai--Pfeifer's
wide-interval equivalence. Enomoto, *From the lattice of torsion classes
to the posets of wide subcategories and ICE-closed subcategories*,
arXiv:2201.00595v1, likewise uses Hom-only torsion hearts.

A tempting direct heart here is

    H0=U^{perp0} intersect ^{perp0}Q.

Indeed Hom(U,Q)=0 implies T(U) is contained in ^{perp0}Q, and H0 is
the heart of the torsion-class interval [T(U), ^{perp0}Q].
But H0 need not be wide, and W may be strictly smaller. The A2
diagnostic gives precisely this failure. Thus the Ext conditions do
actual work and cannot silently be omitted.

There is nevertheless a standard, separate bridge back to those results.
For our wide W put

    T=T(W), R=T(W) intersect ^{perp0}W.

The heart of [R,T] is W, by Asai--Pfeifer Proposition 6.3, also
explicitly recalled in Enomoto 2201.00595v1. Hence Theorem 4.2 gives

    [R,T] in tors A  ~=  tors W  ->>  Sol_W(C)  ~=  [U,V] in Sol(M).

The middle map is evaluation of torsion parts at C. It is an
order-preserving surjection: for solid B<=C in W, the torsion class
generated by B has C/B in its right Hom perpendicular, so its torsion
part of C is exactly B. This uses only finite length.
No injectivity or preservation of both lattice operations by evaluation
is asserted. In particular the two intervals in this display must not
be identified.

## 8. Primary-source coordinates and evidence boundary

- Geigle--Lenzing Proposition 1.1: primary PDF
  [local literature archive: ga/geigle-lenzing/perpendicular-categories-with-applications-to-representations-and-sheaves.pdf,]
  PDF pages 2--3, printed pages 274--275. PDF page 2 was rendered with the
  repository helper and inspected visually; OCR is only a locating aid.
  Catalog: references/external/geigle-lenzing-perpendicular-categories.ocr.json.
- Asai--Pfeifer [1905.01148v2](https://arxiv.org/abs/1905.01148v2):
  references/items/arxiv/1905.01148v2/source/arxiv-source.tex,
  lines 744--759, label theorem:reduction (Theorem 4.2);
  lines 994--999 and 1053--1063, labels proposition:MS and
  proposition:serremutations (Proposition 6.3), for the wide-heart bridge.
- Enomoto--Sakai [2010.05433v2](https://arxiv.org/abs/2010.05433v2):
  references/items/arxiv/2010.05433v2/source/arxiv-source.tex,
  lines 483--521, interval-heart definition, dual convention, and
  proposition labelled prop:wideint.
- Enomoto [2201.00595v1](https://arxiv.org/abs/2201.00595v1):
  references/items/arxiv/2201.00595v1/source/arxiv-source.tex,
  lines 775--785 and 811--824, heart definition and
  thm:itv-char, including the explicit realization of any wide W.
- Local rigidity input:
  [Claim 37 proof](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md),
  Sections 3.1--3.2.

This check covers the stated interval proposition, every boundary
Hom/Ext vanishing, wide exactness, the supplied A2 diagnostic, and the
comparison above. No computation or new example census was needed.
The later proposed A3 degeneration pattern and flag-incidence codimension
claim have NOT been checked or used here; they remain a separate
unverified proposal. Claims 40--41 retain their existing evidence levels.

## Canonical implications

Add the interval proposition as a reusable modest consequence beside
Claim 37. Attribute the perpendicular-category and torsion-heart inputs
classically; make no priority claim for the elementary fixed-object
observation. The recommended next step is to ask whether this internal
interval interpretation supplies the explanatory connection the owner
wanted before investing in any separate geometric proposal.
