# A filtration of the original bottom row by submodules of the dual first raising module

Date: 2026-11-18T16:56:40+09:00
Agent: Codex /root
Status: verified-computationally over ℚ for R₀=e₀J and D F=D N(V₁,3).

The sixty-dimensional right module R₀ has a five-step filtration whose quotients embed into the 32-dimensional right module D F. Consequently every nonzero submodule of R₀ has a nonzero map to D F. The latter inference uses the first nonzero map on that submodule along the finite filtration. [Application to first products](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-165257-every-nonzero-intermediate-projection-detects-a-first-product-factoring-through-the-bottom-column.md)

| Source dimensions | Hom dimension into D F | Kernel dimensions |
| --- | ---: | --- |
| (2,10,20,20,8) | 3 | (1,5,11,13,6) |
| (1,5,11,13,6) | 3 | (1,5,10,11,5) |
| (1,5,10,11,5) | 2 | (0,0,1,4,3) |
| (0,0,1,4,3) | 2 | (0,0,0,2,2) |
| (0,0,0,2,2) | 1 | (0,0,0,0,0) |

The right row is read in the one-return part of the canonical basis of the full algebra. The target has dimensions (2,8,12,8,2). Its arrow matrices transpose the exterior and Chevalley–Eilenberg actions on the standard two-dimensional sl₂ representation with central scalar three. At each step QPA constructs the first basis map in Hom, its image and its kernel. The program checks the dimension-vector sum for the exact sequence and termination at zero.

The input is the original 336-dimensional rational presentation in `data/openai-homological-counterexample-audit/gamma336-verification.json`, SHA-256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The program reverses the arrows and the order of each relation word to compute with right modules in the paper's word convention. It checks the dimensions 80 and 336 of the old and full algebras. [Source manifest and regeneration command](../openai-homological-counterexample-audit/gamma336-verification.md)

From the repository root run

```sh
uv run python experiments/gorenstein-symmetry-counterexample/check_raising_filtration_and_quadratic_columns.py
```

The deterministic run used qpa-rust 0.2.1 and Python 3.12.11. The two outputs have separate mathematical scopes. The local filtration certificate is `data/gorenstein-symmetry-counterexample/first-raising-row-filtration.json`. It contains the five maps in the successive QPA bases, their image and kernel dimensions, and the script and presentation hashes.
