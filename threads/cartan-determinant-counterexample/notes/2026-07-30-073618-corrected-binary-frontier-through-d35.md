# Corrected binary rank-two bound-five frontier through dimension 35

Date: 2026-07-30T07:36:18+09:00

Agent: codex, with a complete artifact audit by an internal agent

Status: verified-computationally

## Exact conclusion

Every split-basic algebra `A` over `GF(2)` with exactly two simple modules,

```text
dim A<=35,   det C(A)=-1,
```

satisfies `gldim(A)>5`.

The corrected exact runner closed every profile in dimensions 31 through 35:

| Dimension | Profiles | Route 1 | Presentation/QPA | Candidate | Parked | Error |
|---:|---:|---:|---:|---:|---:|---:|
| 31 | 20,829 | 20,827 | 2 | 0 | 0 | 0 |
| 32 | 27,507 | 27,478 | 29 | 0 | 0 | 0 |
| 33 | 1,798 | 1,798 | 0 | 0 | 0 | 0 |
| 34 | 42,123 | 42,119 | 4 | 0 | 0 | 0 |
| 35 | 18,167 | 18,164 | 3 | 0 | 0 | 0 |
| **Total** | **110,424** | **110,386** | **38** | **0** | **0** | **0** |

The preceding canonical frontier already covered dimensions at most 30; the
audit preserving that boundary is
[`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Corrected evidence boundary

The accepting checkout used:

```text
profile schema       cartan-campaign-profile-result-v1
Route-1 schema       cartan-campaign-route1-v16
presentation schema  cartan-campaign-presentation-qpa-v19
```

These schemas include the correction that terminal filtered flatness is not,
by itself, a minimal-relation certificate.  The earlier July 29
dimension-35 record used the withdrawn filtered-minimality transfer and
remains refuted.  It is not evidence for this conclusion.

The current run requeued invalidated work.  Its latest invocation then reused
completed, current-schema checkpoints.  A separate complete audit read all
`110,424` profile artifacts, found no malformed file, checked every validation
schema, and confirmed that every census and profile scan is complete with no
candidate, parked case, or operational error.

The run was resumed rather than performed as one uninterrupted invocation.
This does not weaken the finite conclusion: every reused artifact passed its
current validation epoch, and the final complete artifact audit checked every
file.  The live manifest's cumulative reuse counter is not interpreted as a
per-dimension profile count.

## Program, command, and conventions

Exact command:

```bash
bash tools/hunt_cartan.sh \
  --max-algebra-dimension 100 \
  --max-global-dimension 5 \
  --workers 4
```

Software and conventions:

- accepting repository commit:
  `f4de6708aefbbd36765b8f37d51781bdb098bbd1`;
- Python `3.12.11`;
- `qpa-rust 0.1.0` through the Python `qpa` binding;
- `swiglpk 5.0.13` / GLPK `5.0` exact rational LP, followed by
  Z3 `5.0.0` QF_LIA;
- field `GF(2)`;
- QPA right modules;
- left-to-right path multiplication;
- four spawned QPA worker processes;
- no coverage caps.

The `2,000,000` filtered-action-step value is a completion-safe optimization
budget: overflow falls through to slower exact enumeration rather than
parking or discarding a profile.

The ignored preserved evidence is

```text
data/cartan-determinant-counterexample/
  cartan-hunt-gf2-r2-g5-d31-d35-corrected-20260730/
```

It contains a compact certificate plus hard-linked views of the closed five
censuses and all profile certificates.  The normal resume path does not
rewrite closed dimensions, but physical write-protection is not claimed.
The live manifest and the still-running dimension-36 directory were not
linked.

The full computational manifest is
[`rank-two-gf2-gldim5-through-dimension35-corrected.md`](../../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension35-corrected.md).

## Canonical implications

- Extend the binary part of Claim 18 from algebra dimension 30 through
  algebra dimension 35.
- Keep the old dimension-35 note and result explicitly refuted as historical
  correction evidence.
- Dimension 36 is not part of this claim unless and until its complete
  current-schema run closes.
