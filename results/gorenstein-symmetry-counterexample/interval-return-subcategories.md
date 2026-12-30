# The seven-object return subcategories over ℚ

On 2026-12-02 Codex finite_side computed the Hom compositions in the rational five-vertex algebra R of dimension 336, using qpa-rust 0.2.1. The canonical travel-order presentation describes Rᵒᵖ. Dualizing the fourth left s-interval gives an ordinary right R-module, with kernel K in its projective cover. The seven rows are maps from each of the five right projectives, the right simple S₄ and K, in that order. The map and dimension calculations are deterministic. The note gives the rank inequalities and the complete dimension bounds before enumeration. [Construction and integer reduction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-030031-no-injective-return-from-the-fourth-interval-syzygy-to-its-cover.md).

The matrix for the 521-dimensional algebra has determinant one and exceptional row (−3,−15,−30,−30,−12) on the old columns of C⁻¹Cᵀ. For all subcategories under consideration, 1,086 nonsingular integer patterns meet the preliminary arithmetic conditions. The four composition restrictions leave 643, 444, 354 and zero. No singular boundary pair passes the common-kernel condition. These calculations exclude finite left regular dimension for every subcategory in the statement. The exact QPA computations use rational coefficients. The final Schur complements and divisibility tests use integer arithmetic. All integer matrices in the latter test are two-by-two or involve five old vertices; the stated entry bounds put the intermediate products well within signed 64-bit range.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_interval_return_subcategories.py --output data/gorenstein-symmetry-counterexample/interval-return-subcategories.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_interval_return_subcategories.py --verify data/gorenstein-symmetry-counterexample/interval-return-subcategories.json
```

The output records the QPA, Python, NumPy and SymPy versions, the chosen basis indices and all comparison data. [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_interval_return_subcategories.py).
