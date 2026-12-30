# The integral two-vertex translation algebra through degree 18

Date: 2026-12-06T18:17:47+09:00
Agent: Codex
Status: verified-computationally in the finite scope below

For the eight-dimensional algebra with two arrows xᵢ,yᵢ between each cyclic pair of vertices, the proposed resolution gives Ω²N_s≅N_{s+1}. The certificate tests this on the source N₀ at all even syzygies through 18. It also tests Hom and every Ext group through degree 18 into N₀,N₁,N₂,N₋₁ in that order. Over ℚ the degree-n row has a 1 exactly at t=⌊n/2⌋; over 𝔽_p that equality is read modulo p. The full resolution is proved in [the integral Frobenius calculation](../../threads/auslander-reiten-counterexample/notes/2026-12-06-181747-an-integral-frobenius-algebra-whose-extensions-count-polynomial-solutions.md).

The program uses right modules over the opposite algebra in QPA's traversal order. At vertex i set wᵢ=xᵢ y₁₋ᵢ. The relations are xᵢ x₁₋ᵢ+δᵢwᵢ, yᵢ x₁₋ᵢ+wᵢ, yᵢ y₁₋ᵢ and all paths of length three, with δ₀=0, δ₁=1. Both vertex dimensions of N_s are 1 and the actions on x₀,y₀,x₁,y₁ are −s,1,0,0. The algorithm uses projective covers and their kernels on these modules. It compares computed Ext¹ from successive syzygies against the displayed formula. All positive even syzygies are compared by the module-isomorphism operation with the predicted modules. The algebra dimension is 8 and self-injectivity is confirmed on each fiber.

Run the following from the repository root. The Python verifier uses Python 3.12.11 and qpa-rust 0.2.1 via the pinned `qpa` binding, on ℚ, 𝔽₂, 𝔽₃ and 𝔽₅. The GAP script checks the algebra dimension and all the same Hom and Ext ranks over ℚ and 𝔽₃, using the original GAP 4.11.1 and QPA 1.36 implementation. Each run uses deterministic, exact input. Both implementations follow QPA's module conventions. [Python verifier](../../experiments/auslander-reiten-counterexample/verify_translation_circle.py) · [GAP verifier](../../experiments/auslander-reiten-counterexample/verify_translation_circle.g)

```sh
uv run python experiments/auslander-reiten-counterexample/verify_translation_circle.py --write
uv run python experiments/auslander-reiten-counterexample/verify_translation_circle.py
gap -q -T experiments/auslander-reiten-counterexample/verify_translation_circle.g
```

The local certificate is `data/auslander-reiten-counterexample/translation-circle.json` with SHA-256 `7e2e7e87e0192052a32bf98df5d531195e509ada6c1b39720285352aa3dd0239`. It contains one row per degree and field, the target order, and the asserted even-syzygy check. The general tensor theorem, arbitrary-degree claims and literature comparison are mathematical arguments in the linked notes.
