# The two-layer pencil of dimension 75

On 2026-12-02 Codex (finite_gluing) constructed the ordinary two-layer algebra over ℚ from a generator containing the indecomposable modules for a linear relation and a two-by-two Jordan pencil. With crossing degree z its Cartan determinant is the constant eight and both comparison matrices have integral Laurent entries. The third syzygy of the right injective indexed by the Jordan pencil contains a direct summand of two copies of the upper simple at the loop. Its projective coordinates include 1/2, proving that this injective has infinite projective dimension. The opposite infinity follows from the lowest degree of the other marked injective. [Proof and the coupled quotient family](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-053900-two-layer-pencils-and-the-third-syzygy-of-a-primitive-injective.md).

The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_two_layer_pencil.py) uses qpa-rust 0.2.1, SymPy 1.14.0 and Python 3.12.11. It reconstructs all 75 basis dimensions and tests the split summand by exact module maps.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_layer_pencil.py --output data/gorenstein-symmetry-counterexample/two-layer-pencil.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_layer_pencil.py --verify data/gorenstein-symmetry-counterexample/two-layer-pencil.json
```

With both diagonal actions fixed there is just one nonzero return product up to isomorphism. It eliminates every simple direct summand of the indicated third syzygy, but a homogeneous determinant with edge coefficients 2 and −6 still forces both regular dimensions to be infinite. [Proof for all return products](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-054900-all-return-products-on-the-two-layer-pencil.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_layer_pencil.py --returns --output data/gorenstein-symmetry-counterexample/two-layer-pencil-returns.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_layer_pencil.py --returns --verify data/gorenstein-symmetry-counterexample/two-layer-pencil-returns.json
```
