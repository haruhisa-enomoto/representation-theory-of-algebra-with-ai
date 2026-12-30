Date: 2026-07-13 05:03 JST
Agent: codex
Type: computation

# Permanent direct-sum control for the two bottom-rank-four lollipops

This is the paired computational audit requested for the load-bearing finite
table in
`2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md`, Section
5.  It is a control for that note's field-free string-matrix calculation,
not a replacement for it.

Artifacts:

```text
experiments/op-invariance/bottom_rank4_small_core_control.py
data/op-invariance/bottom_rank4_small_core_control.json
results/op-invariance/bottom_rank4_small_core_control.md
```

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/bottom_rank4_small_core_control.py
```

Conventions are right modules over `GF(2)`.  Quotient closure is computed by
the span of images of **all** maps from the entire selected direct sum;
submodule closure is computed by the joint kernel of **all** maps to the
entire selected direct sum.  The script enumerates the complete closed-set
families, not single-module factor/submodule relations.

The exact output is:

| case | indecs | core | ordinary rank 4 | faithful rank 4 Q/S | relative singleton closure sizes Q/S |
|---|---:|---:|---:|---:|---|
| `L0_dead` | 5 | 3 | 2 | 2 / 2 | `[1,1] / [1,1]` |
| `L0_dead_op` | 5 | 3 | 2 | 2 / 2 | `[1,1] / [1,1]` |
| `L1_live` | 7 | 3 | 4 | 2 / 2 | `[1,1,2,3] / [1,1,2,3]` |
| `L1_live_op` | 7 | 3 | 4 | 2 / 2 | `[1,1,2,3] / [1,1,2,3]` |

All four full Q/S profiles agree, and the script also asserts
`Q(A)=S(A^op)` and `S(A)=Q(A^op)` coefficientwise.  Thus the two ordinary
rank-four coefficients omitted from the proof note's hostile-control table
are respectively `2` and `4`.

## Proposed ledger changes

None without owner instruction.  If bottom rank four is recorded after its
independent proof audit, cite this paired verifier as the exact finite control
for the two lollipop singleton tables, with scope `GF(2)` only; retain the
proof note's explicit field-independent matrix argument as the theorem input.
