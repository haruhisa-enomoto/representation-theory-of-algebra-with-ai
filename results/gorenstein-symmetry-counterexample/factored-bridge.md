# A primitive injective after factoring an arrow

The two rational 29-dimensional local presentations check the projective resolutions in the two choices of product. The all-degree statements for the 10,108-dimensional algebras follow separately from the proof in the note.

[Construction and conventions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-071414-factoring-an-old-arrow-changes-an-infinite-injective-to-a-projective.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_factored_bridge.py) · Local certificate

Reproduce from the repository root with Python 3.12 and qpa-rust 0.2.1.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_factored_bridge.py > data/gorenstein-symmetry-counterexample/factored-bridge.json
```
