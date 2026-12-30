# Staged relation-socle scheduling

Date: 2026-07-27T06:01:37+09:00

Agent: Codex

Status: verified-computationally for the stated `GF(2)` benchmark; exact
scheduler composition from Claims 42 and 45

## Question

The automatic module-template harvester made the QPA part of the complete
dimension-23/P25 benchmark cheaper than the presentation screens. Test
whether the expensive part of the exact relation-socle calculation can be
delayed until after a bounded template miss without changing the exhaustive
decision.

## Exact stage split

The existing relation-socle calculation had a natural exact early-return
boundary:

1. test recurrence blocks inside the span of the defining relations;
2. if that section does not close, search the full truncated ideal by
   endpoints.

The maintained API now exposes `complete`, `defining-relation-section`, and
`full-ideal` phases. A positive result from either phase is an unchanged
Claim-42 certificate. A negative phase result has no closing force and is
not stored as nonclosure evidence.

The production order is now

```text
positive grading
  -> quadratic top-socle
  -> defining-relation section
  -> bounded template harvest/replay
  -> full-ideal relation-socle on template misses
  -> former exact QPA fallback
```

A positive target-specific template replay is independently sufficient by
Claim 45, so it may bypass the full-ideal search. Every template miss or cap
continues to the full-ideal phase; every remaining miss continues to the
unchanged QPA fallback. Template worker errors retain the existing
conservative parked behavior.

Fresh production retains each precomputed exact ideal basis and annihilator
in parent-only metadata. Before deferred use it checks the paired relations
and arrow counts directly; no hash is calculated. Supplying only one of the
two exact-ideal values is rejected. Serialized benchmark rows reconstruct
the ideal only if a template residual actually reaches the deferred phase.

## Rejected whole-delay order

Delaying the entire relation-socle calculation was slower. On the complete
1,037-row P25 fixture it exposed all rows to template grouping, created 328
groups, performed 94 harvests and 1,693 replays, and took `39.56 s` internal
versus `34.41 s` for the then-current relation-first runner. Keeping the
cheap defining section first preserves the useful nine-group, 269-row
template lane.

## Complete P25 comparison

Both final runs used:

- fixture `d23-p25-all`;
- field `GF(2)`;
- two simples, Cartan matrix `[[3,4],[7,9]]`, algebra dimension `23`, and
  Loewy length `5`;
- right QPA modules and left-to-right path multiplication;
- the source-faithful QPA Rust port through Python package `qpa 0.1.0`;
- five spawned workers and production batches `[209,60]`;
- one deterministic complete run per mode.

Commands:

```bash
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  pre-deferred-relation-socle --fixture d23-p25-all --workers 5
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  optimized --fixture d23-p25-all --workers 5
```

The exact outcomes agree row for row:

| Outcome | Control | Staged |
|---|---:|---:|
| input representatives | 1,037 | 1,037 |
| defining/full relation-socle closures | 768 | 768 |
| template closures | 269 | 269 |
| harvests / templates / replay attempts | 9 / 20 / 404 | 9 / 20 / 404 |
| deferred full-ideal tests | not applicable | 0 |
| QPA fallbacks | 0 | 0 |

The measured timings were:

| Timing | Complete relation first | Staged | Change |
|---|---:|---:|---:|
| internal total | `27.083 s` | `23.800 s` | `-12.124%` |
| relation-socle stage | `13.809 s` | `10.146 s` | `-26.525%` |
| QPA wall | `7.675 s` | `8.034 s` | `+4.681%` |
| summed QPA worker | `20.287 s` | `22.435 s` | `+10.589%` |
| external wall | `37.30 s` | `34.56 s` | `-7.346%` |

The QPA difference moved against the optimization in this pair; the accepted
end-to-end gain comes from avoiding the full-ideal linear algebra, not from
claiming a QPA speedup. The machine-readable current record is
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.

## Validation

Focused phase, scheduler, production-wiring, cache-reuse, spawned-pool, and
empty-cover tests pass. They include:

- section-positive equality with the former complete certificate;
- a defining-section miss whose full-ideal phase equals the former complete
  radically-adjusted certificate;
- exact-ideal and reconstructing phase agreement;
- ordered template hit, full-ideal hit, QPA fallback, and terminal worker
  error outcomes;
- exact context/payload identity and incomplete-context rejection;
- canonical recording of a deferred Claim-42 closure;
- stale-counter reset during cached-cover reuse; and
- the exact-empty filtered-tail timing path.

The final repository suite reports `356 passed, 18 subtests passed`.

## Canonical implications

- Use the staged order in fresh rank-two presentation hunting.
- Keep `pre-deferred-relation-socle` as the direct current control.
- Preserve the complete relation API for validation and historical controls.
- The next presentation optimization should profile the actual fresh
  defining-section/grading work before changing another stage; serialized
  source reconstruction is not itself a production target.
