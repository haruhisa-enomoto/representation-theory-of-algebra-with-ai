# Two rational endomorphism algebras of dimension 962

On 2026-12-02 Codex (receiver) constructed two pairs of simultaneous extensions over the rational five-vertex algebra. The verifier checks both surjections and their kernels, the trace of the terminal module, the factorization dimensions, the socle tests and the full Hom matrices. Both Cartan determinants are one. The omitted left simples have projective dimensions (1,1) and (1,3), respectively. The [proof of descent and both regular dimensions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-053800-descent-to-an-idempotent-corner-and-two-algebras-of-dimension-962.md) uses these data. The calculation uses qpa-rust 0.2.1, SymPy 1.14.0 and Python 3.12.11.

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_terminal_interval_pairs.py) from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_terminal_interval_pairs.py --output data/gorenstein-symmetry-counterexample/terminal-interval-pairs.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_terminal_interval_pairs.py --verify data/gorenstein-symmetry-counterexample/terminal-interval-pairs.json
```
