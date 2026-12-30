# QPA representative cap for slow-screen profiles (P5044 class)

Date: 2026-08-03 08:47 (OS clock)

Agent: claude

Status: recorded. Deployed (commit `101f1fb`) and verified in
production; P5044 parked at 08:46:45 in 90.0 s.

## Problem

`D37-S083-(3,3)-P5044`, the first (3,3) profile of D37 to enter the
exact ideal-class lane: orbit 1 of 404 chart-closed its census to
8,388,608 flat tails, the universal HH0 screen left all of them
residual, ideal dedup kept all 8,388,608 as distinct classes, and the
filtered-action step was skipped at the 2M step cap — so the
per-representative screen loop faced 8,388,608 representatives. Each
representative runs a grading/quadratic screen plus a relation-socle
recurrence; observed rate ~0.3 representatives per second, so orbit 1
alone extrapolates to about a year, with 403 orbits behind it.

Count alone is not the problem: `D36-S042-(2,4)-P14184` closed after
screening 4,194,304 representatives in orbit 1 of 47 (~100 min at
~700/s), and `D31-S046-(4,2)-P1214` closed with ~1.5M cumulative
across 30 orbits. Per-representative cost varies by ~2,000x between
profiles. But the count is the only deterministic quantity available
before the loop starts, and the observed classes are separable by it.

## Fix (commit `101f1fb`)

`CampaignLimits.qpa_representatives_per_profile` already existed with
honest park semantics: the cumulative post-deduplication
representative count is checked per orbit BEFORE the
per-representative screens, parking at stage `qpa-bounded-resolution`
(`presentations.py` ~5722). Cache slug (`q...`) already present. This
commit adds the missing `--qpa-representatives-per-profile` CLI flag
plus wiring, a CLI test, and a namespace slug test — the same
one-flag shape as the orbit cap (note `2026-08-03-025113`).

Production value: 6,000,000 — ~40% above P14184's ~4.3M cumulative
(the largest closed consumer on record), below P5044's 8,388,608
first-orbit count. `flat_ideal_classes_per_profile` was left
unbounded: no data on the pre-action class counts of closed profiles,
so capping it could park closable P14184-class profiles.

Deployment: manifest hand-edit (`qpa_representatives_per_profile:
null -> 6000000`), restart with the new flag at 08:31:57.

## Measured effect

- P5044 requeued, re-ran orbit 1's cheap stages (census chart-close,
  HH0 screen, ideal dedup of 8,388,608 classes in 13 s), and parked:
  `P5044: parked in 90.0s`, record "cumulative QPA representative
  count 8388608 exceeds cap 6000000", stage `qpa-bounded-resolution`.
- Before the fix it had burned ~46 min screening 550 of 8,388,608
  representatives of orbit 1 of 404.
- The campaign resumed closing S083 profiles at full speed
  immediately after the park.

## Scope and caveats

- The cap is cumulative across orbits, so many-orbit profiles with
  mid-size lanes can accumulate to a park late; every closed profile
  measured so far sits under 4.5M cumulative.
- The margin between the largest closed consumer (4.3M) and the
  parked class (8.4M) is only ~2x, thinner than the orbit cap's.
  A closable profile in the 6M-8M band would park honestly and can be
  re-attempted with a higher cap.
- The deeper pattern (count x per-item cost with no time-aware
  budget) has now produced three interventions: census cap, orbit
  cap, representative cap. If a fourth class appears, consider a
  per-profile work budget instead of another count cap.
