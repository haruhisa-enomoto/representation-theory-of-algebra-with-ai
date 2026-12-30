# Chiral source-hammock current discriminator

Script: `experiments/op-invariance/source_hammock_chiral_current_discriminator.py`

Date: `2026-07-17`

Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/source_hammock_chiral_current_discriminator.py`

Scope: every simple injective in the 11 acyclic algebraic AR controls of the fixed 16-case corpus; bounded mechanism discriminator, not a census

Conventions: `x` counts kept old indecomposables; `z` counts kept indecomposables in the simple-composition hammock; `F_Q-F_S=(z-x)C`; closure is tested by exact integer complementary-basis inverse positivity.

| case | n | simple injective | hammock size | min current coefficient | negative terms |
|---|---:|---:|---:|---:|---:|
| `A3_fork` | 6 | 1 | 4 | 1 | 0 |
| `A3_line` | 6 | 2 | 3 | 1 | 0 |
| `A3_rad2` | 5 | 2 | 2 | 1 | 0 |
| `D4_star` | 12 | 1 | 6 | 1 | 0 |
| `D4_star` | 12 | 2 | 6 | 1 | 0 |
| `D4_star` | 12 | 3 | 6 | 1 | 0 |
| `crossing` | 13 | 3 | 4 | 1 | 0 |
| `crossing` | 13 | 4 | 4 | 1 | 0 |
| `comm_square` | 11 | 3 | 5 | 1 | 0 |
| `A4_line` | 10 | 3 | 4 | 1 | 0 |
| `A4_mixed` | 10 | 1 | 6 | 1 | 0 |
| `A4_mixed` | 10 | 3 | 4 | 1 | 0 |
| `A5_zigzag` | 15 | 1 | 8 | 1 | 0 |
| `A5_zigzag` | 15 | 3 | 8 | 1 | 0 |
| `poset_n5_a` | 18 | 3 | 6 | 1 | 0 |
| `poset_n5_a` | 18 | 4 | 7 | -4 | 5 |
| `poset_n5_b` | 19 | 3 | 9 | 1 | 0 |
| `poset_n5_b` | 19 | 4 | 8 | 1 | 0 |

## Verdict

Universal source-hammock current positivity is refuted. The 18-object chiral poset algebra `poset_n5_a`, at simple injective `4`, has five negative current coefficients:

```text
x^8 z^6: -2 (rank 15, tail >= 7)
x^7 z^6: -4 (rank 14, tail >= 7)
x^7 z^5: -2 (rank 13, tail >= 6)
x^6 z^6: -3 (rank 13, tail >= 7)
x^5 z^6: -1 (rank 12, tail >= 7)
```

The same algebra has a second simple injective (`3`) with a nonnegative current, and every one of the eleven acyclic controls has at least one nonnegative source. This leaves an existential good-source theorem as a falsifiable proof target; it does not prove that theorem or OP.

The D4 row at simple injective `1` is asserted equal to the independently stored exact current in `source_hammock_bigraded_current.json`, fixing the Hom/mesh handedness of this verifier.
