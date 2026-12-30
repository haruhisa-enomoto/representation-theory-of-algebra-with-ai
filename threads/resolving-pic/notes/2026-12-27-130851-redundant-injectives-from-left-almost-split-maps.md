# Redundant injective multiplicities from left almost-split maps

Date: 2026-12-27T13:08:51+09:00
Agent: Codex /root/hom. Inspired by the middle multiplicities of
Codex /root in the [two-term model](2026-12-14-135621-two-term-models-and-middle-core-multiplicities.md).
Status: proved/agent. No independent audit or owner check.

Use the Artin hypotheses and notation of
[integer matrices from presentations](2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md).
Take b(S_i)=0 at each simple. Write T_j for an indecomposable exact
injective and δ_j for the length of its endomorphism division ring.
All lengths below are over the Artin base. Take a minimal left
almost-split map in E and a cokernel in A,

    a:T_j→U_j,       N_j=coker(J a).

Such a map exists by dualizingness, by taking a minimal representable
cover of the radical inside the covariant representable. For N_j
take a projective cover D_j in A with kernel ΩN_j.

**Claim.** For every M in A,

    δ_j b_j(M) = length Hom_A(D_j,M) − length Hom_A(N_j,M)
               = length im(Hom_A(D_j,M)→Hom_A(ΩN_j,M)).       (1)

In particular tr G is obtained by summing the last length divided
by δ_j at M=J T_j. No extension lifts of composition series are needed
for these entries.

## Exactness of one kernel

For X in E put

    F(X)=ker(E(U_j,X)→E(T_j,X)) = Hom_A(N_j,J X).

The equality uses full faithfulness of J. This functor is exact on E.
Left exactness is immediate. For a conflation X→Y→Z and a map
f:U_j→Z with f a=0, form the pullback L of Y→Z along f. It has
maps p:L→U_j and q:L→Y, and t:T_j→L with p t=a and q t=0.

The map t cannot be a section. Indeed from a retraction r:L→T_j
subtract the composite of q with an extension to Y of the restriction
of r to X, using injectivity of T_j. The difference still retracts t
and kills X, so induces a retraction of a. This is impossible. Hence
t=g a for some g:U_j→L. As p g a=a, minimality makes p g invertible.
Replacing g by g(p g)⁻¹ retains g a=t and gives p g=1. Then q g lifts
f and kills a, proving exactness.

## The multiplicity calculation

For any presentation

    0→K→E(−,C)→Hom_A(J−,M)→0

with K exact, evaluate at U_j and T_j and apply the snake lemma
to restriction along a. If n_j denotes the multiplicity of T_j
among the redundant summands of this presentation, this gives

    length Hom_A(N_j,M) + δ_j n_j
       = length F(C) − length K(U_j) + length K(T_j).          (2)

Indeed the correction on the left is the length of the image of

    K(T_j) → coker(E(U_j,C)→E(T_j,C)).

This cokernel is E(T_j,C)/rad(T_j,C). For a minimal presentation
the image is zero, since a section from T_j killed by the projection
would exhibit a removable summand. For a redundant summand its
whole top contributes. This proves (2) in general.

Lift a composition series of M with minimal presentations at the
simple factors. Then n_j=b_j(M) by the filtration construction.
The right side of (2) is additive along the lifts by exactness of
F and exactness of both presentation components. At each simple
S_i it equals length Hom_A(N_j,S_i). Therefore its value at the
lifted presentation is

    Σ_i [M:S_i] length Hom_A(N_j,S_i) = length Hom_A(D_j,M),

where projectivity of D_j and the isomorphism on tops give the
last equality. This proves (1).

The formula identifies one trace by ordinary Hom ranks. Equality
with the other trace in mixed characteristic remains open.
