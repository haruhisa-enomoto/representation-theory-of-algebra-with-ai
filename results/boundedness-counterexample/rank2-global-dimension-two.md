# Finite checks of the rank-two global-dimension-two Ext formula

Date: 2026-09-05T12:15:27+09:00
Agent: Codex
Status: verified-computationally

The computation checks the first-syzygy decomposition and the formula

```text
Omega M = S_0^{u(M)} direct-sum P_1^{v(M)},
dim Ext^2(M,N) = u(M) dim Ext^1(S_0,N),
Ext^2(M,N)=0 <=> pd M<=1 or id N<=1.
```

The algebras have `p` arrows `a_i:0->1`, `q` arrows `c_j:1->0`, and
relations `c_j*a_i=0`. Products are in traversal order and modules are
right modules. The coefficient field is `GF(2)`. The engine is the
source-faithful QPA Rust port through its Python binding, distribution
`qpa-rust` version `0.1.0`. The session's `qpa` research preflight passed.

Each pool consists of all indecomposable modules through the stated length,
together with every indecomposable projective and injective, deduplicated
by QPA isomorphism tests.

| p | q | Length bound | Bounded census | Enlarged pool | Ordered pairs |
|---|---|---|---|---|---|
| 2 | 2 | 4 | 59 | 61 | 3,721 |
| 3 | 1 | 3 | 31 | 34 | 1,156 |
| 1 | 3 | 3 | 31 | 34 | 1,156 |

All 6,033 ordered checks passed. The program also checks the simple
projective dimensions, projective dimension vectors, every first-syzygy
indecomposable type, and the projective/injective dimension criteria for
each module. It preserves the full Ext-two matrices in the output.

Exact command, from the repository root:

```bash
uv run python experiments/boundedness-counterexample/verify_rank2_global_dimension_two.py --output data/boundedness-counterexample/rank2-global-dimension-two.json
```

Output: `data/boundedness-counterexample/rank2-global-dimension-two.json`.
This is finite verification only. The unrestricted Artin-algebra theorem
is proved in the [proof note](../../threads/boundedness-counterexample/notes/2026-09-05-121527-boundedness-in-rank-two-global-dimension-two.md).
