# QPA-certified copoints of radical-square-zero residual cores

Date: 2026-07-10

## Method

QPA computes canonical indecomposables and exact fixed residual cores.  The
Python driver `scripts/python/rad2_core_copoint_qpa.py` caches those bitmasks
and computes maximal avoiders, copoints, unique covers, and cover differences.

## Results

| Case | Indecomposables | Quotient classes | Fixed cores | Copoints | Expected positive roots |
|---|---:|---:|---:|---:|---:|
| A2 rad2 | 3 | 6 | 5 | 3 | 3 |
| A3 linear rad2 | 5 | 18 | 13 | 6 | 6 |
| A3 hereditary fork | 6 | 24 | 14 | 6 | 6 |
| D4 rad2 outfork | 8 | 72 | 35 | 9 | 12 (fails) |
| D4 hereditary star | 12 | 192 | 50 | 12 | 12 |
| Transitive triangle rad2 | 9 | 60 | 19 | 9 | - |
| Two-cycle rad2 | 4 | 9 | 7 | 3 | - |
| Loop with two exits rad2 | 11 | 96 | 18 | 7 | - |

The positive-root copoint theorem for linear type A is therefore special to
the serial cap-rescue language.  The D4 outfork is the first branching
counterexample.

## D4 witness

With modules ordered as

```text
S4,S3,S2,M24,M23,M2{3,4},S1,M12,
```

the nine copoint cover differences are

```text
{4,5,6}, {7,8}, {8}, {3,4,5,6}, {5,6},
{4,6}, {6}, {2}, {1}.
```

Thus branching consolidates several modules into one copoint root cluster.
This copoint is the unique non-torsion D4 copoint: its overlap with its
residual class is S2, and its cover difference is precisely the full
non-simple top-S2 quotient fiber.  The transitive triangle has the analogous
overlap S2 and one-element cluster `{M(2->3)}`.

## Artifacts

```text
scripts/python/rad2_core_copoint_qpa.py
data/rad2_core_copoint_qpa_cache.json
data/rad2_core_copoint_qpa.json
agents/codex/2026-07-10-1930-rad2-copoint-root-counterexample.md
```
