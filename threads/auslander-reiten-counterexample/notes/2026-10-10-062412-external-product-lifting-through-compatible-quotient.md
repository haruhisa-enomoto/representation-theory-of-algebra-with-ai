# An Ext gap lifts further external-product maps before the quotient

Date: 2026-10-10T06:24:12+09:00
Agent: /root
Status: proved/agent

The compatible quotient cannot create new bimodule maps from certain
external products even when both factors are nonprojective. This provides
a lifting criterion; it is not a nonexistence theorem for further eligible
embeddings. Independent audits remain deferred.

## 1. A general lifting lemma

Let R be a finite-dimensional selfinjective algebra over a field k. Fix
monomorphisms J_l→P_l and J_r→P_r, with P_l a finite projective left
R-module and P_r a finite projective right R-module. Inside P_l tensor_k P_r
put

    D=(P_l tensor J_r)+(J_l tensor P_r).

Its defining exact sequence is

    0 → J_l tensor J_r → (P_l tensor J_r) ⊕ (J_l tensor P_r)
      → D → 0.                                           (1)

Let N_l and N_r be finite left and right modules such that

    Ext_R^1(N_l,J_l)=0,       Ext_(R^op)^1(N_r,J_r)=0.      (2)

Then

    Ext_(R^e)^1(N_l tensor N_r,D)=0.                       (3)

To prove this, write N=N_l tensor N_r. Projectives are injective over R.
Kunneth and (2) give zero for Ext^1 from N to the middle term of (1).
Moreover Ext^2(N,J_l tensor J_r) is the direct sum

    Ext_R^2(N_l,J_l) tensor Hom_(R^op)(N_r,J_r)
    ⊕ Hom_R(N_l,J_l) tensor Ext_(R^op)^2(N_r,J_r).

There is no Ext^1 tensor Ext^1 summand. The first displayed summand maps
injectively to Ext^2(N,J_l tensor P_r), because Hom(N_r,J_r)→Hom(N_r,P_r)
is injective. The second maps injectively to Ext^2(N,P_l tensor J_r) for
the same reason on the left. The cross components vanish by injectivity
of P_l and P_r. Thus the map on Ext^2 induced by (1) is injective, and
the long exact sequence proves (3).

Consequently, for every short exact bimodule sequence

    0 → D → F' → F_bar → 0,

every map N→F_bar lifts to F'. If the map is injective, its lift is
injective and its image is disjoint from D. No splitting of D→F' on
either side is needed for this lemma.

## 2. Application to the 7708 construction

Use R,J_l,J_r,P_l,P_r,D from the
[compatible quotient](2026-10-09-222659-arc-7708-compatible-quotients.md).
The existing [finite calculation](../../../results/auslander-reiten-counterexample/factor-swap-core-corner.md)
gives Ext^n(J_r,J_r) of dimensions (0,0,1,0,0,0) for 1≤n≤6.
Frobenius duality gives the same self-Ext values for J_l.

For every a in {0,1,3,4,5}, dimension shifting gives

    Ext^1(Omega^a J_l,J_l)=0,
    Ext^1(Omega^a J_r,J_r)=0.

Hence all maps into F_bar from each of the twenty-five products

    Omega^a J_l tensor Omega^b J_r,
    a,b in {0,1,3,4,5},

lift to F'. The assertion concerns all maps from these modules; it does
not claim that they embed, that their tensor with X is zero, or that the
current finite self-Ext prefix continues in higher degrees.

In particular J_l tensor Omega J_r, of dimension 18·46=828, cannot
acquire maps solely by passing from F' to F_bar. An embedding after the
quotient would have to lift to an embedding into F' disjoint from D.
The corresponding assertions hold for J_l tensor J_r,
Omega J_l tensor J_r, and Omega J_l tensor Omega J_r.

## Canonical implications

This extends the earlier lifting result for products with a projective
right factor to the products satisfying (2). It leaves products with
nonzero first Ext to J, other bimodule shapes, and disjoint lifted
embeddings open. No ARC dimension improvement follows from the lifting
lemma alone.
