# Backward tensor saturation

Date: 2026-07-29T01:35:46+09:00

Agent: codex

Status: proved/agent; exact `GF(2)` D29/G6 leverage verified computationally

## Statement

Let `(V_i)` be two-periodic, with `V_(i+2)=V_i`, and let `n>=2`. Put

```text
E <= V_0 tensor ... tensor V_(n-1),
F <= V_1 tensor ... tensor V_n,
```

and let actual positive children

```text
A <= (E tensor V_n) intersect (V_0 tensor F),
B <= (F tensor V_(n+1)) intersect (V_1 tensor E)
```

have dimensions `u,v>0`. If the following source-zero overlap

```text
(A tensor V_(n+1)) intersect (V_0 tensor B)
```

has its maximal possible dimension `uv`, then

```text
dim E >= u+v-1.                                      (1)
```

The source-one version gives the same bound for `dim F`.

For `n=3`, suppose in addition that the two quadratic prefix spaces are
transverse under rotation, as they are in the finite-global-dimension
rank-two determinant-`-1` setting by Claim 46. Then

```text
dim E >= u+v,                                        (2)
u,v <= dim V_0-1.                                   (3)
```

Both (1) and the simultaneous bounds (2)--(3) are sharp over every field.

In source-indexed quotient-dual radical-layer notation, an actual following
layer of dimension `uv` forces the universal following overlap to be
saturated. Hence, if

```text
h_(n+1)(0)=u>0,  h_(n+1)(1)=v>0,  h_(n+2)(s)=uv,
```

then `h_n(s)>=u+v-1`; at a cubic parent, quadratic transversality strengthens
this to `h_3(s)>=u+v` and gives `u,v<=h_1(s)-1`.

## Proof

The equality case of the tensor-overlap theorem in Claim 14 says that
saturation has an aligned middle line: there are

```text
H <= V_0,  dim H=u,
K <= V_(n+1),  dim K=v,
0 != ell in F
```

with

```text
A=H tensor k ell,  B=k ell tensor K.                 (4)
```

Contracting the final factor of `ell` nontrivially gives a tensor `c` and

```text
H tensor k c <= E.
```

Contracting its initial factor nontrivially gives a tensor `d` and, after the
two-periodic identification,

```text
k d tensor K <= E.
```

The intersection of these two subspaces has dimension at most one. Indeed, a
nonzero tensor in

```text
(H tensor k c) intersect (k d tensor K)
```

has tensor rank one across both end cuts. Its first, middle, and last factor
lines are therefore fixed by `c` and `d`, so all nonzero intersection
elements are proportional. The two subspaces have dimensions `u` and `v`,
which proves (1).

For the cubic strengthening, suppose equality held in (1). For every
nonzero final contraction `c` and initial contraction `d` of `ell`, the two
subspaces above would meet in a line. Fixing one contraction and varying the
other forces both end contraction spaces to share fixed boundary lines.
Consequently

```text
ell=y tensor x tensor y
```

for nonzero `x in V_0` and `y in V_1`, with `x in H intersect K`. The cubic
parent then contains `x tensor y tensor x`, so its two quadratic
compatibility conditions put `x tensor y` in the source-zero quadratic
space and `y tensor x` in the source-one quadratic space. Rotation therefore
puts a nonzero tensor in their forbidden transverse intersection. This rules
out equality and proves (2).

For (3), a nonzero final contraction `c` gives

```text
H tensor L(c) <= Q_0,  c in Q_1.
```

If the `V_0` support of `c` lay in `H`, rotation would again produce a
nonzero element of `Q_0 intersect tau(Q_1)`. Thus `H` is proper in `V_0` and
`u<=dim V_0-1`. Initial contraction gives the identical argument for `K`
and `v`.

For an explicit equality in (1), take the degree-two setup
`V_0=X,V_1=Y`, choose `x in H<=X`, `y in K<=Y`, and put

```text
F=k(y tensor x),
E=H tensor k y + k x tensor K,
A=H tensor y tensor x,
B=y tensor x tensor K.
```

Then `dim E=u+v-1`, and the following source-zero overlap is
`H tensor y tensor x tensor K`, of dimension `uv`.

The cubic bounds are simultaneously sharp. Let

```text
X=k{x_0,x_1,x_2},  Y=k{y_0,y_1},
H=K=k{x_1,x_2},    ell=y_0 tensor x_0 tensor y_1,

Q_0=H tensor k y_0 + k x_0 tensor k y_1,
Q_1=k y_0 tensor k x_0 + k y_1 tensor K,

E=H tensor y_0 tensor x_0 + x_0 tensor y_1 tensor K,
F=k ell,
A=H tensor ell,    B=ell tensor K.
```

The displayed coordinate bases of `Q_0` and `tau(Q_1)` are disjoint, so the
quadratic prefix is transverse. The following source-zero overlap is
`H tensor ell tensor K`, of dimension four, while
`dim E=4=u+v` and `u=v=2=dim X-1`. Replacing `X` by a two-dimensional space
and `H,K` by lines gives the sharp two-arrow case. These coordinate examples
work over every field.

## Exact D29/G6 leverage

The complete binary dimension-29 Route-1 fixture contains all 6,004 profiles
with at least one arrow direction of size at most two. A paired exact run used

```bash
tools/benchmark_cartan_route1_frontier.sh \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-backward-saturation-production.json

tools/benchmark_cartan_route1_frontier.sh \
  --pre-backward-saturation \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-backward-saturation-control.json
```

Both runs used Python 3.12.11, `swiglpk` 5.0.13/GLPK exact rational LP, Z3
5.0.0 `QF_LIA`, `GF(2)`, rank two, determinant `-1`, dimension 29, and
global-dimension bound six.

The new screen reduces survivors from 150 to 129, prescreen calls from 2,897
to 2,530, solver calls from 2,743 to 2,394, and exact infeasibility audits
from 1,143 to 1,012. Stage ordering attributes 67 closures to the new screen;
21 of these are former final survivors. Screen time changed from 29.626 to
25.983 seconds under shared-machine load, so the exact work counts—not the
wall time—are the stable comparison.

## Canonical implications

- Strengthen Claims 14 and 47 by the backward saturation inequalities.
- Route 1 applies the new characteristic-free screen before constructing its
  feasibility systems and uses numerical schema `cartan-campaign-route1-v8`.
- The current D29/G6 Profile/Route-1 residual is 129 profiles.
