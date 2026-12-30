# Automatic cycle-module template harvesting

Date: 2026-07-27T05:20:42+09:00

Agent: codex, with independent mathematical, module-schema, and scheduler
audits by `harvester_math_review`, `harvester_code_review`, and
`scheduler_code_review`

Status: proved/agent for cycle compression; verified-computationally for the
stated `GF(2)` covers and benchmark comparisons

## Cycle compression

Let `A` be a finite-dimensional algebra and work on one fixed module side.
Use syzygies from minimal projective covers. If `U` is a direct summand of
`V`, then minimal projective covers are additive and

```text
Omega^e(U) | Omega^e(V)
```

for every `e>=0`.

Suppose nonzero modules `X_0,...,X_(m-1)` and positive integers `d_i`
satisfy, with cyclic subscripts,

```text
X_(i+1) | Omega^(d_i)(X_i).
```

Put `D=sum_i d_i`. Applying the summand-preservation observation successively
around the directed cycle gives

```text
X_i | Omega^D(X_i)
```

for every `i`. Therefore every `X_i` has infinite projective dimension.
This compresses a multi-node syzygy-summand cycle into a whole-module
self-recurrence at every cycle node. It strengthens the certificate form of
Claim 45 without changing its conclusion.

## Exact template boundary

On a source quotient over `GF(2)`, QPA explores indecomposable summands
reachable from nonprojective right simples. When it finds a directed cycle,
every cycle rotation is exported as a coordinate module with:

- ordered vertex names;
- ordered named arrows with endpoints;
- a dimension vector and exact `GF(2)` arrow matrices;
- right-module and left-to-right path conventions; and
- the compressed positive recurrence depth.

Coordinates do not transport mathematical force between presentations. Each
portable template is reconstructed and directly tested once on its source.
Every target quotient independently checks the same quiver schema, constructs
the proposed module through QPA, verifies its defining relations, computes
the recorded syzygy, and closes only after the direct test

```text
M | Omega^D(M).
```

One deterministic positive direct-summand computation is the target-specific
certificate. Repeating the identical same-engine calculation is not
independent evidence and is reserved for a concrete nondeterminism risk.
Candidate counterexamples retain their separate verification boundary.

The maintained screen is deliberately bounded:

```text
graph nodes                         16
graph expansions                    16
graph intermediate total dimension 256
exported source total dimension      64
replay target total dimension       256
compressed recurrence depth           8
source harvests per orbit group        4
```

Replay stops immediately when an intermediate syzygy is zero, projective, or
over the target cap. Discovery stops before decomposing a syzygy over its
dimension cap. These outcomes, a relation failure, a nonrecurrence, and every
other bounded miss have no closing force and enter the former exact verifier.

## Scheduler

New templates first replay within their homogeneous-orbit group. A template
with at least two successful transfers may enter a promoted profile bank of
size at most four for later production batches. The source closure itself is
not counted as a transfer hit. Individual target replays are independent
process-pool tasks, results retain deterministic input order, and every miss
falls through to the reduced grading/Saorín, adaptive simple, fixed-module,
selected-branch, and bounded-GSZ path.

The measured batch-target pilot on the complete P25 QPA lane compared `64`,
`96`, `128`, and `256`. Fresh process pools gave QPA wall times
`12.21`, `10.19`, `9.63`, and `10.27` seconds, respectively. Target `128`
was retained; on this cover it makes whole-orbit batches of `209` and `60`
rows. The same partitions are used by every benchmark control. Cached
presentation-cover reverification now uses the same scheduler when a later
global-dimension bound reuses earlier presentation work.

An immediate unbounded profile-wide broadcast pilot was rejected. It learned
14 templates from six sources but made 907 target attempts, used
`28.96` worker-seconds, and took `18.88` scheduler wall-seconds. The bounded
promoted bank preserves cross-orbit wins without broadcasting every new
template.

## Complete P25 benchmark

The deterministic fixture is every post-action representative in the durable
dimension-23/P25 cover:

```text
field                         GF(2)
Cartan matrix                 [[3,4],[7,9]]
arrows                        (3,2)
Loewy length                  5
global-dimension bound        5
input representatives         1,037
minimal-relation-socle closed   768
QPA entries                     269
```

Nine source searches close their source rows and emit 20 exact templates.
Then 404 ordered transfer attempts close the remaining 260 rows. Thus all 269
QPA entries receive target-specific module recurrences and none enters the
former fallback.

The optimized and `pre-template-harvest` modes used five spawned workers and
the same `209+60` batches:

| Measurement | Harvester | Former exact fallback | Change |
|---|---:|---:|---:|
| Internal pipeline | `34.414 s` | `37.018 s` | `-7.0%` |
| QPA wall | `10.785 s` | `14.313 s` | `-24.7%` |
| QPA worker sum | `27.368 s` | `45.107 s` | `-39.3%` |
| External wall | `48.23 s` | `49.41 s` | `-2.4%` |

The machine record is
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.

## Complete P78 QPA validation

The second fixture is the complete 57-row QPA cover for dimension-24/P78,
Cartan matrix `[[5,6],[6,7]]`, arrows `(2,2)`, Loewy length `6`, over
`GF(2)`. Cheap pre-QPA screens are bypassed to isolate the QPA lane.

Seven source harvests close their rows and emit 11 templates. Fifty-eight
ordered transfer attempts close the remaining 50 rows; no row falls back.
Against adaptive depth four followed by bounded resolution:

| Measurement | Harvester | Adaptive control | Change |
|---|---:|---:|---:|
| Internal fixture | `6.314 s` | `9.018 s` | `-30.0%` |
| QPA wall | `4.484 s` | `8.842 s` | `-49.3%` |
| QPA worker sum | `5.022 s` | `22.894 s` | `-78.1%` |

The exact record is
`cartan-hunt-d24-p78-template-harvest-achievement.json`.

## Implementation and verification

The reusable template schema, bounded discovery, reconstruction, and replay
are in `lib/cartan_rank_two/module_cycles.py`. Structural verification is in
`candidate_verifier.py`; production batching, learning, promoted-bank
selection, cache-cover reuse, and exact fallback are in
`lib/cartan_campaign/presentations.py`. The cache validator checks the exact
field/side/quiver schema, integer-bit matrices, positive trace rows, resource
bound, final trace vector, and direct-summand verification count.

The QPA engine was the source-faithful Rust port through Python package
`qpa-rust 0.1.0`; modules are right modules and paths multiply
left-to-right. The exact benchmark commands were:

```text
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d23-p25-all --workers 5 --output RUN.json
tools/benchmark_cartan_hunt.sh pre-template-harvest \
  --fixture d23-p25-all --workers 5 --output RUN.json
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d24-p78-all-qpa --workers 5 --output RUN.json
tools/benchmark_cartan_hunt.sh adaptive \
  --fixture d24-p78-all-qpa --workers 5 --output RUN.json
```

The QPA preflight passed. Targeted changed-area validation passed 53 tests,
including real spawned-process harvest and replay tasks. The final repository
suite passed 353 tests and 18 generated subtests.

## Canonical implications

- Strengthen Claim 45 with minimal-syzygy cycle compression
  `X_i | Omega^D(X_i)`.
- Run the bounded automatic template harvester before the former
  per-presentation QPA sequence, preserving exact fallback on every miss.
- Use deterministic batch target `128`, orbit-local learning, and the bounded
  promoted profile bank in fresh and cached-cover runs.
- Make relation-socle stage ordering the next measured attack because the
  pre-QPA screens now dominate roughly two thirds of P25 internal time.
