# All radical-layer generators of the rational 336-dimensional algebra

On 2026-12-02 Codex receiver classified the ordinary endomorphism algebras of G, where G contains all five indecomposable left projectives of R and any subset of their 20 distinct proper radical truncations. The projective Loewy lengths are (3,4,5,6,7). The stored travel-order bound quiver presents Rᵒᵖ, so QPA right modules on that presentation model the stated left modules. Rational module calculations use qpa-rust 0.2.1. The determinant enumeration uses Python integers, checks all divisions are exact and independently checks the inverse against the full Cartan matrix. No random parameters enter the run.

| Omissions | Number | Consequence |
|---|---:|---|
| No adjacent vertices at one length and no consecutive lengths at one vertex | 8,980 | Finite global dimension by relative resolutions |
| Other choices with graded determinant at 3 unequal to 1 | 1,039,036 | Both regular injective dimensions infinite |
| Remaining choices, each triangular with a finite-global-dimension second corner | 560 | Both regular injective dimensions infinite |
| Total | 1,048,576 | All choices classified |

The machine-readable output includes the full graded Hom coefficients, the ordering of the twenty omitted-label bits, the layer matrices for the positive construction, and the split heredity orders for the 560 triangular cases. The old projective socles are supported only at vertex zero, with respective multiplicities 2,10,20,20,8. The determinant argument uses the parity of the coefficients and the composition checks verify the heredity ideals in the residual small categories. [Proof and exact scope](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-030732-regular-dimensions-for-every-radical-layer-generator-of-the-five-vertex-algebra.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_adr_thinnings.py --output data/gorenstein-symmetry-counterexample/adr-thinnings.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_adr_thinnings.py --verify data/gorenstein-symmetry-counterexample/adr-thinnings.json
```

The seed is the [rational five-vertex presentation](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). The JSON records the Python and QPA versions used. [Standalone verifier](../../experiments/gorenstein-symmetry-counterexample/verify_adr_thinnings.py).
