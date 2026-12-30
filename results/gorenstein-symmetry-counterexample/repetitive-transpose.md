# A two-layer algebra from the transpose of the terminal module

Over ℚ the projective map P₄→P₃ for the transpose of the five-vertex terminal module is monic. Its cokernel has dimension vector (0,0,2,11,12) on the reversed travel quiver. On 2026-12-02 Codex and finite_gluing computed all needed dimensions of maps and the two-layer Cartan determinant (1−z²)^5 using qpa-rust 0.2.1, Python 3.12.11 and SymPy 1.14.0. The algebra has dimension 1,577. The certificate gives the two diagonal Cartan matrices and an entry with a genuine pole in each direction. [The relative resolution and later tensor powers](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-052300-two-repetitive-layers-from-a-generator-of-projective-dimension-one.md).

Use the original source presentation and the [standalone verifier](../../experiments/gorenstein-symmetry-counterexample/verify_repetitive_transpose.py).

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_repetitive_transpose.py --output data/gorenstein-symmetry-counterexample/repetitive-transpose.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_repetitive_transpose.py --verify data/gorenstein-symmetry-counterexample/repetitive-transpose.json
```
