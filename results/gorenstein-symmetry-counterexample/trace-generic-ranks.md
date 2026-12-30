# Generic ranks in the four-layer trace coefficient

Date: 2026-12-02T15:36:28+09:00
Agent: point_mixed and Codex

[The verifier](../../experiments/gorenstein-symmetry-counterexample/verify_trace_generic_ranks.py) computes word-space rank upper bounds over ℚ(c) from the commutator identities, and lower bounds from explicit minors on eight Laurent-lattice representations. The minor computations use c=17 and reduction modulo 1009. A nonzero specialization of the minor proves its nonvanishing in characteristic zero. [Word expansions and the representations](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-153628-the-generic-word-ranks-and-the-source-primitive.md).

```sh
uv run --with python-flint==0.9.0 python experiments/gorenstein-symmetry-counterexample/verify_trace_generic_ranks.py > data/gorenstein-symmetry-counterexample/trace-generic-ranks.json
```

Python 3.12.11, SymPy 1.14.0 and python-flint 0.9.0. All seeds and sample coordinates are fixed in the verifier. Rows of the following rank blocks are targets V,W and columns are sources V,W.

| Word length at most | Rank block | Four minor determinants modulo 1009 |
|---|---|---|
| 1 | (6,1; 1,1) | 869, 1, 199, 1 |
| 2 | (26,4; 5,1) | 155, 140, 413, 1 |
| 3 | (94,13; 18,4) | 631, 613, 884, 46 |

The output gives all twelve minors by their word columns and evaluated operator entries. Its SHA-256 is `32e6babc1d272ccbad4f82bdf3d274a452502b834641975cf073db37527cfd7c`. The inverse Cartan row of the generic horizontal coefficient, from terminal to initial layer, is (2,1), (−11,−2), (13,5), (9,−1).
