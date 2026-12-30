# Presentation/QPA benchmark frontier

Date: 2026-07-29

Agent: codex

Status: partially superseded; P279 through degree four remains current for
homogeneous construction, while affected downstream measurements require
schema-v17 regeneration

> Correction (2026-07-29): the D20/P20 higher-degree relation-capacity counts
> and flat-minimal-section measurements, together with any benchmark mode
> depending on that shortcut, are withdrawn. Unaffected homogeneous,
> `HH_0`, gauge, and exact per-representative results remain historical
> evidence. See
> [`filtered-minimality correction`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-172959-filtered-minimality-correction.md).

## Current homogeneous-construction scope

The current generated fixture is the exact homogeneous prefix

```text
profile: D29-S040-(3,3)-P279
dimension: 29
global-dimension bound: 5
Cartan matrix: ((7,5),(10,7))
arrows: (3,3)
radical layers: ((3,3),(4,5),(6,2),(2,1),(1,0))
Loewy length: 6
benchmark boundary: exact completion through homogeneous degree 4
```

Run it from the repository root:

```bash
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d29-p279-through-degree4 --workers 1 \
  --output RUN.json
```

The current local machine-readable record is
`data/cartan-determinant-counterexample/cartan-hunt-d29-p279-prepared-quadratic-cache-benchmark.json`.

It visits all 3,309,747 primary subspaces in 239 primary orbits and all 239
quotient graph fibers. The target-aware traversal tests all 250,609,664
logical graph maps; 339,551 are compatible with the cubic dimensions `(6,2)`.
They give 6,799 quadratic orbits of raw weight 177,463,104. Exact continuation
then gives 30,823 degree-three orbits of raw weight 846,280,960 and 78,281
degree-four orbits of raw weight 2,167,744,320.

This is a complete deterministic prefix, not a sample, work cap, or profile
closure. Degrees five and six, tails, post-prefix structural screens, and QPA
are outside this benchmark. The completed D20/P20 regression below records
the complete downstream/QPA pipeline.

The maintained timing is:

| Stage | Seconds |
|---|---:|
| homogeneous orbit construction | 38.045 |
| partial relation-capacity prefix screens | 1.604 |
| quadratic `HH_0` prefix screen | 0.162 |
| quartic `HH_0` prefix screen | 2.749 |
| total through degree four | 42.560 |

The exact degree-two-only form took 36.756 seconds after the dense primary
optimization and was therefore too small to remain representative. Extending
the same natural prefix through degree four exercises both the optimized
quadratic front and later stabilizer-fiber construction without padding or
disabling any screen.

The former degree-four implementation took 80.051 seconds. It transposed
represented bases through the full ambient path space to construct an
intersection kernel, and it rebuilt right and left path-extension coordinates
from word dictionaries before reducing them again. The current implementation
instead projects `ker([L|R])` through `L` and uses the exact lexicographic
coordinate embeddings, whose residue classes or disjoint blocks are already
in reduced order. That first reduced total time to 56.119 seconds.

The current code additionally packs sufficiently large closed
subgroup-stable graph fibers into sorted fixed-width basis keys, certifies
each generator as a permutation of that subset, and carries compact
transporter indices through the same ordered Schreier traversal. Smaller or
unsupported fibers retain the generic exact route. The quartic certificate
prepares the arrow-only two-step fixed-space quotient once for repeated
intersections and reuses exact quadratic trace data across cubic children.
The full dense primary cover is also cached across compatible profiles in one
process; the cold P279 timing does not exercise that cross-profile cache.

The current payload is literally equal to
`cartan-hunt-d29-p279-packed-graph-fixedspace-benchmark.json` after deleting
timings. Relative to the 80.051-second baseline, total time falls by 37.491
seconds, or 46.83%, a `1.88x` speedup. Relative to the preceding 43.663-second
implementation, total time falls by 2.53%, while the quartic `HH_0` prefix
stage falls by 35.55%.

## Completed downstream/QPA scope

The completed downstream regression uses the complete serialized binary
homogeneous cover

```text
profile: D20-direct-(3,2)-P20
canonical opposite: D20-S002-(2,3)-P19
dimension: 20
global-dimension bound: 5
Cartan matrix: ((4,5),(5,6))
arrows: (3,2)
radical layers: ((3,2),(2,3),(2,2),(1,2),(0,1))
Loewy length: 6
```

The source contains all 680 terminal arrow-change orbits, of total raw
homogeneous weight 218,673. Its older schema omits stabilizer elements, so
the maintained loader reconstructs each stabilizer inside
`GL(3,2) x GL(2,2)`, checks every orbit-stabilizer identity and the recorded
distribution, and validates the direct profile through its current canonical
opposite. No homogeneous orbit, tail, ideal class, action component, theory
screen, or QPA residual is sampled.

Run it from the repository root:

```bash
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d20-p20-complete --workers 1 \
  --output RUN.json
```

Software and conventions for the recorded run:

```text
Python 3.12.11
lib.cartan_campaign presentation schema v12
QPA Python binding to qpa-rust port d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99
field GF(2)
right modules
left-to-right path multiplication
Cartan rows=targets, columns=projective sources
```

The required QPA preflight passed its smoke computation before the run.

## Expected exact invariants

The result is `closed`, `complete=true`, with no candidate or parked stage.

| Quantity | Exact value |
|---|---:|
| terminal homogeneous orbits | 680 |
| homogeneous raw weight | 218,673 |
| raw tail assignments | 1,103,872 |
| relation-valuation simple-summand closures | 150 |
| relation-valuation closed raw tails | 246,784 |
| universal `HH_0` closures | 520 |
| universally closed raw tails | 846,848 |
| residual homogeneous orbits | 10 |
| residual raw tails | 10,240 |
| flat tail assignments | 832 |
| equal ideal classes | 832 |
| filtered-isomorphism classes | 27 |
| filtered-action steps | 10,496 |
| positive-grading closures | 15 |
| quadratic top-socle closures | 8 |
| exact minimal-relation simple-summand closures | 3 |
| reduced-basis Saorin closures | 1 |
| QPA resolution representatives | 0 |
| final QPA residuals | 0 |

One filtered representative enters the reduced-basis/QPA fallback and closes
by the Saorín certificate before a simple resolution is needed. There is no
remaining bounded-resolution row.

## Current measurement and screen-order achievement

The current optimized timing is:

| Stage | Seconds |
|---|---:|
| serialized homogeneous-cover validation | 11.350 |
| relation-valuation screen | 0.097 |
| universal and per-tail `HH_0` | 0.253 |
| single-jump gauge on ten residual orbits | 0.124 |
| filtered-tail census | 0.220 |
| ideal equality | 0.034 |
| filtered action | 0.474 |
| reduced-basis/QPA fallback | 0.563 |
| internal pipeline | 6.507 |
| total including source validation | 17.857 |

The simple-free theorem moves 150 homogeneous orbits ahead of all tail work.
The separately regenerated exact prefix census shows that it also closes 59
of 589 extendable penultimate parents, avoiding 177 representative child
extensions and 49,329 raw extensions. Those parents have exactly the 150
terminal descendants. The old same-side-cycle rule closed none of them. The
tracked reproducer is
[`presentation_census.py`](../../experiments/cartan-determinant-counterexample/rank-two-simple-free-screens/presentation_census.py).

The earlier screen-order achievement remains valid: evaluating universal
`HH_0` before the expensive single-jump gauge miss leaves gauge analysis only
for the ten residuals. The current run was performed under a different
machine load, so its wall time is not compared as a paired speed result. The
exact avoided work is the achievement.

This fixture is now below the benchmark sizing guide and no longer reaches a
QPA resolution. Preserve it as a complete regression and advance the
downstream lane to the smallest natural harder complete workload before the
next timing study; do not pad or sample it.

## Exact quotient-syndrome structural achievement

The first filtered orbit of `D31-S046-(4,2)-P1214` is a complete structural
bottleneck probe, not a whole-profile or QPA frontier. It contains
`2^24 = 16,777,216` raw tail assignments and 65,536 exact ideal classes. All
65,536 classes close by the minimal-relation socle recurrence screen.

The fixed-projection graph chart now evaluates the 112 required arrow-product
polynomials directly in its 23-dimensional nonpivot quotient. It never
reconstructs the 65,536 ambient ideal annihilators. A full differential
comparison against the exact ambient-annihilator control matched every linear
map kernel and every recurrence certificate. On that paired calculation, the
compact screen took 13.575 seconds instead of 24.238 seconds, a `1.785x`
speedup.

In the maintained first-orbit pipeline, reusing each relation's channel
polynomials and constructing the independent channel blocks directly first
reduced the representative-screen stage from 22.206 to 16.100 seconds. The
orbit has 393,216 exact linear-map kernel calls but only about 33,000 distinct
column tuples. A 32,768-entry orbit-local exact cache recorded 360,204 hits;
every miss still performs the complete kernel calculation. A paired probe
reduced the stage from 14.892 to 13.013 seconds, and the final maintained run
took 13.398 seconds for the stage and 18.743 seconds overall. These timings do
not claim that all 30 homogeneous orbits of P1214 have been processed.

## Completed P1214 filtered-family achievement

The corrected schema-v17 pipeline now closes all 30 homogeneous orbits of
`D31-S046-(4,2)-P1214`. Exact relation-family certificates close 24 orbits
and `289,406,976` raw tails; universal `HH_0` closes the other six orbits and
`75,497,472` raw tails. The complete `364,904,448`-assignment cover reaches
neither tail enumeration nor QPA.

The 24 relation-family certificates consist of 18 fixed homogeneous
relations, three affine defining relations, two fixed-dual certificates, and
one `W=RI+IR`-adjusted incidence certificate. The last occurs only on orbit
29, where `r,s,r+s` cover all 65,536 flat tails. Orbit 30 closes by an
ordinary fixed degree-six relation.

The final promoted cap-free replay takes about 73 seconds under the recorded
load.
It is a complete filtered-family achievement and regression, but it no longer
exercises the downstream QPA lane; advance that lane naturally before using
another workload for a QPA timing comparison. The exact record is
[`p1214-complete-profile-closure.md`](p1214-complete-profile-closure.md), with
the orbit-29 subcertificate in
[`p1214-adjusted-relation-family.md`](p1214-adjusted-relation-family.md).

## Completed P280 homogeneous achievement

The former homogeneous fixture remains the exact regression

```text
profile: D29-S040-(3,3)-P280
Cartan matrix: ((7,5),(10,7))
arrows: (3,3)
radical layers: ((3,3),(4,5),(7,1),(2,1),(0,1))
```

Its complete primary universe is
`Gr(4,9)(GF(2))`, with 3,309,747 subspaces in 239
`GL(3,2) x GL(3,2)` orbits. All 250,609,664 target-aware graph maps fail the
cubic dimensions `(7,1)`, so the exact profile closes at degree two.

With six componentwise generators, the first maintained run took 144.824
seconds in homogeneous construction. An exact coupled two-generator
presentation of the same group reduced that time to 69.790 seconds, and
fixed-rank exact Gauss-Jordan reduction reduced it to 55.810 seconds. The
current packed dense universe materializes the two generator permutations in
6,619,494 exact edges, then performs orbit and Schreier traversal by compact
integer index. It reduced homogeneous construction to 14.136 seconds and
total time to 14.137 seconds.

The dense and fixed-rank benchmark payloads are literally equal after deleting
timings. An independent full primary-stage audit reconstructed all 3,309,747
subspaces and all 239 orbit-stabilizer identities; its measured peak resident
memory was 296.7 MiB. Relative to the first 144.824-second maintained run, the
dense implementation removes 90.24% of homogeneous time, a `10.25x` speedup.
P280 is retained as an exact regression but is too short to remain the current
fixture.

## Completed P439 homogeneous achievement

The former homogeneous fixture remains the exact regression

```text
profile: D31-S043-(3,3)-P439
Cartan matrix: ((6,5),(11,9))
arrows: (3,3)
radical layers: ((3,3),(3,6),(6,1),(1,2),(2,1),(1,0))
```

It visits all 788,035 primary subspaces in 95 primary orbits and all 95
quotient graph fibers. Of 24,903,680 logical graph maps, exactly 1,236 meet
the cubic target; they give 154 quadratic orbits of raw weight 2,667,584.
The later stage orbit counts are 542, 182, and zero in degrees three, four,
and five.

The target-rank rollback search first reduced a paired profile run from
122.112 to 42.238 seconds. The current implementation additionally tabulates
each repeatedly used small linear map on its complete source space and selects
the same least unseen orbit seeds by one monotone ordered pass. An exact
profile probe then fell from 42.238 to 28.592 seconds. The maintained outputs
before and after this change agree after deleting timings; their total times
were 77.179 seconds under the earlier slower load and 29.446 seconds now, with
29.136 seconds in homogeneous construction. Coupling the same full product
into two generators then reduced that stage to 16.177 seconds and total time
to 16.485 seconds. Fixed-rank exact reduction for its independent rank-three
images then reduced the stage to 12.752 seconds and total time to 13.067
seconds. The packed dense primary universe further reduced the stage to 5.833
seconds and total time to 6.143 seconds. Its payload is literally equal to the
fixed-rank control after deleting timings. P439 is therefore retained as an
achievement and regression, but is too short to remain the current
homogeneous fixture.

## Completed P452 homogeneous achievement

The former homogeneous fixture remains the exact regression

```text
profile: D28-S012-(2,4)-P452
Cartan matrix: ((6,7),(7,8))
arrows: (2,4)
radical layers: ((2,4),(3,5),(3,2),(1,2),(2,1),(1,0))
```

It visits 97,155 primary subspaces in 17 orbits, 17 quotient fibers, and
557,056 logical graph maps. Exactly 43,080 maps meet the cubic target; they
give 530 quadratic orbits of raw weight 43,614,720. The later stage orbit
counts are 15,360, 1,206, and zero.

The current exact command took 19.369 seconds, with 17.581 seconds in
homogeneous construction, compared with 75.559 and 73.997 seconds
respectively before incremental graph ranks. The two benchmark payloads are
identical after deleting timings. P452 is retained as an achievement and
regression, but it is now too short to be the current homogeneous fixture.

## Completed P7 achievement

The complete generated `D26-S004-(4,2)-P7` cover remains the exact regression
for homogeneous-construction changes and Claim 51:

```bash
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d26-p7-generated --workers 1
```

Claim 51 partitions its 524,288 raw tails as 8,192 flat and 516,096 nonflat
and proves that the flat family in each terminal orbit is one positively
graded gauge orbit. The paired complete-cover time fell from 54.824 to 31.690
seconds, avoiding 8,192 ideal constructions and 434,176 action steps. Because
P7 no longer exercises those downstream stages or QPA, it is not the current
downstream fixture.

The generated P7 regression now applies the prescribed cubic dimensions
`(4,1)` inside the transverse quadratic stabilizer fibers. Of 56,064 graph
choices, 580 are compatible; the retained cover has 31 quadratic orbits and
raw weight 867,440, compared with 17,754 orbits and raw weight
1,799,051,520 in the complete transverse control. A full control replay
filtered afterward agrees literally in every retained signature, raw weight,
stabilizer order, and stabilizer generator.

With the current target-aware construction, direct path-space linear algebra,
validated zero-layer shortcut, and forced singleton-child route, the
complete generated regression took 0.758 seconds internally, with 0.600
seconds in homogeneous construction. Its common exact outcome counts agree
with the preceding 29.613-second regression; the current schema additionally
records 867,440 cubic-compatible and 1,798,184,080 cubic-incompatible raw
transverse flags. P7 is therefore now a fast exact regression rather than a
timing frontier.

## Verification and local data manifest

The maintained benchmark and cache tests validate legacy-source loading,
canonical opposition, reconstructed stabilizers, exact analyzer input,
schema-v10 gauge reconstruction, target-aware reconstruction, current
presentation-schema-v12 simple-summand closure,
downgrade and tamper rejection, screen fallbacks, exhaustive small-map
agreement in the tested finite source range, and preservation of least-orbit
representatives for unordered inputs. Maintained exhaustive tests compare the
intersection replacement on all 4,775 ordered pairs of subspaces in ambient
dimensions zero through four, and compare the direct path embeddings with the
word-index route in 720 asymmetric cases. Complete and proper closed packed
universes are compared against the generic orbit route in maintained tests.
The current filtered-family and compact-cover suites additionally reconstruct
the schema-v17 adjusted relation-family certificate and compare representative
full ideals. A complete P7 replay after the stage reorder retained its
two gauge closures, 8,192 flat tails, two filtered classes, and zero QPA
residuals; universal `HH_0` closed neither orbit.

Local machine-readable outputs:

```text
data/cartan-determinant-counterexample/
  cartan-d20-p20-any-relation-edge-census.json
  cartan-hunt-d20-p20-simple-free-production.json
  cartan-hunt-d20-p20-complete-successor-pilot.json
  cartan-hunt-d20-p20-complete-gauge-disabled-control.json
  cartan-hunt-d20-p20-universal-before-gauge-benchmark-completed.json
  cartan-hunt-d28-p452-incremental-graph-rank-benchmark.json
  cartan-hunt-d26-p7-fixed-span-benchmark-completed.json
  cartan-hunt-d26-p7-isolated-two-block-benchmark-completed.json
  cartan-hunt-d26-p7-gauge-transitivity-benchmark-completed.json
  cartan-hunt-d26-p7-gauge-transitivity-control-completed.json
  cartan-hunt-d26-p7-universal-before-gauge-regression.json
  cartan-hunt-d26-p7-singleton-child-regression.json
  cartan-hunt-d28-p452-target-aware-benchmark.json
  cartan-hunt-d28-g5-target-aware-closure/
  cartan-hunt-d31-p439-incremental-graph-rank-benchmark.json
  cartan-hunt-d31-p439-small-map-orbit-traversal-benchmark.json
  cartan-hunt-d31-p439-paired-generators-benchmark.json
  cartan-hunt-d31-p439-fixed-rank-rref-benchmark.json
  cartan-hunt-d31-p439-dense-primary-benchmark.json
  cartan-hunt-d29-p280-small-map-orbit-traversal-benchmark.json
  cartan-hunt-d29-p280-paired-generators-benchmark.json
  cartan-hunt-d29-p280-fixed-rank-rref-benchmark.json
  cartan-hunt-d29-p280-dense-primary-benchmark.json
  cartan-hunt-d29-p279-dense-quadratic-stage-benchmark.json
  cartan-hunt-d29-p279-dense-through-degree4-benchmark.json
  cartan-hunt-d29-p279-kernel-path-extension-benchmark.json
  cartan-hunt-d29-p279-packed-graph-fixedspace-benchmark.json
  cartan-hunt-d31-p1214-quotient-syndrome-benchmark.json
  p1214-complete-profile-closure.json
  cartan-hunt-gf2-r2-g5-d25-d28-certified/
  cartan-hunt-presentation-qpa-benchmark-frontier.json
```

These files are intentionally ignored by Git. No hash is required for these
small deterministic records; reproduce them with the command and check the
exact invariants above.

Mathematical and computational records:

- [`2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md)
- [`2026-07-27-230208-d20-p20-benchmark-successor-and-screen-order.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-27-230208-d20-p20-benchmark-successor-and-screen-order.md)
- [`2026-07-28-010830-target-aware-quotient-ranks-and-d28-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-010830-target-aware-quotient-ranks-and-d28-closure.md)
- [`2026-07-29-013640-simple-free-higher-syzygies.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-013640-simple-free-higher-syzygies.md)
- [`2026-07-29-214835-p1214-complete-profile-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-214835-p1214-complete-profile-closure.md)
- [`p1214-complete-profile-closure.md`](p1214-complete-profile-closure.md)
- [`rank-two-gf2-gldim5-through-dimension28.md`](rank-two-gf2-gldim5-through-dimension28.md)
