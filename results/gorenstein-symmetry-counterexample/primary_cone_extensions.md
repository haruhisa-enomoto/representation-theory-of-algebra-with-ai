# Hom and degree-one extensions between the eight primary cones

On 2026-12-08 Codex ran the rational computation of the eight primary localization cones in the 651-dimensional ordinary algebra. Rows are sources in the order p01, b01, T, D, K₋, K₊, p12, b12. The Hom dimensions at degree zero and one of all 64 ordered pairs are given in [the eight-cone calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-161101-the-eight-primary-cones-and-their-repeated-scalar-extensions.md). It also proves the consequence for the separated connective specialization.

From the repository root, run

```sh
uv run python experiments/gorenstein-symmetry-counterexample/primary_cone_extensions.py
```

The input is the full chart in `data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json` with SHA-256 `baabf5d7e427092e22cdc35217e8073c5acd5233f0a07d3e6375e2d986fdf5c4`. The [six-vertex window manifest](../auslander-reiten-counterexample/six-vertex-odd-cycle-windows.md) gives its deterministic generation command. The program uses QPA Rust 0.2.1 over the rationals to build the quotient, obtain the canonical basis at every pair of vertices, and multiply all entries of the two differentials in each Hom complex. Exact rational column elimination computes both ranks. Python 3.12.11 and SymPy 1.14.0 give the determinant of the resulting degree polynomial. No random choices enter.

The output `data/gorenstein-symmetry-counterexample/primary_cone_extensions.json` has SHA-256 `96257803541de030a85c09902dd4794cedbf0dd9d26c9eb2af83c08c9bad0386`. The degree-minus-one groups all vanish. Both K labels are isolated scalar factors of the ordinary endomorphisms. Their degree-one diagonal dimensions are four and 86. The determinant is −(t+1)⁵(642t³+1026t²−169t−1).

## Period-two cubic products

For the fourteen arrow objects consisting of these eight marks and the six identity projectives, the relative parities of the eight boundary objects determine which ordinary cubic products reach the quadratic mark K₊. The six identity labels do not contribute. The [cubic calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-163813-nine-scalar-extensions-survive-the-cubic-products-at-every-parity.md) proves the reduction to the seven nonzero ordered pairs of intermediate marks. Run from the same directory with the same input and QPA version:

```sh
uv run python experiments/gorenstein-symmetry-counterexample/primary_cone_extensions.py --ternaries
```

The program takes a rational pivot section of the two-term Hom differential, projects each ternary value to its cokernel, and eliminates the resulting columns exactly. The nonzero component ranks are 6, 12, 31, 55, 8, 10 and 4. Their combined rank is 77 in an 86-dimensional space. The 128 masks record all choices modulo simultaneous shift, with bit i belonging to the ith mark in the listed order, starting at bit zero, and the K₊ bit fixed to zero. Output `data/gorenstein-symmetry-counterexample/primary_cone_ternaries.json` has SHA-256 `cc8a00327f451763a533dd59780b2c3e15454a1cc23a85c01b6ddc336df70ea8`.
