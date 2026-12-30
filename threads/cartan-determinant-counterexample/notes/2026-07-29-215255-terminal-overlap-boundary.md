# Terminal overlap defects require exact minimality and arrow channels

Date: 2026-07-29T21:52:55+09:00

Agent: codex

Status: proved/agent; proved/literature over infinite fields for the cited
Kirkman--Kuzmanovich finite-global-dimension family;
verified-computationally for the two stated `GF(2)` control presentations

## Refuted inference

Let `A=kQ/I`, let `R` be the arrow ideal, and write `H_d` for the
source-indexed quotient-dual degree-`d` radical layer. Let `U_d` be the
universal overlap determined by the two degree-`d-1` parent layers.

The tempting implication

```text
H_N is proper in U_N and H_(N+1)=0
  => a nonzero terminal relation-socle block
```

is false, for two independent reasons:

1. `U_N/H_N` controls minimal relations of the associated-graded ideal, not
   automatically classes in the filtered quotient `I/(RI+IR)`.
2. For a degree-`N` relation, the first- or last-arrow annihilation channel
   still lies in degree `N`. Vanishing of degree `N+1` paths is therefore
   off by one.

Consequently a terminal-overlap defect in the current `D=29`, `G<=6`
Route-1 residual is not a profile-only closure.

## Exact filtered boundary

Put

```text
P_d=R^d/R^(d+1),        G=gr_R(I),        V=R/R^2,
D_d=V G_(d-1)+G_(d-1)V,                   U_d=D_d^perp.
```

Since `D_d<=G_d`,

```text
H_d<=U_d,
(U_d/H_d)^* ~= G_d/D_d.                              (1)
```

For the actual minimal-relation quotient `M=I/(RI+IR)`, put
`E_d=gr_d(RI+IR)`. Then

```text
D_d<=E_d<=G_d,
G_d/D_d ->> gr_d M,
(gr_d M)^* -> U_d/H_d.                               (2)
```

Thus `dim(U_d/H_d)` is an upper bound on the number of actual minimal
relations of valuation `d`. Equality requires the extra strictness

```text
gr_d(RI+IR)=V G_(d-1)+G_(d-1)V.                      (3)
```

Even under (3), Claim 41 applies only to the kernel of the exact first- or
last-arrow channel on `I/(RI+IR)`, not to the whole minimal-relation space.

An explicit filtered example is obtained on a two-arrow two-cycle from

```text
I=(ab+xyxy, ba+yxyx, R^6).
```

The degree-five element

```text
a(ba+yxyx)-(ab+xyxy)a=ayxyx-xyxya
```

lies in `RI+IR`, while its initial form is not in
`R gr(I)+gr(I)R`. This realizes strictness in (2) at the terminal degree.

## Small homogeneous counterexample

Over `GF(2)`, take the two-cycle

```text
0 --a--> 1 --b--> 0,        A=kQ/(ba),
```

with left-to-right path multiplication. It has basis
`e0,e1,a,b,ab`, radical layers

```text
h1=(1,1),       h2=(1,0),       h3=0,
```

and exact degree-two universal dimensions `(1,1)`. Hence its terminal layer
is proper in the exact universal overlap.

The right projective resolutions are

```text
0 -> P1 -> P0 -> S0 -> 0,
0 -> P1 -> P0 -> P1 -> S1 -> 0,
```

so `pd S0=1`, `pd S1=2`, and `gldim A=2`. The missing relation is
`ba=b(a)`, but the suffix satisfies `ab!=0`; it is not a right
relation-socle class. The `qpa` Python binding `0.1.0` independently
reconstructed dimension five and simple projective dimensions `[1,2]`; see
the
[`GF(2)` control computation](../../../results/cartan-determinant-counterexample/terminal-overlap-controls-gf2.md).

## Determinant-one positive control `KK_2`

Over an infinite field, the stronger Kirkman--Kuzmanovich algebra `KK_2`
has two arrows in each direction, `J^4=0`, and global dimension five. In
repository conventions its radical layers and Cartan matrix are

```text
h1=(2,2),       h2=(2,2),       h3=(2,0),
C=[[3,2],[4,3]],                det C=1.
```

Its exact cubic universal dimensions are `(2,1)`, so again the terminal
layer is proper. The missing cubic relation can be represented by
`b2 c2 b1`; its suffix has a nonzero outgoing product
`(c2 b1)c1=c2 b1 c1`, and the relation-socle kernel is zero.

Orlov, *Twisted tensor product, smooth DG algebras, and noncommutative
resolutions of singular curves*, arXiv:2405.04738v1, assumes an infinite
base field for this section at TeX line 953 and gives:

- the finite-global-dimension theorem for the containing `R_F` family at
  TeX lines 1283--1288;
- `J^4=0` and `gldim(KK_n)=2n+1` for `n>=2` at lines 1365--1370;
- the defining relations at lines 1372--1381; and
- the identification with an `R_F` family satisfying property (G) at lines
  1386--1402.

Separately, the repository QPA engine over `GF(2)` returned dimension 12,
simple projective dimensions `[5,4]`, and global dimension five for the same
displayed presentation; see the
[`GF(2)` control computation](../../../results/cartan-determinant-counterexample/terminal-overlap-controls-gf2.md).
Thus
finite global dimension, the two-arrow lower bound, the global-dimension
lower bound, and the terminal Ext/Loewy shape still do not force terminal
overlap saturation. Any salvage on the counterexample branch must use
determinant `-1` essentially.

## Safe shifted theorem

There is a valid statement at the first zero degree.

Let `A=kQ/I` be nonsemisimple, split basic, have exactly two simples and
finite global dimension. If `J^(N+1)=0`, equivalently
`R^(N+1)<=I`, then

```text
R^(N+1)<=RI+IR.                                      (4)
```

Indeed, write a homogeneous
`rho in e_i R^(N+1)e_j` as `rho=sum alpha rho_alpha`. For every arrow
`beta` leaving `j`, the product `rho_alpha beta` has degree `N+1` and lies
in `I`. A nonzero class of `rho` in `I/(RI+IR)` would therefore split
`S_j` from `Omega^2(S_i)` by Claim 41, contradicting Claim 43.

For a homogeneous presentation, (4) says that the first-zero-degree
universal overlap `U_(N+1)` vanishes. For a filtered presentation it only
forces the whole defect into
`gr(RI+IR)/(R gr(I)+gr(I)R)`; exact filtered minimality remains necessary.

## Residual implication

Profiles exhibiting this defect remain presentation-level targets when their
candidate source relation spaces have dimension one or two. The correct
object is the specialization-dependent map

```text
minimal relations modulo full (RI+IR)
  -> first/last-arrow annihilation channels.
```

A fixed dual, adjusted relation, or exact incidence cover may exploit this
small source. Terminal Loewy vanishing alone controls neither the source
quotient nor the channel kernel.

## Canonical implications

- Do not add the proposed terminal-overlap Route-1 closure.
- Strengthen Claim 41 by the safe first-zero-degree inclusion (4).
- Retain `KK_2` as a positive finite-global-dimension control for future
  determinant-specific terminal arguments.
- Use terminal-overlap defects only at the exact filtered-presentation stage.
