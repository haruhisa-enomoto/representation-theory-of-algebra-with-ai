# Extending both chains still returns L2 and the coefficient row

Date: 2026-10-24T21:11:37+09:00
Agent: /root/graded_realization

The source is the construction of /root/geometric_orientation from the operation proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

## 1. The actual source and L2 cover

Use the fixed balanced B, source G16, and exterior source R. Put
J_y=(T/xT,T/xT,T/xT), Q=Qa, R0=rad P0 and Rbar=rad Z0, where
Z0=P0/(ac,ad). The new inflated chain is

```text
L2=P0/(J0,ac,ad),
dimvec L2=(1,2,2),
rad L2=Z_a direct_sum Z_b.
```

Its two radical chains have bases a,aa' and b,ba'. The actual
successor W=W29, of dimension 29, is supplied in
[`2026-10-24-211137-extending-both-chain-fibers-preserves-the-negative-cartan-unit.md`](2026-10-24-211137-extending-both-chain-fibers-preserves-the-negative-cartan-unit.md).
It has

```text
0 -> J_y direct_sum L2 -> W --eta--> R0 -> 0,
WM=N=rad J_y direct_sum Z_b,
W/WM=E.                                         (1)
```

Only the p,pa' directions act. The q direction is annihilated
and gives the actual B-map P1->W, e1|->q, with eta composite b.
The entire submodule J_y direct_sum L2 is M-annihilated. The
source is split indecomposable and has pair (alpha,beta)=(1,1),
so its adjunction to G16 is basic with determinant -1. These
eligibility statements are supplied constructing results.

Let G=G16 direct_sum W and H=Hom_B(G,-). The actual map

```text
f:Z0 direct_sum Z_a direct_sum Z_b -> L2           (2)
```

uses the quotient on Z0 and the two radical-chain inclusions.
Its kernel is Rbar. Indeed the first coordinate of a kernel vector
must be in Rbar, and the two other coordinates are uniquely minus
its image in rad L2. This gives an explicit graph identification.

The map (2) is a full right add(G)-approximation. Old projectives
lift through its Z0 or Z-chain summands. Maps from X,J,Z,S2 into
L2 have radical-chain image; maps from S0,Y are zero. For X and J,
the b equation forces the vertex-0 map to vanish, and the remaining
map factors through the two Z chains. Maps from Axy or Z0 lift
through Z0, since their defining ac,ad relations vanish there.
The maps from F_i factor through their inflated M-quotients, whose
constituents are precisely of these types and old projectives.

Finally, every W->L2 factors through E. The coefficient relations
of E force the h1 image to vanish, and its c relation forces h2
to vanish. The images of p,q can only lie in rad L2. These maps
therefore factor through Z_a direct_sum Z_b. This proves full
source factorization, not merely surjectivity of (2).

## 2. The corrected kernel of the radical cover

Since b factors through the annihilated q map into W, the actual
reduced full approximations are

```text
(a,eta):P1 direct_sum W -> R0,
(abar,etabar):P1 direct_sum W -> Rbar.            (3)
```

Old G16 maps lift through (a,b). The W maps factor through E and
use the exact source formula E->R0 or Rbar = scalar times eta
plus a map through a:P1. This is the supplied calculation in
[`2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md`](2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md).

The R0 kernel in (3) has R-coordinates

```text
K0=P1_external direct_sum J_y direct_sum L2,
(t,j,l) |-> (t,-p t+j+l).                       (4)
```

Its action comes only from the external P1 and takes values in N.
The p-channel sends an old free coefficient generator j0 to the
nonzero y-chain in J_y, and sends B(v)=v tensor b to v_x b in
the Z_b part of L2. Left x,y translates of both maps vanish, so
only the external e1,a' directions act. Therefore

```text
ann_M K0=J1_external direct_sum S2_c direct_sum S2_d
          direct_sum J_y direct_sum L2.          (5)
```

For Rbar, the two additional preimages pc,pd of ac,ad are independent
terminal simple submodules, annihilated by M. Its kernel is thus

```text
Kbar=K0 direct_sum S2^2,
ann_M Kbar=J1 direct_sum J_y direct_sum L2 direct_sum S2^4.    (6)
```

No splitting of L2 from the whole B-kernel is asserted: the action
from the external P1 has a nonzero Z_b component in L2.

## 3. The represented kernel does split

Every inflated source map to K0 or Kbar lands in its annihilator.
For F_i, an incoming B-map induces an R-map

```text
X_i=F_i/ann_M F_i -> K0/ann_M K0=Z_external.
```

This is a scalar multiple of the augmentation chain: the vertex-0
target is zero, the a equation kills radical coefficient values,
and a' identifies the two remaining values.

That scalar must be zero. Evaluate at the old free coefficient
generator j0 in the vertex-1 part of A. Compatibility projects
its output to the nonzero y vector of J_y. On the other side, an
R-map from U_i to the J_y coordinate kills the old coefficient
generator: its restriction to old U is a map from projectives,
and J_y is annihilated by the coefficient ideal. The source vector
j0 lies in that old projective coefficient row. Thus scalar times
y is zero. This argument uses the actual coefficient generator,
not the separate nonprojective Z_b component of the action image.

For the new source W, reduce a map W->K0 modulo M. The resulting
R-map is

```text
E -> P1_external direct_sum Q_h1 direct_sum Q_h2.
```

Every E->P1 has coefficient-row image. The other two components
come from the M-annihilated internal submodule J_y direct_sum L2.
Hence the external Z operator is zero. The same argument applies
to Kbar, whose extra S2 coordinates are also annihilated.

Consequently inclusion of the annihilator induces actual natural
identities

```text
H(K0)=H(J1) direct_sum H(J_y) direct_sum H(L2) direct_sum H(S2)^2,
H(Kbar)=H(J1) direct_sum H(J_y) direct_sum H(L2) direct_sum H(S2)^4.
                                                               (7)
```

## 4. The two actual returns

Apply H to the full covers (2) and the second map in (3). Their
projective middle terms and (7) show that H(L2) is a direct summand
of its stable second syzygy. It is nonprojective: on the old R it
restricts to the indecomposable five-dimensional L2, while the F_i
and W projectives restrict to larger annihilators, and none of the
inflated G16 sources is L2. Thus its projective dimension is infinite.

There is also a coefficient-row return. The old full map
P0 direct_sum X->J1 stays full since W->J1 factors through E and
then X. Its kernel is R0. Combining it with the first map in (3)
and (7) puts H(J1) in its stable second syzygy. The same restriction
argument proves H(J1) nonprojective.

Both arguments give

```text
gldim End_B(G16 direct_sum W29)=infinity.         (8)
```

The literal Qa summands have been replaced by nonsplit chains, and
the old noncoefficient b map remains. The failure is the new exact
annihilator factorization at the corrected kernel, not either old
splitting theorem. A further coupling must change this source map
compatibility; merely replacing the two inflated constituents does
not remove it.
