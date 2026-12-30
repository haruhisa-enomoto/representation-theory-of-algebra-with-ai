# Regular dimensions for five directed colours

On 2026-12-02, Codex computed the following finite data over ℚ using Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. The 36-dimensional algebra has two regular dimensions four if every optional parameter is nonzero. For each of the other 31 normalized parameter tuples, both dimensions are infinite. The program resolves the six injectives in the finite case, and verifies a restriction or a split syzygy summand outside the projective lattice for each infinite orientation. Twisting the grading extends the normalized results to all characteristic-zero fields. [Construction and proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-052300-regular-dimensions-in-a-five-colour-pbw-family.md).

Run the deterministic [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_five_colour_bridge.py) from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_five_colour_bridge.py --output data/gorenstein-symmetry-counterexample/five-colour-bridge.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_five_colour_bridge.py --verify data/gorenstein-symmetry-counterexample/five-colour-bridge.json
```
