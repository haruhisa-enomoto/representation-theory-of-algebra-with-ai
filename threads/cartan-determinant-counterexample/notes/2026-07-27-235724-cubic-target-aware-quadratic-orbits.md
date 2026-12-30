# Cubic-target-aware quadratic orbit construction

Date: 2026-07-27 23:57:24 JST
Agent: Codex
Status: proved/agent for the exact lookahead; verified-computationally over
`GF(2)` for the stated finite orbit covers

## Result

Let `H_2=(H_2(0),H_2(1))` be a quadratic quotient-dual layer for a bipartite
arrow space, and let `U_3(s)` be the universal degree-three quotient-dual
space determined by `H_2`. A prescribed cubic dimension pair
`(h_3(0),h_3(1))` extends `H_2` if and only if

```text
h_3(s) <= dim U_3(s)  for s=0,1.
```

Necessity is immediate. Conversely, when the inequalities hold, choose an
`h_3(s)`-dimensional subspace of each `U_3(s)`; these are exactly the children
enumerated by the next quotient-dual flag stage. This only asserts existence
of the prescribed cubic layer, not completion through later degrees.

Arrow changes commute with tensor extension and intersection, so the two
universal dimensions are invariant under the stabilizer of a quadratic
fiber. It is therefore exact to discard cubic-incompatible graph choices
inside each primary/quotient stabilizer fiber before computing graph orbits.

## Maintained implementation

`lib/cartan_rank_two/flag_orbits.py` now provides

```text
gf2_bipartite_target_aware_quadratic_flag_orbit_stage(
    arrows,
    quadratic_target_dimensions=...,
    required_cubic_dimensions=...,
)
```

The typed stage separates all three exact populations:

```text
ambient = HH0-obstructed + transverse
transverse = cubic-incompatible + cubic-compatible.
```

The old complete transverse constructor remains unchanged as an exact
fallback and benchmark control. A zero cubic target follows that old path.
The campaign invokes lookahead only for a nonzero prescribed cubic layer.

The pre-existing full-transverse orbit lower-bound cap remains a conservative
construction guard before graph traversal. It may park a profile whose
target-compatible subset is small; the artifact now labels this explicitly
as a pre-lookahead full-transverse cap. It never turns such a profile into a
closure.

Presentation schema v11 validates the target dimensions and recomputes the
complete target-aware stage, both count partitions, graph-fiber counts,
orbit-weight and stabilizer histograms, and stage-to-stage accounting.
Genuine schema-v9 transverse covers and schema-v10 gauge covers remain
reusable and are promoted without being relabeled as target-aware covers.

## Exact finite checks

All computations used Python 3.12.11 and SymPy 1.14.0. No QPA computation is
involved in this homogeneous-orbit stage.

Two small covers compare the new orbit records literally with the complete
transverse cover filtered afterward:

| arrows | quadratic target | cubic target | transverse raw | compatible raw | full/compatible graph choices | compatible orbits |
|---|---|---|---:|---:|---:|---:|
| `(2,2)` | `(1,1)` | `(1,0)` | 210 | 18 | 14 / 2 | 1 |
| `(2,2)` | `(2,1)` | `(0,1)` | 420 | 126 | 28 / 9 | 5 |

The second row exercises the rotated `primary_start=1` branch.

For the complete binary `D26-S004-(4,2)-P7` quadratic cover:

```text
ambient ordered pairs                    2,167,495,665
HH0-transverse pairs                     1,799,051,520
HH0-obstructed pairs                       368,444,145
full transverse orbits                          17,754
full graph choices                               56,064
cubic-compatible graph choices                      580
cubic-compatible pairs                          867,440
cubic-incompatible transverse pairs       1,798,184,080
cubic-compatible orbits                              31
```

A full replay constructed all 17,754 transverse orbit records, filtered them
by universal cubic dimensions `(4,1)`, and compared the resulting tuple with
the target-aware output. All 31 signatures, raw weights, stabilizer orders,
and stabilizer generators agreed literally.

The dimension-26 `(3,2)` profile
`D26-S002-(3,2)-P1`, with quadratic target `(2,4)` and cubic target `(5,1)`,
has no compatible quadratic pair. Production now closes its homogeneous
cover at degree two instead of first constructing 215 transverse orbits and
discovering an empty cubic stage.

The maintained verification suites passed:

```text
tests/test_cartan_rank_two_flag_orbits.py             12 passed
tests/test_cartan_rank_two_filtered_presentations.py  31 passed
tests/test_cartan_campaign_cache.py                   32 passed
tests/test_cartan_campaign_benchmarks.py              25 passed
tests/test_cartan_campaign.py and CLI                 39 passed
resume and progress suites                            22 passed
```

The P7 optimized/control wall-clock comparison is deliberately deferred while
the owner runs the autonomous hunt in the validated worktree. The exact work
elimination above is established, but this note makes no new production
timing claim.

## Canonical implications

- Replace the theory program's pending target-aware implementation step by
  this completed exact stage.
- Add the cubic reachability filter and schema-v11 validation to the runner
  documentation and thread ledger.
- Retain complete D20/P20 as the downstream Presentation/QPA benchmark and P7
  as the homogeneous-construction regression.
- No new `CLAIMS.md` entry is needed: the lookahead implements the existing
  quotient-dual extension condition rather than adding a new prerequisite
  theorem for readers.
