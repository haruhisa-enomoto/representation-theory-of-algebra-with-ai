# Adjacent subsets in cyclic repetitive corners

On 2026-12-02 Codex checked all 961 pairs of nonempty subsets and 31 possible boundary subsets for each of the rational 336- and 260-dimensional cores. The two graded matrices come from the original rational presentation and its [verified quotient](edge-corestriction.md). The calculation uses exact polynomial arithmetic in SymPy 1.14.0 with Python 3.12.11. Of the 130 and 83 allowed ordered pairs after the first tests, only the 336-dimensional core has a strongly connected component with distinct subsets. Its constant-term tests exclude all 18 distinct edges in those components. [Proof for every period](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-052300-idempotent-corners-of-cyclic-repetitive-algebras-on-the-two-five-vertex-cores.md).

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_repetitive_corner_profiles.py) after generating the faithful-quotient certificate.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_repetitive_corner_profiles.py --output data/gorenstein-symmetry-counterexample/repetitive-corner-profiles.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_repetitive_corner_profiles.py --verify data/gorenstein-symmetry-counterexample/repetitive-corner-profiles.json
```
