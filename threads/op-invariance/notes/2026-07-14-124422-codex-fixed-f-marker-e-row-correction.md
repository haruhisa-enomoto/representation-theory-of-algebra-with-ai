Date: 2026-07-14T12:44:22+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; global occurrence-to-five-set assembly

# Correction to the E column of the projective-marker table

## 1. Exact correction

In the five-state table of
`2026-07-14-124249-codex-fixed-f-marker-wall-switch-obstruction.md`, the
row `010` incorrectly listed the wall-exit bit `E=[P->z]` as optional.
It is forced to be zero.

Indeed, `010` means

```text
z->v,       tau v=a.
```

Mesh incidence gives `a->z`.  If also `P->z`, then

```text
P->a->z,       with chord P->z,
```

is a forbidden transitive triangle.  Therefore

```text
R_v=1  =>  E=0.                                      (1.1)
```

This uses only a length-two transitive triangle and is unaffected by the
CBHR nonsectional-bypass correction.

## 2. Correct table

On the strict center-safe projective-marker locus, the corrected table is:

| state | `V_i` | `R_v` | marked P-face | second F face rooted at `z` | allowed `E=[P->z]` |
|---|---:|---:|---|---|---|
| `000` | 0 | 0 | persists by marker `M` | no | 0 or 1 |
| `001` | 0 | 0 | persists by marker `M` | yes | 0 only |
| `010` | 0 | 1 | repaired by `R_v` | no | 0 only |
| `100` | 1 | 0 | persists on `M cap V` | no | 0 or 1 |
| `101` | 1 | 0 | persists on `M cap V` | yes | 0 only |

Equivalently, on this marker subsystem,

```text
E=1  =>  R_v=0 and U=[z->a]=0.                       (2.1)
```

Thus `M cap E` has only the `000` and `100` rows, and
`M cap E cap V` remains exactly the `100` row.  The wall-switch
obstruction, its five-state transition graph, the second-F classification,
and the projective degeneration of `F_sus` are unchanged.

## Proposed ledger changes

- Read the marker table in the 12:42 note with the corrected E column above.
- Retain the wall-switch obstruction and next-gate alternatives unchanged.
