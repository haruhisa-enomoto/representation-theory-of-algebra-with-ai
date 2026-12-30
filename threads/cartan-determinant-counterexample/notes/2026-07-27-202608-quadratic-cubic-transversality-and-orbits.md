# Quadratic-to-cubic transversality and transverse quadratic orbits

Date: 2026-07-27T20:26:08+09:00

Agent: codex

Status: proved/agent for the arbitrary-field bound; verified-computationally
for the stated binary orbit covers and runner comparisons

## Result

The quadratic `HH_0` transversality of Claim 46 has a field-independent
degree-three consequence that can close a numerical profile before any
Route-1 system or homogeneous flag is constructed.

Let `X,Y` be vector spaces over an arbitrary field, with

```text
dim X=p>=2,       dim Y=2.
```

Let

```text
A subset X tensor Y,       dim A=2,
C subset Y tensor X,       dim C=b,
B=tau(C) subset X tensor Y,
```

where `tau(y tensor x)=x tensor y`. Assume `A intersect B=0`, and put

```text
U=(A tensor X) intersect (X tensor C)
    subset X tensor Y tensor X.
```

Then

```text
dim U <= beta(p,b):=max{b, 2 min(b,p-2)}.                 (1)
```

For a loopless rank-two algebra, take `X` to be the quotient-dual arrow
space leaving a source `s`, `Y` the reverse-arrow space, `A=H_2^s`, and
`C=H_2^(1-s)`. Claim 46 supplies `A intersect tau(C)=0` under finite global
dimension, while Claim 14 identifies `U` with the universal possible
`H_3^s`. Therefore, whenever

```text
dim Y=dim H_2^s=2
```

and the prescribed `h_3(s)` exceeds `beta(p,b)`, the entire profile is
impossible over every field.

## Proof

For `phi in X*`, define the contraction

```text
c_phi:A -> Y,       c_phi(a)=(phi tensor 1)(a).
```

There are two cases.

### An invertible contraction

Suppose some `c_phi` is invertible. After rotating the last two tensor
factors, contraction gives an isomorphism

```text
T:A tensor X -> X tensor Y,
T(a tensor z)=z tensor c_phi(a).
```

If `u in U`, its expression in `X tensor C` shows that `T(u)` lies in
`tau(C)=B`. Hence `T` embeds `U` into the `b`-dimensional space `B`, and

```text
dim U<=b.
```

### Every contraction is singular

The space

```text
L={c_phi:phi in X*} subset Hom(A,Y)
```

is a subspace of `2 by 2` singular matrices. Its common kernel is zero:
an element of `A subset X tensor Y` annihilated by every contraction is
zero.

The following elementary matrix lemma is valid in every characteristic.

> A linear subspace of `2 by 2` singular matrices with zero common kernel
> has a common one-dimensional image.

To prove it, choose a nonzero member and bases in which it is
`diag(1,0)`. Write another member as `[[a,b],[c,d]]`. The determinants of
this matrix and of its sum with `diag(1,0)` force `d=0` and `bc=0`. Zero
common kernel gives one member with `b!=0`, hence with `c=0`; adding that
member to every member with `b=0` shows that all `c` vanish. Thus all images
lie in the first coordinate line. This argument also works in
characteristic two.

Consequently there are a two-plane `V subset X` and a line `ell subset Y`
such that

```text
A=V tensor ell.
```

Define `R subset X` by

```text
B intersect (X tensor ell)=R tensor ell.
```

Rotating the last two tensor factors gives the exact intersection

```text
U ~= V tensor R,
```

so `dim U=2 dim R`. Moreover

```text
A intersect B=(V intersect R) tensor ell=0.
```

Thus `R intersect V=0`, whence

```text
dim R<=p-2,       dim R<=b.
```

This gives `dim U<=2 min(b,p-2)`, and combining the two cases proves (1).

The bound is sharp in both branches. In particular, the tempting stronger
bound `dim U<=max(p,b)` is false: for `p=5`, choose disjoint
`V,R subset X` of dimensions two and three, take
`A=V tensor ell`, and let `B` contain `R tensor ell` with `dim B=4`.
Then `dim U=6>5`.

## Profile effect

On the ten former `D26`, `gldim<=6` Route-1 survivors, (1) closes exactly
four:

| `(p,b)` | Bound | Profile consequence |
|---|---:|---|
| `(3,4)` | 4 | closes P1 and P2, with cubic targets 5 and 6 |
| `(4,3)` | 4 | closes P3 at target 5; P2 at target 4 passes |
| `(4,4)` | 4 | closes P8 at target 5; P7 at target 4 passes |
| `(4,5)` | 5 | P13 at target 5 passes |
| `(5,4)` or `(5,5)` | 6 | the current targets pass |

Across all 459 D26 profiles, the new stage intercepts 11 profiles because
seven of those also had later numerical closures. The net survivor count
falls from ten to six.

On the complete D27/G9 one/two-arrow benchmark, the paired control and
production runs give:

| Quantity | Control | Production |
|---|---:|---:|
| numerical survivors | 104 | 91 |
| interval/GCD prescreens | 4,873 | 4,236 |
| solver calls | 2,777 | 2,453 |
| exact infeasibility audits | 977 | 909 |
| profile-screen seconds | 81.112 | 68.407 |

The new stage intercepts 31 profiles and removes 13 survivors. Solver
runtime varies between fresh processes, so the exact outcome and call-count
reductions are the primary performance evidence. The full record is
`cartan-route1-benchmark-d27-g9-quadratic-cubic-transversality-completed.json`.

## Exact binary degree-two construction

The same transversality is now built into the binary homogeneous cover
rather than imposed after constructing the full Cartesian product.
Identify the two degree-two components in

```text
W=GF(2)^p tensor GF(2)^q
```

by rotating the second. For dimensions `a,b`, the unconstrained and
transverse ordered-pair counts are

```text
F = [N choose a]_2 [N choose b]_2,
T = [N choose a]_2 [N-a choose b]_2 2^(ab),       N=pq.
```

The implementation chooses the cheaper component as a primary subspace
orbit. For each primary representative `P`, it orbits the quotient image
of the second subspace under `Stab(P)`, then orbits the graphs
`L -> P` under the quotient stabilizer. Graphs are represented as actual
subspaces of `W`, so the affine term caused by a non-invariant complement is
included automatically.

For arrows `(3,2)` and dimensions `(2,4)`, the old full construction has
590 orbits and raw weight 423,801. The exact transverse construction has
215 orbits and raw weight 166,656, agreeing orbit-for-orbit with the old
cover after filtering and canonicalizing under all 1,008 arrow changes.
Its measured construction time fell from 0.697 to 0.303 seconds.

The first `(4,2)` strata, which the old raw-product cap could not enter, are:

| Quadratic dimensions | Unconstrained pairs | Transverse pairs | Orbits |
|---|---:|---:|---:|
| `(2,3)` | 1,048,788,225 | 963,777,600 | 10,026 |
| `(2,4)` | 2,167,495,665 | 1,799,051,520 | 17,754 |
| `(2,5)` | 1,048,788,225 | 696,407,040 | 6,957 |

The new presentation schema is v9. Its validator recomputes `F`, `T`, the
rejected count, orbit-weight and stabilizer histograms, and aggregate
accounting. The old full-pair cap is not applied to this stabilizer-fiber
construction. Before starting larger cases, an exact lower bound
`ceil(T/|G|)` parks any stratum that already exceeds the configured orbit
cap. The exact pilot record is
`rank-two-quadratic-transverse-orbit-pilot-gf2.json`.

## Verification

The focused changed-code suite passed:

```text
164 passed in 29.11s
```

It includes:

- direct equality and false-bound fixtures for (1);
- an exact Route-1 early-closure and cache-tamper check;
- exhaustive comparison of the old and new small binary orbit covers modulo
  the full arrow-change group;
- the exact `(3,2),(2,4)` orbit census and stabilizer distribution;
- primary-component reversal, zero and boundary dimensions, orbit lower
  bounds, schema-v8 compatibility, and schema-v9 tamper rejection; and
- the integrated D26 profile behavior.

No counterexample is produced. The sharp P7 equality case survives the
cubic theorem; its next genuine cost is filtered-tail flatness, not a
stronger cubic-only inequality.

## Canonical implications

- Add the arbitrary-field bound as Claim 47 and run it immediately after
  Claim 46's quadratic profile screen.
- Replace the binary degree-two Cartesian construction by the exact
  transverse stabilizer-fiber cover whenever the quadratic `HH_0` gate is
  enabled.
- Advance the Profile/Route-1 benchmark from D27/G8 to the complete D27/G9
  one/two-arrow cover.
- Treat P7 filtered-tail flatness as the next Presentation/QPA bottleneck.
