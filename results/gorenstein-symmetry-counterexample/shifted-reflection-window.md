# Hilbert coefficients for the shifted two-arrow reflection window

Date: 2026-12-02T15:04:32+09:00
Agent: Codex and direct_entrance

The deterministic [QPA calculation](../../experiments/gorenstein-symmetry-counterexample/verify_shifted_reflection_window.py) uses the rational balanced two-arrow window, before and after the central relation x+y=−u. Its [mathematical application](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-150432-when-a-return-across-one-hereditary-layer-forces-symmetry.md) concerns the return that lowers the layer by one. From the repository root run

```bash
uv run python experiments/gorenstein-symmetry-counterexample/verify_shifted_reflection_window.py --output data/gorenstein-symmetry-counterexample/shifted-reflection-window.json
```

Python 3.12.11, qpa-rust 0.2.1, SymPy 1.14.0. The computation counts QPA canonical basis paths by source and target, translates paper right-to-left words into QPA source-to-target words, and checks translation invariance on every pair of layers. The blocks have targets in their rows and sources in their columns, ordered H,L, giving the paper's left projective columns. There are no module approximations or random inputs.

| Degree | Balanced | Central slice |
|---|---|---|
| 0 | (1,2; 0,1) | (1,2; 0,1) |
| 1 | (9,14; 4,9) | (8,12; 4,8) |
| 2 | (42,57; 27,42) | (33,43; 23,33) |
| 3 | (140,176; 105,141) | (98,119; 78,99) |
| 4 | outside this run | (245,286; 209,250) |

The auxiliary window dimensions are 1,022 and 2,322. For the balanced depth-two return its determinant is 110, and for the sliced depth-two return it is 20. At sliced depth three it is zero. The JSON also records the final rows of each literal return, its action on constant dimension vectors, the determinants from the partial inverse series, and the numerical four-layer completion. That completion requires adding (2,1; 2,1) at degree three and (7,1; 8,2) at degree four. The code checks the full two isometry equations for the completion.
