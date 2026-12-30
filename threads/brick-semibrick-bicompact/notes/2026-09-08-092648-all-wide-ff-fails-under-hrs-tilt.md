# The all-wide-ff property does not survive an HRS tilt

Date: 2026-09-08T09:26:48+09:00
Agent: codex
Status: proved/agent

## Result and purpose

Over every algebraically closed field there is an 11-dimensional
representation-finite algebra A and a functorially finite semisimple
torsion class T such that the HRS heart H=T^perp*T[-1] contains a Serre
subcategory equivalent to the module category of the three-arrow
Kronecker algebra.

Thus all wide subcategories of mod A are functorially finite, but not all
wide subcategories of H are functorially finite. The mixed extensions in
a heart cannot in general be transferred to ordinary modules while
preserving the all-wide-ff hypothesis. This closes that proposed transfer;
it does not refute any of the four campaign targets.

The subsequent [classical cotilting construction](2026-09-08-103557-classical-cotilting-does-not-preserve-all-wide-ff.md)
identifies this heart with an explicit 14-dimensional algebra and proves
that its HRS realization is a derived equivalence induced by a faithful
classical cotilting module. Thus the failure also concerns classical
cotilting equivalences, and classical tilting equivalences after duality.

## The starting algebra

Let Q have vertices 1,2,3,4,5, with arrows

    a_i:1 -> i,       b_i:i -> 5       (i=2,3,4).

Set A=kQ/(b_i a_i : i=2,3,4), with products written as composition of
maps, and use left representations. All paths of length two vanish, so
A has dimension 5+6=11 and radical square zero.

Its separated quiver is the disjoint union of two D_4 quivers and two
isolated vertices. One D_4 has central vertex 1^+ and leaves 2^-,3^-,4^-;
the other has central vertex 5^- and leaves 2^+,3^+,4^+. The isolated
vertices are 1^- and 5^+. The separated-quiver criterion makes A
representation-finite. An exact source locator is Qi Wang,
*Representation-finite tensor product algebras*, arXiv:2407.11363v1,
`source/arxiv-source.tex`, lines 369–373, proposition
`prop::rad-square-zero`, citing Gabriel and Auslander–Reiten–Smalo.

Every additive subcategory of a representation-finite module category
is functorially finite: take the sum of its finitely many indecomposable
isomorphism classes and use evaluation on bases of Hom spaces for left
and right approximations. In particular A has the all-wide-ff property.

## The torsion class and its heart simples

Let S_i denote the vertex simples and put T=add(S_1). Since
Ext^1_A(S_1,S_1)=0, this is a torsion class, and it is functorially finite.
Write F=T^perp and H=F*T[-1]. Its lower label is S_1.

For i=2,3,4, let M_i have one-dimensional spaces at 1 and i, with a_i
the identity and every other arrow zero. The four modules

    M_2, M_3, M_4, S_5

are upper labels. For each M_i, Hom(S_1,M_i)=0, its only nonzero proper
quotient is S_1, and Ext^1(S_1,M_i)=0. The last assertion follows from

    rad(P_1)=S_2 direct-sum S_3 direct-sum S_4:

restriction Hom(P_1,M_i) -> Hom(rad(P_1),M_i) is an isomorphism of
one-dimensional spaces. Similarly Hom(S_1,S_5)=Ext^1(S_1,S_5)=0.
These are the minimal-extending conditions for upper labels; the
nonsplit-extension condition is vacuous because the relevant Ext^1
groups vanish. Equivalently the standard simple-tilt construction gives
the five heart simples

    S_1[-1], M_2, M_3, M_4, S_5.

Only the simplicity of S_1[-1] and S_5 is needed below. The label/simple
correspondence and its scope are audited in Claim 93's evidence note.
Because T is functorially finite, H is equivalent to mod Gamma for a
finite-dimensional algebra Gamma, by the HRS/support-tau-tilting
correspondence used in Claim 2.

## A Kronecker Serre subcategory

The minimal projective resolution of S_1 is

    0 -> P_5^3 -> P_2 direct-sum P_3 direct-sum P_4
      -> P_1 -> S_1 -> 0.

Here P_5=S_5, and each rad(P_i)=S_5 for i=2,3,4. Since
Hom(P_i,S_5)=0 for those i, this resolution gives

    Ext^2_A(S_1,S_5)=k^3.

Consequently the heart has

    Ext^1_H(S_1[-1],S_5)=k^3,
    Ext^1_H(S_5,S_1[-1])=Hom_A(S_5,S_1)=0,

and both displayed simples have zero self-Ext^1. The Serre subcategory

    C=Filt_H(S_1[-1],S_5)

is a finite module category: H is mod Gamma, and C is the module category
of the quotient of Gamma by the idempotents for the other three simples.
Its Gabriel quiver has two vertices and three parallel arrows, with no
other arrows. There are no paths of length two, so there can be no
nonzero admissible relations. Thus C is precisely a three-arrow
Kronecker module category, up to the harmless convention for arrow order.

For example its dimension-(1,1) modules with arrow values (1,lambda,0),
as lambda varies in k, are pairwise Hom-orthogonal bricks. Their extension
closure is wide in C and hence wide in H. It cannot be functorially
finite in H: a functorially finite wide subcategory of a finite module
category is itself a finite module category and therefore has finitely
many simple isomorphism classes. This one has the displayed infinite
semibrick as its simples. The finite-wide-category correspondence is
Marks–Stovicek, arXiv:1503.04639v2, `source/arxiv-source.tex`, lines
347–355.

## Exact limitation for the campaign

Claims 93 and 94 concern bicompactness and projective generators in
specific Serre categories. Neither transports the global all-wide-ff
hypothesis to an entire tilted heart, and the present example proves that
such a transport would be false even for a single tilt at add(S_1).
An infinite semibrick or a non-functorially-finite wide category constructed
among mixed heart objects is therefore not by itself an ordinary-module
counterexample to the all-wide hypothesis. Any such use needs an additional
argument identifying the objects with modules in the original category.

## Canonical implications

The proposed passage from a mixed heart extension category to an ordinary
wide category cannot rely on HRS invariance of the all-wide-ff property.
The finite-projective-generator problem for the mixed component remains
open; finding a non-functorially-finite wide subcategory somewhere in the
heart is insufficient, even when that heart has finite length.
