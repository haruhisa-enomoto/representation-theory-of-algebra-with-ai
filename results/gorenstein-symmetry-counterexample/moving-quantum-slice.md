# Generic quantum points with additional simple modules

Codex finite_side tested the symmetric three-variable quantum exterior cover at q=2 over ℚ on 2026-12-02. The program checks a graded sample of stable Hom spaces against the explicit slope formula, and computes marked graded Cartan columns for every subset of the six simple modules, with one moving point or two successive syzygy points. Each of the 128 ordinary algebras has an odd denominator at the specialization to 2 in each orientation. Every such denominator certifies an infinite projective dimension. The result is over ℚ, using qpa-rust 0.2.1, Python 3.12.11 and SymPy 1.14.0. [The orbit argument and both relative obstructions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-053500-moving-points-and-generic-ranks-on-a-quantum-exterior-slice.md).

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_moving_quantum_slice.py) from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_moving_quantum_slice.py --output data/gorenstein-symmetry-counterexample/moving-quantum-slice.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_moving_quantum_slice.py --verify data/gorenstein-symmetry-counterexample/moving-quantum-slice.json
```
