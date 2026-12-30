# Integrated corank-four assembly control

- Date: 2026-07-13
- Script: `experiments/op-invariance/corank4_complete_assembly_control.py`
- Data: `data/op-invariance/corank4_complete_assembly_control.json`
- Command: `bash tools/uv-run python experiments/op-invariance/corank4_complete_assembly_control.py`
- Convention: right modules; valuation-one AR mesh; a four-set is deleted; corrected marked hooks require nonprojective middle; `E=-M2-M3+M5+M6`; S is the reversed mesh.
- Scope: every four-subset, both sides, of all 16 fixed genuine AR meshes in `ladder_law_full_verification_v1.json`.

For each side the script independently computes rootedness, the positive-part factor ladder, corrected marked hooks, literal satellite choices, signed E1 channels, and the raw B4 descent formula. It asserts casewise:

```text
good=R-K,       K=W-B,
W=direct satellites=|P|q0+sum E,
B=raw-descent-ptau.
```

| case | n | R | K | good | W | B | q0 | sum E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `A3_fork` | 6 | 9 | 4 | 5 | 4 | 0 | 2 | -2 |
| `A3_line` | 6 | 7 | 2 | 5 | 3 | 1 | 1 | 0 |
| `A3_rad2` | 5 | 3 | 0 | 3 | 0 | 0 | 0 | 0 |
| `D4_star` | 12 | 41 | 18 | 23 | 21 | 3 | 3 | 9 |
| `lollipop_dual` | 7 | 10 | 6 | 4 | 6 | 0 | 2 | 2 |
| `crossing` | 13 | 63 | 14 | 49 | 16 | 2 | 2 | 6 |
| `kx4` | 4 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| `kx5` | 5 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| `nak2c3` | 6 | 5 | 2 | 3 | 2 | 0 | 0 | 2 |
| `loop_two_exits` | 11 | 28 | 15 | 13 | 18 | 3 | 3 | 9 |
| `comm_square` | 11 | 35 | 12 | 23 | 14 | 2 | 2 | 6 |
| `A4_line` | 10 | 29 | 9 | 20 | 11 | 2 | 2 | 3 |
| `A4_mixed` | 10 | 36 | 16 | 20 | 19 | 3 | 3 | 7 |
| `A5_zigzag` | 15 | 75 | 26 | 49 | 30 | 4 | 4 | 10 |
| `poset_n5_a` | 18 | 80 | 26 | 54 | 29 | 3 | 4 | 9 |
| `poset_n5_b` | 19 | 82 | 28 | 54 | 32 | 4 | 4 | 12 |

Every Q row equals its S row in all assembly scalars. Aggregate per side:

```text
R=505, K=178, good=327, W=205, B=27, q0=32, sum E=73.
```

**Verdict:** all integrated identities pass. This is a finite handedness/assembly control, not proof of the structural theorems.
