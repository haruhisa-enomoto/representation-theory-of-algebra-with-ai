# Parity-cover corners and exceptional quotient modules

Date: 2026-10-10T04:42:53+09:00
Agent: /root
Status: verified-computationally for the specified rational calculations; proved/agent for the stated elementary obstruction implications

The ARC dimension record remains **7708**. This checkpoint checks two
structurally different attempts to reduce it. Eight parity-cover corners
have dimension 94, but their distinguished simples have positive self-Ext.
A matrix-pencil calculation also finds exceptional quotient-module
parameters missed by the earlier finite sample. Their displayed image
modules, and two successive extensions of one image, fail the required
Ext or embedding conditions. None gives a smaller counterexample.

All computations use Python QPA over Q with q=2. The elementary implications
below are constructing-agent arguments, not independently audited or
owner-checked. The finite scopes do not establish a minimum or exclude other
modules over the tested algebras.

## 1. Eight smaller seed candidates

Let C be the ten-dimensional seed with arrows x:e→e, u:e→f, t:f→e and
relations x²=0, utu=3xu, tut=6tx. Put B=C tensor C. For a parity pair
(a,b) equal to (1,0) or (1,1), grade each x and t arrow in the first factor
by a, each x and t arrow in the second factor by b, and every u arrow by
zero, with degrees in Z/2.

Form the cover whose vertices are (v,c), for a B-vertex v and c in Z/2.
An arrow of degree d from v to w lifts to arrows (v,c)→(w,c+d). Lift each
homogeneous B-relation at both possible starting labels. The cover has
dimension 200. For each epsilon,delta in {0,1}, retain the five vertices

    (ee,0), (ee,1), (ef,epsilon), (fe,delta), (ff,0).

The eight resulting corners all have dimension 94 and Cartan matrix

    [[8,8,4,4,2],
     [8,8,4,4,2],
     [4,4,4,2,2],
     [4,4,2,4,2],
     [2,2,2,2,2]].

Let S be the right simple at (ff,0). For parity (1,1), every choice has
`dim Ext²(S,S)=2`, with Ext¹ zero. For parity (1,0), delta=0 gives
`dim Ext²(S,S)=1`, with Ext¹ zero, and delta=1 gives
`dim Ext¹(S,S)=1`. Thus none supplies the selforthogonal simple required by
the existing seed recipe. The saving from 100 to 94 is an auxiliary
dimension only.

The [finite package](../../../results/auslander-reiten-counterexample/parity-cover-seed-corners.md)
gives all eight presentations and minimal projective tops through degree
two. For a minimal resolution of a split simple, its multiplicity in the
nth projective top is exactly the dimension of Extⁿ(S,S); this is the
displayed obstruction.

## 2. The quotient test module and parameter family

Use the five-vertex A, the corner R=hAh and the right-module notation of
the [7708 construction](2026-10-09-222659-arc-7708-compatible-quotients.md).
The R-vertex order is (0,1,m,p), and X=S_p. Let K have top S_q and radical
S_m, with a14 acting nontrivially, and let H=K tensor_A V be the certified
188-dimensional arrow extension.

QPA gives dim Ext¹_A(K,H)=2. Form the extension of K² by H obtained by
pushing out the direct sum of two projective presentations along an Ext
basis. Restrict it to R and quotient by the recorded embedded P_m in Hh.
Denote the resulting test module by W. Its dimension vector and socle are

    dimvec W=(28,20,40,18),     soc W=(1,0,4,2).

This note tests maps to W. It does not identify every map into W with a
compatible bimodule embedding in the ARC algebra.

In the full A presentation set

    x=a10,
    n=a8 a3+a9 a7,
    c=a11 a13−a12 a14.

For lambda in Q, define the right R-module

    N_lambda=(e_m A / ((x+lambda c)A+nA))h.

At infinity replace x+lambda c by c. The earlier twelve-parameter sample
did not include ±1/6. Its zero-image results therefore do not cover the
exceptional maps below.

On W e_m, multiplication by n has kernel of dimension 22. Restricting
multiplication by x and c to that kernel gives a scalar matrix pencil.
One selected rank-nine minor is

    (128/207) lambda (3lambda+1)² (6lambda−1) (6lambda+1)⁴.

An exact rational-matrix identity shows that, away from these roots,
every vector killed by x+lambda c and n is also killed by the corner word
a8 a0 a1 a3. This word spans the socle of N_1. The identity concerns this
fixed word; no claim that it generates every specialized socle is needed.
The four rational roots and infinity are then tested directly with QPA.

At lambda=1/6 and −1/6 there are nonzero socle maps into W. The ranks of
all socle images are respectively two and three, including images at p.
The displayed maps nonzero on the m-socle have image modules

    I_14: dimvec (4,4,5,1),     socle S_m,
    I_12: dimvec (2,4,5,1),     socle S_m.

Here I_14 denotes the displayed image at 1/6, and I_12 the displayed
12-dimensional image at −1/6. QPA computes

    dim Ext¹_R(X,I_14)=1,      dim Ext¹_R(I_14,X)=0,
    dim Ext¹_R(X,I_12)=0,      dim Ext¹_R(I_12,X)=1.

Another displayed image at −1/6 has the same dimension vector and Ext¹
dimensions as I_14; an isomorphism between them is not asserted.

Each displayed image therefore fails complete perpendicularity to X.
Vanishing in both complete directions is equivalent here by Frobenius
stable duality, since the Nakayama functor fixes X. In particular a
positive Ext obstruction in either direction is enough for this test.
This does not classify arbitrary linear combinations of the saved Hom
basis maps.

## 3. Two extensions of the 14-dimensional image

A nonzero class in the one-dimensional space Ext¹_R(X,I_14) gives

    0 → I_14 → U_15 → X → 0.

The module U_15 has vector (4,4,5,2) and simple socle S_m. Its maps to W
have socle-image rank one, so a map nonzero on its essential socle is an
embedding. The computations give

    Ext¹_R(X,U_15)=Ext¹_R(U_15,X)=0,
    dim Ext²_R(X,U_15)=1.

Thus removing the first defect does not give an eligible module.

Let T=(Omega X)/soc(Omega X), of vector (6,2,8,4). The one-dimensional
space Ext¹_R(T,U_15) supplies the next nontrivial extension U_35. It has
vector (10,6,13,6), socle S_m² and

    dim Ext¹_R(X,U_35)=0,      dim Ext¹_R(U_35,X)=1.

Moreover the images of its entire socle under all maps to W span only
one dimension. Each map therefore has a nonzero kernel on its
two-dimensional socle, so U_35 does not embed in W.

The [finite package](../../../results/auslander-reiten-counterexample/mixed-exceptional-quotient-modules.md)
records the modules, parameter calculation, image maps by Hom-basis index,
and these finite Ext and socle ranks. It does not claim a universal
obstruction to perpendicular completions or further bimodule quotients.

## Canonical implications

The current example and its evidence status are unchanged, and the goal of
an ARC algebra below 7708 remains active. The eight displayed smaller seeds
and the displayed exceptional quotient-module candidates are closed finite
tests. The exceptional parameters also make explicit why the previous
twelve-value sample must retain its finite scope. Other relative complexes,
seed constructions and compatible quotient modules remain possible.
