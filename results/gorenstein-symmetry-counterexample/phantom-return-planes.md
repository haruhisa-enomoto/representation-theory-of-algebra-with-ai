# Rank gap for the unshifted module in the phantom transfer

Date: 2026-12-02T15:48:10+09:00
Agent: point_sets and Codex

The [determinantal calculation](../../experiments/gorenstein-symmetry-counterexample/verify_phantom_return_planes.py) uses the projective differential of the ordinary module E on the 25-dimensional Liu–Shen algebra. Its [input certificate](liu-shen-phantom-seed-maps.md) is generated separately by the command in that manifest. Its [application](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-154810-an-isometric-two-phase-transfer-killing-a-nonzero-complex.md) concerns modules of dimension vector (3,2,1) over any characteristic-zero field.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_phantom_return_planes.py > data/gorenstein-symmetry-counterexample/phantom-return-planes.json
```

Python 3.12.11, Singular 4.2.1, exact rational coefficients. The program takes all ten reduced echelon charts for the five-by-two arrow columns, imposes the 6×6 minors of the seven-relation matrix, and computes the generic rank of the 12×20 evaluated coboundary on each minimal prime. The nonempty charts and respective ranks are 01 (10), 02 (9,9,12), 04 (9,9,10), 24 (8), and 34 (8). The sole rank-12 component has ideal (x₂₅,x₂₄−2,x₁₅,x₁₄,x₁₂−1) and consists of one rational point. Every other component has rank at most ten. The program checks these invariants and includes the chart data in the JSON.
