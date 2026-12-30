# Exact Hom and Ext for the four adjacent intervals

On 2026-12-02 Codex used qpa-rust 0.2.1 over ℚ on the 336-dimensional five-vertex algebra R. For i=1,…,4 the left module T_i has one-dimensional fibres at i−1 and i with s the identity and all other arrows zero. The canonical travel-order presentation describes Rᵒᵖ, so the right module DT_i is formed by QPA field duality and tested against projectives over the opposite of that presentation. The input and its [original generation record](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) fix all arrows and relations.

Every Hom_R(DT_i,e_jR) has dimension zero, for 1≤i≤4 and 0≤j≤4. The dimensions of Ext¹ from DT_i into the five projectives followed by S₄ are (0,0,0,0,0,0) for i≤3 and (13,41,50,28,6,4) for i=4. The dimensions of Hom_R(S₄,DT_i) are 0,0,0,1. For the syzygy K of DT₄ the matrix below gives Hom dimensions, with rows indicating the source and ordering e₀R,…,e₄R,S₄,K. The dimensions of K are (0,0,2,12,14). The trace pairing on End(K) has rank one.

```
 3   2   0   0   0   0   0
15  13   2   0   0   0   0
30  35  13   2   0   0   2
30  50  35  13   2   0  12
13  30  30  15   3   1  14
 8  20  20  10   2   1  10
43  91  85  41   8   4  41
```

The sum of all entries is 749 and the determinant is 19. Both inverse-transpose products have a nonintegral entry in every column. Their top left entries are −27/19 and −4222/19 in the order C⁻¹Cᵀ, (Cᵀ)⁻¹C. The calculation uses exact rational arithmetic in QPA and SymPy and is deterministic.

Run from the repository root, after generating the source presentation if necessary.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_interval_bridges.py --output data/gorenstein-symmetry-counterexample/interval-bridges.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_interval_bridges.py --verify data/gorenstein-symmetry-counterexample/interval-bridges.json
```

The local JSON records the Python and backend versions, platform, UTC timestamp, source path and all four rows. [Program](../../experiments/gorenstein-symmetry-counterexample/verify_interval_bridges.py).
