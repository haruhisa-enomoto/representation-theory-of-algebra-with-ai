# Exact-category counterparts of homological conjectures

Date: 2026-09-17T15:42:43+09:00
Agent: /root
Status: proved/agent for the implication package; no independent audit or certified novelty
Scope: essentially small, idempotent-complete, Hom-finite R-linear exact categories, for a fixed commutative artinian ring R

## Setting and conclusions

Hom-finite means that every Hom is a finite R-module. The categories are
therefore Krull--Schmidt. A projective generator P means that the category
has enough projectives and its projectives are add(P). An injective
cogenerator I has the dual meaning. All Ext and dimensions below are
intrinsic to the given exact structure. Frobenius means that there are
enough projectives and injectives and that their classes coincide.

Write C for universal ordinary ARC, equivalently universal TC2, over
Artin R-algebras (claim 27). The following assertions, quantified over
all exact categories in this setting with P and I, are equivalent to C:

1. Exact ARC: Ext_E^{>0}(X,X direct_sum P)=0 implies X in add(P).
2. Exact TC2: if E is Frobenius, every self-orthogonal X is projective.
3. Exact TC1: Ext_E^{>0}(I,P)=0 implies E is Frobenius.
4. One-sided Frobenius: if P is injective, E is Frobenius.
5. Exact NC: if P has an infinite coresolution by projective-injectives,
   E is Frobenius.
6. Exact GNC: if Q in add(I) admits a coresolution of P by add(Q),
   then add(Q)=add(I).
7. Exact MSOC: every Wakamatsu tilting object is maximal self-orthogonal.

In (5)--(6), a coresolution is a complex starting at P and decomposing
into conflations, with every successive cokernel an object of E. Finite
coresolutions are allowed by appending zero terms. In (7), U is Wakamatsu
tilting when it is self-orthogonal and P has an add(U)-coresolution whose
successive cokernels lie in ^perp_E U. Maximality means that
Ext_E^{>0}(U direct_sum X,U direct_sum X)=0 forces X in add(U).

These are explicit formulations, not a claim that the terminology has
a unique established meaning for all exact categories. For mod-A,
(3) and (5) give ordinary TC1 and NC, and (6) gives ordinary GNC.
For (6), a minimal injective resolution uses a summand of the finite
injective cogenerator; it is a summand of any injective resolution,
so the stated coresolution formulation agrees with GNC.

In particular ordinary universal TC2 implies exact TC1, and exact TC1
implies ordinary universal TC2. This does not assert ordinary TC1=>TC2:
the quantifier in exact TC1 includes many categories other than mod-A.

For the other natural counterparts, one obtains

    exact FDC <=> ordinary FDC,
    exact SNC <=> ordinary SNC,
    exact BC  <=> ordinary BC,
    exact PIC <=> ordinary PIC,
    exact GSC <=> ordinary WTC.                           (1)

The first three can be quantified over categories with P alone. They
mean, respectively, finite supremum of finite intrinsic projective
dimensions; Ext_E^{>=0}(X,P)=0 implies X=0; and |X|<=|P| for every
self-orthogonal X. Here bars count distinct indecomposable summand
types. Exact PIC means |P|=|I|. Exact GSC means

    pd_E I is finite <=> id_E P is finite.                (2)

The exact GSC/WTC equivalence is already literature, not a new result
of this note. Equation (2) need not have the universal strength of
ordinary GSC; replacing module categories by exact categories matters.

## Morita embedding and dimension reflection

Put Gamma=End_E(P), using composition, and use right Gamma-modules.
The functor F=Hom_E(P,-) identifies E with a resolving subcategory
of mod-Gamma. It preserves and reflects the exact structure, and

    FP=Gamma,
    Ext_Gamma^i(FX,FY)=Ext_E^i(X,Y),   i>=0.              (3)

Indeed successive E-projective deflations give a projective resolution
after F. Two projective terms prove full faithfulness by presentations;
the resulting termwise Hom identifications prove (3). This is the
standard exact-category Morita embedding, not a new construction.

The embedding reflects projectivity: if FX is a summand of (FP)^m,
the splitting lifts by full faithfulness, so X is in add(P). Applying
this to the syzygies in a projective resolution proves

    pd_E X = pd_Gamma FX, including infinity.            (4)

It preserves summand counts, with |Gamma|=|P|. Applying the same
argument to E^op gives H=Hom_E(-,I), taking values in left
Delta=End_E(I)-modules, and

    H(I)=Delta,
    Ext_Delta^i(HX,HY)=Ext_E^i(Y,X).                      (5)

Both endomorphism algebras are Artin algebras over the original R.

If Q is E-injective and P has an add(Q)-coresolution, then FQ is
Wakamatsu tilting over Gamma. Self-orthogonality follows from (3),
and the core becomes a proper FQ-core of Gamma: injectivity of Q
gives the Hom-exactness and all the required intrinsic Ext vanishings.
In particular FI is always Wakamatsu tilting. The analogous statement
holds for any relative Wakamatsu object U by its definition and (3).

## From ordinary C to the exact counterparts

Exact ARC follows at once from ARC(Gamma) and (3). If E is Frobenius,
Ext_E^{>0}(X,P)=0 for every X, so exact ARC implies exact TC2.

For exact TC1, suppose Ext_E^{>0}(I,P)=0. Then FI is self-orthogonal
and regular-orthogonal over Gamma. ARC(Gamma) implies I in add(P).
On the opposite side, HP is self-orthogonal and, by (5),

    Ext_Delta^{>0}(HP,Delta)=Ext_E^{>0}(I,P)=0.

ARC for left Delta-modules implies P in add(I). Thus the two classes
coincide. This proof needs ordinary ARC at two endomorphism algebras;
it does not assert a fixed-algebra implication from TC1(Gamma).
One-sided Frobenius follows because injectivity of P supplies the
Ext hypothesis automatically.

For exact GNC, use C=>MSOC from the four-corner theorem (claim 177).
The preceding embedding gives a Wakamatsu module FQ. Since Q and I
are both E-injective, FQ direct_sum FI is self-orthogonal. MSOC(Gamma)
forces FI in add(FQ), whence add(I)=add(Q).

For exact NC, let Q be the sum of the distinct projective-injective
summand types of P that occur in the assumed coresolution. There are
finitely many because P is one object. Then FQ is Wakamatsu tilting.
Since P and Q are projective in E, FQ direct_sum FP is self-orthogonal.
Apply MSOC first to this sum; it makes P a summand of copies of Q
and hence injective. Now Q, P and I are all E-injective, so
FQ direct_sum FP direct_sum FI is self-orthogonal. A second
application of MSOC gives I in add(Q). Thus E is Frobenius.

Finally F sends a relative Wakamatsu object U to a Wakamatsu module
over Gamma. Equation (3) carries a self-orthogonal enlargement of U
to one of FU. MSOC(Gamma) proves exact MSOC.

## Reverse implications and a common exact-category witness

Exact ARC, TC2, GNC, NC and MSOC recover their respective ordinary
assertions by restriction to module categories. Claims 27 and 177
identify their universal strength with C. For exact NC, a Frobenius
module category is precisely one over a self-injective algebra.

The less immediate reverse for exact TC1 and one-sided Frobenius
has an explicit witness. Let M be an ordinary ARC input over A:

    Ext_A^{>0}(M,M direct_sum A)=0.

Put T=A direct_sum M. This is Wakamatsu tilting: it is self-orthogonal
and the identity A->A is a proper add(T)-coresolution of A. Let
E=X_T be the full subcategory of mod-A of modules admitting proper
add(T)-coresolutions, including membership in ^perp T.
The Wakamatsu-category theorem gives

    projectives(E)=add(A),   injectives(E)=add(T).

This E is resolving and idempotent complete. Since A is a summand
of T, its projective generator P=A is already injective. Also

    Ext_E^{>0}(I,P)=Ext_A^{>0}(T,A)=0,   I=T.

Either exact TC1 or one-sided Frobenius makes T E-projective, so
M is A-projective. Thus either assertion implies ordinary ARC.
An actual nonprojective ARC input would therefore produce a category
in which every projective is injective, but some injective is not
projective, despite finite generators on both sides. This construction
uses no assumed existence of an ARC counterexample.

## Finitistic, strong Nakayama, numerical and symmetry counterparts

Equations (3)--(4) immediately give the forward transfers for FDC,
SNC and BC in (1); module categories give their reverses. For FDC,
specifically, findim(E)<=findim(Gamma), with no claimed equality.
There is no comparison with higher Ext in an unrelated ambient algebra.

For PIC, FI is Wakamatsu over Gamma and preserves counts. Ordinary
PIC therefore gives |I|=|FI|=|Gamma|=|P|. Conversely take E=X_T
for an arbitrary Wakamatsu module T over A. Exact PIC gives
|T|=|A|, which is ordinary PIC. This extends the already recorded
subcategory formulation to the stated abstract exact categories.

For completeness, ordinary WTC gives the implication from finite
pd_E I to finite id_E P: FI has finite pd by (4), so WTC makes it
tilting. Its finite add(FI)-coresolution of Gamma has all successive
cokernels in F(E), by backward induction and resolving closure.
Reflecting conflations gives a finite I-coresolution of P in E.
Apply this implication to E^op for the converse in (2).
Conversely, in E=X_T, finite pd_A T equals finite pd_E I. Equation
(2) yields a finite proper T-coresolution of A, making T tilting.
This reproves the literature exact GSC/WTC equivalence and explains
precisely why its ordinary counterpart is WTC.

## Sources, paper relevance and limitations

The local catalog was checked first. The load-bearing primary sources are:

- Enomoto, *Classifying exact categories via Wakamatsu tilting*,
  [arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3),
  source/arxiv-source.tex, lines 287--313 (Morita embedding and all Ext),
  419--448 (resolving image and reflection of exactness), and 620--670
  (relative Wakamatsu definition and X_T projectives/injectives).
- Enomoto, *Maximal self-orthogonal modules and a new generalization
  of tilting modules*, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2),
  source/arxiv-source.tex, lines 936--963 (exact GSC equivalent to WTC),
  and 1021--1033 (PIC and relative projective/injective counts).

Focused public searches for exact-category Nakayama and Tachikawa
formulations did not supply an exact source match for the whole package.
This is not an exhaustive novelty audit. The Morita embedding, Wakamatsu
category construction, exact GSC/WTC equivalence, and relative PIC
interpretation must retain their literature attribution.

For the TC2 implication paper, the substantive structure is the two-fold
ordinary transfer, the four-corner ARC=>MSOC transfer, and their exact
Nakayama--Tachikawa consequences. The other rows of (1) explain how the
exact-category map separates the conjectures. They do not add TC2=>WTC,
TC2=>PIC, TC2=>BC, or TC2=>SNC. No manuscript edit is made here.

## Canonical implications

Add one compact claim for this exact-category comparison, referencing
the existing ordinary equivalences and the four-corner theorem. Add its
universal comparison table to the map and record the owner's inclusion
of exact-category counterparts in the existing investigation. No new
thread, numerical computation, or data/ output is needed.
