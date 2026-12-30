# Primitive dimensions after shifting the full line-bundle triple

Date: 2026-12-02T08:29:30+09:00

At height two with all three bundles shifted by one, the original ordinary algebra has dimension 346. The three Frobenius labels give projective injectives. The two point injectives have projective dimension eight and the three line labels have projective dimension ten in each orientation. Thus both regular injective dimensions are ten.

The native qpa-rust 0.2.1 calculation over ℚ uses simultaneous syzygy of the five proper marks to compute the same approximation lengths with smaller modules. Morphisms composing through the radical of the marked additive category and through projectives determine the minimal right approximation. The record includes the dimensions of every successive kernel and the checks of termination. To test left approximations as right approximations the verifier uses the geometric duality RHom(−,O(2))[2], which transposes the point jets and reverses the geometric automorphism. Its weights in the second presentation are (6,3,2), giving the inverse projective transformation. Under this duality the three line labels are reversed; all three resulting dimensions are ten. [Shift and duality](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-082930-moving-all-three-line-bundles-one-degree.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_shifted_triple.py) · Local certificate

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_shifted_triple.py --output data/gorenstein-symmetry-counterexample/shifted-triple-resolutions.json
```

On the ordinary vector-space duals the direct left computations also give projective dimensions 8,8,10,10,10. Run the same verifier with `--direct-dual --verify data/gorenstein-symmetry-counterexample/direct-dual-triple.json`. Direct dual certificate
