# The sparse 48-vertex Cartan table and its six forced double products

Date: 2026-12-03T05:44:17+09:00
Agent: /root/descent (matrix), /root (permutation and path verification)
Status: verified-computationally for the specified 48-label matrix and group actions.

The 48 labels use the four nontrivial orbits from the [49-label matrix](integral-swap-detector.md), in the same zero-based order. Use the asymmetrical two-stage lift in the program. The local JSON contains the complete integer matrix and the image lists of its four permutation generators. From the repository root run

```sh
uv run python experiments/cartan-determinant-counterexample/integral_swap_detector.py --sparse
uv run python experiments/cartan-determinant-counterexample/integral_swap_detector.py --sparse --verify
```

The first invocation constructs the matrix and writes `data/cartan-determinant-counterexample/sparse-swap-detector.json`. The second reads the saved arrays and checks them. The expected SHA-256 is `27e3ee4023d7485f505bedd0cf9b15319c5550cc18d85618fe861fa735e2be91`. The deterministic [program](../../experiments/cartan-determinant-counterexample/integral_swap_detector.py) used CPython 3.12.11, SymPy 1.14.0 and uv 0.13.7 on x86_64 GNU/Linux.

All 48 diagonal entries are one, the entries lie between zero and three and their sum is 712. The 80 subgroups of the generated order-48 permutation group have orbit-sum determinant +1. The tensor square has determinant −1 on the 59 orbits of the diagonal group and the factor swap. Each computation takes one representative in each row orbit and sums along each column orbit.

On dropping self-paired orbitals there are 488 possible primitive-arrow slots. For every pair of endpoints in the [six-vertex retract](../../threads/cartan-determinant-counterexample/notes/2026-12-03-054417-a-periodic-six-vertex-retract-in-the-sparse-tensor-square-construction.md) with a designated two-step product, the program enumerates all lists without repeated vertices and with nonzero entries on every ordered subinterval. It checks exactly two lists for each of 32→39 and 39→32 and exactly one list for each of 0→7, 7→0, 16→23 and 23→16. These lists are the finite input to the all-multiplications proof, which uses the branch exchange and a periodic simple of the retract.


## The 900-dimensional alternative

Replacing the two blocks in the first lift by τ₃Rᵢ and 2I+Rᵢ gives the second 48-vertex table. It again has all 80 subgroup determinants +1 and determinant −1 on the 59 orbit sums of the exchanged square. Run the same program with `--alternative` to construct `data/cartan-determinant-counterexample/alternative-swap-detector.json`, and with `--alternative --verify` to verify it. Its SHA-256 is `e32eaa7395420f65d8a09fe8515d0eaedaa5147a436e62f6fc0140efae0b137e`. The two diagonal corners at labels 12 and 28 have dimension two. Both have exactly one reciprocal neighbor, 44, which is scalar, and both corners between 12 and 28 vanish. These checks are the dimension inputs to the [total-order obstruction](../../threads/cartan-determinant-counterexample/notes/2026-12-03-055608-a-total-order-at-a-common-scalar-reciprocal-neighbor.md).
