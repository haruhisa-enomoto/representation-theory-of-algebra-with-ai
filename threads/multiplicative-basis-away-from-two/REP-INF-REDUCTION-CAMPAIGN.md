# Campaign: elementary reductions for every representation-infinite source

Date: 2026-08-31

## Target

Make an exhaustive inventory of every explicitly presented algebra or source
category whose representation-infiniteness is used in the multiplicative-bases
manuscript.  This includes `A1`--`A29`, the four completed-fold algebras
`Lambda1`, `Lambda0`, `LambdaE`, and `LambdaL`, their sources `I01`--`I04`,
and every additional ad hoc hereditary, radical-square-zero, or bound quiver
source occurring in the body.  For every entry, give an exact reduction to a
standard representation-infinite category.  No entry may be omitted because
its reduction is difficult.

## Permitted scope

Permitted reductions include idempotent subalgebras, quotients, combinations
of these operations, radical-square-zero categories with non-Dynkin separated
graph, non-Dynkin hereditary categories, and comparably elementary cleaving
diagrams.  QPA and finite combinatorial searches may be used to discover and
check candidates, but the final witness for each source must have a short
field-independent mathematical verification.

## Completion

The campaign is complete only when the inventory is proved exhaustive and
every entry has a verified elementary reduction.  A computation without a
human-checkable witness, an incomplete inventory, or a result for only some of
the sources is progress rather than completion.  Paper editing is outside this
campaign unless the owner later authorizes it.

## Current progress

The five bound sources which resisted direct corner and quotient reductions
are now settled by explicit exact fully faithful embeddings from hereditary
Euclidean categories.  The shortest checked package is

```text
kDtilde5 -> A4,
kDtilde6 -> A27 ~= A28,
kDtilde4 -> I01,
kAtilde3 -> I02.
```

The audits are recorded in
[`notes/2026-08-31-230554-larger-euclidean-embedding-audit.md`](notes/2026-08-31-230554-larger-euclidean-embedding-audit.md)
and
[`notes/2026-09-01-072935-corrected-i02-affine-cycle-embedding.md`](notes/2026-09-01-072935-corrected-i02-affine-cycle-embedding.md).
In particular, the manuscript presentations `A27` and `A28` are isomorphic.
The owner-facing comparison of the competing proofs and the preferred final
organization are recorded in
[`notes/2026-09-01-080414-preferred-euclidean-reductions.md`](notes/2026-09-01-080414-preferred-euclidean-reductions.md).
The chosen arguments use `Dtilde5` for `A4`, `Dtilde6` for `A27` and hence
`A28`, `Dtilde4` for `I01`, and the corrected bipartite `Atilde3` four-cycle
for `I02`; APR and direct `k[t]` arguments remain unnecessary alternatives.
The remaining campaign work is the exhaustive inventory and consolidation of
the already elementary hereditary and radical-square-zero entries.
