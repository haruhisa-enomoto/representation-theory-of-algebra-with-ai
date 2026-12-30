# The v2-transport `P2 -> P1` presentation cell over `GF(4)`

Date: 2026-07-22T18:19:18+09:00
Agent: codex
Status: verified-computationally

The explicit v2-transport pair of dimension vectors `[2,0]` and `[6,2]`
remains indecomposable, self-orthogonal, and mutually all-degree
Ext-orthogonal after scalar extension from `GF(2)` to `GF(4)`.

The `[6,2]` module `M2` has the projective presentation

```text
0 -> P2 -> P1 -> M2 -> 0.
```

Over `GF(4)`, `Hom(P2,P1)` has dimension four.  The exact cell therefore
contains 256 maps.  Of these, 240 are injective and their cokernels form
exactly two isomorphism types, both indecomposable of projective dimension
one and dimension vector `[6,2]`.  One has one-dimensional first self-Ext;
the other is precisely the known `M2` and is rigid.  Hence the entire
field-parameter cell adds no new rigid letter and no third partner.

This does not classify other projective presentations or arbitrary modules
over the `GF(4)` v2-transport algebra.  In particular, it does not close the
parallel campaign's larger native-`GF(4)` third-partner search.

The source-faithful QPA engine was used through the Python API for right
modules: `qpa-rust` 0.1.0, port commit
`9d682f42e2074876430dd9cf5924745a818a9bac`, Rust 1.88.0.

```text
uv run python experiments/boundedness-counterexample/v2-transport-gf4-presentation-cell-python-qpa.py --output data/boundedness-counterexample/v2-transport-gf4-presentation-cell.json
```
