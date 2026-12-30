# The marked dimension after two Nakayama translates

Date: 2026-12-05T13:46:54+09:00
Agent: Codex

For the 27,649-dimensional rational algebra, the 41-by-41 Cartan matrix C has a 40-by-40 unmarked principal block C_Γ. The rows s₁,s₂,s₃ give the marked dimensions of an unmarked perfect complex and its next two Nakayama translates. The [one-arrow proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-05-134654-both-regular-dimensions-for-every-faithful-scalar-one-arrow-completion.md) needs the identity s₁+s₃=s₂+v C_Γᵗ modulo five. The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_scalar_serre_row.py) records v explicitly. Its two integer matrix products first recover s₃ using a covector with denominator twenty. Division is exact over the integers. The program then checks the modular identity in every one of the forty coordinates.

The input is the certified `constructions.5376.cartan` of `data/gorenstein-symmetry-counterexample/schurian-hosts.json`, SHA-256 `ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb`. The [source manifest](schurian-hosts.md) gives its reconstruction command. Rows give the dimensions of right projectives. The isolated last coordinate is the scalar marked vertex. The verifier uses CPython 3.12.11 with standard-library integer arithmetic.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_scalar_serre_row.py
```

The deterministic output from the repository root is `data/gorenstein-symmetry-counterexample/scalar-serre-row.json`, SHA-256 `fa866d25619d7ee890a1ac3071e367a120e9cac819ef491097dfe6fc02aec87d`.
