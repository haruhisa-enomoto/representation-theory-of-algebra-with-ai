# Graded and mixed returns on the seven-object category

On 2026-12-02 Codex finite_side and /root used rational QPA modules and SymPy rational linear algebra on the five-vertex algebra R. The stored travel-order presentation is Rᵒᵖ. In the ordinary right R-module category the seven objects are the five projectives, the last simple S, and the first syzygy K of the last dual interval. All basis-map indices in the certificate start at zero. The versioned JSON records the chosen generators, their closure dimensions, the old and new degree matrices, and the exact ranks separating the mixed return from the homogeneous one.

The only ambient return degrees are zero and one. Both seven-object examples have dimension 528, ordinary Cartan determinant one, and old entries (1,4,6,4,1) in the S-row of C⁻¹Cᵀ. The homogeneous determinant has coefficients (1,2,2,72,−212,504,−368) in ascending powers. In the mixed example the fixed 26-dimensional return subspace and coordinate-change corrections have joint rank 28, increasing to 29 with the mixed degree-one component. The row from S has top (0,0,0,7,0). Its first syzygy Hom calculation into the five old columns has dimensions (0,0,0,0,1) before extending maps from Af. The two second-syzygy Hom bounds at old vertices 0 and 1 both give (4,20). [Derivation, mixed multiplication and both regular dimensions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-031923-graded-return-maps-and-the-second-extension-in-a-mixed-algebra.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_graded_interval_returns.py --output data/gorenstein-symmetry-counterexample/graded-interval-returns.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_graded_interval_returns.py --verify data/gorenstein-symmetry-counterexample/graded-interval-returns.json
```

The calculation uses qpa-rust 0.2.1 over ℚ and is deterministic. The JSON records the runtime Python, QPA and SymPy versions. [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_graded_interval_returns.py).
