# Adjoining Q creates no new defect in the approximation of L2

Date: 2026-10-24T15:47:42+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used.

The parent proposed adjoining the actual returned module Q to the
three-graph source. Its Hom/Cartan algebra is assigned to
`/root/geometric_orientation`; the remaining resolution problem is
assigned to `/root/graded_realization`. This note supplies the new
Q-source lifting calculation and its exact kernel consequence.

Constructing inputs are the old paired cover in
[`2026-10-24-152234-paired-quotient-approximation-maps.md`](2026-10-24-152234-paired-quotient-approximation-maps.md), the
full graph cover in
[`2026-10-24-154041-three-relation-graphs-have-an-exact-nine-map-correction.md`](2026-10-24-154041-three-relation-graphs-have-an-exact-nine-map-correction.md), and
the actual Q and its two direct kernel summands in
[`2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md`](2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md) and
[`2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md`](2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md). The latter two are
the constructing results of `/root/geometric_orientation` and
`/root/graded_realization`, respectively. They are not independently
audited here.

## 1. The module being adjoined

Use right Lambda-modules P_W=H(W) and S=H(S2). Let
b0:P_(P2)->P_(E3) be the q0 buffer inclusion. The new module is

```text
Q=P_(E3)/b0(H(X)),       pi_Q:P_(E3)->Q,
X=rad P2.                                           (1)
```

The map b0 is monic, but H(X) is not assumed projective. No
projective-dimension-one argument will be applied to Q.

Let Mjoint be the fourteen-object source consisting of the nine
retained projectives, D1,D2, and Delta_u,Delta_c,Delta_d. Put

```text
Mplus=Mjoint direct_sum Q,
Jplus=Hom_Lambda(Mplus,-).
```

The existing right approximation of L2=H(X)/j(P_Z) is

```text
delta_joint:Qtot -> L2,
Qtot=P_(E3) direct_sum D2
     direct_sum Delta_u^2 direct_sum Delta_c^3 direct_sum Delta_d^4,
Kjoint=ker delta_joint.                              (2)
```

All nine graph maps in (2) are the actual maps already constructed.
We prove that this same map remains a right approximation for
add(Mplus); it does not require an additional Q summand.

## 2. Factorization of every Q-to-L2 map

The smaller paired map

```text
delta=(a,alpha2):P_(E3) direct_sum D2 -> L2            (3)
```

is an epimorphism of Lambda-modules. For any f:Q->L2, projectivity
of P_(E3) gives maps F:P_(E3)->P_(E3) and G:P_(E3)->D2 such that

```text
f pi_Q=a F+alpha2 G.                                (4)
```

First, G descends to a map Gbar:Q->D2. It lifts through the
epimorphism P_(P2)->D2 because P_(E3) is projective. Such a lift
is an actual B-map E3->P2 under Yoneda. Its target is inflated,
so it kills E3M. The whole q0 buffer P2 lies in E3M. Hence the
lift, and therefore G, kills b0(P_(P2)), in particular b0(H(X)).

Next use the actual endomorphism decomposition of E3:

```text
F=lambda identity + mu t + nu t^2 + F_zero.           (5)
```

Here F_zero is a zero-intertwiner correction through the action
quotient into the action annihilator. It kills E3M, so it kills
the q0 buffer. Scalar multiplication by t also kills that buffer
in E3, since t q0=tau0=0 modulo T0. Thus

```text
F-lambda identity
```

descends to an actual map Fbar:Q->P_(E3).

It remains to factor the scalar identity contribution. The graph
g_u:P_(P2)->P_(E3), e2↦q0+xac, restricts on H(X) to b0,
because xac is a simple socle vector. Therefore the quotient
P_(E3)->Delta_u factors as

```text
P_(E3) --pi_Q--> Q --r_u--> Delta_u.                 (6)
```

The graph map alpha_(u,identity):Delta_u->L2 was defined by
alpha_(u,identity) pi_Delta_u=a. Combining this with (4)--(6)
and using surjectivity of pi_Q gives the exact factorization

```text
f=a Fbar + alpha2 Gbar
  +lambda alpha_(u,identity) r_u.                    (7)
```

All three terms factor through summands already in Qtot. This proves

```text
Hom(Q,Qtot) -> Hom(Q,L2) is surjective.               (8)
```

The other source components were already covered by the full graph
calculation. Thus delta_joint in (2) is a right add(Mplus)-approximation.
Formula (7) specifies its complete new-source factorization; no
approximation property is inferred from a dimension equality.

## 3. The precise Ext comparison, without a pd-one shortcut

The sequence (1) supplies, for any Lambda-module Y, the exact formula

```text
Ext^1(Q,Y)=coker[
 Hom(P_(E3),Y) -> Hom(H(X),Y)],                       (9)
```

where the restriction uses b0|H(X). This follows from projectivity
of P_(E3), without requiring H(X) to be projective.

Applying Hom(Q,-) to (2), equation (8) gives

```text
ker[Ext^1(Q,Kjoint)->Ext^1(Q,Qtot)]=0.                (10)
```

This is the exact new-source defect statement. It is not a claim
that Ext^1(Q,Kjoint) vanishes. In terms of (9), the induced map
between the two displayed cokernels is injective; the factorization
(7) proves precisely that injectivity.

## 4. The ordinary projective prefix after adjoining Q

One also has Hom(Q,S)=0: it injects into Hom(P_(E3),S)=0 by
(1). Thus the previous right approximation D2->S remains valid
after adjoining Q, with the same kernel L2. Combining it with
(8) gives the actual ordinary projective prefix

```text
0 -> Jplus(Kjoint) -> Jplus(Qtot)
  -> Jplus(D2) -> Jplus(S) -> 0.                    (11)
```

The underlying Lambda-module Kjoint in (11) is unchanged. The
separate inventory proof gives an actual decomposition

```text
Kjoint=Q^2 direct_sum Remainder.                     (12)
```

After this adjunction Jplus(Q) is projective, so (12) becomes

```text
Jplus(Kjoint)=Jplus(Q)^2 direct_sum Jplus(Remainder).
```

Consequently the known Q^2 part of the second kernel is now
projective. The former recurrence through Q cannot simply be reused
as an infinite tail. Conversely, there is no justification for
discarding Jplus(Remainder): its projective dimension is the remaining
homological problem. The exact kernel in (11), rather than an
assumed cancellation of all its summands, is the output of this note.

No further module is proposed or adjoined here, and no finite-global-
dimension conclusion is drawn from the zero approximation defect.
