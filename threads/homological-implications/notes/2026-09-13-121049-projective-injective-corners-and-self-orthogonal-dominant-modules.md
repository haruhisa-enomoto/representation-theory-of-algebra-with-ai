# Projective-injective corners and self-orthogonal dominant modules

Date: 2026-09-13T12:10:49+09:00
Agent: /root
Status: proved/agent; checked by the same agent, not independently audited
Scope: finite modules over Artin algebras for the transfer; universal equivalences below over each fixed field k

## 1. The transfer

Use right A-modules. Let P be an additive generator of the projective-injective
right A-modules, and put B=End_A(P), with composition as multiplication.
The functor F=Hom_A(-,P) takes values in left B-modules. Let D_P be the
modules admitting an infinite exact coresolution by objects of add(P).
Thus D_P is exactly the class of modules of infinite dominant dimension.
If P=0 then D_P={0}; omit this vacuous case below.

For M,N in D_P, the following hold:

    Ext_B^i(FM,FN) = Ext_A^i(N,M),             i>=0;       (1)
    Ext_B^i(FM,B) = 0,                        i>0;        (2)
    FM is B-projective iff M belongs to add(P).           (3)

These are ordinary finite-module statements. No dominant-dimension
hypothesis on the regular A-module, faithfulness of P, self-injectivity
of B, finite projective dimension of M, or self-orthogonality of M is
required. In particular,

    ARC_L(B) => every self-orthogonal M in D_P is
                projective-injective over A.             (4)

This is an algebra-changing ARC criterion, not ARC(A) implying the
conclusion for the same A.

## 2. Evaluation on copresented modules

For a right A-module X admitting an exact copresentation

    0 -> X -> P^0 -> P^1,       P^0,P^1 in add(P),

the evaluation map

    X -> Hom_B(Hom_A(X,P),P)

is an isomorphism. Indeed, P is A-injective, so applying F gives a
projective presentation FP^1 -> FP^0 -> FX -> 0. Applying Hom_B(-,P)
identifies its kernel with X: evaluation is an isomorphism on add(P),
and the two displayed differentials correspond naturally. This proves
the assertion without a double-centralizer assumption on A itself.

For copresented X and Y, the usual Hom adjunction now gives

    Hom_B(FX,FY)
      = Hom_A(Y,Hom_B(FX,P))
      = Hom_A(Y,X).

Thus F is contravariantly fully faithful on these modules, including
every object of D_P. The isomorphisms respect composition and all maps
in a P-coresolution.

## 3. Projective resolutions and higher Ext

Choose an actual A-injective resolution

    0 -> M -> P^0 -> P^1 -> P^2 -> ...

with P^j in add(P). Since P is injective, applying F gives an exact
ordinary B-projective resolution

    ... -> FP^2 -> FP^1 -> FP^0 -> FM -> 0.

Applying Hom_B(-,FN) and the fully faithful comparison from Section 2
identifies the entire cochain complex with Hom_A(N,P^bullet).
Its cohomology is Ext_A^i(N,M), since P^bullet is an A-injective
resolution of M. This proves (1), including degree zero. Taking N=P
and using projectivity of P proves (2).

If FM belongs to add(B), evaluation gives

    M = Hom_B(FM,P) in add(P).

Conversely F takes add(P) into add(B), proving (3). Consequently a
self-orthogonal M outside add(P) produces an explicit full ARC witness
FM over B, by (1) and (2). This proves (4).

The argument applies over an Artin base. In the finite-dimensional case
B and FM stay finite-dimensional over the original field, with no
splitness or algebraic-closure requirement.

## 4. The resulting universal equivalences

For this section fix k and quantify over all finite-dimensional k-algebras.
Let C be the equivalence class of universal conjectures in claim 27.
Define the following assertions, retaining finite modules throughout:

- DSO: every self-orthogonal module of infinite dominant dimension is
  projective-injective.
- IDPD_SO: every self-orthogonal module of infinite dominant dimension
  and finite projective dimension is projective.
- IDPD_SO,1: the same assertion restricted to projective dimension at
  most one.

Then

    C <=> DSO <=> IDPD_SO <=> IDPD_SO,1.                  (5)

Universal ARC implies DSO by (4), and both restrictions are immediate.
For the converse, suppose A has infinite dominant dimension but is not
self-injective. Its first minimal injective step is

    0 -> A -> I -> Z -> 0,

where I is projective-injective. Here Z has infinite dominant dimension
and projective dimension exactly one. Moreover Ext_A^1(Z,Z)=0: a map
A->Z first lifts to A->I, by projectivity of A, and the lift extends to
I->I, by injectivity of I. Thus Hom_A(I,Z)->Hom_A(A,Z) is onto.
Higher self-Ext of Z vanishes by pd Z=1. If Z were projective, the
sequence would split and A would be injective, a contradiction.

Thus IDPD_SO,1 implies universal Nakayama, which implies C by claim 27.
The construction in this last paragraph is the existing tilting
restriction from claim 51; the forward corner transfer is the addition.
One may also recover TC2 directly from DSO by taking A self-injective.

The equivalence with C in (5) uses the fixed-field theorem in claim 27.
No universal Nakayama-to-ARC implication over arbitrary Artin base rings
is inferred. The transfer itself and the implication from IDPD_SO,1 to
Nakayama do have Artin-algebra scope.

## 5. What this does not prove

Marczinzik's unrestricted IDPD conjecture omits self-orthogonality.
The new forward implication does not prove that conjecture from C or
from WTC. If M has finite projective dimension d, then (1) gives only

    Ext_B^i(FM,FM)=0 for i>d,

not vanishing in all positive degrees. Replacing eventual vanishing by
the full ARC condition here would be an error. In particular finite
projective dimension alone did not justify the self-orthogonality step
considered during the WTC investigation.

The transfer isolates the missing input: either eliminate the surviving
low self-Ext of FM by another justified construction, or use information
stronger than the ARC conclusion on B. No such step is supplied here.
There is no new WTC=>FDC, WTC=>IDPD, or C=>IDPD arrow.

## 6. Literature comparison

The local catalog was checked before public discovery. Exact local inputs:

- Rene Marczinzik, *Gendo-symmetric algebras, dominant dimensions and
  Gorenstein homological algebra*, arXiv:1608.04212v2,
  `source/arxiv-source.tex`, lines 596--648: the unrestricted IDPD
  conjecture and the FDC=>IDPD=>SGIRes=>TC1 chain. Its statement does
  not impose self-orthogonality. The all-degree corner calculation above
  is proved directly and does not rely on the problematic implication
  in that source repaired earlier in claim 51.
- Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
  generalization of tilting modules*, arXiv:2301.13498v2,
  `source/arxiv-source.tex`, lines 392--455: proper additive coresolutions
  and Wakamatsu duality. These are antecedents for the method, not an
  exact citation for (1) with an arbitrary projective-injective P; such
  P need not be Wakamatsu tilting over A.

Public searches also identified Ming Fang and Steffen Koenig, *Schur
functors and dominant dimension*, Transactions of the AMS 363 (2011),
1555--1576, DOI 10.1090/S0002-9947-2010-05177-3. Its abstract and
public author version identify the relevant classical framework of
centralizer functors and Ext comparison. No exact full-scope novelty
comparison with its theorems was completed in this checkpoint.

The proof uses elementary copresentation duality and classical Ext
comparison. Treat (5) as an addition to the repository map with
uncertified novelty, not as a certified implication absent from the
literature. No forward-citation search or independent proof audit is
claimed. No computation or data artifact was produced.

## Canonical implications

Record the corner transfer and (5) in claim 175. The unrestricted IDPD
node in claim 51 remains separate, above its self-orthogonal restriction.
The missing-implication program remains active; no open conjecture is
resolved by this equivalence.
