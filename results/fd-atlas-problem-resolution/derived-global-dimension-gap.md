# Endpoint verification for the derived global-dimension gap

Date: 2026-09-06T22:01:49+09:00
Agent: codex

Command, from the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/fd-atlas-problem-resolution/verify_derived_global_dimension_gap.py --out data/fd-atlas-problem-resolution/derived-global-dimension-gap.json
```

Both commands passed. The engine is the QPA Rust port through its Python
binding, package `qpa-rust` 0.1.0. The certificate also records Python's
runtime version. Modules are right modules; paths multiply in traversal
order. All composable mixed-color pairs are relations.

| Algebra | Field | Algebra dimension | Simple projective dimensions | Global dimension |
|---|---|---|---|---|
| Λ((1,2,3,4,5),(1,2,3,4,5)) | Q and F_2 | 25 | (4,3,2,1,0) | 4 |
| Λ((1,2,3,4,5),(5,1,2,3,4)) | Q and F_2 | 25 | (8,7,6,5,4) | 8 |

The verifier checks the last nonzero and first zero projective term for
each simple and agrees with QPA's projective-dimension and
global-dimension routines. The JSON preserves every resolution's term
dimension vectors, presentations, fields and versions.

This certifies the four displayed finite computations. The
[proof note](../../threads/fd-atlas-problem-resolution/notes/2026-09-06-220149-gaps-in-derived-global-dimensions.md)
establishes derived equivalence and excludes odd global dimensions for
every representative of the derived class over C. Those assertions are
not inferred from the finite computation.
