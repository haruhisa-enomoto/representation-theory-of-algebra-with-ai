# Auslander boundary-colon/Tor probe

Date: `2026-07-12T00:20:09+09:00`

Script: `experiments/op-invariance/auslander_boundary_colon_probe.py`

Command: `bash tools/uv-run python experiments/op-invariance/auslander_boundary_colon_probe.py`

Conventions: right A-modules over `GF(2)`;
`Gamma=End_A(G)^op`; `Q` is the left annihilator by the
projective-A boundary ideal, and `S` is the right annihilator by the
injective-A boundary ideal. The zero loci are checked only on the
three displayed hereditary controls; their equality is not assumed
or extrapolated beyond them.

| case | dim Gamma | Q zero count | S zero count | full distributions equal? | complement-safe mismatches |
|---|---:|---:|---:|---:|---:|
| A2 | 5 | 6 | 6 | yes | 4 |
| A3_fork | 15 | 24 | 24 | no | 30 |
| D4_center_source | 56 | 192 | 192 | no | 334 |

Exact nullity distributions (`dimension: number of coordinate subsets`):

- `A2` Q: `{0: 6, 1: 2}`
- `A2` S: `{0: 6, 1: 2}`
- `A3_fork` Q: `{0: 24, 1: 18, 2: 16, 3: 4, 5: 2}`
- `A3_fork` S: `{0: 24, 1: 16, 2: 12, 3: 8, 5: 4}`
- `D4_center_source` Q: `{0: 192, 1: 360, 2: 424, 3: 656, 4: 248, 5: 600, 6: 248, 7: 288, 8: 272, 9: 120, 10: 104, 11: 144, 12: 96, 13: 64, 14: 48, 15: 72, 17: 72, 18: 24, 19: 8, 20: 24, 23: 24, 28: 8}`
- `D4_center_source` S: `{0: 192, 1: 392, 2: 572, 3: 726, 4: 398, 5: 432, 6: 208, 7: 168, 8: 254, 9: 174, 10: 62, 11: 162, 12: 138, 13: 8, 14: 42, 15: 108, 17: 24, 18: 6, 19: 16, 20: 6, 23: 6, 28: 2}`

A2 is a false positive: its full nullity distributions agree. They
already differ on the A3 fork and differ strongly on D4, although the
zero counts happen to agree in these known OP controls. Thus grade-two
simple duality does not extend to a nullity-distribution or ordinary
statewise transpose-nullity theorem. The matching zero counts are precisely the
weak-OP datum in these cases, not a consequence established by this run.
The JSON also tests the standard ground-set complement/matroid-dual
shadows. Pointwise complement-safety has mismatches in every case;
the standard nullity-shift expression is not constant even on A2.

