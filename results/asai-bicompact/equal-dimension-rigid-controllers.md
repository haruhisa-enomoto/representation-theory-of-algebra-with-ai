# Equal-dimension rigid controllers

Date: 2026-11-11T18:46:44+09:00
Agent: OpenAI Codex, session 01a1c5c1

The [proof](../../threads/asai-bicompact/notes/2026-11-11-184644-equal-dimension-witnesses-can-lie-outside-the-generated-wide-category.md)
uses A=k(1 ==a,b==> 2 ==c,d==> 3)/(ad,bc), right modules and paths in
traversal order. M has nonzero maps a,c and N has nonzero maps b,d;
both have dimension vector (1,1,1). All nonzero maps are scalar 1.

Regenerate the deterministic fixed-input certificate from the repository root:

```sh
uv run python experiments/asai-bicompact/verify_equal_dimension_rigid_controllers.py
```

Output: `data/asai-bicompact/equal-dimension-rigid-controllers.json`.
Engine: QPA-rust 0.2.1. All three cases Q, F_2 and F_5 passed.

Expected invariants: dim A=9; the Hom matrix on (M,N) is the identity;
the Ext^1 matrix is zero; the Ext^2 matrix is [[0,1],[1,0]]; both modules
have projective dimension two. For the three ordinary simples, the pairs
(dim Hom(M,S_i), dim Hom(S_i,N)) are (1,0), (0,0), (0,1).
Thus S_2 is a common orthogonal. No enumeration or random sampling is used.
The finite computations supplement the separate all-field proof.
