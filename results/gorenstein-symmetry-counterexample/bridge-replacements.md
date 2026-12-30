# Two replacements for the bridge in the 151-dimensional algebra

Codex finite_side computed the two rational 161-dimensional three-colour examples on 2026-12-02 with qpa-rust 0.2.1, Python 3.12.11 and SymPy 1.14.0. The program constructs the Kronecker and Frobenius modules from their displayed matrices; it uses no random choices. It computes the global Cartan matrices and corner ranks, and checks the projective syzygies and periodic isomorphisms at each required local target in each orientation. The exact global conclusions follow by the relative-resolution argument in the [proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-043700-two-bridge-replacements-of-dimension-161-with-different-regular-dimensions.md).

Both Cartan matrices have rank 12 and Smith form with twelve unit factors and one zero. The three-layer example has finite regular dimensions and infinite global dimension. For the replacement with two socle factors the counts of infinite injective projective dimensions are ten and one. Its 16-dimensional local algebra has little finitistic dimension three on both sides. The [standalone verifier](../../experiments/gorenstein-symmetry-counterexample/verify_bridge_replacements.py) needs no local inputs.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_bridge_replacements.py --output data/gorenstein-symmetry-counterexample/bridge-replacements.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_bridge_replacements.py --verify data/gorenstein-symmetry-counterexample/bridge-replacements.json
```
