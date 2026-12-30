# P9666 has a socle-deformation square but no formal syzygy transport

Date: 2026-07-30T05:23:16+09:00

Agent: codex, with structural analysis by `p9666_recurrence_theory`

Status: proved/agent for the displayed normal-form relations;
verified-computationally over `GF(2)` for the syzygy obstruction

## The four homogeneous normal forms

Use left-to-right path multiplication on the quiver

```text
x0,x1:0->1,       y0,y1,y2,y3:1->0.
```

The homogeneous P9666 census orbits 55, 56, 69, and 70 have the common
source-zero quadratic relations

```text
x1y3, x1y2, x0y1+x1y0, x0y3, x0y0.
```

Their source-one quadratic relations have two types:

```text
type A (55,56):
  y3x1, y0x1+y3x0, y2x0, y0x0+y1x1;

type B (69,70):
  y3x0+y3x1, y2x0, y0x0+y1x1, y0x1.
```

Put `g=x1y1` and `q=x0y2`. The independent terminal choice is:

```text
type L (55,69):
  kill y2gqg in degree 7 and (gq)^2 in degree 8;

type R (56,70):
  kill y1qgq in degree 7 and (qg)^2 in degree 8.
```

All degree-three through degree-six homogeneous layers agree. Thus these
four exact presentations form the square

```text
                  terminal L   terminal R
quadratic A           55           56
quadratic B           69           70.
```

The maintained computation reconstructs these relations directly from the
four canonical runner signatures.

## Socle deformation

Let `h=y3x0`. In each displayed quadratic presentation, `kh` is a
nonzero one-dimensional space. Indeed, in type A the unique `y0x1`
coefficient forces the coefficient of `y0x1+y3x0` to vanish in any
linear combination equal to `h`; in type B the unique `y3x1` coefficient
does the same for `y3x0+y3x1`. The other quadratic generators cannot
contribute `h`, and higher homogeneous generators cannot kill a degree-two
class. The same unique-coordinate argument works throughout the
`lambda`-family below.

The space `kh` is a two-sided socle ideal. Left multiplication by either
`x`-arrow vanishes because `x0y3=x1y3=0`. On the right,
`hy0=hy3=0` follows from `x0y0=x0y3=0`. Moreover,
`hy1=-y3x1y0`: this is zero directly in type A, while in type B
`y3x1=-h` reduces it to `hy0=0`.

For type A, `hy2=-y0x1y2=0`; for type B,
`hy2=-y3x1y2=0`.

Modulo `kh`, the type-A and type-B quadratic presentations become
identical:

```text
y3x0=y3x1=y0x1=y2x0=0,       y0x0+y1x1=0.
```

Hence, over any field for the displayed signed normal forms,

```text
A55/(h) ~= A69/(h),       A56/(h) ~= A70/(h).
```

The quadratic switch lies in the one-parameter family

```text
y0x1=-lambda h,       y3x1=-(1-lambda)h.
```

The same calculation shows that `kh` is a two-sided socle ideal for every
`lambda`. Uniformly,

```text
hy1=-y3x1y0=(1-lambda)hy0=0,
```

and the two displayed equations imply
`lambda*hy2=(1-lambda)*hy2=0`, whose sum is `hy2=0`.
This explains the common higher homogeneous normal forms, but it asserts
neither stable equivalence nor transport of direct syzygy summands.

## Exact failure of syzygy transport

Over `GF(2)`, take the coordinate module

```text
M=M_(x0+x1),  dim M=(1,1),
x0=x1=1, y0=y1=y2=y3=0.
```

The ideal `(h)` annihilates `M`. Nevertheless, exact QPA computation gives

```text
orbit   type   dim Omega^2   Hom(M,O2),Hom(O2,M)   pairing
55      A,L       (2,2)              (0,0)             0
56      A,R       (2,2)              (0,0)             0
69      B,L       (2,2)              (1,1)             1
70      B,R       (2,2)              (1,1)             1.
```

For all four algebras, `dim Omega^3(M)=(14,16)`, the two Hom dimensions
are `(0,2)`, and the composition-pairing rank is zero. Therefore the
recurrence in type B neither survives the socle switch to type A nor
reappears one syzygy later. The additional calculation through degree five
is only a bounded diagnostic; in types A it still finds
`Hom(M,Omega^d(M))=0` for `2<=d<=5`.

The same computation adds `h` to the two quadratic relation spaces and
constructs the resulting QPA quotients. Each has dimension 35, and the
two presentations agree for a fixed terminal type, directly verifying the
common quotient by the one-dimensional socle ideal `kh`.

## Consequence for the search

Let `A_B` and `A_A` be the paired type-B and type-A extensions of their
common quotient by the one-dimensional two-sided socle ideal `kh`.
Even though `kh` lies in `J^2` and annihilates `M`, the implication

```text
M | Omega^2_(A_B)(M)
  =>
M | Omega^2_(A_A)(M) or M | Omega^3_(A_A)(M)
```

is false for both terminal types.
Any positive transport theorem must control the change-of-rings connecting
maps, or concretely the composition-pairing rank. For filtered P9666
families the obstruction is stronger: orbit 55 has `2^22` flat tails,
whereas orbit 69 has `2^21`, and filtered tails can destroy the literal
socle property of the homogeneous element `h`. Exact flat-chart and
relative-rank work therefore remains necessary.

The maintained program and exact output are recorded in
[`p9666-socle-transport-obstruction.md`](../../../results/cartan-determinant-counterexample/p9666-socle-transport-obstruction.md).

## Canonical implications

- Record the four-orbit socle/terminal square as a structural guide, not a
  presentation shortcut.
- Do not infer bounded-depth recurrence transport from a common socle
  quotient without an additional rank or connecting-map theorem.
- Prefer exact relative composition-pairing identities when attempting to
  transfer recurrence between neighboring P9666 families.
