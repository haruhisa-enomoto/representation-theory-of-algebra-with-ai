# A source-independent kernel reduction and the remaining periodic core

Date: 2026-10-24T14:00:54+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent`; constructing proof by
`/root/geometric_orientation`, 2026-10-24. No independent audit, owner
check, or computation. This is a bounded consequence of the actual
approximation maps in the two preceding kernel notes, not a claim that
an old-simple repair suffices for finite global dimension.

## 1. Precise hypotheses on the varying source

Keep the A38 algebra R and the balanced coefficient family fixed.
Keep D=S_1, V_R=P_1, and K=rad P_1. Allow L and its projective
cover U→L to vary, subject to

```
LJ=0,       Hom_R(L,S_2)=0,
underlineHom_R(L,K)=0,                              (1)
```

where J is the square-zero coefficient ideal of R. The common-channel
action uses I=ker(U→L), assumed nonzero. The supplied Hom formulas
and the simple calculations are insensitive to the dimension of U.

The first two conditions imply that every map L→rad P_0 lifts
through (a,b):P_1²→rad P_0. Indeed

```
ann_J(rad P_0)=J_0⊕k(ac)⊕k(ad),                      (2)
```

where J_0 is the full row-0 coefficient module and the last two
summands are S_2. To verify (2), the left actions of a,b on J are
identity and multiplication by ε, so no nonzero combination of them
annihilates J. The same argument excludes aa',ba' at vertex 2,
while ac,ad do annihilate J. All of J_0 does, since J²=0.
The image of a map from L lies in (2), and its S_2 components vanish
by (1). Finally left multiplication by a identifies J_1 with J_0,
so the map lifts through the J_1 part of P_1.

Thus the old-vertex-0 source approximation remains valid for every
L satisfying (1); this is not limited to the two previous choices of L.

## 2. Exact common reduction to H(K)

Write H=Hom_B(G,-), let X=rad P_2, and let J_1 be the full row-1
coefficient module. The constructed source presentations give

```
Ω_Λ H(K) ≅ H(rad P_0)⊕H(X)²,
Ω_Λ H(rad P_0) ≅ H(J_1)⊕H(S_2)²,                    (3)
```

up to projective summands. The first uses
Ω_R K=rad P_0⊕X² and the stable-Hom condition in (1); the second
uses the lift through (a,b) proved above. The exact sequences supplying
(3), rather than merely Euler identities, were constructed in the
preceding two notes.

Because Hom_R(P_1,S_2)=0 and Hom_R(L,S_2)=0,

```
H(S_2)=S_old2,       H(X)=Ω_Λ S_old2.                (4)
```

There is also an actual exact sequence

```
0→H(J_1)→H(K)→H(S_2)³→0.                            (5)
```

Before applying H, the quotient K/J_1 consists of the three directed
arrows a',c,d, each spanning S_2. Applying H remains surjective
at the quotient: its new E_i components are zero by (1), while its
old projective components lift by projectivity. This proves (5).
The separate source decomposition K=(a'R+uR)⊕S_2² gives an actual
H(S_2)² direct summand of H(K).

The following equivalence now has a full finite list of source maps
behind it:

```
gldim Λ<∞  if and only if  pd_Λ H(K)<∞.              (6)
```

The forward implication holds for every finite-dimensional module.
For the reverse implication, H(S_2) is finite-pd by the direct summand
just noted, and then H(J_1) is finite-pd by (5). The old vertex-0
second syzygy H(J_1)⊕H(S_2)² is finite-pd. The old vertex-2 simple
is H(S_2). The old vertex-1 third syzygy is
H(K)^9⊕H(Ω_R K)^8, and all three new-simple second syzygies are
the explicitly constructed sums of H(K) and H(Ω_R K). Finally
H(Ω_R K)=Ω_Λ H(K) up to projectives. These are all the old and
new simples, so each has finite projective dimension and Λ has finite
global dimension.

This reduction is independent of L within (1). It is not a claim that
H(K) is finite-pd, and it does not replace the construction goal by an
arbitrary prescribed module condition.

## 3. Why the same argument does not reduce to H(S_2) alone

Suppose only that H(S_2) has finite projective dimension. Then (4)
makes H(X) finite-pd as well. Pass to the singularity category
D_sg(Λ)=D^b(mod Λ)/perf(Λ). The exact sequence (5) identifies
H(J_1) with H(K) in that category. Equations (3) identify
Ω_Λ²H(K) with H(J_1), since all the additional H(S_2) and H(X)
terms vanish there. Consequently

```
H(K) ≅ Ω_Λ²H(K) in D_sg(Λ).                        (7)
```

Equation (7) says that the unresolved part is two-periodic; it does
not say that it is zero. A periodic singular object may be nonzero.
Thus proving finite projective dimension of H(S_2) would remove the
previous semisimple recurrence but would not, from these maps alone,
establish (6). The additional obligation is to show that the periodic
H(J_1)/H(K) class vanishes, or to construct a nonzero class if it is
an obstruction. Neither conclusion is claimed in this note.

## 4. Application to the targeted L=X=rad P_2

The module X is contained in J, so XJ=0. The separate constructing
calculation by `/root/graded_realization` supplies
Hom_R(X,S_2)=0 and underlineHom_R(X,K)=0. Thus (1) applies to the
new target L=X with its cover U=P_0²⊕P_1. This uses that agent's
source calculation with provenance, without repeating or auditing it.

The old1/new-simple maps apply unchanged, and old0 follows from (2).
The active old2 pullback is owned by that agent. If it removes the
known S_2 survivor, the specific remaining module identified by this
note is H(K), equivalently the two-periodic class (7) once H(S_2)
is perfect. No further source or coefficient search is performed here.

## Constructing inputs

- [Source algebra and multiplication](2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md).
- [New-simple approximations](2026-10-24-135854-new-simple-resolutions-in-the-euler-neutral-composite.md).
- [Old vertex-0 and vertex-1 approximations](2026-10-24-135854-old-simple-resolutions-after-source-image-adjunction.md).

## Canonical implications

The common construction for this fixed source and coefficient family reduces to the projective dimension of H(K) under the stated hypotheses. Finiteness of H(S2) alone would leave a potentially nonzero two-periodic class. The separately completed [full-syzygy adjunction](2026-10-24-140054-full-syzygy-adjunction-retains-a-functor-level-summand.md) in fact retains H(S2) of infinite projective dimension; consequently this instance has infinite global dimension and all six simples have infinite projective dimension. This uses the constructing proof with its provenance, without independent audit.
