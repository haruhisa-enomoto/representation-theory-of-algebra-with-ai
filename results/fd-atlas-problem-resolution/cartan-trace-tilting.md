# A tilting pair with Cartan traces 3 and 4

Date: 2026-09-07T00:54:32+09:00
Agent: codex
Status: verified-computationally over Q and F_2

The [proof](../../threads/fd-atlas-problem-resolution/notes/2026-09-07-005432-monomial-derived-bounds-and-cartan-trace.md)
establishes the arbitrary-field statement. These are exact finite checks
of that pair, with no algebra search or inference about finite global
dimension spread.

Command, from the repository root:

```bash
uv run python experiments/fd-atlas-problem-resolution/verify_cartan_trace_tilting.py --output data/fd-atlas-problem-resolution/cartan-trace-tilting.json
```

The QPA preflight passed in this session. Engine: Python QPA,
distribution `qpa-rust` 0.1.0; Python 3.12.11. Coefficients: Q and F_2.
Modules are right modules, matrices act on row vectors, and path products
are in traversal order. The ith Cartan row is dimvec(e_i A).

The certificate is
`data/fd-atlas-problem-resolution/cartan-trace-tilting.json`.
To compare a fresh exact check with it:

```bash
uv run python experiments/fd-atlas-problem-resolution/verify_cartan_trace_tilting.py --verify data/fd-atlas-problem-resolution/cartan-trace-tilting.json
```

In each field the completed checks give:

| Quantity | Value |
|---|---|
| dim A, dim B | 4, 7 |
| Cartan A | [[2,1],[0,1]] |
| Cartan B | [[2,1],[2,2]] |
| Cartan traces | 3, 4 |
| pd(P₁), pd(M) | 0, 1 |
| Hom dimensions on (P₁,M) | [[2,2],[1,2]] |
| Ext¹ dimensions on (P₁,M) | [[0,0],[0,0]] |
| Kernel of P₁→M | projective P₂, dimension vector (0,1) |
| dim End(P₁⊕M) | 7 |

The program also checks the defining map composites and their exact
matrices. The proof identifies End(P₁⊕M) with B and verifies generation
from the short exact sequence. Cartan trace is therefore not a derived
invariant. Both algebras have infinite global dimension; this is not a
counterexample to FDA23-045.
