# Corrected binary rank-two global-dimension-five frontier through dimension 35

Date: 2026-07-30T07:36:18+09:00

Agent: codex, with a complete artifact audit by an internal agent

Status: verified-computationally

## Result

Over `GF(2)`, no split-basic two-simple algebra of dimension at most `35`
with Cartan determinant `-1` has global dimension at most five.

The newly validated dimensions are:

| D | Cartan orbits | Labeled Cartans | Arrow states | Profiles | Route 1 | Presentation/QPA |
|---:|---:|---:|---:|---:|---:|---:|
| 31 | 7 | 28 | 72 | 20,829 | 20,827 | 2 |
| 32 | 4 | 14 | 40 | 27,507 | 27,478 | 29 |
| 33 | 5 | 18 | 43 | 1,798 | 1,798 | 0 |
| 34 | 4 | 14 | 77 | 42,123 | 42,119 | 4 |
| 35 | 6 | 22 | 58 | 18,167 | 18,164 | 3 |
| **Total** | **26** | **96** | **290** | **110,424** | **110,386** | **38** |

Every one of the `110,424` profiles is closed.  There are zero candidates,
parked rows, operational errors, incomplete scans, or malformed profile
artifacts.  Together with the independently audited frontier through
dimension 30, this gives the stated contiguous closure.

## Correction boundary

This is a fresh certificate under Route-1 schema `v16` and presentation/QPA
schema `v19`.  The prior result
`rank-two-gf2-gldim5-through-dimension35.md` is explicitly refuted because
it used a withdrawn filtered-minimality transfer.  Its counts and closures
are not reused here.

The current runner invalidated and recomputed affected material before
accepting current-schema checkpoints.  The final invocation was resumptive:
it reused completed D31--D34 checkpoints and 1,217 D35 closures already
accepted by the corrected validation epoch.  A complete independent audit
then read every D31--D35 profile artifact.  Consequently the conclusion
rests on current validated artifacts, not on an assumption that the run was
uninterrupted.

One stale D31 metadata label names the then-current Claim 18 as evidence.
The actual closure method is the generated census, Route 1, presentations,
and QPA recorded in the artifact.  This result does not use that circular
label as evidence.

## Command and software

```bash
bash tools/hunt_cartan.sh \
  --max-algebra-dimension 100 \
  --max-global-dimension 5 \
  --workers 4
```

- Repository commit:
  `f4de6708aefbbd36765b8f37d51781bdb098bbd1`.
- Python: `3.12.11`.
- Algebra/module engine: `qpa-rust 0.1.0` through `import qpa`.
- Route 1: `swiglpk 5.0.13` / GLPK `5.0` exact rational LP, then
  Z3 `5.0.0` QF_LIA.
- Field: `GF(2)`.
- Module side: right.
- Path multiplication: left-to-right.
- QPA workers: four spawned processes.
- Nondeterminism: none.

All coverage caps are null.  The configured
`filtered_action_steps_per_profile=2,000,000` is completion-safe: an overflow
uses the slower exact path and does not truncate coverage.

## Preserved artifacts

Ignored local root:

```text
data/cartan-determinant-counterexample/
  cartan-hunt-gf2-r2-g5-d31-d35-corrected-20260730/
```

It contains:

```text
certificate.json
dimension-31/census.json and profiles/*.json
dimension-32/census.json and profiles/*.json
dimension-33/census.json and profiles/*.json
dimension-34/census.json and profiles/*.json
dimension-35/census.json and profiles/*.json
```

There are `110,429` snapshotted JSON files before the compact certificate:
five censuses and `110,424` profile certificates.  The dimension directories
are hard-linked views of already closed live-run files.  Normal resume does
not rewrite closed dimensions, but the package is not physically
write-protected.  The evolving live manifest, summaries, logs, shared cache,
and dimension-36 work were deliberately excluded.

No hashes are used.  The compact certificate records the exact scope,
counts, schemas, command, software, conventions, cap semantics, and audit
outcome.

The mathematical statement and correction provenance are in
[`2026-07-30-073618-corrected-binary-frontier-through-d35.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-073618-corrected-binary-frontier-through-d35.md).
