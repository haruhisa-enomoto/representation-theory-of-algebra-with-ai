# Maps between old injectives and the terminal interval

For the fixed active eight-dimensional interval extension the program constructs its dual syzygy W, computes the outgoing and incoming maps of the injectives and their quotients, and checks all 256 choices of old injectives and reflected endpoints. For extensions of W by the quotient of the injective at vertex one it computes the four pushouts along a basis of the extension space used in the proof. With that injective present, the divisibility check covers all 16 choices of its companions and all positive numbers of distinct rational lines. The quantified statement about lines uses the radical actions and the Schur complement in the proof.

On 2026-12-02 Codex finite_side used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. All inputs are deterministic. The calculations use exact rational module maps and integer or rational matrix arithmetic. The input is the five-vertex presentation. The JSON records tool versions. See the [construction and deduction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-040858-adding-old-injectives-and-extensions-through-their-quotients.md) and the [standalone verifier](../../experiments/gorenstein-symmetry-counterexample/verify_injective_bridges.py).

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_injective_bridges.py --output data/gorenstein-symmetry-counterexample/injective-bridges.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_injective_bridges.py --verify data/gorenstein-symmetry-counterexample/injective-bridges.json
```
