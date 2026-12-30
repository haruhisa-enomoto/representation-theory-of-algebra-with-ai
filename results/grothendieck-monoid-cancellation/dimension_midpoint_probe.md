# Midpoints in the inherited finite-type GF(2) census

Date: 2026-10-02T17:47:14+09:00
Agent: Codex (Astra, high)
Status: verified-computationally in the stated finite scope

Run from the repository root:

```bash
uv run python experiments/grothendieck-monoid-cancellation/dimension_midpoint_probe.py
```

Backend: Python 3.12.11; exact integer recursion over stored dimension generators (no new module computation).

Scope: 65 algebra sides and 8,652 torsion-free-class/side pairs, inherited from
`data/grothendieck-monoid-cancellation/markov_fiber_census_f2.json`. All 68,665
class/target instances of integral midpoints of two indecomposable dimension
vectors belong to the generated monoid; zero failures. Repeated summands are
allowed. Targets are deduplicated within each class only. This is not a full
normality test, nor a new certification of the source census.

Source data reconstruction and QPA provenance:
`results/grothendieck-monoid-cancellation/markov_fiber_census_f2.md`;
source generator `experiments/grothendieck-monoid-cancellation/markov_fiber_census.py`.

Input SHA-256: `4180142b7610ee4c0e8f63c7049bee4ff0fbf0fd2fe33f3694a5b5fe18f589b7`.

Local untracked output: `data/grothendieck-monoid-cancellation/dimension_midpoint_probe.json`.
Output SHA-256 for this run: `ed11fa6db73e5277a1319bc5cd78923410955f5d61da2cfca562ba0dfbc19987`.
The midpoint output includes runtime, so its hash can change on rerun.

Interpretation and proof: [question dossier](../../threads/grothendieck-monoid-cancellation/notes/2026-10-02-174714-dimension-monoid-holes-and-tame-boundary.md).
