# Flag-orbit prune, audit memoization, auditor fix, and the P5844 work cap

Date: 2026-08-02 09:51 (OS clock)

Agent: claude

Status: recorded. Campaign running past P5844 (parked); D36 scan in
progress at S047 as of 09:50.

## Problem

The production rank-two GF(2) hunt (dimensions 2-100, global dimension
<= 5, worktree `homological-conjectures-hunt-stable`, screen
`hunt_cartan`) was killed five times by the kernel OOM killer at about
47 GiB RSS, and its slowest profiles stalled the whole campaign. After
the prune and memo commits below, two further failure modes surfaced
and were fixed: a stale auditor (false validation failure on P9666) and
a single flag parent in P5844 whose subspace tier cannot be
materialized at all.

## Fixes (main repository, deployed to the hunt worktree)

### Commit `1e22d12`: prune hopeless flag parents before subspace enumeration

1. Stage-level universal-lookahead prune in
   `gf2_bipartite_flag_orbit_stage`: rank computations decide, per
   parent, whether any lookahead-compatible child can exist; hopeless
   parents skip subspace enumeration entirely
   (`ordinary-universal-lookahead-prune`).
2. Per-primary prune plus incremental rank in `_extension_orbits`; the
   per-choice value `len(variable_extension) - len(residual_pivots)` is
   the intersection dimension dim(F cap V) — verified correct and
   documented in-code (commit `964eab9`).
3. BFS instead of DFS in the three Schreier orbit traversals, bounding
   parent-chain depth by orbit diameter.

All certified counts are computed from closed-form `gf2_subspace_count`
values before any prune; artifacts are unchanged.

Guard: the screen shell runs under `ulimit -v 46137344` (44 GiB).

### Commits `15b40a2`, `67bdb64`: same-process audit reuse

Process-local 256-entry LRU memos for `stagewise_flat_tail_census`
(skipping results with over 50,000 terminal flat tails) and
`automatic_gf2_line_omega2_recurrence` (default limits only; hits
return deep copies because the attempt object carries a mutable closure
dict). A `tests/conftest.py` autouse fixture clears both between tests.

### Commit `964eab9`: auditor accepts the lookahead partition

Root cause of the campaign stop at 2026-08-01 23:56 on
`D36-S042-(2,4)-P9666`: commit `3219492` began passing
`required_next_dimensions` into ordinary flag stages, so stage children
reconstruct only the lookahead-compatible side of the extension
partition, while `_v5_extension_stage_audit` still demanded children ==
full raw output. The preserved payload was mathematically valid; only
the auditor was stale. The fix teaches the auditor the partition
accounting (compatible + rejected == full at both the extension and
raw-flag level, children checked against compatible, full counts
exposed as `unconstrained_*`), revives two regression tests broken by
`3219492`, and adds a mixed-partition lookahead regression test.
Soundness of all previously closed profiles: a false lookahead omission
would have produced exactly this audit failure, and only P9666 failed.

Commit `1332a69` (test-only): stop a benchmark CLI test from leaking a
permanent reassignment of the exact-ideal relation-socle boundary into
later tests, which broke a socle test in full-suite runs.

### Commit `379ce68`: stream secondary lookahead extensions per choice

Replaces an all-at-once cache of per-choice extension bases with
on-demand computation. A memory simplification; measurements later
showed this cache was not the P5844 killer (extension rows at these
degrees are about 100 bits wide).

### Commit `7305895`: park profiles whose flag parents exceed a subspace cap

The real P5844 killer, proved by a live faulthandler stack dump on a
local reproduction: a degree-3 parent (around index 5,700 of 143,167)
whose component subspace tier is at least 10^8, so
`gf2_subspaces_inside` exhausts the 44 GiB guard while materializing
the choice list (`SystemError: error return without exception set`
from the failed C-level allocation, twice, deterministically). The
closed-form tier size is known before enumeration, so the stage now
refuses exactly: `gf2_bipartite_flag_orbit_stage` gained
`max_parent_subspace_choices`, raising
`GF2BipartiteOrdinaryStageWorkLimitExceeded` when a parent's extension
product or either component tier exceeds the cap, and
`analyze_profile_presentations` parks the profile with an honest
`homogeneous-flag-parent-work-cap` record. The component-tier clause
covers zero-product parents invisible to the stage-wide estimate cap.
CLI: `--homogeneous-extensions-per-stage`; production cap 50,000,000.
One-time migration: the run-dir `manifest.json` limits were updated to
match, since resume validation requires limits equality.

Outcome: P5844 parked in 0.2 s at its degree-2 target-aware quadratic
stage ("factorized-subspace-choice count 53,743,987 exceeds cap
50,000,000") and the campaign continued immediately. P5844 is parked,
not closed. Closing it needs either a higher cap plus wall-time (its
degree-2 stage is doable; the degree-3 mega-tier parent is not) or
theory: exact compatible-choice counting for tensor-form extension
intersections, a candidate future claim.

## Measured effect

Before (old code, from pre-restart logs):

- `D36-S043-(2,5)-P5844` degree-3 stage: 35,904 s in
  ordinary-subspace-generation alone; five OOM kills at ~47 GiB RSS.
- `D36-S042-(2,4)-P9666`: 52,487 s across OOM-killed attempts.
- Restart requeue sweep: 5.3 h.

After (new code):

- Restart requeue sweep D2-D35: 14 min.
- `P9666` retry under the fixed auditor (2026-08-02): closed in
  10,928 s (~3 h 2 m) total at <= 3.5 GB RSS; the
  homogeneous-prefix-cover-audit step passed in 14 ms, versus the
  ~1 h 55 m census-and-recurrence audit tail before the memos and the
  false CampaignOperationalError before the auditor fix.
- Audit census portion with the memo: 32 orbits in 37 s (was ~13 min).
- `P5844` degree-3 with the prune (reproduction): about 5,700 parents
  in roughly 40 minutes at flat ~2 GB RSS (lookahead loops around 10^4
  tests/s), before the mega-tier parent.
- `P5844` under the cap: parked in 0.2 s; campaign continued.

## Scope and caveats

- The prune and the cap are conservative and exact: the prune only
  skips parents proved to have zero compatible children; the cap only
  parks, never closes. Any profile parked by the cap is recorded with
  the exact refusing count and can be re-attempted later.
- Final stages (no `required_next_dimensions`) are never pruned but are
  capped like any other ordinary stage.
- Deferred: exact compatible-only enumeration for mega-tier parents
  (needs the tensor-intersection counting theory); numpy vectorization
  of `gf2_subspaces_inside`.
