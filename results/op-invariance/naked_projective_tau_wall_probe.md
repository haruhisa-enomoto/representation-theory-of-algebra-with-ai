# Naked projective tau-wall probe

Command:

```text
uv run python experiments/op-invariance/naked_projective_tau_wall_probe.py
```

The mesh categories and monic right approximations are enumerated over GF(2).
The displayed inward-A3 separation itself is field-independent: the empty
subcategory is always right rejective, while the listed object receives no
nonzero map from the intrinsic plus wall.

| algebra | killed P | old wall | relative wall | intrinsic wall | cut | old visibility | relative visibility | intrinsic visibility | RR |
|---|---:|---|---|---|---|---:|---:|---:|---:|
| A3_fork | 0 | [1, 2] | [1, 2, 5] | [1, 2, 5] | [] | 8 | 12 | 12 | 16 |
| A3_fork | 1 | [0, 2] | [0, 2, 4] | [0, 2, 4] | [] | 12 | 20 | 20 | 20 |
| A3_fork | 2 | [0, 1] | [0, 1, 3] | [0, 1, 3] | [] | 8 | 12 | 12 | 16 |
| A3_line | 0 | [1, 2] | [1, 2] | [1, 2] | [] | 6 | 6 | 6 | 10 |
| A3_line | 1 | [0, 2] | [0, 2, 4] | [0, 2, 4, 5] | [5] | 8 | 12 | 24 | 24 |
| A3_line | 2 | [0, 1] | [0, 1, 5] | [0, 1, 5] | [] | 12 | 18 | 18 | 18 |
| A3_rad2 | 0 | [1, 2] | [1, 2] | [1, 2, 3] | [3] | 6 | 6 | 12 | 12 |
| A3_rad2 | 1 | [0, 2] | [0, 2] | [0, 2, 4] | [4] | 6 | 6 | 12 | 12 |
| A3_rad2 | 2 | [0, 1] | [0, 1, 4] | [0, 1, 4] | [] | 9 | 12 | 12 | 12 |
| A4_line | 0 | [1, 2, 3] | [1, 2, 3] | [1, 2, 3] | [] | 24 | 24 | 24 | 32 |
| A4_line | 1 | [0, 2, 3] | [0, 2, 3, 6] | [0, 2, 3, 6] | [] | 30 | 48 | 48 | 80 |
| A4_line | 2 | [0, 1, 3] | [0, 1, 3, 9] | [0, 1, 3, 8, 9] | [8] | 40 | 72 | 144 | 144 |
| A4_line | 3 | [0, 1, 2] | [0, 1, 2, 8] | [0, 1, 2, 8] | [] | 60 | 96 | 96 | 96 |
| A4_mixed | 0 | [1, 2, 3] | [1, 2, 3, 7] | [1, 2, 3, 7] | [] | 40 | 72 | 72 | 84 |
| A4_mixed | 1 | [0, 2, 3] | [0, 2, 3, 8] | [0, 2, 3, 8] | [] | 60 | 108 | 108 | 108 |
| A4_mixed | 2 | [0, 1, 3] | [0, 1, 3, 5] | [0, 1, 3, 5, 9] | [9] | 20 | 60 | 120 | 160 |
| A4_mixed | 3 | [0, 1, 2] | [0, 1, 2, 9] | [0, 1, 2, 9] | [] | 60 | 96 | 96 | 96 |

Decisive inward-A3 rows:

- killing endpoint P0: intrinsic visibility has 12 subsets, RR has 16;
  object 3 has zero Hom from every intrinsic plus-projective;
- killing endpoint P2 is the dual-shaped plus-side witness: 12 versus 16;
- killing the central simple P1 gives equality, 20 versus 20.

The JSON contains every accepted subset and the independently matched Hom
dimension tables.
