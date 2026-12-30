# Dimension-sixteen `(2,3)` short high graded-kernel closure

Date: 2026-07-23T14:39:35+09:00
Agent: codex
Status: proved/agent
Structural proof: `dim16_22_seed_deformations`; audited by the lead

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix `[[3,4],[4,5]]` and opposite arrow counts `(2,3)`. Orient
the two-arrow space from the diagonal-3 vertex. None of the six remaining
short-profile incidences with small graded quadratic-kernel dimension five
can have finite global dimension:

```text
G=(5,4), Aker=(4,2),(4,3),(4,4),
G=(5,3), Aker=(4,2),(4,3),
G=(5,2), Aker=(4,2).
```

All three profiles have

```text
g3=(2,1),       g4^0=1,       J^5=0.
```

A cubic contraction first forces the large graded quadratic kernel into the
right radical of the surviving small quadratic form. Rank two gives an
actual-kernel top-summand immediately. In rank one, unitriangular arrow
changes reduce every genuine small quadratic tail to

```text
bd=acac.
```

The remaining graded large quadratic plane and every allowed large
quadratic-to-quartic tail are then homogeneous for one uniform positive
arrow weighting. Wilson's theorem excludes determinant `-1` at finite global
dimension.

This removes six of claim 43's 14 incidences and leaves exactly eight.

## Graded cubic contraction

Write

```text
X=<a,b>:0->1,       Y=<c,d,e>:1->0,
R0^gr=ker B <= X tensor Y,
T=R1^gr <= Y tensor X.
```

Here `B:X times Y->k` is nonzero because `dim R0^gr=5`. For
`r=sum y_j tensor x_j`, put

```text
T_r(x)=sum B(x,y_j)x_j.
```

Modulo `R0^gr tensor X`, the universal small-oriented cubic quotient is

```text
X / sum_(r in T) image(T_r).                         (1)
```

It surjects onto the two-dimensional layer `G3^0`. Since `dim X=2`, (1)
must itself have dimension two. Therefore

```text
T_r=0 for every r in T,
T <= D tensor X,       D=R_Y(B).                     (2)
```

This constraint applies to the whole graded kernel `T`, not only to its
actual subkernel.

## Rank two triggers the first top-summand test

If `rank B=2`, then `dim D=1`, so (2) gives `dim T<=2`. The `(5,4)` and
`(5,3)` profiles are impossible numerically. In the `(5,2)` profile,

```text
T=D tensor X=R1^act.
```

The four-dimensional `R0^act` is a hyperplane in the five-dimensional
`R0^gr`, while `X tensor D` is a two-dimensional subspace of `R0^gr`.
Hence

```text
dim(R0^act intersect (X tensor D)) >= 4+2-5=1.
```

Because `D=L_Y(R1^act)`, this is the first actual-kernel top-summand
intersection. It forces a simple summand in a second syzygy and rules out
finite global dimension.

## Rank-one tail gauge

Now normalize the rank-one form by

```text
B(a,c)=1,       D=<d,e>,
R0^gr=aD direct-sum k(bc) direct-sum bD,
T <= D tensor X.                                    (3)
```

Let `z=[ac]` generate `G2^0`. Degree-one generation and `g4^0=1` imply that

```text
w=z^2=acac
```

is nonzero and spans `G4^0`. Write the small quadratic tail functional as

```text
C(ay)=f(y)w,       C(bc)=h w,       C(by)=m(y)w
for y in D.                                             (4)
```

Let `t` generate the one-dimensional `G3^1`. Since `bY<=R0^gr`, one has
`bt=0`; since multiplication `X tensor G3^1->G4^0` is onto, scale `t` so
that

```text
at=w,       bt=0.                                      (5)
```

The unitriangular arrow changes

```text
y -> y-f(y)t,       y in D,                            (6)
```

kill the whole `f` part of (4). They may change large quadratic quartic
tails, but retain their initial space `T<=D tensor X`; those tails remain in
the argument.

If `m=0` after (6), then `X tensor D<=R0^act` and
`R_Y(R0^act)=D`. For the new arrow lifts, `R1^act` still has dimension at
least two, is contained in `T`, and hence lies in `D tensor X`. The fourth
actual-kernel top-summand intersection is therefore nonzero.

Suppose instead that `m!=0`. Choose `y0 in D` with `m(y0)=-h` and shear
`c->c+y0`; this kills the `bc` tail without changing `B`. Choose a basis of
`D` with `m(d)=1` and `m(e)=0`. The complete small filtered quadratic data
become

```text
ad=ae=bc=be=0,       bd=w=acac.                       (7)
```

Only division by the declared nonzero value of `m` is used, so the
normalization works in every characteristic.

## Associativity and all remaining relations

Every large cubic class has a representative `yac`. Since

```text
a(cac)=w!=0,
```

the class of `cac` spans `G3^1`, and left multiplication by `a` is an
isomorphism `G3^1->G4^0`. For `y=d,e`, (7) gives

```text
a(yac)=(ay)ac=0,
```

so associativity forces

```text
dac=eac=0,       G3^1=k(cac).                         (8)
```

The large quartic layer is consequently a quotient of

```text
<caca,cacb>.                                           (9)
```

This has the required dimension two, one, or zero in the `(5,4)`, `(5,3)`,
or `(5,2)` row. The small cubic layer is exactly `<aca,acb>` by (1), and
the sole small quartic class is `w`; there is no hidden cubic or quartic
choice of a different weight.

Give the arrows the positive weights

```text
wt(a)=wt(b)=wt(c)=1,       wt(d)=wt(e)=3.              (10)
```

Then:

- `bd` and `acac` both have weight four;
- every element of `T<=D tensor X` has weight four;
- every possible quartic tail in (9) has weight four;
- `dac,eac` have weight five;
- `aca,acb` have weight three.

Thus (7), every arbitrary large graded quadratic plane and its allowed
rank-zero, rank-one, or rank-two quartic tail, all cubic and quartic
relations, and the `J^5=0` truncation are homogeneous for (10). The
positive-degree ideal is the radical. Wilson's graded Cartan-determinant
theorem therefore contradicts the target determinant `-1` at finite global
dimension.

## Remaining frontier

The six excluded incidences leave exactly

```text
long G=(5,4): Aker=(4,2),(4,3),(4,4),
long G=(5,3): Aker=(4,2),(4,3),
G=(4,4):      Aker=(4,2),(4,3),
G=(4,3):      Aker=(4,2).
```

## Canonical implications

- Remove all short-profile incidences with `dim R0^gr=5` from the live
  dimension-16 `(2,3)` frontier.
- Reduce the live count from 14 to eight.
- Retain the two long `G0=5` rows separately: their possible
  cubic-to-quintic tails are not covered by the `J^5=0` grading argument.
