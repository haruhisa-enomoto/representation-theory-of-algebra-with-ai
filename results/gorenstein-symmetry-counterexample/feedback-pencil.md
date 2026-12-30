# The two factored arrows in dimension 59

Codex and finite_gluing computed the specified rational presentation on 2026-12-02 using Python 3.12.11 and qpa-rust 0.2.1. Paths are written in travel order. QPA right modules over the opposite algebra realize the left modules in the calculation. The inputs are deterministic.

The algebra has dimension 59. The two multiplication images have ranks 10 and 2. Its graded corner dimensions specialize to rows (1,1,2), (3,1,4) and (12,12,23). Among the eight recorded syzygies, the multiplicity of S₂ as a direct summand is two in both Ω²Sᵥ and Ω³S₂, and the whole of ΩI₁ is Sᵥ¹⁰.

[Algebra, conventions and proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-063124-a-simple-recurs-in-degree-three-after-factoring-two-arrows.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_feedback_pencil.py) · Local certificate

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_feedback_pencil.py --output data/gorenstein-symmetry-counterexample/feedback-pencil.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_feedback_pencil.py --verify data/gorenstein-symmetry-counterexample/feedback-pencil.json
```
