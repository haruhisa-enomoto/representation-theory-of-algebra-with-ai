# Type-A image-closed supersolvability classification

Date: 2026-07-20.

Field-independent source/sink-cover computation, with independent GF(2) regression checks.

## Classification

For any orientation `Q` of `A_n`, `Gamma_h(kQ)` is acyclic, equivalently `L_I(kQ)` is supersolvable, exactly when `n <= 4` or `Q` is equioriented.

The proof uses the five nonconstant `A5` obstruction orbits below, quotient-stem persistence, and A-SORT for the equioriented positive family.

## Orientation census

| n | orientations | acyclic | cyclic |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | 4 | 4 | 0 |
| 4 | 8 | 8 | 0 |
| 5 | 16 | 2 | 14 |
| 6 | 32 | 2 | 30 |
| 7 | 64 | 2 | 62 |
| 8 | 128 | 2 | 126 |

## Minimal bad A5 orbits

`R` means `i -> i+1` and `L` means `i+1 -> i`. Each listed pair is a directed two-cycle; the JSON artifact records both irredundant stems and their private source/sink requirements.

| orientation | cycle | stem for first edge | stem for second edge |
|---|---|---|---|
| `LLLR` | `[2,5] -> [3,5] -> [2,5]` | `{[2,5], [3,4], [4,5]}` | `{[1,5], [2,4], [3,5]}` |
| `LLRL` | `[1,5] -> [2,5] -> [1,5]` | `{[1,5], [2,3], [3,5]}` | `{[1,3], [1,4], [2,5], [4,5]}` |
| `LLRR` | `[1,4] -> [2,4] -> [1,4]` | `{[1,4], [2,3], [3,4]}` | `{[1,3], [1,5], [2,4]}` |
| `LRLR` | `[1,4] -> [1,5] -> [1,4]` | `{[1,3], [1,4], [2,5], [3,5]}` | `{[1,2], [1,5], [2,4]}` |
| `LRRL` | `[1,3] -> [1,5] -> [1,3]` | `{[1,3], [1,4], [2,5], [3,5]}` | `{[1,2], [1,5], [2,3]}` |

## Audits

- `8466` complete subset closure triples through A4 agree with first-principles GF(2).
- All `28` directed cycle edges in the fourteen nonconstant A5 orientations pass direct trace/reject and deletion-minimality checks.
- The source/sink dependency census exhausts all `255` labelled orientations through A8.

## Reproduction

```bash
bash tools/uv-run python experiments/image-closed/li_type_a_supersolvable_classification.py
```
