# Coordinate-module cycles and residual depth-four completion

Date: 2026-07-27T03:47:52+09:00

Agent: codex, with independent presentation and syzygy audits by
`p20_residual_presentations`, `invariant_scan`, and
`p20_residual_syzygies`

Status: proved/agent for the syzygy-summand-cycle theorem;
verified-computationally for the stated `GF(2)` covers and benchmarks

## Strong syzygy-summand-cycle theorem

Let `A` be a finite-dimensional algebra and work on either fixed module
side. Let

```text
X_0, X_1, ..., X_(m-1)
```

be nonzero finitely generated modules. Suppose that for positive integers
`d_i`, with subscripts read cyclically,

```text
X_(i+1) | Omega^(d_i)(X_i).
```

Then every `X_i` has infinite projective dimension. More generally, if
`X_0 | Omega^a(N)` for some module `N` and `a>=0`, then `N` has infinite
projective dimension.

For if one `X_i` had finite projective dimension `p_i`, every following
module would also have finite projective dimension. A nonzero summand at
depth `d_i` forces `p_i>=d_i`, and

```text
p_(i+1) <= p_i-d_i.
```

Adding these inequalities around the cycle gives

```text
p_0 <= p_0-sum_i d_i,
```

a contradiction. The final assertion follows because a direct summand of a
finite-projective-dimension module has finite projective dimension.

The previous Claim 45 is the one-vertex case
`X_0 | Omega^d(X_0)`. This stronger formulation also justifies the general
QPA syzygy-summand graph search without requiring a whole syzygy to repeat.

## The fixed `(1,4)` coordinate module

The current `D23/P25` presentation boundary has arrows

```text
x0,x1,x2: v0 -> v1,
y0,y1:    v1 -> v0.
```

For each presentation separately, construct the right module `M` with
dimension vector `(1,4)` and arrow matrices

```text
x0 = [0 1 0 0]          y0 = [1 0 0 0]^T
x1 = [0 0 1 0]          y1 = 0
x2 = [0 0 0 1].
```

QPA first checks that these matrices satisfy the defining relations. A
positive certificate then checks

```text
M != 0,       M is nonprojective,
M | Omega^2(M),
```

and reconstructs `M` and replays the direct-summand test before
serialization. Claim 45, already in its original one-vertex form, proves
`pd(M)=infinity`, hence infinite global dimension. No occurrence in a
simple syzygy is needed.

A failed module construction or failed summand test has no closing force.
In particular, no homogeneous-tail invariance is assumed. Orbit `1186`
provides an exact control: the same matrices define a module on all 128
tails, but the recurrence holds on only 48.

On orbit `1183`, the recurrence holds on all 128 canonical gauge-cover
presentations and all 21 post-action representatives. Independently, QPA
also finds `M | Omega(S0)` and `M | Omega^2(S1)` on all 21, but these
stronger access statements are not part of the production screen.

Across all 1,037 durable `D23/P25` QPA representatives, the standalone fixed
template has the exact partition

```text
cycle certified       663
valid, no recurrence  287
not a module           87
total                1,037.
```

The exact four-worker scan took `4.736 s` wall and `18.064 s` summed worker
time. Two independent orbit-`1183` audits replayed the module certificate;
the targeted screen was about 13 times faster end to end than the general
summand-decomposition graph on that 21-row cover.

## Production ordering

A template-first pilot was not uniformly beneficial. On the exact 20-row
orbit-`1186` boundary, adaptive depth four already closes every row. Running
the template first changed internal time from `5.099 s` to `5.222 s` and QPA
wall time from `3.287 s` to `3.683 s`. The maintained order is therefore:

1. reduced Gröbner grading and Saorín guards;
2. adaptive whole-simple recurrence through depth four;
3. the fixed coordinate module only on the adaptive residual;
4. the skipped depth-four simple branch only if the module also fails;
5. bounded GSZ.

The fourth step recomputes only the selected skipped simple chain. It does
not rerun both simple resolutions. On the full P25 cover it is invoked on
exactly three rows:

```text
residual 932, orbit 1383, tail 40
residual 933, orbit 1383, tail 42
residual 936, orbit 1383, tail 168.
```

In each, adaptive depth four computed the smaller `S0` branch and skipped
`S1`; the selected replay certifies

```text
Omega^2(S1) | Omega^4(S1).
```

This exact closure is independent of the requested global-dimension bound.
On residual `932` at bound eight, the selected recurrence route took
`1.024 s`, while the otherwise identical bounded-GSZ route took `20.466 s`
on the same machine.

## Exact cover partitions

On the former orbit-`1183` benchmark, production now partitions all 21 QPA
entries as

```text
adaptive simple recurrence   5
fixed coordinate module     16
bounded GSZ                   0.
```

The full P25 post-action cover is the new Presentation/QPA benchmark. Its
final exact partition is

```text
input representatives             1,037
minimal-relation-socle closures     768
QPA entries                         269
adaptive simple recurrences         234
fixed coordinate-module cycles       32
selected skipped-branch cycles         3
bounded GSZ                            0.
```

The 32 fixed-module closures are precisely the 16 adaptive residuals in
orbit `1183` and the 16 adaptive residuals in orbit `1184`.

## Maintained benchmark

All rows use the exact source
`data/cartan-determinant-counterexample/rank-two-dimension23-p25-gf2-qpa-audit.json`.
The benchmark uses five spawned workers, `GF(2)`, right modules,
left-to-right path multiplication, Cartan matrix `[[3,4],[7,9]]`, algebra
dimension `23`, Loewy length `5`, and global-dimension bound `5`.

One deterministic run of each maintained mode gave:

| Measurement | Adaptive control | Fixed module, before selected completion | Final |
|---|---:|---:|---:|
| External wall | `44.58 s` | `39.36 s` | `40.63 s` |
| Internal pipeline | `34.799 s` | `29.777 s` | `28.734 s` |
| QPA wall | `14.032 s` | `10.420 s` | `9.933 s` |
| QPA worker sum | `52.041 s` | `34.732 s` | `33.093 s` |
| Bounded-GSZ rows | `35` | `3` | `0` |

Relative to the adaptive control, the final implementation reduces internal
time by `17.4%`, QPA wall time by `29.2%`, and summed QPA worker time by
`36.4%`. External timings are noisier because process startup and the
sequential pre-QPA screen dominate a substantial fraction of the run.

The exact commands are:

```text
tools/benchmark_cartan_hunt.sh adaptive \
  --fixture d23-p25-all --workers 5 --output RUN.json

tools/benchmark_cartan_hunt.sh pre-residual-completion \
  --fixture d23-p25-all --workers 5 --output RUN.json

tools/benchmark_cartan_hunt.sh optimized \
  --fixture d23-p25-all --workers 5 --output RUN.json
```

The compact machine record is
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.

## Implementation and verification

The maintained coordinate template and exact replay live in
`lib/cartan_rank_two/module_cycles.py`. The candidate verifier invokes it
only for `(3,2)` presentations and only after the adaptive simple screen.
The general bounded-simple screen now accepts a sorted selection of root
simple indices, allowing the last stage to recompute only the branch that
adaptive depth four skipped.

Certificates retain the existing `syzygy_recurrence` decision and Claim 45
evidence. Their nested schema distinguishes a coordinate-module cycle from
a whole-simple recurrence. Cache validation checks the exact template,
module dimensions, recurrence depth and dimensions, both QPA summand flags,
and the replay flag.

The final repository verification passed `343` tests and `18` generated
subtests; Ruff passed on every changed Python file.

## Canonical implications

- Strengthen Claim 45 to the directed syzygy-summand-cycle theorem.
- Insert the fixed `(1,4)` coordinate-module replay and selected residual
  depth-four completion before bounded GSZ.
- Preserve orbit `1183` as an achievement fixture and advance the current
  Presentation/QPA benchmark to the complete P25 post-action cover.
- Treat the three orbit-`1383` rows as selected-branch recurrence closures,
  not merely bound-five GSZ closures.
