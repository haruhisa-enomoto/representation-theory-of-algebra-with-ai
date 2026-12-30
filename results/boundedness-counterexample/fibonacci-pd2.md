# Fibonacci projective-dimension-two checks

Date: 2026-09-05T12:29:57+09:00
Agent: Codex
Status: verified-computationally

The engine is the source-faithful QPA Rust port through its Python binding,
distribution `qpa-rust` version `0.1.0`. The field is `GF(2)`, modules
are right modules, and path products are in traversal order. The session's
`qpa` research preflight passed.

For `F_n` take arrows `r_i:0->1` for odd `i` and `r_i:1->0` for
even `i`, and relations `r_i*r_j=0` for `i>j` with `i-j` odd. There
is no extra truncation. Put `K=P_0/r_1P_1` and
`N=P_0/(r_1r_2)F_n`.

| n | Algebra dimension | Simple projective dimensions | dim N | dim Ext²(N,N) |
|---|---|---|---|---|
| 3 | 8 | 3, 2 | (1,2) | 1 |
| 4 | 13 | 3, 4 | (3,2) | 1 |
| 5 | 21 | 5, 4 | (3,5) | 4 |
| 6 | 34 | 5, 6 | (8,5) | 4 |
| 7 | 55 | 7, 6 | (8,13) | 12 |
| 8 | 89 | 7, 8 | (21,13) | 12 |

For each row QPA verifies `LL(P_0)=n+1`, `LL(P_1)=n`, injectivity
of `r_1:P_1->P_0`, `pd K=1`, `pd N=2`, and `Omega N=K`.

The separate `F_4` census is exact through module length five, with
102 indecomposables. Adjoining all projectives and injectives gives
104 isomorphism types. Every positive Ext degree is controlled by the
verified global dimension four. Only the two indecomposable projectives
and two indecomposable injectives are self-orthogonal. Their graph has
two disjoint edges and clique number two.

For each projective-dimension-two module in that pool whose top is
`S_0^t`, the program verifies `Omega M=K^u direct-sum P_1^v`,
`u>0`, `u+v<=t`, and `dim Ext^2(M,M)>=u^2`. The output records
the per-module self-Ext profiles, applicable resolution multiplicities,
and all cross profiles between self-orthogonal types.

Exact command, from the repository root:

```bash
uv run python experiments/boundedness-counterexample/verify_fibonacci_pd2.py --output data/boundedness-counterexample/fibonacci-pd2.json
```

Output: `data/boundedness-counterexample/fibonacci-pd2.json`.
The theorem for every `n>=3`, every field, and every module dimension
comes from the [proof note](../../threads/boundedness-counterexample/notes/2026-09-05-122957-fibonacci-algebras-have-no-self-orthogonal-pd2-modules.md),
not from enlarging these finite checks.
