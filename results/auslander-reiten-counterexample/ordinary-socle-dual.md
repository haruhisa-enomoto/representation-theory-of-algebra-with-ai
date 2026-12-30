# Finite check of the 145-dimensional ordinary algebra and its socle quotient

Date: 2026-12-08
Agent: OpenAI Codex, ordinary sphere computation.

Status: verified-computationally for the two algebras, three fields and listed marks.

The input is the saved 679-dimensional leaf of the [three-window computation](six-vertex-odd-cycle-windows.md). The independently materialized 145-dimensional ordinary Koszul dual D has six vertices, 72 reversed arrows and 601 quadratic quiver relations. The quotient by the two reversed root links in succession adds one monomial relation and has rank 144. The integral coefficient matrix of the original leaf has 67 rows, 668 chronological two-arrow columns, and 161 nonzero entries. Ordering two-arrow words lexicographically by their two arrow names, the first 67 independent columns have determinant −1. This supplies both an integral path basis for the dual and a direct saturation certificate.

The code constructs integer matrices of X_n by eliminating the identity links and link-commutation rows in the Koszul cochains from vertex simples. Multiplication by the two-arrow root path is checked to be minus the inclusion of the final root relation slot. The quotient modules are obtained by deleting this single coordinate at the sink. The output contains the entire integral reversed quiver presentation, the pivot words, and all sparse right-module arrow matrices of X₁,X₂,X₃, of dimensions 69,107,145. Coordinates in its sparse matrices are zero-based and path words are chronological.

The qpa-rust 0.2.1 engine under Python 3.12.11 constructed both algebras and the six marked modules over ℚ, 𝔽₂ and 𝔽₃. Over each field it recovered ranks 145,144 and computed Hom, Ext¹, Ext² on all nine ordered pairs in each chart. On D they have dimensions (1,0,0) for equal marks and (0,0,1) for unequal marks. On D/(u) the corresponding triples are (1,1,0) and (0,0,0). In addition, for each full mark over each field, the groups into the distinguished projective sink simple have dimensions (0,0,1). The finite scope consists of six direct algebra dimensions, 54 direct marked-pair triples, and nine direct triples into the sink. The original-GAP relation-complex oracle, GAP 4.11.1 with QPA 1.36, independently returned both dimensions and the corresponding sink-simple triples for all three heights over 𝔽₂ and 𝔽₃, a total of four dimensions and twelve triples. In its transcript zero is the sink-simple label. These checks concern the six-vertex ordinary input. Sphere cohomology over its tensor quotient and the finite compact adjunction use the separate transfer proof.

The presentation and all inputs are deterministic. The [ordinary sphere theorem](../../threads/auslander-reiten-counterexample/notes/2026-12-08-121706-a-single-ordinary-path-relation-realizes-the-sphere-and-all-its-marks.md) gives the unrestricted argument. From the repository root, with the same original-GAP sidecar as the earlier computation, run

```bash
uv run python tools/research_preflight.py --profile qpa-python
uv run python tools/research_preflight.py --profile qpa-gap
uv run python experiments/auslander-reiten-counterexample/materialize_ordinary_socle_dual.py --input data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json --primes 0 2 3 --heights 1 2 3 --ext --gap --gap-transcript data/auslander-reiten-counterexample/ordinary-socle-dual-gap.txt --write data/auslander-reiten-counterexample/ordinary-socle-dual.json
```

| File | SHA-256 |
| --- | --- |
| materialize_ordinary_socle_dual.py | 2536e9c46789cc8381da7215e10f242ab3717a74a56fddd6ad0aedde6bd003a4 |
| verify_six_vertex_odd_cycle_windows.g, shared oracle | 4de57bd686d439dba3707af751524264da87ef6e1f9b63b8a2188d9dcfe5f968 |
| six-vertex-odd-cycle-windows.json, input | baabf5d7e427092e22cdc35217e8073c5acd5233f0a07d3e6375e2d986fdf5c4 |
| ordinary-socle-dual.json | 35fafa6be9fd9d31559ddf5603c65910e89b51a2d416fbbc0fabc2a1808ac630 |
| ordinary-socle-dual-gap.txt | 9fe85cd366a74d356ccce99b75e49ea59eefb6a62f2c8c2301ad40586e1dc5e4 |
