# The sharp three-by-two cubic hyperplane threshold

Date: 2026-07-28T06:04:40+09:00

Agent: codex, with independent structural and proof audits by
`three_two_hyperplane_structure` and `three_two_hyperplane_proof`, and an
independent finite audit by `three_two_hyperplane_compute`

Status: proved/agent; verified-computationally for the stated runner
comparisons

## Statement

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field, with
`dim X=2`. Let

```text
A subset X tensor Y,       C subset Y tensor X,
A intersect tau(C)=0,
```

and let

```text
E subset (A tensor X) intersect (X tensor C),       dim E=3,
F subset (C tensor Y) intersect (Y tensor A),       dim F=2.
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Then

```text
dim W0<=3,       dim W1<=3,
dim W0=3  implies  dim Y>=5 and dim A>=8,
dim W1=3  implies  dim Y>=5 and dim C>=8.
```

All three thresholds are sharp over every field. In particular,

```text
dim Y<=4  implies  dim W0,dim W1<=2,
dim A<=7  implies  dim W0<=2,
dim C<=7  implies  dim W1<=2.
```

The unrestricted hoped-for bound `dim W0,dim W1<=2` is false.

## Excluding a four-dimensional overlap

The ambient space `X tensor F` has dimension four. If `W0=X tensor F`,
choose `0!=f in F` and a contraction on its final `Y` factor giving
`0!=c in C`. Then

```text
X tensor c subset E.
```

Writing `c=sum_i y_i tensor x_i` and using `E subset A tensor X`, contraction
on the final `X` factor gives `X tensor y_i subset A` for every `i`. Hence

```text
0!=tau(c)=sum_i x_i tensor y_i
    in A intersect tau(C),
```

contrary to transversality. Thus `dim W0<=3`.

The same argument after reversing all tensor factors gives `dim W1<=3`.

## Normal form for a three-dimensional overlap

Suppose `dim W0=3`. It is a hyperplane in `X tensor F`, so its annihilator is
a nonzero element of `X* tensor F*`.

If this bilinear form has rank one, `W0` contains `X tensor k f` for some
`0!=f in F`. Contracting `f` to a nonzero element of `C` gives the same
transversality contradiction as above. The annihilator therefore has rank
two. Choose bases `x0,x1` of `X` and `f0,f1` of `F` so that

```text
W0=span{
  x0 tensor f1,
  x1 tensor f0,
  x0 tensor f0-x1 tensor f1
}.                                                     (1)
```

This normal form is valid in characteristic two as well.

For `lambda in Y*`, contract the final factor of `F subset C tensor Y`:

```text
R_lambda:F -> C.
```

Some `R_lambda` is injective. Indeed, otherwise the linear space of maps
`{R_lambda}` consists entirely of maps of rank at most one. Such a matrix
space with two-dimensional domain has either a common kernel or a common
image line. A common kernel would be a nonzero tensor of `F` killed by every
final-factor contraction. A common image line `k c` would put
`F subset k c tensor Y`; the two off-diagonal tensors in (1) would then give
`X tensor c subset E`, again contradicting transversality.

Fix an injective member `R_0` and put `C'=R_0(F)`. The image of (1) is a
three-space contained in the three-space `E`, so it equals `E`. Every other
contraction has image in `C'` and induces an endomorphism `S_lambda` of `F`
preserving the hyperplane (1). Since (1) is the kernel of a nondegenerate
pairing, `S_lambda` is scalar. Linearity in `lambda` therefore gives
`0!=y in Y` such that

```text
F=C' tensor k y.
```

Writing a basis of `C'` as `c0,c1`, the complete normal form is

```text
E=span{
  x0 tensor c1,
  x1 tensor c0,
  x0 tensor c0-x1 tensor c1
},
F=span{c0 tensor y,c1 tensor y}.                       (2)
```

The rank-at-most-one matrix-space dichotomy used here is field-independent:
the sum of two rank-one maps with distinct images can remain singular only
when their kernels agree, and the symmetric argument gives the common-image
alternative.

## Transversality forces the sharp thresholds

Write

```text
c_i=u_i0 tensor x0+u_i1 tensor x1
```

and define

```text
L:k^2 tensor k^2 -> Y,       L(e_i tensor e_b)=u_ib.
```

On `Omega=X tensor k^2 tensor k^2`, put

```text
q(x_a tensor e_i tensor e_b)=delta_ai e_b,
D=ker q,
r_i=sum_b x_b tensor e_i tensor e_b,
R=span{r_0,r_1}.
```

Then

```text
Omega=D direct-sum R,       dim D=6.
```

For `P=id_X tensor L`, direct expansion of (2) gives

```text
P(D)=H subset A,       P(R)=tau(C').
```

The map `L` is injective. If `0!=k in ker L`, choose `x in X` with
`q(x tensor k)!=0` and decompose `x tensor k=d+r` along `D direct-sum R`.
Then `r!=0`, while

```text
0=P(x tensor k)=P(d)+P(r).
```

The first term lies in `H subset A`, and `0!=P(r)` lies in
`tau(C') subset tau(C)`, contradicting transversality. Here `P|R` is
injective because `c0,c1` are independent.

Consequently the four vectors `u_ij` are independent and

```text
dim H=6,       H direct-sum tau(C')=X tensor im(L).    (3)
```

Each `c_i` therefore has full right support `X`. From
`F=C' tensor k y subset Y tensor A`, first-factor contractions give

```text
X tensor y subset A.                                  (4)
```

Moreover `y` is not in `im L`. If `y=L(k)`, choose `x` with
`q(x tensor k)!=0` and again write `x tensor k=d+r`. Equations (3)--(4)
give

```text
0!=P(r)=x tensor y-P(d) in A intersect tau(C'),
```

a contradiction. Thus the four `u_ij` together with `y` are independent,
so `dim Y>=5`. Also

```text
H direct-sum (X tensor k y) subset A
```

has dimension `6+2=8`, proving `dim A>=8`.

Reversing every tensor factor applies the same argument to `W1` and gives
`dim W1=3 => dim C>=8`.

## Sharp all-field family

Let `x0,x1` be a basis of `X`, and choose independent
`a,b,c,d,u in Y`. Put

```text
c0=a tensor x0+b tensor x1,
c1=c tensor x0+d tensor x1,
C=span{c0,c1},

A=span{
  x0 tensor c,       x0 tensor d,
  x1 tensor a,       x1 tensor b,
  x0 tensor a-x1 tensor c,
  x0 tensor b-x1 tensor d,
  x0 tensor u,       x1 tensor u
},

E=span{
  x0 tensor c1,
  x1 tensor c0,
  x0 tensor c0-x1 tensor c1
},
F=span{c0 tensor u,c1 tensor u}.
```

The first six generators of `A` are the final-factor contractions of `E`,
and the last two give the second compatibility for `F`. The direct-sum
decomposition above gives `A intersect tau(C)=0`. Moreover

```text
W0=E tensor k u,       dim W0=3,
W1=0.
```

Thus `dim Y=5` and `dim A=8` are attained over every field. Tensor reversal
gives the sharp `dim C=8` example for `W1`.

## Rank-two radical-layer form

For the quotient-dual radical layers of a split-basic rank-two algebra of
finite global dimension, suppose for a source `s` that

```text
h1(s)=2,       h3(s)=3,       h3(1-s)=2.
```

Claim 46 supplies quadratic transversality, and the radical-layer children
satisfy the four tensor inclusions in the theorem. Hence, for `t=0,1`,

```text
h4(t)<=3,
h4(t)=3  implies  h1(1-s)>=5 and h2(t)>=8.
```

Equivalently,

```text
h1(1-s)<=4 or h2(t)<=7  implies  h4(t)<=2.
```

## Exact runner impact

The certificate is evaluated after the preceding Claim-53 contraction and
opposite-line screens and before the Claim-52 quartic stages. On the complete
binary D28/G6 one/two-arrow fixture:

| Quantity | Pre-capacity control | Production |
|---|---:|---:|
| profile screen | 15.082 s | 13.592 s |
| new early closures | 0 | 50 |
| survivors | 122 | 107 |
| prescreen calls | 1,700 | 1,427 |
| solver calls | 1,305 | 1,098 |
| exact infeasibility audits | 476 | 389 |

The stage removes 15 numerical survivors and avoids 273 prescreens, 207
solver calls, and 87 exact audits. Its 50 interceptions replace 17 generic
Route-1 closures, 16 uniform-Loewy closures, two overlap-infeasible outcomes,
and 15 survivors.

The current D29/G6 benchmark remains in its intended range. The 6,004-profile
production run intercepts 44 profiles at the new stage, takes 57.675 seconds
in screening after an 18.288-second census under concurrent machine load, and
leaves 325 survivors. It makes 7,008 prescreens, 5,441 solver calls, and
2,082 exact audits. The exact work counts, rather than the load-sensitive
wall time, are the primary benchmark evidence.

## Canonical implications

- Strengthen Claim 53 with the sharp `(2,3,2)` hyperplane threshold rather
  than adding an overlapping catalog entry.
- Add the componentwise capacity screen to Route 1, parked-artifact
  requeueing, and candidate-cache guards.
- Reduce the D28/G6 residual from 122 to 107 profiles.
- Retain D29/G6 as the Profile/Route-1 benchmark with the new 325-survivor
  baseline.
