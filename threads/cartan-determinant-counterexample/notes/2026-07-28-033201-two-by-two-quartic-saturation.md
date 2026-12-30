# Two-by-two quartic saturation and its forced cyclic trace

Date: 2026-07-28T03:32:01+09:00

Agent: codex, with independent classification and proof checks by
`general_cubic_record_audit` and `general_cubic_code_audit`, and finite-field
falsification by `next_rank2_theory`

Status: proved/agent; verified-computationally for the stated finite checks
and benchmark

## Tensor theorem

Let `X,Y` be two-dimensional vector spaces over an arbitrary field. Let

```text
A subset X tensor Y,       dim A=2,
C subset Y tensor X,       dim C=2,
B=tau(C),                  A intersect B=0,
```

and put

```text
E=(A tensor X) intersect (X tensor C),
F=(C tensor Y) intersect (Y tensor A).
```

Suppose `dim E=dim F=2`. Define the universal quartic spaces

```text
W_0=(E tensor Y) intersect (X tensor F),
W_1=(F tensor X) intersect (Y tensor E).
```

Let `rho` denote one-step cyclic rotation, identifying the start-one and
start-zero quartic path spaces. Then

```text
dim W_0=dim W_1=2,
rho(W_1)=W_0,
dim(W_0 intersect Fix(rho^2))=1.
```

In particular, the two rotated fixed intersections in Claim 46 are the same
line.

## Classification proof

All constructions are kernels of linear maps, so dimensions, intersections,
and fixed spaces commute with field extension. Extend scalars to an algebraic
closure. The rank-one tensors form the smooth quadric

```text
Q=P(X) times P(Y) subset P(X tensor Y).
```

The projective line `P(A)` is a ruling of `Q`, is tangent to `Q`, or is a
secant. These cases also cover characteristic two.

### Secant

Choose bases with

```text
A=span{e_00,e_11}.
```

Every complementary two-plane has a unique basis of the form

```text
b_0=e_01+alpha e_00+beta e_11,
b_1=e_10+gamma e_00+delta e_11.
```

A direct slice calculation in `X tensor Y tensor X` gives

```text
dim E=2  if and only if  alpha=delta=0,
```

while the factor-reversed calculation gives

```text
dim F=2  if and only if  beta=gamma=0.
```

Thus the only simultaneous possibility is

```text
B=span{e_01,e_10}.
```

### Tangent and rulings

For a tangent line take

```text
A=span{e_00,e_01+e_10}.
```

Using the complement `span{e_01,e_11}`, write

```text
b_0=e_01+alpha e_00+beta(e_01+e_10),
b_1=e_11+gamma e_00+delta(e_01+e_10).
```

The cubic constraint matrix has a two-dimensional kernel exactly when

```text
beta=-1,       delta=-alpha.
```

Under these equations the factor-reversed cubic constraint matrix is
invertible, so `F=0`. The calculation is unchanged in characteristic two.

If `A=x_0 tensor Y`, then

```text
E=x_0 tensor C,       F=(C intersect (Y tensor x_0)) tensor Y=0,
```

where the last equality is transversality. For the other ruling
`A=X tensor y_0`, the same argument gives `E=0`. Hence neither a tangent nor
a ruling can satisfy the hypotheses.

Therefore every qualifying pair becomes the diagonal/off-diagonal pair
after scalar extension.

For completeness, this normal form descends without an additional twist.
Let `beta` be the polar form of the determinant quadratic form on
`X tensor Y`. The split calculation gives

```text
B=A^perp,       beta restricted to A is nondegenerate.
```

Both assertions descend. Hence `Z=P(A) intersect Q` is an etale degree-two
scheme with coordinate algebra `K`, and its projections give the same
degree-two line pair in `P(X)` and `P(Y)`. The diagonal and cross matchings
therefore descend to

```text
End_k(K)=K direct-sum K sigma,
```

where `sigma` is the nontrivial automorphism of the quadratic etale algebra.
Explicitly, for

```text
K=k[theta]/(theta^2-s theta+n),       Delta=s^2-4n!=0,
```

one may take

```text
T=[[0,-n],[1,s]],       J=[[1,s],[0,-1]],
A=span{I,T},            B=span{J,TJ}.
```

The determinant of these four basis matrices is `Delta`, completing the
explicit descent classification. Inseparable characteristic-two and
nonreduced quadratic algebras correspond to the excluded tangent case.

## Quartic calculation

In the split normal form,

```text
A=span{x_0 y_0,x_1 y_1},
B=span{x_0 y_1,x_1 y_0},
```

one obtains

```text
E=span{x_0 y_0 x_1,x_1 y_1 x_0},
F=span{y_1 x_0 y_0,y_0 x_1 y_1},

W_0=span{
  w_0=x_0 y_0 x_1 y_1,
  w_1=x_1 y_1 x_0 y_0
},

W_1=span{
  y_1 x_0 y_0 x_1,
  y_0 x_1 y_1 x_0
}.
```

Cyclic rotation sends `W_1` onto `W_0`, and `rho^2` exchanges `w_0,w_1`.
Its fixed space is therefore `span{w_0+w_1}`, also in characteristic two.
Flat descent proves the tensor theorem over the original field.

## Rank-two algebra consequence

Suppose a split-basic rank-two determinant-minus-one algebra of finite global
dimension has

```text
h_1=h_2=h_3=(2,2).
```

Claim 46 gives quadratic transversality. Claim 47 bounds each universal cubic
space by two, while the prescribed cubic layer has dimension two, so the
tensor theorem applies. Both universal quartic spaces consequently have
dimension two.

Thus a prescribed quartic component greater than two is impossible. If

```text
h_4=(2,2),
```

both quartic children equal their universal spaces and share the fixed trace
line above. The quadratic cyclic-trace map is surjective and has kernel

```text
ell=4-h_2(0)-h_2(1)=0.
```

Claim 46's tail-aware quartic theorem therefore gives

```text
dim HH_0(A)>=3,
```

contradicting finite global dimension. Hence every finite-global-dimension
profile with `h_1=h_2=h_3=(2,2)` must have both quartic dimensions at most
two, but cannot have `h_4=(2,2)`.

## Exact D28/G6 impact

On the complete binary D28/G6 one/two-arrow fixture, the theorem closes 48
profiles immediately after Claim 47:

```text
39  exceed a universal quartic dimension two,
 9  have h_4=(2,2) and force the cyclic-trace line.
```

Relative to the immediately preceding cubic code, those 48 profiles
previously comprised three generic closures, twelve overlap infeasibilities,
twenty uniform-Loewy closures, and thirteen survivors. The paired benchmark
is:

| Quantity | Pre-quartic control | Production |
|---|---:|---:|
| profile screen | 31.200 s | 30.098 s |
| survivors | 281 | 268 |
| prescreen calls | 3,813 | 3,656 |
| solver calls | 2,919 | 2,802 |
| exact infeasibility audits | 1,035 | 999 |

Thus the stage avoids 157 prescreens, 117 solver calls, and 36 exact audits.
The exact work reduction, rather than the small and process-sensitive wall
difference, is the primary benchmark evidence.

The trace case also removes the former D24/P30 presentation-level quartic
fixture. The nine D28 trace profiles are P74 through P82 in state S010.
Thirteen of the 48 D28 profiles were prior Route-1 survivors; the three trace
survivors are P77, P79, and P81.

Because the D24/P30 closure is field-independent, the arbitrary-field D24
bound-five frontier shrinks from four profiles to the three profiles
`S04/P1`, `S04/P22`, and `S05/P93`.

## Falsification and verification

Exhaustive checks of all ordered complementary two-plane pairs found exactly
`20`, `90`, `272`, and `650` qualifying pairs over `GF(2)`, `GF(3)`,
`GF(4)`, and `GF(5)`. Every one had quartic dimensions `(2,2)` and the same
one-dimensional fixed trace. The characteristic-two extension-field check
and symbolic tangent/inseparable checks found no exceptional form. These
calculations are non-load-bearing checks of the arbitrary-field proof.

The maintained tests cover the exact profile boundary, quartic capacity,
forced trace, Route-1 ordering, certificate tampering, cache requeue,
candidate rejection, and benchmark-control hierarchy.

## Canonical implications

- Add the saturated two-by-two profile consequence as Claim 52.
- Run the new screen immediately after Claim 47's cubic-overlap bounds.
- Keep D28/G6 as the Profile/Route-1 fixture and rebase its paired control on
  the immediately preceding cubic code.
- Treat the saturated two-by-two quartic stratum as closed before
  presentations over every field.
- Remove P30 from the arbitrary-field D24 bound-five frontier.
