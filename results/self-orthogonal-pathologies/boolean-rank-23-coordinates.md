# Coordinates for the characteristic-zero rank-23 Boolean example

Date: 2026-12-05T11:37:11+09:00

Status: verified-computationally for the finite coordinate comparisons and cuts.

The [rank-23 construction](../../threads/self-orthogonal-pathologies/notes/2026-12-05-113711-the-rank-23-boolean-lattice-over-the-rationals-and-complex-numbers.md) places two coefficient diagrams and their glued cells inside 21 Boolean coordinates, then uses two further coordinates to represent them by ordinary modules. Its nine-bit code for 24 distinguished sites preserves and reflects every order comparison. In the first block, 192 of the 512 masks belong to the specified completion, of which 40 have empty old downset. Among the other masks there are 61 distinct residual upsets, each having a least element in every connected component. The last check verifies all 23,409 ordered source and face comparisons.

```sh
uv run experiments/self-orthogonal-pathologies/boolean_rank_23_coordinates.py
```

The finite tests use integer masks. The proof of the infinite family, including the cohomological bound needed to pass to ordinary modules, is in the linked construction. [Replay](../../experiments/self-orthogonal-pathologies/boolean_rank_23_coordinates.py)
