# Rectangular Segre modules and one-way maps between double duals

Date: 2026-10-28 02:29:08 JST
Agent: /root
Status: proved/agent using the specified exact rational certificate and
the matched gradability theorem. Not independently audited or owner-checked.
Novelty is unassessed.

## 1. The rectangular input and the stronger mixed theorem

Use the graded Segre ring S_0, regular-pair ideal I_0=(a,e), and module
N_0=coker(-e,a,cf)^t from
[the original construction](2026-10-27-231313-double-dual-idempotents-and-segre-couplings.md).
Work over any characteristic-zero field. Define W_0 as the cokernel of

    S_0(-1)^3 -> S_0^7,

    [ -e   0   0 ]
    [  a   0   0 ]
    [  0  -e   0 ]
    [  0   a   0 ]
    [  0   0  -e ]
    [  0   0   a ]
    [  b   c   d ].                                      (1)

The columns are independent because a is regular. The last generator
gives an injection S_0->W_0, and its quotient is I_0(1)^3. Thus (1)
realizes the extension row (b,c,d) for (p,q)=(1,3). The common zero
of the row on Spec(S_0/I_0) is supported at the homogeneous maximal
ideal, so the row has rank one on every minimal component. It meets
the necessary generic rank condition in the preceding mixed theorem.

Let S,I,N,W denote localization at the homogeneous maximal ideal or
completion, and let R=S x_(S/I) S. For every compatible R-action on

    M|_S = S^p direct_sum I^q direct_sum N^r direct_sum W^s,

the three vanishings

    Ext_R^1(M,M)=Ext_R^1(M,R)=Ext_R^2(M,R)=0             (2)

force r=s=0, p=q, and M=R^q. All multiplicities and all ungraded
actions are included. For any graded action on a sum of independently
shifted copies of these four coefficient modules, the two regular-
target vanishings alone force graded freeness.

## 2. The full hull and cross-map calculation

Put H=W_0** and K=N_0**. The
[native certificate](../../../results/commutative-auslander-reiten/rectangular-segre-coefficients.md)
computes the full modules, not just selected low-degree maps. It gives

    W_0 -> H is injective,     Ann(H/W_0)=I_0+(cf),
    End(H) has no negative degrees,     End(H)_0=k,
    Hom(H,S_0)_0=0=Hom(H,K)_0.                         (3)

All cross Hom modules between H and S_0,K have no negative degrees.
The H generator degrees are thirteen zeros and three ones. The
Hom(H,S_0) generators have degrees 1,1,1,1,1,2. The generators of
Hom(H,K) all have positive degrees; those of Hom(K,H) have degrees
zero or one. These statements include every homomorphism in the
specified degrees. Scalar extension of the rational calculation
proves the same facts over every characteristic-zero field.

In particular End_S(W) is local: the graded endomorphism algebra of
W_0 embeds in End(H), has no negative degrees and has degree-zero
part k. Its quotient by the homogeneous maximal ideal is a finite
connected nonnegatively graded algebra, with nilpotent positive
part. Localization and completion therefore have local endomorphism
rings. The same applies to H. A single W admits only the two branch
actions, by the double-dual idempotent theorem.

The mixed situation needs more care. Degree-zero maps from the old
hulls to H can fail to preserve the coefficient lattices. We do not
discard them by conjugating with arbitrary hull automorphisms.
Instead, the vanishing of all degree-zero maps out of H in (3)
gives an invariant coefficient submodule.

## 3. Constant actions and their first obstruction

First place all four kinds of coefficient summands at shift zero.
On the hull

    H^s direct_sum (S_0^(p+q) direct_sum K^r),

every degree-zero idempotent has block form

    [ D_H   F ]
    [  0    D_old ].                                  (4)

Here D_H is a scalar matrix idempotent. The conductor annihilates
the hull quotient of every coefficient summand, so (4) defines an
action precisely as in the earlier double-dual theorem. It leaves
W_0^s invariant. A scalar change of basis splits this submodule into
W_A and W_B branch copies. The quotient has the old coefficient
restriction S_0^p direct_sum I_0^q direct_sum N_0^r, and its constant
action decomposes into

    R_0, S_A, S_B, I_A, I_B, N_A, N_B

by the already proved mixed coefficient theorem. Thus every one-level
action Q has an exact sequence

    0 -> W_br -> Q -> V_old -> 0.                     (5)

This retains every possible cross block F, including maps which do
not preserve the old or new lattices separately.

For a W branch module, the presentation (1) and
Hom_R(S_branch,R)=I, Ext_R^1(S_branch,R)=0 give

    Ext_R^1(W_branch,R)=coker[I^7 -> I(1)^3].           (6)

It has no negative components and has dimension six in degree zero:
I^7 has no degree-zero part, whereas I(1)^3 has a six-dimensional
degree-zero part. The native calculation of Ext_S^1(W_0,I_0)
confirms the whole finitely presented module in (6). It also gives

    Hom_R(W_branch,R)_j=0 for j<1.                    (7)

Recall the old degree bounds. Hom into R from any old branch module
has no negative degrees. The first regular Ext of I_A,I_B,N_A,N_B
has a nonzero degree-minus-one component and no lower components.
The S branch modules have zero first regular Ext and nonzero second
regular Ext in degree minus one.

Split any free R_0 summands from the quotient V_old in (5); their
projectivity splits them from Q as well. The remaining alternatives
are exhaustive:

- If V_old has an I or N branch summand, its nonzero degree-minus-one
  first Ext injects into Ext_R^1(Q,R), by (7).
- If V_old is a nonzero sum of S branch modules, its degree-minus-one
  second Ext injects into Ext_R^2(Q,R), since (6) has no negative part.
- If V_old=0 and W_br is nonzero, (6) gives a nonzero degree-zero
  first Ext of Q.

Every one-level action has Hom into R supported in degrees at least
zero and first regular Ext supported in degrees at least minus one.
These bounds follow from (5) and the corresponding bounds on its
two ends. Therefore the listed obstructions survive arbitrary F.

## 4. Different shifts and ungraded actions

All hull Hom modules have no negative degrees, including the old
cross modules recorded in the earlier certificate. Hence the sum
of coefficient summands with shifts at most d is an R_0-submodule.
At the highest shift d, its quotient Q is a shifted one-level action
as above. The lower submodule L has

    Hom_R(L,R) in degrees >=1-d,
    Ext_R^1(L,R) in degrees >=-d.

The first two alternatives of Section 3 supply an obstruction in
degree -d-1; the third supplies a first-Ext obstruction in degree
-d. The long exact sequence for 0->L->M->Q->0 and the displayed
bounds show that each obstruction survives in the indicated first
or second regular-target Ext of M. If Q is free, split it off and
continue to the next level. This proves the graded assertion.

For the ordinary local assertion, rigidity gives a graded model
after completion by Keller--Murfet--Van den Bergh,
*On two examples by Iyama and Yoshino*, arXiv:0803.0720v3,
Proposition 7.1. Its exact characteristic-zero and connected graded
hypotheses are stated at lines 1268--1274 of
`references/items/arxiv/0803.0720v3/source/iyama_yoshino_example_v10.tex`;
they were read for this application. No Cohen--Macaulay assumption
is present in that proposition.

The indecomposable completed coefficient modules S,I,N,W have
pairwise distinct isomorphism types and local degree-zero endomorphism
algebras. The homogeneous-component splitting argument of the earlier
isotypic note therefore applies with W added: a graded S_0-module
whose completion is the given direct sum is a direct sum of shifts
of those same modules. Concretely, take the degree-zero component
of a completed split identity on one indecomposable summand; it is
a finite sum in its local degree-zero endomorphism algebra, so one
summand is a unit. This gives a graded splitting, and Krull--Schmidt
cancellation permits iteration.

The graded assertion now proves freeness after completion under (2).
Faithful flatness gives the localization assertion. Comparison of the
indecomposable S-summands gives r=s=0 and p=q.

## Canonical implications

Claim 71 now includes arbitrary mixtures with the explicitly engineered
rectangular module W. This excludes the row (b,c,d), its arbitrary
multiplicities, and all couplings to the earlier S,I,N inputs, not
merely a chosen action or matrix size. It does not exclude other
rectangular rows or coefficient modules. The necessary generic rank
condition remains valid, but meeting it does not ensure enough hull
maps in both directions to cancel the low-degree Ext classes.

The exact output paths are listed in the linked computation record.
The new first-Ext argument and mixed theorem are agent proofs, with
no independent audit or owner checking and no novelty claim.
