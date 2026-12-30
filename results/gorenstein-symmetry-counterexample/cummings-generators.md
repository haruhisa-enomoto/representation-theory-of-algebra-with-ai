# Two mixed generators of the Cummings algebra

For each orientation of the rational 336-dimensional core, the original mixed generator has dimension 1,233 and Cartan determinant 57,695. The generator containing the regular module, its dual and all five inflated old injectives has dimension 2,522 and determinant 21. In each orientation, the reproducible calculation tests all 32 subsets of the inflated old injectives and, with all five included, all 16 subsets of the old simples that have no maps to the core. The Cartan obstruction excludes each selection.

On 2026-12-02 Codex finite_gluing used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. All inputs are deterministic. The calculations use exact rational module maps and integer or rational matrix arithmetic. The input is the five-vertex presentation. The JSON records tool versions. See the [construction and deduction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-040858-both-regular-dimensions-of-the-mixed-cummings-generator-descend-to-the-socle-quotient.md) and the [standalone verifier](../../experiments/gorenstein-symmetry-counterexample/verify_cummings_generators.py).

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_cummings_generators.py --output data/gorenstein-symmetry-counterexample/cummings-generators.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_cummings_generators.py --verify data/gorenstein-symmetry-counterexample/cummings-generators.json
```
