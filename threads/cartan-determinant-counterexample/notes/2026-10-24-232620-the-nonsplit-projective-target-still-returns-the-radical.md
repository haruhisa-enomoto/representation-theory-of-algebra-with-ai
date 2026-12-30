# The projective P2 image still returns rad P0 through a full cover

Date: 2026-10-24T23:26:20+09:00
Agent: /root/graded_realization

The actual source is the construction of /root/geometric_orientation and the amalgam is the construction of /root/field_reductions. The full target cover and its pullback decomposition were co-developed with /root.
Status: `proved/agent`, over Q, not independently audited or
owner-checked. No computation is used.

The kernel P2 in the first-chain extension is projective, but that
extension is nonsplit. The proof below respects the extension and
constructs its full pullback. It does not replace Hhat by P2 plus Qa.

## 1. Fixed constructing inputs

Use
[`2026-10-24-232620-a-projective-p2-target-supports-a-nonsplit-negative-unit-source.md`](2026-10-24-232620-a-projective-p2-target-supports-a-nonsplit-negative-unit-source.md).
The current algebra is B=R semidirect(M plus L), where

```text
N=P2 plus Z_b,       L=dual_k(Z) tensor_k N,
Hhat=(P2 plus J1)/identified Irow,
H0=Hhat plus L2,     L2=P0/(J0,ac,ad).                (1)
```

The actual nonsplit sequence is

```text
0 -> P2 -> Hhat --rho--> Q=Qa -> 0.                  (2)
```

Write h_j(t) for the J1 row in Hhat, u1,u2 for its two additional
coefficient-unit vectors from P2, and e2 for the P2 top. In particular

```text
u1 a'=u2, u1 c=h2(x), u1 d=h2(y),
rho(h_j(t))=epsilon(t), rho(P2)=0,
w1=u1-h1(1), w2=u2-h2(1) span an inflated Z_w.        (3)
```

The source W has dimension 38 and actual sequences

```text
0 -> H0 -> W --eta--> R0=rad P0 -> 0,
W(M plus L)=N,       W/N=E.                          (4)
```

Here E is the original inflated extension with two identity-chain
kernel summands. The source is basic with seventeen objects and
Cartan determinant -1, by the supplied source proof.

Only p and pa' have nonzero evaluation action. The old-M p action
uses C_aug->h2(x), D_aug->h2(y) and is zero on every other displayed
coordinate. The new L p action is onto N. The q and H0 coordinates
are annihilated. Every coefficient source has one incoming p operator,
given by

```text
first old P1 generator -> u1 in P2<=Hhat,
second old P1 generator -> p,
appended N -> N, all other coordinates zero.          (5)
```

All these maps are generated from the F1 map by the canonical
coefficient quotients to level one. Their actual compatibility and
completeness are constructing inputs from the source note.

## 2. The full first and relative covers

Since q is annihilated and lifts b, the full first cover is

```text
P1 plus W --(a,eta)--> R0,
K=ker(a,eta).                                        (6)
```

All old-source maps use the established (a,b) factorization. A W
map to an inflated target factors E. Its maps to R0 are a scalar
multiple of eta plus coefficient-valued maps lifting through a.
Thus (6) is full also on W. In the R-kernel coordinates
(t,h)|->(-t,pt+h), one has

```text
K=P1_external plus H0 as R-modules,
ann K=J1_external plus S2_c plus S2_d plus H0.         (7)
```

The actual F1 version of (5) lifts to a map r:F1->K, with second
P1 mapping to the external projective and first P1 mapping to u1.
There is a full epic relative cover

```text
q_K:H0 plus F1 -> K.                                (8)
```

This time no separate S2 corrections are required. At level one
X1=S0^2 plus Z, so rho1(c)=rho1(d)=0. The second c,d vectors in F1
are genuine inflated simple vectors: they are killed by both
evaluation ideals and by the radical of R. They therefore lift the
two simple directions in (7). The second coefficient row lifts J1.
After subtracting the supplied operator class, every map is
annihilator valued and its remaining part factors H0. Maps from W
have zero external operator because Hom_R(E,P1) is coefficient
valued. These are the actual source factorizations establishing
fullness of (8).

Write

```text
F1=U1(first) plus N(first) plus O1(second),
U1=P1 plus Y_x plus Y_y plus P2,
O1=P1 plus Y_x plus Y_y.                             (9)
```

In the kernel of (8), the entire second P1 coordinate must be zero.
Define the actual B-submodule

```text
T1=U1(first) plus (Y_x plus Y_y)(second).             (10)
```

Its old-M action is inherited from F1; its new-L action is zero,
because both remaining second inputs have zero image in the Z
evaluation quotient. The appended N is a separate inflated summand.
Let a_U be the first-P1 map to u1. The exact kernel graph gives

```text
ker q_K=T1 plus N,
H0-component of its inclusion = -(a_U(t)+n).          (11)
```

The restricted map a_U:T1->P2 is a B-map. One can obtain it by
projecting the actual kernel embedding to H0, or directly: the
remaining second inputs are in I at vertex zero, so their evaluations
have zero constant free-orbit contribution to the first P1. Thus
a_U kills every old-M image; new L already acts zero on T1.

Here dim T1=34+6=40, dim N=14 and dim K=16+20=36. The relative
kernel has dimension 54.

## 3. A full cover of the nonsplit Hhat

There is an actual epic map

```text
q_hat:Qhat=P0 plus P2 plus X plus Z_w -> Hhat,         (12)
```

whose four components are

```text
e0 -> h0(1),
P2 -> Hhat by its actual inclusion,
X=(I,T,T) -> J1_h by coefficient-row inclusion,
Z -> span(w1,w2) by identity.                        (13)
```

It is full on every current source. A P0 map is a constant multiple
of its displayed unit map plus a radical-row map through X. Maps
from P1,P2 use the P2 inclusion for u1,u2,e2 and X for the remaining
row values. The coefficient-ideal annihilator is precisely
J1_h plus Z_w, so maps from X,J,Z,S0,S2 and every X_i factor X or
Z_w. The source ac,ad relations force Axy and Z0 top values into
the radical row, which factors X. Y has zero top image. The F_i
inflated-target quotients are sums of these same modules, so their
maps factor too.

For W, factor through E. Its possible images in Hhat have the form

```text
p -> A u1+h1(t),
q -> B(u1-h1(1))+s_y h1(y)+s_z h1(z),
first Q chain -> 0,
second Q chain -> -s_y h(z).                         (14)
```

Indeed coefficient products force the first chain to vanish. The
qc relation forces B plus the constant coefficient of the q-row
value to vanish; qd forces its x coefficient to vanish. Formula
(14) follows. Its P2 component lifts through P2, its row component
through X, and its difference-chain component through Z_w. This
proves the final source for fullness of (12).

The composite of (12) with rho from (2) is particularly simple:

```text
Qhat -> Q,
(p,v,x,z) |-> j(p)+delta(x)-i_Z(z),                  (15)
```

where j:P0->Q is the identity-chain quotient, delta:X->Q is the
augmentation map into its radical Z, and i_Z is the radical-chain
inclusion. The P2 summand maps zero. The minus sign follows from
w=u-h and rho(u)=0.

Because P2->Hhat is monic, the ordinary fiber product is the actual
kernel of (15). Write delta=i_Z delta_Z. Replace z by
z-delta_Z(x). The remaining condition is j(p)=i_Z(z), which forces
p into rad P0 and determines z uniquely. Thus

```text
Qhat fiber_product_Hhat P2 = P2 plus X plus R0.       (16)
```

All maps in this calculation are between inflated modules. This is
a B-isomorphism of the fiber product. It does not give a section of
Hhat->Q and does not split the nonsplit sequence (2).

## 4. Completing the projective step

The full L2 cover is

```text
q_L:Z0 plus Z_a plus Z_b -> L2,
```

using the quotient and the two radical-chain inclusions. Its source
factorizations are unchanged: W maps factor E and have radical
image after its two Q chains are killed by the coefficient and c
relations. Its actual kernel is Rbar=rad Z0, and

```text
(Z0 plus Z^2) fiber_product_L2 Z_b=Rbar plus Z_b.      (17)
```

Combine (12) with q_L to obtain the full generator cover

```text
q0:Q0=Qhat plus Z0 plus Z^2 -> H0.                   (18)
```

Compose (8) with (18). Its ordinary kernel is the pullback of
(11). Since a_U is an actual map into the separate N summand,
the B-linear shear n'=n+a_U(t) removes its attachment. Equations
(16)--(17) then give the explicit next kernel

```text
ker[Q0 plus F1 -> K]
 = T1 plus P2 plus X plus R0 plus Rbar plus Z.         (19)
```

This is an actual module isomorphism. Both maps being composed are
full, so applying H gives a projective step; no general right
exactness of H is assumed. The dimensions agree:

```text
dim Q0=44+21=65, dim F1=56+14=70,
dim kernel=135-36=99,
40+12+11+18+16+2=99.                                 (20)
```

## 5. Infinite global dimension and the exact scope

The first cover (6) and the full next cover in (19) are two genuine
projective steps. Consequently, modulo projectives,

```text
Omega^2 H(R0) contains H(R0).                        (21)
```

H(R0) is not projective. The fixed R0 is indecomposable of dimension
18. Evaluating a hypothetical projective represented module at the
inflated R summand would identify it with a sum of annihilators of
generator summands. None is R0: the fixed inflated objects have
different dimensions, the coefficient annihilators contain U_i plus
N and have dimension at least 48, and ann W has dimension 36.
The source basicness is the supplied eligibility input.

Finite projective dimension contradicts the nonprojective return
(21). Hence the actual projective-target source satisfies

```text
pd H(R0)=infinity,
gldim End_B(G)=infinity.                             (22)
```

Neither the unused-image return for a nonprojective N nor a splitting
of Hhat/P2 was used. The surviving term is the radical kernel of the
actual P0-plus-Z cover of Q, exposed after pulling back the full
Hhat cover. Thus changing the action image to a retained projective
P2 and making the first-chain extension nonsplit does not remove this
specific source recurrence.
