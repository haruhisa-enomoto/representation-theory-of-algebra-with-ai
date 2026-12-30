# Tail-aware quartic Hochschild prefix screen

Date: 2026-07-27T18:06:40+09:00

Agent: codex

Status: proved/agent; the exact `GF(2)` fixtures, full P30 cover, and paired
benchmark are verified-computationally over their stated scopes

## Result

A degree-three homogeneous quotient flag already gives a
completion-monotone lower bound on the quartic cyclic traces that survive
every prescribed quartic child. The kernel of the quadratic cyclic-trace map
is an upper bound for how many of those classes filtered quadratic tails can
kill. If the former number is larger than the latter, every compatible
filtered completion has excess `HH_0` and therefore infinite global
dimension.

The resulting exact `GF(2)` screen runs before quartic child enumeration. On
the complete `D24-S004-(2,2)-P30` cover, the preceding quadratic screen
closes 15 parent orbits and avoids 83 representative, or 437 raw, child
extensions. The quartic screen closes both remaining viable parents and
avoids their two representative, or 20 raw, children. No terminal
homogeneous orbit, filtered tail, or QPA computation remains.

## The quartic bound

Work over an arbitrary field in a loopless two-vertex bipartite path
presentation. Let `H_d^s` denote the source-`s` quotient-dual degree-`d`
layer. Fix compatible layers `H_2^s,H_3^s`, and prescribe quartic child
dimensions `d_0,d_1`.

Let `K_s=(H_2^s)^perp` be the homogeneous quadratic relation space, let
`Z_2` be the quadratic cyclic-trace space, and let

```text
q_2 : K_0 direct-sum K_1 -> Z_2
```

be the cyclic-trace map. The earlier quadratic screen has missed exactly
when `q_2` is surjective. In that case put

```text
ell = dim ker(q_2).
```

Let `U_s` be the universal quartic quotient-dual space allowed by `H_3`.
Identify the start-one quartic path space with the start-zero space by
one-step cyclic rotation. Let `F` be the fixed space for two-step rotation in
the start-zero quartic space, and set

```text
A_0 = U_0 intersect F,
A_1 = rotate(U_1) intersect F,
r   = dim(A_0 + A_1).
```

For `s=0,1`, define

```text
m_s = max(0, d_s - dim(U_s) + dim(A_s))
```

and

```text
e = max(0, m_0 + m_1 - r).
```

Then every pair of prescribed-dimensional homogeneous quartic children has
at least `e` common quartic cyclic traces. After allowing every filtered
quadratic tail, every compatible filtered completion still has

```text
dim HH_0 >= 2 + max(0, e - ell).
```

In particular,

```text
q_2 surjective and e > ell
```

proves that every finite-dimensional compatible filtered completion has
infinite global dimension. Failure of the strict inequality has no closing
force.

## Proof

For quartic child spaces `H_4^0 subset U_0` and
`H_4^1 subset U_1`, the dual of their surviving homogeneous quartic
cyclic-trace quotient is

```text
H_4^0 intersect rotate(H_4^1) intersect F.
```

Every `d_s`-dimensional child in `U_s` meets `A_s` in dimension at least
`m_s`. Conversely, a child can realize that minimum by taking the rest of
its basis outside `A_s`. Two subspaces of dimensions `m_0,m_1` in
`A_0,A_1` meet in dimension at least

```text
max(0, m_0 + m_1 - dim(A_0+A_1)) = e,
```

and the usual Grassmann-space decomposition along
`A_0 intersect A_1` shows that this minimum is attainable. Thus `e` is the
minimum homogeneous quartic trace dimension over all quartic children.

Filtered quadratic relations have the form

```text
k + (quartic and higher tails),   k in K_0 direct-sum K_1.
```

After `q_2(K_0 direct-sum K_1)=Z_2` kills the quadratic trace block, only
linear combinations whose leading quadratic trace vanishes can add
independent quartic trace rows. That space has dimension `ell`, so quadratic
tails can kill at most `ell` of the surviving quartic classes. Odd-degree
relations cannot have quartic tails in the bipartite presentation, and
higher leading degrees cannot change the quartic block. This proves the
displayed lower bound.

Claim 46's Keller input says that a finite-global-dimension split-basic
two-simple algebra has `dim HH_0=2`. Hence a positive residual quartic trace
dimension proves infinite global dimension.

## Exact checks

The maintained certificate is
`gf2_bipartite_quartic_hh0_prefix_certificate`. It computes annihilator
relation spaces, the exact quadratic trace rank and kernel, the two quartic
rotation maps, fixed-space intersections, and the Grassmann minimum.

A strict `(2,2)`-arrow fixture has

```text
dim ker(q_2)=0,
dim U_0=dim U_1=2,
dim A_0=dim A_1=1,
dim(A_0+A_1)=1,
e=1.
```

The new screen therefore gives `dim HH_0>=3`. Direct construction of all
eight filtered-tail coordinates checks every one of the `256` tails and
finds `dim HH_0=3` in every case. The older total-coefficient-span bound
misses this same fixture. A separate unequal-arrow fixture realizes the
boundary `e=ell=1`, on which the new screen correctly declines to close.
Further tests cover quadratic nonsurjectivity, incompatible cubic flags,
strict bit-vector validation, and the quadratic-to-quartic screen order on a
resumed cubic prefix.

The full P30 integration test reconstructs the schema-v8 presentation cover,
recomputes both quartic certificates during cache validation, and rejects
tampering with either a certificate or its aggregate counts. Schema-v7
quadratic-prefix covers remain reusable and are promoted after exact
validation.

## Completed P30 comparison

The deterministic paired commands from the repository root were

```text
/usr/bin/time -f 'external_wall_seconds=%e\nmaximum_resident_kib=%M' \
  tools/benchmark_cartan_hunt.sh \
  pre-quartic-zeroth-hochschild-homology \
  --fixture d24-p30-generated --workers 5 --output RUN.json

/usr/bin/time -f 'external_wall_seconds=%e\nmaximum_resident_kib=%M' \
  tools/benchmark_cartan_hunt.sh optimized \
  --fixture d24-p30-generated --workers 5 --output RUN.json
```

Both used Python 3.12.11 on Linux x86-64. The coefficient field was
`GF(2)`; paths were multiplied left-to-right; Cartan rows were targets and
columns were projective sources; homogeneous layers were quotient-dual
subspaces. The cover is complete and unsampled. Neither run reached an
algebra/module operation in QPA.

| Measurement | Quartic screen disabled | Quartic screen enabled |
|---|---:|---:|
| External wall | 12.33 s | 8.28 s |
| Internal pipeline | 0.330682 s | 0.020268 s |
| Terminal homogeneous orbits | 2 | 0 |
| Flat filtered tails | 512 | 0 |
| Exact per-tail `HH_0` closures | 512 | 0 |
| Quartic-closed parent orbits | 0 | 2 |
| Quartic avoided representative/raw children | `0/0` | `2/20` |
| QPA representatives | 0 | 0 |

Startup dominates these short external timings, so this is an exact work
elimination and completed achievement, not a representative wall-time
benchmark. No tracked natural complete successor currently reaches
downstream QPA work: the available dimension-24 and dimension-25 covers are
either preempted by earlier screens or become homogeneous-infeasible. The
Presentation/QPA lane therefore remains awaiting a harder natural cover,
with generated full P25 retained only as its deterministic regression.

Machine-readable record:
`cartan-hunt-d24-p30-quartic-hh0-completed.json`.

## Canonical implications

- Strengthen Claim 46 with the tail-aware quartic prefix theorem.
- Run the exact binary certificate before quartic child enumeration and
  validate schema-v8 cache rows by recomputation.
- Preserve P30 as a completed achievement; do not inflate it into a current
  benchmark or pad the Presentation/QPA lane.
- Mark the quartic-prefix attack complete and select the next theoretical
  target from a fresh uncovered cost map.
