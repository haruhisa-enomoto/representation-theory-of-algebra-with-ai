# Three finite bound quivers and their marked extension groups

Date: 2026-12-08
Agent: OpenAI Codex, finite quiver computation.

Evidence: verified-computationally for the fields, algebras and ordered pairs below.

The ordinary quivers come from the [six-vertex construction](../../threads/auslander-reiten-counterexample/notes/2026-12-08-113442-two-six-vertex-ordinary-quivers-for-the-odd-cycle-charts.md) and the [one-relation square](../../threads/auslander-reiten-counterexample/notes/2026-12-08-115217-one-socle-relation-and-its-exterior-square-produce-the-three-sphere.md). Three presentations have vertices P₀,B₀,P₁,B₁,P₂,B₂. Each arrow advances one layer and each relation combines parallel paths of length two. The common algebra R has 72 arrows, 66 relation rows, and dimension 680. The first full chart sets the two holonomy arrows equal to the two root links. It has 70 arrows, 65 rows, and dimension 651. The second full chart B retains all 72 arrows and imposes just the additional quadratic relation (g₀−t₀)t₁=0. It has 67 rows and dimension 679. The JSON stores all integer arrow endpoints and all path words in every defining relation, as well as the computed field dimensions and cohomology groups.

For each of these three algebras, the QPA Python engine constructed the quotient path algebra and its marked right modules M₁,M₂,M₃. For every ordered pair (i,j) in {1,2,3}² it computed

    (dim Hom(M_i,M_j), dim Ext¹(M_i,M_j), dim Ext²(M_i,M_j)).

The fields were ℚ, 𝔽₂ and 𝔽₃. The three displayed algebra dimensions were recovered in all three fields. The 81 ordered-pair triples were as follows.

| Chart | i=j | i≠j |
| --- | --- | --- |
| Common, dimension 680 | (1,1,0) | (0,0,0) |
| Full, dimension 651 | (1,0,0) | (0,0,1) |
| Single added relation, dimension 679 | (1,0,0) | (0,0,1) |

QPA uses chronological path order and right-module matrices with source rows and target columns. The input odd-permutation construction is expressed on columns before the indicated transpose. Characteristic zero denotes the rational field, and the parameter n is the half-length of the odd cycle of length 2n+1. The direct calculation used `hom_basis_to`, `ext1_dimension`, and `first_syzygy().ext1_dimension` via dimension shifting.

The original GAP/QPA oracle independently calculated all three quiver dimensions over 𝔽₂ and 𝔽₃. It checked the 24 triples from the four ordered pairs (1,1),(2,2),(1,4),(4,1) in each chart over both fields. It formed the full degree 0–2 deformation complex of each marked pair from the saved relation words, verified that its two differentials compose to zero, and computed their exact ranks. The complex computes the indicated groups because every defining relation ends at the terminal layer and there are no paths of length three. This cross-check uses an independent computation of the groups from the same integer presentations and permutation matrices. The direct QPA computations used qpa-rust 0.2.1 on Python 3.12.11. The oracle used GAP 4.11.1 with QPA 1.36.

The finite computation concerns the three small inputs to the construction. General statements about all fields and heights use the algebraic proof. The final compact successor kernel and ordinary counterexample algebra are outside this computation.

## Reproduction

All inputs and height lists are deterministic. From the repository root run

```bash
uv run python tools/research_preflight.py --profile qpa-python
uv run python tools/research_preflight.py --profile qpa-gap
uv run python experiments/auslander-reiten-counterexample/materialize_six_vertex_odd_cycle_windows.py --primes 0 2 3 --heights 1 2 3 --gap --write data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json
uv run python experiments/auslander-reiten-counterexample/materialize_six_vertex_odd_cycle_windows.py --verify-with-gap data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json > data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows-gap.txt
```

`--verify-with-gap` checks its 30 original-GAP results against the saved certificate and prints its version and all 30 lines. The first command with `--gap` generates that certificate from its integral formulas. To restrict the direct calculation, use `--charts common`, `--charts full`, or `--charts socle`; the last selection is the equal-quiver quotient of rank 679.

| File | SHA-256 |
| --- | --- |
| materialize_six_vertex_odd_cycle_windows.py | cec7f1b2591535cc37f025fa6a75b02d8876a90203a4f33a662ba125e714d03c |
| verify_six_vertex_odd_cycle_windows.g | 4de57bd686d439dba3707af751524264da87ef6e1f9b63b8a2188d9dcfe5f968 |
| six-vertex-odd-cycle-windows.json | baabf5d7e427092e22cdc35217e8073c5acd5233f0a07d3e6375e2d986fdf5c4 |
| six-vertex-odd-cycle-windows-gap.txt | 0b9d03b1cd2961379cc977c2fa7436906e24ea176a1306718af6736f7e85d56b |
