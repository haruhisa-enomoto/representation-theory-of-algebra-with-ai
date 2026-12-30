# Complete two-by-two quartic transitions

Date: 2026-07-28T04:10:42+09:00

Agent: codex, with an independent proof and finite-field audit by
`quartic_extension` and a separate D28 survivor audit by `survivor_strata`

Status: proved/agent; verified-computationally for the stated finite checks
and benchmark

## Setup

Let `X,Y` be two-dimensional vector spaces over an arbitrary field. Let

```text
A subset X tensor Y,       C subset Y tensor X,
dim A=dim C=2,
B=tau(C),                  A intersect B=0.
```

Put

```text
Ebar=(A tensor X) intersect (X tensor C),
Fbar=(C tensor Y) intersect (Y tensor A).
```

For nonzero actual cubic children `E subset Ebar` and `F subset Fbar`, put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

These are the universal quartic spaces after the prescribed cubic child.

## Nonsaturated cubic theorem

The complete proper-cubic transition is:

```text
(dim E,dim F)=(1,1)  implies  dim W0+dim W1<=1;
(dim E,dim F)=(1,2)  implies  dim W0=dim W1<=1;
(dim E,dim F)=(2,1)  implies  dim W0=dim W1<=1.
```

Moreover,

```text
W0 intersect Fix(rho^2)=0,
rho(W1) intersect Fix(rho^2)=0.
```

Thus a proper cubic child creates no quartic cyclic trace.

### Proof

All spaces and intersections commute with field extension, so extend to an
algebraic closure. The line `P(A)` is a ruling, a tangent, or a secant of the
Segre quadric in `P(X tensor Y)`.

For a ruling, one of `Ebar,Fbar` is zero. For example, if
`A=x0 tensor Y`, then

```text
Ebar=x0 tensor C,
Fbar=(C intersect (Y tensor x0)) tensor Y=0
```

by transversality.

For a tangent, take

```text
A=span{e00,e01+e10}
```

and write a graph complement as

```text
b0=e01+alpha e00+beta(e01+e10),
b1=e11+gamma e00+delta(e01+e10).
```

The determinants of the two `8 by 8` sum matrices defining `Ebar` and
`Fbar` are respectively

```text
(beta+1)^2,       beta^2.
```

They cannot both vanish in any characteristic. Hence positivity of both
universal cubic spaces forces the secant case.

Choose the secant chart

```text
A=span{x0 y0,x1 y1},

b0=x0 y1+alpha x0 y0+beta x1 y1,
b1=x1 y0+gamma x0 y0+delta x1 y1.
```

Direct slicing gives all possible cubic basis lines:

```text
delta=0: e0=x0 y0 (gamma x0+x1)       in Ebar,
alpha=0: e1=x1 y1 (x0+beta x1)        in Ebar,

beta=0:  f0=(alpha y0+y1) x0 y0       in Fbar,
gamma=0: f1=(y0+delta y1) x1 y1       in Fbar.
```

Thus `dim Ebar` is the number of zeros among `alpha,delta`, and
`dim Fbar` is the number of zeros among `beta,gamma`.

Only coordinate child lines yield nonzero quartic intersections. The `W0`
matches are

```text
(e0,f1) -> k w0,       w0=x0 y0 x1 y1,
(e1,f0) -> k w1,       w1=x1 y1 x0 y0.
```

After rotating the start-one space into the start-zero path space, the
`W1` matches are

```text
(e0,f0) -> k z0,
z0=x0 y0 (gamma x0+x1)(alpha y0+y1),

(e1,f1) -> k z1,
z1=x1 y1 (x0+beta x1)(y0+delta y1).
```

A non-coordinate linear combination has no match. A pair of cubic lines
therefore chooses at most one of the `W0` and `W1` matches. If one cubic
child is a plane, it equals its universal cubic space; a coordinate line on
the other side gives one match in each orientation, while a non-coordinate
line gives none. This proves the dimension assertions without assuming that
the other universal cubic is saturated.

Two-step rotation exchanges `w0,w1`, so neither coordinate line is fixed.
A fixed `z0` would require `x0` proportional to `gamma x0+x1`, and a fixed
`z1` would require `x1` proportional to `x0+beta x1`; both are impossible.
Descent proves the theorem over the original field.

## Proper quartic children after cubic saturation

Now suppose `dim Ebar=dim Fbar=2` and take the full cubic children. Claim
52's quadratic-etale classification gives, after scalar extension,

```text
W0=span{w0,w1},
w0=x0 y0 x1 y1,       w1=x1 y1 x0 y0,

W1=span{v0,v1},
v0=y1 x0 y0 x1,       v1=y0 x1 y1 x0.
```

Let `G subset W0` and `H subset W1` be actual quartic children. Their
universal quintics are

```text
Q0=(G tensor X) intersect (X tensor H),
Q1=(H tensor Y) intersect (Y tensor G).
```

For every proper quartic child, the complete transition table is:

| Quartic dimensions | Universal quintic dimensions |
|---|---|
| one side zero | `(0,0)` |
| `(1,1)` | `(0,0)`, `(1,0)`, or `(0,1)` |
| `(2,1)` | `(0,0)` or `(1,1)` |
| `(1,2)` | `(0,0)` or `(1,1)` |

Indeed, the only basis-word matches are

```text
q0=w0 x0=x0 v1,       q1=w1 x1=x1 v0,
r0=v0 y1=y1 w0,       r1=v1 y0=y0 w1.
```

For quartic dimensions `(2,1)`, write
`H=k(a v0+b v1)`. Both quintic lines occur exactly when `ab=0`; otherwise
both quintic spaces vanish. When both quintic children are lines, their
universal sextic dimensions are exactly `(1,0)`. Reversing sources gives
sextic dimensions `(0,1)` from quartic dimensions `(1,2)`. If one actual
quintic side is zero, both sextic spaces vanish.

For quartic dimensions `(1,1)`, the coordinate pairs producing `Q0` are
disjoint from those producing `Q1`, and non-coordinate lines give no
additional case. Hence at most one quintic side is nonzero and both sextic
spaces vanish.

It follows in every proper-quartic case, for every choice of intervening
actual children, that

```text
H_7^0=H_7^1=0.
```

The calculation is sign-free. Scalar extension and descent cover every
field and every nonsplit quadratic-etale form.

## Rank-two algebra consequences

Let `A` now be a split-basic rank-two determinant-minus-one algebra of finite
global dimension. Claim 46 gives quadratic transversality and Claim 10 gives
`J^4!=0`.

For the associated graded algebra, each quotient-dual layer is an actual
child subspace of the universal overlap of the preceding two layers.
Filtered relation tails change the initial homogeneous ideal but not this
ideal-property inclusion, so the tensor transitions apply recursively to
arbitrary filtered algebras.

If

```text
h1=h2=(2,2),
```

then the nonsaturated theorem gives

```text
h3=(1,1)       implies h4=(1,0) or (0,1);
h3=(1,2),(2,1) implies h4 in {(1,0),(0,1),(1,1)}.
```

If instead

```text
h1=h2=h3=(2,2),
```

Claim 52 first bounds both quartic components by two and excludes
`h4=(2,2)` by its cyclic trace. The proper-quartic theorem then gives

```text
h4=(2,1), h5=(1,1)  implies h6<=(1,0);
h4=(1,2), h5=(1,1)  implies h6<=(0,1);
h4=(1,1)             implies h5(0)+h5(1)<=1 and h6=(0,0);
h7=(0,0)             in every case.
```

This closes the former arbitrary-field D24 profile `S04/P22`: its layers
include

```text
h4=(1,2),       h5=(1,1),       h6=(1,1),
```

where the theorem forces `h6<=(0,1)`. The arbitrary-field D24 bound-five
frontier therefore consists of only `S04/P1` and `S05/P93`.

## Exact D28/G6 impact

On the complete binary D28/G6 one/two-arrow fixture:

- the proper-cubic theorem intercepts 11 profiles, including five previous
  survivors;
- the post-saturation theorem intercepts 22 disjoint profiles, including
  five previous survivors; and
- together they reduce the numerical survivors from 268 to 258.

The exact paired benchmark is:

| Quantity | Pre-transition control | Production |
|---|---:|---:|
| profile screen | 33.345 s | 32.144 s |
| saturated-quartic closures | 48 | 70 |
| proper-cubic quartic closures | 0 | 11 |
| survivors | 268 | 258 |
| prescreen calls | 3,656 | 3,551 |
| solver calls | 2,802 | 2,720 |
| exact infeasibility audits | 999 | 975 |

Thus the transition screens preempt 33 profiles and avoid 105 prescreens,
82 solver calls, and 24 exact audits. The exact work reduction, rather than
the process-sensitive wall difference, is the primary benchmark evidence.

## Falsification and verification

The nonsaturated theorem was checked exhaustively over every transverse
quadratic pair and every relevant actual cubic line or plane over `GF(2)`
and `GF(3)`, with universal-pair checks also over `GF(4)`.

The proper-quartic transition was checked over every quartic, quintic, and
sextic subspace in the split normal form over `GF(2)`, `GF(3)`, `GF(4)`,
and `GF(5)`. No exception occurred, including for non-coordinate
intermediate subspaces. These calculations are non-load-bearing checks of
the arbitrary-field proofs.

The maintained tests cover both sharp transition boundaries, source
reversal, degree-seven termination, disabled controls, Route-1 ordering,
artifact validation, parked-artifact requeue, and candidate rejection.
