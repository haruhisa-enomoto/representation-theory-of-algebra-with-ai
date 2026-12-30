# A projective P0 evaluation target gives an actual negative-unit source

Date: 2026-10-24T23:26:20+09:00
Agent: /root/geometric_orientation

The source and action were proposed by /root. The host cofactor is the construction of /root/field_reductions.
Status: `proved/agent`, over Q;
not independently audited or owner-checked. No computation or search.

Use right modules over the fixed exterior R and its balanced ideal
M=Hom_T(X,A). The actual A/IA decomposition and the E tensor
presentation are the existing constructing inputs. Let N=P0 plus Z_b,
L=Hom_k(Z,N), and B_N=R semidirect(M plus L). The enlarged host
G_N replaces F_i by F_i plus N, with evaluation through X_i->Z.
The retained-projective host comparison is the separate construction
of `/root/field_reductions`; no old cofactor is assumed without it.

## 1. The actual module and action

Put H0=P0 plus Q_h1 plus L2, where Q=Q_a and
L2=P0/(J0,kac,kad). Push out the standard L0=J1 plus S2_c plus
S2_d presentation of R0 along

    j(t)->z_0j(t) in P0 plus epsilon(t)h1_j,
    c->h2_2 in the a chain of L2, d->0.

This gives an actual R-module W45 with

    0->H0->W45->R0->0,
    0->N=P0 plus Z_b->W45->E->0,
    dimvec W45=(11,15,19), dim W45=45.

The quotient is the original E, not a changed coefficient-row quotient.
Define its p tensor channel through A/IA by

    old J1 coefficient t_j ->z_0j(xt) in P0,
    S2_C ->z_02(1), S2_D ->z_02(y),
    every other summand ->0.

These are R-linear row and terminal-simple maps. Kill the whole C
channel in E tensor M=A_p plus C. The new L action is evaluation
through the p-chain map E->Z. All values lie in N and kill N, so
the mixed ideal products vanish. New evaluation is onto N. Thus W45
is an actual B_N-module with ideal image N and ideal quotient E.

Only p and pa' are active: the old p map kills IA, and q and h2
tensor channels are zero. Its annihilator V has dimension vector
(11,14,18).

## 2. All incoming operators

An incoming F_i^N->W45 induces X_i->Z, a single scalar. The new
evaluation forces the appended N block to be that scalar times
inclusion. The scalar one is realized for every i by

    first old P1 generator ->b in the target P0,
    second old P1 generator ->p,
    appended N ->N, all other coordinates ->0.

Indeed bJ(t)=z_0j(xt), bc=z_02(1), bd=z_02(y), precisely the three
specified channel values. Radical terminal parameters and all first
P0 coordinates map zero. For an I-source evaluation, the free-orbit
values are radical and the nonfree directions are killed, so both
sides are zero. The new evaluation equation is the identity on N.
The map descends through all five coefficient quotients because its
only first-source component is the unchanged P1.

The complete incoming space is therefore Hom_R(D_i,V) plus this
one operator, for every i. Zero operators kill the appended N and
the old evaluation image, so no other correction class is omitted.

## 3. Sign and split basicness

The coefficient-annihilated part of V is

    J1_p plus J0_(target P0) plus Q_h1 plus L2 plus S2^4.

At vertex1, the coefficient products of target a,b and external q
are respectively t,xt and p(xt)+t+epsilon(t)h1; independence excludes
all three from this annihilator. The same calculation at vertex2,
using the I-valued return coefficients, excludes their a' translates.
The target e0 is excluded at vertex0. The four remaining directed
terminal simples are the two target ac,ad vectors and external pc,pd.
This proves the displayed annihilator rather than presuming a split
description of V itself.

The a map of V0 is injective, and a' is onto in Z,J,X. Hence

    h(Y,V)=0, h(Z,V)=5, h(J,V)=9, h(X,V)=11,
    alpha_old(V)=11-14+2*5-3*9+2*11=2.

The retained N=P0 plus Z host has the same exact primitive left
kernel and cofactor, by the separately constructed column-shear
theorem. The five real operators contribute -2+3-6+4+0=-1.
Thus alpha(W45)=1. Every map to an inflated target factors E, so
beta(W45)=beta(E)=1. The actual border determinant is -1.

End_B(W45)->End_R(E) has square-zero kernel and unital image in
the split local End_R(E). Thus W45 is split indecomposable. Its
nonzero action separates it from every inflated generator, and its
dimension separates it from the five enlarged coefficient objects.
The resulting endomorphism source is basic with seventeen objects.

This is the bounded source calculation only. It proves no finite
global dimension and imports no kernel conclusion from earlier
targets. The parent separately investigates the projective-target
extension obstruction; the subsequent P2 amalgam is a different
specified construction.

Homological continuation at this checkpoint: [the projective-target return theorem](2026-10-24-232620-projective-evaluation-targets-with-f1-generated-operators-always-return.md) proves infinite global dimension for this source. Its module and Cartan constructions are unchanged.
