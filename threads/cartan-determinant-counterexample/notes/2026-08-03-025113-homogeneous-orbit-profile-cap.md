# Orbit-count cap for mega-cover profiles (P16252 class)

Date: 2026-08-03 02:51 (OS clock; verification section updated after
restart)

Agent: claude

Status: recorded. Deployed (commit `260399c`) and verified in
production; P16252 parked at 03:21:20 in 70.7 s.

## Problem

`D36-S047-(3,3)-P16252` has a homogeneous cover of 152,044 orbits.
Each orbit individually behaves: the universal screen leaves a
residual 2^50-tail family (~1 s), the symbolic socle screen refuses
(~3-5 s), the automatic-line-recurrence screen grinds 6-12 min to a
safe miss, and the filtered-tail census then either chart-closes in
~10-20 min under the 20M work cap or screens millions of flat tails.
Orbits 1-4 averaged roughly 20+ min each. The per-orbit caps (census
work cap, tail caps) all hold — but 152,044 orbits x ~20 min is about
six years. Nothing bounded orbits x per-orbit cost.

Cover construction trace (from the log): degree 2: 180,052 orbits ->
degree 3: 303,124 -> degree 4: 76,968 -> degree 5: 76,968 -> degree
6-9: 152,044. The full cover build took ~26 min; the orbit loop then
started its multi-year crawl.

## Fix (this commit)

`CampaignLimits.homogeneous_orbits_per_profile` already existed with
full park semantics in `analyze_profile_presentations`: after every
cover degree stage, `len(parents) > cap` parks the profile honestly at
stage `homogeneous-cover` with the exact count in the reason
(`presentations.py` ~4209), and a transverse lower-bound pre-check can
park even earlier (~3888). The cache namespace slug (`ho...`) also
already existed. The only missing piece was CLI exposure: this commit
adds `--homogeneous-orbits-per-profile` to `__main__.py` and wires it
into `CampaignLimits`, plus a CLI wiring test and a namespace slug
test.

Production value: 100,000.

- Every profile closed so far sits far below it: the largest closed
  cover seen is P13879 at 41,233 orbits (closed in ~2.5 h on cheap
  screens); no other profile in the current log window printed a
  cover above 76,968 (P16252's own degree-4 narrowing).
- P16252 crosses it at its first cover stage, so it parks minutes
  into the profile instead of running for years. In practice the
  target-aware quadratic pre-check fired before full enumeration
  (see below), making the park even cheaper.

Deployment followed the census-cap playbook: manifest resume
validation requires limits-dict equality, so the run-dir
`manifest.json` was hand-edited once
(`homogeneous_orbits_per_profile: null -> 100000`) and the campaign
restarted with the new flag. Requeue recomputes P16252 from the
analysis start; it re-pays only the ~8 min to the degree-2 cover
stage, then parks. The namespace change (`hou -> ho100000`) cold-
starts the shared cache, which past migrations showed is dominated by
run-dir checkpoints.

## Measured effect

- Campaign restarted 03:11:39; checkpoint reuse reached P16252 at
  ~03:20; `P16252: parked in 70.7s` at 03:21:20.
- Park record (artifact `d36-s047--3-3--p16252.json`): decision
  `parked`, stage `homogeneous-cover`, reason "target-aware quadratic
  output-orbit count 100111 exceeds cap 100000", analysis 61.3 s,
  zero presentation orbits processed. The last flag stage is kind
  `quadratic-hh0-cubic-target-aware-work-cap` with the full prefix
  partition — the target-aware degree-2 pre-check parked the profile
  before the 180,052-orbit raw cover was ever materialized.
- Before the fix the same profile had burned ~1 h 56 min on cover
  construction plus orbits 1-4 (of 152,044) with no end in sight.
- The next profile (P16273) started flag stages immediately after the
  park; the campaign proceeds normally.
- Margin note: the target-aware count 100,111 clears the cap by only
  0.1%. The tightness is coincidence, not tuning; the raw and final
  covers (180,052 / 152,044) clear it comfortably.

## Scope and caveats

- The cap fires on intermediate cover degrees too, and covers are not
  monotone (P16252: 303,124 at degree 3 narrowed to 76,968 at degree
  4). A profile whose intermediate cover tops 100,000 but whose final
  cover is small would park despite being potentially closable. No
  closed profile so far has shown that shape; parks are honest and
  re-attemptable with a higher cap.
- Count alone does not measure cost: a hypothetical 120k-orbit profile
  with P13879-cheap orbits (~275 orbits/min) would close in hours yet
  parks under this cap. If such parks accumulate, the finer lever is a
  per-profile work budget (cumulative census evaluations or wall
  time), which does not currently exist.
- The (3,3) stratum taxonomy now has four honest outcomes: instant
  close, socle-heavy close (~4 h, memo-backed audit), census-cap park
  (minutes), and orbit-cap park (~8 min for the mega-cover class).
