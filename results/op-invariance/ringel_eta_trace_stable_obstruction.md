# Ringel eta does not carry the D4 trace family to its column family, even stably

Date: `2026-07-11T21:57:23+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/ringel_eta_trace_stable_obstruction.py`

Conventions: the hereditary D4 algebra and all Hom spaces are computed over
`GF(2)`.  The costable Auslander boundary is
`B = Gamma/Gamma i Gamma`, with right row-trace modules and left column-trace
modules.  Boundary vertices are `(1, 2, 3, 4, 9, 10, 11, 12)`.

## Certified witness

Both trace semilattices have `104` states.  For row mask `224`, namely
`U = (10, 11, 12)`,
the exact minimal-presentation construction gives

```text
dim eta(M_U) = 29
top eta(M_U) = (0, 0, 0, 0, 0, 3, 3, 3)
dim Omega eta(M_U) = 7
Ext1_B(eta(M_U), simples) = (1, 1, 1, 1, 0, 0, 0, 0)
```

The 104 column modules have only `16` distinct
`Ext1(-, simples)` signatures:

```text
(0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0, 0), (0, 0, 0, 2, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0, 0, 0), (0, 0, 2, 0, 0, 0, 0, 0), (0, 0, 2, 2, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0, 0, 0), (0, 1, 0, 1, 0, 0, 0, 0), (0, 1, 1, 0, 0, 0, 0, 0), (0, 1, 1, 1, 0, 0, 0, 0), (0, 2, 0, 0, 0, 0, 0, 0), (0, 2, 0, 2, 0, 0, 0, 0), (0, 2, 2, 0, 0, 0, 0, 0), (0, 2, 2, 2, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0, 0, 0)
```

None equals `(1, 1, 1, 1, 0, 0, 0, 0)`.

## Interpretation

Adding or deleting projective summands does not change
`Ext1_B(-, S_i)`.  Therefore `eta(M_U)` is not stably isomorphic to any
column module, and no arbitrary projective bookkeeping repairs this witness.
This refutes the proposed objectwise use of Ringel's stable duality to match
the universal-image row modules with the column modules.  It does **not**
refute the equality of their cardinalities or an aggregate counting mechanism
that is not induced objectwise by `eta`.
