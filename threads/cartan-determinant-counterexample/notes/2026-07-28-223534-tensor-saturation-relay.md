# Tensor saturation relays exact capacities two degrees forward

Date: 2026-07-28T22:35:34+09:00
Agent: codex
Status: proved/agent; verified-computationally for the stated finite census

## Outcome

A saturated overlap child does more than force its opposite child to be a
line. It determines the dimensions of both universal spaces two degrees
forward.

Let `V_(i+2)=V_i`, let `n>=2`, and let

```text
E <= V_0 tensor ... tensor V_(n-1),       dim E=r>0,
F <= V_1 tensor ... tensor V_n,           dim F=t>0.
```

Put

```text
U_0=(E tensor V_n) intersect (V_0 tensor F),
U_1=(F tensor V_(n+1)) intersect (V_1 tensor E[2]),
```

where `[2]` denotes the two-position shift. Choose actual children
`A<=U_0`, `B<=U_1`. If one child has the saturated dimension `rt` and the
other has dimension `d`, then their following universal children have
dimensions exactly

```text
(rd,td).                                             (1)
```

The formula is independent of which source child saturates and holds over
every field. For quotient-dual radical layers, if

```text
(h_n(0),h_n(1))=(r,t)
```

and one component of `h_(n+1)` equals `rt`, with opposite component `d`,
then

```text
h_(n+2)(0)<=rd,       h_(n+2)(1)<=td.                (2)
```

For `n>=3`, Claim 14 already gives `d<=1`. Thus a positive saturated branch
must relay componentwise back below its parent pair, while `d=0` forces the
entire following layer to vanish.

## Proof

Assume first that `dim A=rt`. Since Claim 14 gives `dim U_0<=rt`,

```text
A=U_0.
```

The equality classification in Claim 14 supplies subspaces
`P<=V_0`, `R<=V_n` and a middle-window line `k ell` such that

```text
E=P tensor ell,       F=ell tensor R,
A=P tensor ell tensor R,
dim P=r,              dim R=t.                       (3)
```

The two inclusions defining `B<=U_1` then give unique `d`-planes `B_R` and
`B_P` with

```text
B=ell tensor B_R,       B_R<=R tensor V_(n+1),
B=B_P tensor ell[2],    B_P<=V_1 tensor P[2].         (4)
```

For subspaces `P<=V` and `T<=S`,

```text
(P tensor S) intersect (V tensor T)=P tensor T.
```

Apply this identity to the two following overlaps, using the two forms in
(4). They are exactly

```text
Z_0=P tensor B,       Z_1=B tensor R.                 (5)
```

Their dimensions are `rd` and `td`, proving (1). Shifting the source origin
proves the other saturation orientation; after returning to the original
source order the dimensions are again `(rd,td)`. If `d=0`, (5) gives two
zero spaces. Since the actual degree-`n+2` layer is a subspace of `(Z_0,Z_1)`,
(2) follows.

The argument uses the opposite child `B` itself, so it remains valid when
`B` is a proper subspace of its universal overlap.

## Maintained screen and checks

The Claim-14 certificate now inspects every available three-layer window.
It records the saturated source, the opposite child dimension, the exact
following universal dimensions, and any component exceeding them. The
screen runs before Route-1 solver construction. Stored Route-1 records use
schema `cartan-campaign-route1-v6`.

Focused maintained tests cover:

- both saturation orientations;
- the sharp `(rd,td)` boundary;
- a proper nonsaturated child, where no relay is asserted;
- the `d=0` forced-vanishing case;
- the degree-two onset; and
- a real former Route-1 survivor whose closure certificate is recomputed
  during artifact validation.

An additional exhaustive `GF(2)` proof sanity audit checked 8,970 saturated
relays in degrees two through four, including both source orientations and
nonzero proper opposite children. This finite audit is not the evidence for
the characteristic-free proof.

## Exact D29/G6 comparison

The comparison fixture is every profile having a one- or two-arrow direction
in the complete binary dimension-29 rank-two determinant-`-1` census,
screened for global dimension at most six: 6,004 profiles. The control
disables only the two-step relay and retains the older one-step saturation
gap.

```text
Control:
tools/benchmark_cartan_route1_frontier.sh \
  --pre-tensor-saturation-relay \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-tensor-saturation-relay-control.json

Production:
tools/benchmark_cartan_route1_frontier.sh \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-tensor-saturation-relay-production.json
```

The environment used Python 3.12.11,
`swiglpk 5.0.13 / GLPK 5.0` exact rational LP, and Z3 5.0.0 QF_LIA. No QPA
module calculation enters this profile-stage comparison.

The theorem intercepts 41 profiles in the production ordering. It changes:

```text
survivors                    208 -> 185
prescreen calls             3836 -> 3581
solver calls                3663 -> 3412
exact infeasibility audits  1431 -> 1361
```

Thus it removes 23 genuine numerical survivors and avoids 255 prescreens,
251 solver calls, and 70 exact audits. The load-sensitive screen time was
43.267 seconds for the control and 39.183 seconds for production; the exact
population and work counts are the durable comparison.

The characteristic-free theorem applies beyond this binary fixture. The
finite census claim has only the scope stated above.

## Residual boundary

After the new screen, the same complete D29/G6 cover has 185 survivors:

```text
Cartan [[7,5],[10,7]]: 164
Cartan [[4,5],[9,11]]:  20
Cartan [[3,5],[8,13]]:   1
```

Exactly three profiles still admit `g=5`; all three have aligned left/right
Loewy orders. The other 182 are forced to `g=6` by the current exact
necessary systems.

Repeated equality in (2) can reproduce an alternating rectangular pattern,
but actual later layers may be proper subspaces. No infinite-global-dimension
conclusion follows from the relay alone.

## Canonical implications

- Strengthen Claim 14 by (1)--(2), rather than adding an overlapping claim.
- Treat 185 as the present D29/G6 diagnostic residual for theorem selection;
  it is not a certified no-counterexample frontier.
- The next tensor attack must use proper-child structure or multiplicative
  tail information. One-step dimension gaps and the saturated relay are now
  exhausted at this level.
