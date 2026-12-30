# Opposite edge modules on a finite outgoing tail

The algebra has a two-cycle q⇄0 and a tail 0→1→⋯→l. All length-two paths vanish. The two-dimensional module Y has its single nonzero arrow 0→q. The opposite arrow is the projective at q. Python QPA computed the following for each length l=1,…,6 over ℚ, 𝔽₂ and 𝔽₃. Each calculation covers degrees zero through 2l+2, including both endpoints.

| l | Algebra dimension | Projective dimension of Y | Positive degrees of Ext(Y,B) |
|---|---|---|---|
| 1 | 6 | 1 | 1 |
| 2 | 8 | 2 | 2 |
| 3 | 10 | 3 | 3 |
| 4 | 12 | 4 | 4 |
| 5 | 14 | 5 | 5 |
| 6 | 16 | 6 | 6 |

Every reported regular group has dimension one. Hom(Y,B) and End(Y) also have dimension one. Positive self-extensions of Y vanish throughout the specified ranges. The new simple S_q has one self-map in each even degree in range and zero in odd degrees. Its products in all degrees and the results for arbitrary length follow from the mathematical proof. The QPA calculation checks vector-space dimensions, projective dimensions, the projective edge and the actual successive simple syzygies of Y.

The computation uses qpa-rust 0.2.1 with row actions on right modules. It builds the bound quivers by their quadratic relations, constructs both edge representations, then calls the engine for Hom, Ext¹, syzygies, projective dimensions and module isomorphisms. The API preflight passed. The full run gave identical bytes on repetition.

```sh
uv run python experiments/auslander-reiten-counterexample/single_arrow_outgoing_tail.py --output data/auslander-reiten-counterexample/single-arrow-outgoing-tail.json
```

The local output is `data/auslander-reiten-counterexample/single-arrow-outgoing-tail.json`, SHA-256 `8f16b919dc212e86d55333cd1a064b79782eff0aea4efea8d38c5bf5155a5736`. The [program](../../experiments/auslander-reiten-counterexample/single_arrow_outgoing_tail.py) contains the comparisons and the declared field and length range.
