# Bounded verification of the eventual regular-Ext counterexample

Date: 2026-09-11T02:02:08+09:00
Agent: /root
Status: verified-computationally over Q through Ext degree six

The [symbolic proof](../../threads/homological-implications/notes/2026-09-11-020208-eventual-regular-ext-does-not-detect-injective-dimension.md)
constructs a seven-dimensional algebra with infinite regular injective
dimension and regular-Ext cutoff two. This computation checks its concrete
rational presentation and the first six Ext degrees. The all-degree vanishing
and infinite dimensions are proved in the note, not inferred from this prefix.

The engine is Rust QPA through its Python bindings, package `qpa-rust` 0.1.0.
The session's `qpa` preflight passed. The coefficient field is Q; q=2 and t=1.
We use right modules over Lambda=B^op, equivalently left modules over the
triangular algebra B in the proof. The vertices are ordered `(old,new)`.
There are loops x,y at old and an arrow c from new to old. Paths are multiplied
in traversal order, with relations

    x*x=0, y*y=0, y*x+2*x*y=0, c*x-c*y=0.

The quotient has dimension seven. The two indecomposable right projectives
have dimension vectors `(4,0),(2,1)`; the two indecomposable right injectives
have vectors `(4,2),(0,1)`. Their sum is D(Lambda^op). The regular module's
socle has vector `(2,0)`.

| Degree n | dim Ext^n(D(Lambda^op),Lambda) |
|---|---:|
| 1 | 6 |
| 2 | 3 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |

The two injectives contribute respectively two and one dimensions in degree
two. The first syzygy of their sum has vector `(6,0)`; the subsequent source
syzygies needed for this six-degree check have the same vector.

Generation and verification both completed successfully:

```sh
uv run python experiments/homological-implications/verify_eventual_regular_ext_counterexample.py --output data/homological-implications/eventual-regular-ext-counterexample.json
uv run python experiments/homological-implications/verify_eventual_regular_ext_counterexample.py --verify data/homological-implications/eventual-regular-ext-counterexample.json
```

The saved certificate is
`data/homological-implications/eventual-regular-ext-counterexample.json`.
The verifier checks the fixed presentation, dimensions, socle, Ext values,
and individual degree-two contributions. Its version field is provenance,
not a compatibility gate. No broad search or random choices are involved.

The separate source-discovery output is
`data/homological-implications/li-regular-ext-forward-citations.json`.
It records the completed Semantic Scholar and OpenAlex queries for
arXiv:2608.10049v2, each returning zero citing records. This is bounded
literature-index evidence, not a certification of publication novelty.
