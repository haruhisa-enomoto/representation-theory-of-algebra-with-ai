# The return-arrow middle module has a forced fourth syzygy

Date: 2026-07-26T15:05:42+09:00
Agent: codex, with independent development by internal agent
`period3_decomposable_class`
Status: proved/agent

## Setup

Use the singleton `d=1` branch of Claims 186, 194, and 200:

```text
0 -> T -> A -> B -> 0,
T=e_rTe_l isomorphic to k,
J(A)T=TJ(A)=0,
Omega_B^3(S_r) isomorphic to S_r.
```

Let

```text
x in Ext_A^1(S_r,S_l)=Ext_B^1(S_r,S_l)
```

be the unique return-arrow class, let

```text
0 -> S_l -> M_x -> S_r -> 0                       (1)
```

represent it, and put

```text
m=-det C(A)[hat l]
 =1+dim Ext_A^2(S_l,S_l)>=2.
```

## The `A`-resolution at the left peak

The peak Ext blocks give

```text
dim Ext_A^1(S_r,S_l)=1,
Ext_A^q(S_r,S_l)=0 for q>=2,
Ext_A^1(S_l,S_l)=Ext_A^3(S_l,S_l)=0,
dim Ext_A^2(S_l,S_l)=m-1.                          (2)
```

Apply `Hom_A(-,S_l)` to (1).  The connecting map

```text
End_A(S_l) -> Ext_A^1(S_r,S_l)
```

sends the identity to `x`, so it is an isomorphism.  The resulting long
exact sequence gives

```text
Ext_A^q(M_x,S_l)=
  k^(m-1)  for q=2,
  0        for q=0,1,3.                            (3)
```

Thus the multiplicities of `Ae_l` in a minimal `A`-resolution of `M_x`
are

```text
beta_q^A(M_x,l)=(0,0,m-1,0),   0<=q<=3.            (4)
```

For an arbitrary coefficient module, the same long exact sequence gives
`Ext_A^3(M_x,-)=Ext_A^3(S_l,-)`.  Hence

```text
pd_A(M_x)=3.                                       (5)
```

## Change of rings

As a right `A`-module, `T` is the right simple at `l`, and

```text
T tensor_A Ae_i =
  S_r  if i=l,
  0    otherwise.
```

Tensoring a minimal `A`-resolution of `M_x` with `T` kills every
differential because its entries lie in `J(A)` and `TJ(A)=0`.  The top of
`M_x` is `S_r`, so `T tensor_A M_x=0`.  From (4) and the long exact Tor
sequence of `0->T->A->B->0`,

```text
Tor_q^A(B,M_x)=
  S_r^(m-1)  for q=3,
  0          for q>0, q!=3.                        (6)
```

The reduced minimal `A`-resolution is exact through projective degree two
over `B`; its degree-three kernel is (6).  All reduced differentials remain
radical.  Therefore the result is the actual minimal-syzygy identity

```text
Omega_B^4(M_x) isomorphic to S_r^(m-1).            (7)
```

It follows that

```text
Omega_B^(4+3u)(M_x) isomorphic to S_r^(m-1)
  for every u>=0,                                  (8)
pd_B(M_x)=infinity.                                (9)
```

In the singularity category,

```text
M_x isomorphic to S_r^(m-1)[1].                   (10)
```

Combining (10) with Claim 200 sharpens its retract decomposition to

```text
S_l[1] isomorphic to
  S_r direct-sum S_r^(m-1)[2],                     (11)

S_l isomorphic to
  S_r[2] direct-sum S_r^(m-1)[1].                  (12)
```

The complement is nonzero for every genuine `m>=2`, not merely when `m`
is even.

## Localized endomorphisms

The nonsplit length-two module `M_x` is indecomposable.  Its endomorphisms
act by compatible scalars on its distinct simple top and socle, so

```text
End_B(M_x)=stable End_B(M_x)=k.                    (13)
```

Using the cofinal syzygy stages in (8), the Keller--Vossieck stabilization
formula instead gives

```text
End_(D_sg(B))(M_x)=Mat_(m-1)(k).                   (14)
```

Thus Verdier localization creates the matrix idempotents displayed in
(11)--(12); module indecomposability cannot prevent them.

The Cartan class is

```text
[M_x]=(m-1)[S_r]=(m+1)[S_r] in coker C(B)=Z/2.
```

For odd `m`, (7) explicitly supplies the nonzero nonperfect object of zero
Grothendieck class that Claim 200 left possible.  For even `m`, it recovers
the nonzero generator class.  Neither parity is excluded.

## Canonical implications

- The projective-dimension condition left open by Claim 200 always fails:
  `M_x` is eventually three-periodic with exact fourth syzygy (7).
- The singular image of `S_l` is necessarily decomposable, even though
  `M_x` is indecomposable before localization.
- Any further singleton obstruction must constrain how the `m-1` terminal
  kernel copies in (7) arise from actual Loewy multiplication; parity,
  Hom-finiteness, and localized indecomposability are closed routes.
