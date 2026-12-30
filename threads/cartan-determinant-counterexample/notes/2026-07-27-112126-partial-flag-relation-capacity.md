# Completion-monotone relation capacity on partial quotient flags

Date: 2026-07-27T11:21:26+09:00

Agent: Codex, with implementation audits by `audit_relation_checkpoint`,
`benchmark_frontier_design`, and `harvest_gate_design`, and an independent
schema-v5 soundness review by `review_v5_validator`

Status: proved/agent for independently certified minimal-relation sections;
refuted for the asserted higher-degree transfer to all filtered completions

> Correction (2026-07-29): completion monotonicity is valid once the relation
> counts come from a genuine minimal section, but terminal flatness does not
> supply that certification in higher degree. The P25 `7/493` prefix pruning
> count and downstream timing are withdrawn; production uses only the
> automatically safe degree-two section unless stronger minimality is proved
> separately. See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Outcome

Claim 43's relation-valuation capacity obstruction can be evaluated before
choosing the next homogeneous quotient layer. For a fixed complete
radical-layer profile, a partial quotient-dual flag determines all earlier
minimal-relation dimensions. Its universal next space and the prescribed
next-layer dimension also determine the number of new minimal relations,
independently of which next subspace is chosen. Unknown later relation
dimensions may be replaced by zero: every resulting capacity edge and
same-side cycle persists under every compatible homogeneous completion of
that prefix inside the fixed profile.

The runner now applies this completion-safe screen before each homogeneous
child-space enumeration. This strengthens Claim 43 and does not create an
overlapping claim.

## Setup

Let `A=kQ/I` be split-basic over an arbitrary field, with two loopless
vertices. Fix a complete proposed radical-layer dimension profile and use
the quotient-dual homogeneous flag convention. Suppose

```text
H_1, ..., H_(d-1)
```

is a partial flag. For paths of degree `d` beginning at vertex `s`, let
`C_d(s)` be the degree-`d` two-sided consequences of the ideal already fixed
in lower degrees. The universal compatible quotient-dual child is

```text
W_d(s) = C_d(s)^perp.
```

Every admissible child `H_d(s)` is a subspace of `W_d(s)` of the prescribed
dimension `h_d(s)`.

Write `rho_m(s)` for the number of minimal homogeneous relations of path
degree `m` beginning at `s`. The partial flag determines `rho_m(s)` for
`m<d`.

## Exact next relation count

For every child of the prescribed dimension,

```text
rho_d(s) = dim W_d(s) - h_d(s).
```

Indeed, the degree-`d` ideal component is `H_d(s)^perp`, while the
consequences of earlier relations are `C_d(s)=W_d(s)^perp`. Hence the new
minimal-relation quotient is

```text
H_d(s)^perp / W_d(s)^perp,
```

whose dimension is the displayed codimension. Thus `rho_d(s)` is known
before enumerating the possible child subspaces. It contributes to the
Claim-43 valuation coordinate `r_(d-1)(s,j)`, where
`j congruent s+d mod 2` is the endpoint of a degree-`d` path from `s`.

## Completion monotonicity

For one Claim-43 relation-valuation block, recall

```text
cap(r,t)
 = min_R [
     sum_(n<R) r_n + sum_(m>=R+1) t_m
   ]
```

and the forced simple-summand floor

```text
q(r,t) = sum_n r_n - cap(r,t).
```

Rewrite it as

```text
q(r,t)
 = max_R [
     sum_(n>=R) r_n - sum_(m>=R+1) t_m
   ].
```

For a fixed complete radical profile, `t` is fixed. The last expression is
coordinatewise nondecreasing in the minimal-relation valuation dimensions
`r`. Therefore replace every relation count after degree `d` by zero. This
gives a lower bound on every block for every compatible homogeneous
completion of the partial flag inside the fixed profile. Any positive right
or left edge survives every such completion, and any loop or two-cycle formed
entirely on one module side also survives.

By Claim 43, such a cycle proves that every compatible fixed-profile
completion either fails the asserted radical-layer profile or has infinite
global dimension. Once a homogeneous completion is fixed, the existing
terminal-flat argument applies to every filtered lift. A negative partial
test remains only a miss.

The target sequence `t` must come from the fixed complete profile. Zero
padding an unknown target profile would not be sound.

## Exact P25 retrospective audit

The maintained audit command is

```bash
uv run python \
  experiments/cartan-determinant-counterexample/audit-relation-valuation-capacity-p25.py \
  --output data/cartan-determinant-counterexample/rank-two-relation-valuation-capacity-p25-audit.json
```

Its scope is:

```text
field                    GF(2)
profile                  D23-S008-(3,2)-P25
Cartan matrix            [[3,4],[7,9]]
arrows                   (3,2)
radical layers           ((3,2),(2,4),(4,2),(0,4))
Loewy cutoff             5
degree-3 parent orbits   906
terminal orbit reps      1,387
terminal raw flags       834,939
```

At the degree-4 target `(0,4)`, `413` parent orbits are infeasible. The
remaining `493` split as follows:

| Parent kind | Parent orbits | Local child choices |
|---|---:|---:|
| partial-capacity open | 486 | 1 each |
| partial-capacity closed | 7 | 651 each |

All seven closed parents force the self-edge `(1,1)` on both module sides,
with recurrence-rank floor `2`. Closing them before child choice avoids
`4,557` local choices and `669,879` raw terminal flags. The full terminal
audit remains `901/1,387` capacity-closed orbits and `230,656` bypassed raw
tail assignments; all `1,802` exact zero-tail rank-floor comparisons still
pass.

The machine-readable record is
`rank-two-relation-valuation-capacity-p25-audit.json`,
now schema v2.

## Runner integration and schema

`rank_two_partial_relation_valuation_capacity_certificate` records the exact
known degree prefix, its zero-padded lower bound, side edges, cycles, and the
all-completions decision. Before each homogeneous degree extension, the
presentation runner:

1. reconstructs the universal child dimensions;
2. computes the exact earlier minimal-relation layers;
3. appends `dim W_d-h_d`;
4. tests the completion-safe certificate; and
5. removes positive parent orbits before enumerating child subspaces.

Schema v5 stores the parent signature, target and universal dimensions,
known relation-count prefix, full lower-bound certificate, parent stabilizer
data, and avoided representative and raw extension counts. Stage summaries
partition infeasible, open, and closed parents and reconcile the retained
child cover.

Cache validation reconstructs the flag, universal space, relation prefix,
certificate, Gaussian child count, generated stabilizer subgroup, orbit
weights, stage histograms, partition equations, and final terminal totals.
An independent review found that an otherwise coherent truncated stage chain
could initially pass. Validation now requires that a nonempty chain reach the
terminal zero-layer cutoff, while still accepting an earlier stage whose
exact output is empty. An absent chain is accepted only with the explicit
precomputed-terminal-cover descriptor. Legacy v4 extension stages receive
identity no-pruning partitions when promoted to v5. Schema v4 terminal-orbit
artifacts and schema v3 recurrence artifacts remain reusable.

## Advanced Presentation/QPA benchmark

The former terminal stabilizer-order-4 fixture began after the new gate. It
is now a completed achievement record. The current fixture is the complete
natural stratum of all `157` extendable degree-3 P25 prefix orbits with
stabilizer order `4` in `GL(3,2) x GL(2,2)`. The validated source loader
reconstructs all `493` extendable prefix orbits and their full stabilizers
before selecting the stratum. Its selected prefixes have `751` terminal
descendant orbits and `530,964` raw terminal flags.

Both runs used five spawned workers and the source-faithful QPA Rust port
`0.1.0` through the Python binding, over `GF(2)` with right modules:

```bash
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  pre-partial-relation-valuation-capacity \
  --fixture d23-p25-prefix3-stabilizer4 --workers 5
/usr/bin/time -v tools/benchmark_cartan_hunt.sh optimized \
  --fixture d23-p25-prefix3-stabilizer4 --workers 5
```

| Measurement | Partial gate disabled | Optimized |
|---|---:|---:|
| prefix closures | 0 | 3 |
| terminal orbits constructed | 751 | 154 |
| terminal capacity closures | 597 | 0 |
| raw tails processed | 39,424 | 39,424 |
| filtered classes | 3,810 | 3,810 |
| module-template closures | 140 | 140 |
| QPA fallback | 0 | 0 |
| homogeneous extension | `1.327 s` | `0.363 s` |
| internal including source load | `48.794 s` | `48.056 s` |
| external wall | `62.65 s` | `61.67 s` |

The gate moves `597` terminal closures to three parents and reduces local
child choices and raw terminal flags by `92.69%` in this stratum. The
roughly `1.6%` end-to-end wall difference is not material. The optimized
`61.67`-second workload nevertheless lies naturally in the intended
`45--90` second band and begins before the new screen, so it becomes the
current Presentation/QPA benchmark.

The current record is
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.
The former fixture is preserved in
`cartan-hunt-d23-p25-stabilizer4-benchmark-completed.json`.
The Profile/Route-1 lane remains D27/G7 and was not rerun.

## Validation

The QPA profile smoke check had passed earlier in this session, and no engine
code changed. Focused relation-capacity, presentation, benchmark, and cache
tests passed `65/65`. After the independent validator corrections, the full
repository suite passed:

```text
400 passed, 18 subtests passed
```

Ruff lint, Ruff formatting, JSON parsing of the durable artifacts, and
`git diff --check` also pass.

## Canonical implications

- Strengthen Claim 43 with exact next-relation counts and completion
  monotonicity for fixed-profile partial homogeneous flags.
- Apply the partial screen before each homogeneous child-space enumeration;
  retain the exact terminal screen before tails.
- Promote presentation artifact schema v5 while preserving validated v3/v4
  reuse.
- Advance only the Presentation/QPA benchmark to the complete
  degree-3/order-4 prefix stratum; retain D27/G7 for Profile/Route 1.
- Record the benchmark result honestly as a large search-state reduction but
  no material end-to-end wall-time gain.
