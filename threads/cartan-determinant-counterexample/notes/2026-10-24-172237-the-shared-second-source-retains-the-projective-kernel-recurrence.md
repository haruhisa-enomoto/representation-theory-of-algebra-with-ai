# The paired top source still has a recurrent nonprojective module

Date: 2026-10-24T17:22:37+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or
owner-checked. No computation is used.

The parent proposed replacing the single source top S1 by S1 direct_sum
S2, with both evaluation channels landing in the same I'. This note
constructs the new approximation maps and proves that the resulting
endomorphism algebra still has infinite global dimension. It does not
identify H(S2) with a simple of that endomorphism algebra. The paired
Hom/common-intertwiner and basicness results are supplied by the
constructing agent `/root/geometric_orientation` in
[`2026-10-24-172237-a-shared-second-projective-source-preserves-the-cartan-determinant.md`](2026-10-24-172237-a-shared-second-projective-source-preserves-the-cartan-determinant.md).
The V-coordinate
retraction mechanism is the one first constructed for the single-top
source by `/root/graded_realization`; its hypotheses and maps are
established here for the changed source.

## 1. The changed evaluation algebra

Keep R,T,S,U',I', the five right-S coefficient modules, and Z from
[`2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md`](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md) and
[`2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md`](2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md).
Thus T is the exterior algebra on x,y; the coefficient modules are
C_i=S/J^i for i=1,2,3,4 and C_T=T. Put

```text
P=P1 direct_sum P2,       D0=S1 direct_sum S2,
V=S tensor_k P,          D=S tensor_k D0,
M=Hom_S(D,I'),           B=R semidirect M.
```

The module E=U' direct_sum V has the actual evaluation action

```text
(u,v)m=(m(f(v)),0),
```

where f:V->D is induced by the two projective covers. In particular
both top channels evaluate into the same I'<=U'. For a coefficient C
write E_C=C tensor_S E, U_C=C tensor_S U', X_C=C tensor_S X.
Let

```text
G=R direct_sum E1 direct_sum E2 direct_sum E3 direct_sum E4
  direct_sum E_T direct_sum Z,
H=Hom_B(G,-),       Gamma=End_B(G).
```

All old R-modules are inflated by making M act by zero. Write
K1=rad P1 and X=rad P2, so rad P=K1 direct_sum X.

The paired Hom construction establishes the following ordinary facts.
The coefficient action images remain faithful, and

```text
ann_M E_C=U_C direct_sum (C tensor rad P),
E_C/E_CM=X_C direct_sum (C tensor P).               (1)
```

Every map E_C->E_D has one common coefficient intertwiner
C->D for both top channels. The equality of the two intertwiners
comes from evaluating the two channels into the same faithful
direction in I'. The zero-intertwiner part is exactly an R-map
from the displayed quotient in (1) into the displayed annihilator.
In particular its U_C->U_D part factors through X_C->U_D.

The unchanged source calculation gives

```text
rho_T Hom_R(X_C,U_T)=0,
Hom_R(X_C,X)=Hom_S(C,T),
Hom_R(Z,X)=k j,
rho_T Hom_R(Z,U_T)=0.                              (2)
```

Here j sends the two basis vectors of Z to the xy coefficient chain
in X. These facts concern the actual module maps; no derived
identification or old recurrence is being assumed.

## 2. H(S2) changes its support but keeps its projective cover

Set N=H(S2). In this construction Hom_B(E_C,S2) has dimension
dim C, so N is not the old-vertex simple. Each such map nevertheless
has an explicit lift to P2. Indeed (1) gives

```text
Hom_B(E_C,S2)=Hom_R(C tensor P2,S2)=D(C).
```

The X_C part has no map to S2 because its a' map is onto, and the
P1 part has no such map. For a functional lambda:C->k, the map

```text
E_C=U_C direct_sum (C tensor P1) direct_sum (C tensor P2) -> P2
```

which is zero on the first two summands and lambda tensor id on
the last is a B-map: it kills the evaluation image, which lies
in U_C. Composing with P2->S2 gives the prescribed map.

The source Z has no map to S2, and old R-projective sources lift
through P2 in the usual way. Therefore applying H to the source
projective cover gives an actual exact sequence

```text
0 -> H(X) -> H(P2) -> N -> 0.                      (3)
```

Moreover N is nonprojective. The module H(P2) is indecomposable
projective, because P2 is an indecomposable summand of G and the
Yoneda comparison on add G identifies its endomorphism ring with
End_R(P2), a local ring. Both N and H(X) are nonzero: this can
already be seen at old R-projective components. If N were
projective, (3) would split H(P2) into two nonzero summands.
Thus (3) is an epimorphism from an indecomposable projective with
proper nonzero kernel; in particular it is its projective cover.

This proof does not use Gamma-simplicity of N.

## 3. The new full approximation of X and its kernel

Define, using only the U_T component of E_T,

```text
q:E_T direct_sum Z -> X,
q((u,v),z)=rho_T(u)+j(z).                          (4)
```

This is a full right-add(G) approximation in the paired construction.
For a coefficient source, its X_C quotient maps lift to E_T by
the coefficient maps in (2). Its C tensor P quotient consists of
R-projectives, so those maps lift through U->X and then U->U_T.
Old projective sources lift the same way. The Z maps are exactly
the added j. Thus no new source map is omitted in (4).

Let K_X=ker q and put P_pre=rho^(-1)(jZ)<=U. There are actual
right-R models

```text
(K_X)_R=(P_pre/L) direct_sum P2^3 direct_sum (T tensor P),
A:=ann_M K_X
 =(P_pre/L) direct_sum P2^3 direct_sum (T tensor rad P).          (5)
```

The identification sends the first coordinate u to the pair
(u,-j^(-1)rho_T(u)); the V coordinate is unchanged. The M action
on K_X is still its inherited evaluation from T tensor P into
(K/L) direct_sum P2^3. Formula (5) does not erase that action.

Consequently (3),(4) give the actual projective prefix

```text
0 -> H(K_X) -> H(E_T) direct_sum H(Z)
  -> H(P2) -> N -> 0.                              (6)
```

No assertion of minimality of its middle approximation is needed.

For completeness the canonical map from E1 is still

```text
r:E1->K_X,
r=(E_(1|->xy),-delta1),                            (7)
```

where delta1 uses the constant X1 chain to Z and kills both V
parts. On U1=P1 direct_sum Y^2 direct_sum P2, it kills Y^2 and
the root buffer, and on P1 it is v|->xy tensor av modulo L.
Exactly kc and kd_a are killed there. On the enlarged V side
the map P->T tensor P, v|->xy tensor v, is injective. Hence the
ordinary paired-source kernel is still

```text
ker_B r=Y^2 direct_sum P2 direct_sum S2^2.          (8)
```

Equation (8) is checked for the new P1 direct_sum P2 source;
it is not transported from a previous endomorphism algebra.

## 4. The paired scalar reduction

Let f:E_C->K_X be any B-map. Its E_T component has the single
common coefficient intertwiner a:C->T from Section 1. On U_C,
the zero-intertwiner correction factors through X_C->U_T and
is killed by rho_T, by (2). The condition that f lands in K_X
therefore says that the coefficient map induced by a on X_C
has image in jZ. Evaluation at the vertex-1 constant coefficient
forces a(1) to belong to k xy.

Since xy is killed on the right by J, the intertwiner is uniquely
a=c(1|->xy)pi_C, with pi_C:C->k the augmentation quotient.
Subtracting c r E_(pi_C) leaves zero intertwiner. By the paired
Hom theorem, it is annihilator-valued. Thus

```text
f=c r E_(pi_C)+f_A,       f_A:E_C->A.               (9)
```

For old R-projective sources and for Z, every map to K_X is
already annihilator-valued, since those sources have zero M
action. This proves (9) at every generator summand that needs it.

The added P2 top channel has not introduced a second independent
coefficient intertwiner. Sharing the evaluation target I' is the
precise reason the same scalar line k xy remains the only one
visible in these kernel maps.

## 5. Natural V-coordinate retractions and infinite projective dimension

Use the coefficient decomposition

```text
T=k xy direct_sum span{1,x,y}.
```

For b=1,x,y let lambda_b:T->k be its coordinate functional in
the basis 1,x,y,xy. Apply lambda_b to the V coordinate in (5).
For a general element of K_X this lands in P, not necessarily in
rad P. But after composition with every map from a summand of G
it lands in rad P: the canonical term in (9) has V coefficient
xy and is killed by lambda_b, while the remainder is in A.

The resulting composite is a B-map to the inflated module rad P.
It is R-linear, and the evaluation image lies in the U part and
is killed by the V projection. Hence these composites define
natural Gamma-maps

```text
pi_b:H(K_X)->H(rad P),       b=1,x,y.               (10)
```

Naturality follows directly from composition of the displayed
R-coordinate maps with actual B-maps between generator summands.
No B-map K_X->rad P on all elements is assumed.

There are actual B-sections rad P->K_X putting the argument into
the b coefficient of the V coordinate. Their image lies in the
annihilator A. These sections and (10) pair as the identity
matrix on the three coefficient coordinates. Therefore

```text
H(K_X) contains H(K1 direct_sum X)^3
as a Gamma-direct summand.                         (11)
```

The ordinary R-module K1=rad P1 has an explicit direct summand
kc direct_sum kd_a=S2^2. Both paths end at vertex 2 and kill J
on the right, because left c and left d_a on J are zero. Their
complement is the stable submodule k a' direct_sum J1. Thus (11)
contains

```text
N^6=H(S2)^6.                                      (12)
```

Finally suppose pd_Gamma N were finite and positive. Dimension
shifting along the projective prefix (6) gives

```text
Ext^i_Gamma(H(K_X),W)=Ext^(i+2)_Gamma(N,W),   i>=1.
```

Since N is a summand of H(K_X), choose i=pd N and a module W
detecting that projective dimension. The left side is nonzero
and the right side is zero, a contradiction. Projective dimension
zero is excluded by Section 2. Hence

```text
pd_Gamma H(S2)=infinity,
gldim Gamma=infinity.                              (13)
```

The failed premise change is now precise: the paired source changes
H(S2) from a vertex simple to a larger module, but it does not
destroy its projective cover, the kernel scalar reduction, or the
natural V-coordinate recurrence. No claim about the genuine old
Gamma-vertex simple or its radical approximation is needed for (13).
