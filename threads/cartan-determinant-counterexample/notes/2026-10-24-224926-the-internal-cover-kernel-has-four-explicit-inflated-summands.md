# Actual summands of the 104-dimensional H_y cover kernel

Date: 2026-10-24T22:49:26+09:00
Agent: /root/field_reductions

The full cover is a constructing input of /root/graded_realization. This decomposition is not asserted for the larger pullback.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The actual full cover, including its Hom-surjectivity, is the constructing
input of `/root/graded_realization` in
[`2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md`](2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md),
Section 5. This note uses that cover without repeating its fullness proof.
It analyzes its source kernel as an actual B-module. The decomposition
below is not automatically a decomposition of the larger 521-dimensional
pullback kernel.

## 1. The supplied cover

Write Q_v for the identity chain with generator v=h_x-1_T. The target
H_y has the full coefficient row J1_T, the g chain with gJ(t)=xt,
and the v,g_q directions satisfying

```text
g_q c=1_T,2+v_2, g_q d=0, g_q J_R=0.
```

Its dimension is 19. The supplied full cover is

```text
q_H:P0 plus X plus P1_g plus P1_gq plus Z0_v plus Z_v plus W42 -> H_y,
```

with all signs positive. Its component maps send

```text
P0 generator ->1_T,0;
X -> J1_T by the coefficient inclusion;
P1_g generator ->g;
P1_gq generator ->g_q;
Z0 -> Q_v by the identity-chain quotient;
Z -> rad Q_v by the identity-chain inclusion;
W42 -> Etr plus V5 -> H_y, p|->g_q,
       every other displayed quotient generator |->0.
```

The last map is denoted omega. Its image is g_q R, and in particular
its vertex-zero image is zero. The domain has dimension 123, so
K_H=ker q_H has dimension 104.

## 2. The P0 graph splits an actual R0 summand

Every kernel vector has P0 coordinate in R0=rad P0. Indeed its P0 top
would contribute a nonzero multiple of 1_T,0. The X coordinate contributes
only I at vertex 0; the P1_g coordinate contributes xT; P1_gq and omega
have zero vertex-zero image; and the Z0 top contributes the independent
v_0 direction. None can cancel 1_T,0.

Thus projection onto the P0 coordinate gives a B-linear map K_H->R0:
the only noninflated source is W42, and its action does not change that
coordinate. Let kappa0:P0->J1_T be the displayed top map and let
i_X:X->J1_T be the inclusion. The standard graph

```text
r |-> (r,-i_X^(-1)kappa0(r),0,0,0,0,0)
```

is a B-linear section on R0, since kappa0(R0) lies in X. Consequently

```text
K_H=R0 plus K_H^(1), dim K_H^(1)=86,
```

where the complement is obtained by setting the P0 coordinate to zero.

## 3. The g coordinate splits J1 plus S2 squared

In K_H^(1), the P1_g coordinate must have zero e1 and a' components.
No other cover summand has a g or g' component in its image. Hence
that coordinate belongs to

```text
ker(P1->Z_g)=J1 plus S2_c plus S2_d.
```

Its image under the g map lies in X: on its coefficient row it is
left multiplication by x, and c,d map to zero. Projection onto this
coordinate and its compensating graph in X give an actual B-linear
retraction and section. Therefore

```text
K_H=R0 plus J1 plus S2^2 plus K_V, dim K_V=72.   (1)
```

Here K_V can be identified explicitly. The quotient H_y/J1_T is
the direct sum Z_g plus V5, where

```text
V5=Q_v plus Z_(g_q), g_q c=v_2, g_q d=0.
```

After removing the g graph, let

```text
q_V:P1_gq plus Z0_v plus Z_v plus W42 -> V5
```

be the corresponding quotient maps. It is an ordinary B-epimorphism.
For a vector in ker q_V, its total image in H_y lies in the full T
row and has vertex-zero component zero. It therefore lies in X,
and the unique compensating X coordinate identifies

```text
K_V ~= ker q_V.                                (2)
```

This graph identification is B-linear because the total map into
H_y is B-linear and X is inflated. It does not require an R-linear
coordinate projection H_y->J1_T outside that kernel.

## 4. A second graph splits rad Z0

Only the Z0 coordinate in (2) can contribute the v_0 top. Hence every
kernel vector has its Z0 coordinate in Rbar=rad Z0. The image of
Rbar under Z0->Q_v is in rad Q_v, which the separate Z_v maps onto
isomorphically. Therefore the graph

```text
z0 |-> (0,z0,-i_Z^(-1)pi_Z0(z0),0)
```

is a B-linear section of the Z0-coordinate projection. It splits an
actual Rbar summand, of dimension 16.

After setting the Z0 coordinate to zero, the remaining map has source
P1_gq plus Z_v plus W42 and image in rad V5. Quotient rad V5 by its
Q_v radical chain. The resulting Z chain receives the standard
P1->Z quotient and the map pi_p:W42->Z which detects p and kills
q, the old fiber and V5. Define

```text
K_p=ker[P1 plus W42 --(pi_P1,pi_p)--> Z].        (3)
```

For a vector in (3), its total image in rad V5 lies in the Q_v
radical chain; the unique Z_v coordinate cancels that image. This
gives another actual B-linear graph identification. Since the map
in (3) is epic, dim K_p=16+42-2=56. Combining the splittings gives

```text
K_H ~= R0 plus J1 plus S2^2 plus Rbar plus K_p.  (4)
```

The dimensions are 18+12+2+16+56=104.

The label p in K_p is essential. Eliminating the monic a:P1->R0
from the separate cover P1^2 plus W42->R0 leads instead to the
q-detecting quotient map W42->Z. No isomorphism of those two kernels
is asserted here.

## 5. Relative consequence and exact scope

Let H=Hom(G,-) for the current W42 generator. Using the supplied
fullness of q_H, (4) gives the exact first projective-kernel description

```text
0 -> H(R0) plus H(J1) plus P_S2^2 plus H(Rbar) plus H(K_p)
  -> H(domain q_H) -> H(H_y) -> 0.
```

This is useful source information for a further pullback or relative
resolution. The epimorphism in (3) is not claimed to be a full relative
cover of Z; its source does not by itself supply the identity of Z.
Nor does a splitting of K_H automatically extend across the separately
constructed 521-dimensional kernel attachment. Those are distinct
map-level questions. No global-dimension conclusion is made here.
