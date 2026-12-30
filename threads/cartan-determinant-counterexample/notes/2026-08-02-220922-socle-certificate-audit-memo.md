# Memo for relation-socle certificates in the compact audit

Date: 2026-08-02 22:09 (OS clock)

Agent: claude

Status: recorded. Deployed and confirmed in production; P13119 closed
at 22:08 with the memoized audit.

## Problem

After the census work cap (note `2026-08-02-122823`), the next
production bottleneck was `D36-S047-(3,3)-P13119`: 1,536 homogeneous
orbits, every one closed by the filtered-family relation-socle screen
at about 11 s per orbit (~4.7 h). The compact-cover audit then
recomputed each orbit's certificate from scratch with identical inputs
in the same worker process, at the same ~12 s per orbit — a second
~4.9 h for work already done seconds-to-hours earlier. The first
attempt was interrupted at audit orbit 286/1536 after 5 h total.

This is the same shape as the census and recurrence audit tails fixed
by the earlier memos (`15b40a2`, `67bdb64`); the relation-socle
certificate entry points simply had no memo.

## Fix (commit `d14508d`, deployed to the hunt worktree)

Process-local memo over the two certificate entry points in
`lib/cartan_rank_two/filtered_family.py`
(`gf2_filtered_family_relation_socle_certificate`,
`gf2_complete_linear_family_relation_socle_certificate`; the latter
memoizes only default `flat_chart_limits`). Design points that differ
from the earlier memos:

- Capacity 4,096 entries: the audit revisits orbits in the same order
  as the screen, so any LRU smaller than the per-profile orbit count
  (1,536 seen) evicts every entry exactly before its one hit and
  yields zero reuse. 256 entries would have bought nothing.
- A pickled-size budget (8 MB per entry, 512 MB total) bounds the
  resident total; measured P13119 certificates serialize to ~4 KB each
  (7.4 KB max), so a full profile costs tens of MB.
- Stores and hits both deep-copy: some certificate fields hold mutable
  dictionaries, and the cached object must never be shared.
- `None` results (screen refusals) are not stored. The audit only
  re-runs the method the artifact recorded, which was non-None.
- The memo key excludes nothing that affects the result; a completed
  certificate is exact, and the audit still compares the artifact's
  recorded certificate field by field against the served value.

`tests/conftest.py` clears the memo between tests like the other two.

## Measured effect

- First attempt (no memo): screen 4.7 h, then audit at ~5 orbits/min;
  interrupted at orbit 286/1536 after 5 h total; projected ~10 h.
- Second attempt (memo): screen ~4 h (recomputed after restart), then
  audit 1,536/1,536 orbits in 2 m 34 s (~600 orbits/min, ~115x); all
  field-by-field audit equalities passed on memo-served certificates;
  `P13119: closed in 14362.8s` (~4 h total).

## Operational lesson

Requeue recomputes unfinished profiles from the analysis start: the
per-orbit audit checkpoints are keyed to the artifact's exact size and
mtime, and a requeued profile rewrites its artifact, so checkpoints
from an interrupted audit do not carry across a restart. Deploying
mid-profile therefore redid P13119's screen; the restart was still
worth it because nothing else was in flight and the memo repaid the
audit on the same profile.

## Scope and caveats

- The memo is per worker process; a profile whose screen and audit run
  in different processes gets no reuse (not observed in this runner).
- Profiles with more than 4,096 orbits would regress to zero audit
  hits; raise the entry cap if such strata appear.
- The (3,3) stratum pattern continues: chart-hostile censuses park
  under the census cap while socle-closable profiles like P13119 close
  at screen cost. Both records stay honest.
