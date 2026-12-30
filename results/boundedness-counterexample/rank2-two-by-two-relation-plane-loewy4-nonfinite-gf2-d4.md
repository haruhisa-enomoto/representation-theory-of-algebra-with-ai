# Nonfinite paired relation-plane boundary over GF(2)

## Scope

Use the paired quadratic relation-plane stratum of
`boundedness-counterexample:37` on

```text
a,b:v0->v1,    c,d:v1->v0,
```

with all paths of length four killed.  Of its 58 coupled arrow-change
orbits, 42 have nonunit Cartan determinant and therefore infinite global
dimension.

For every one of these 42 representatives, all indecomposable right modules
through total dimension four were enumerated and completed by the
indecomposable projectives and injectives.  Self-orthogonality was accepted
only when the indecomposable syzygy types closed finitely and every resulting
Ext-one test vanished.  The closure limits were 128 types and total syzygy
dimension 2,048.

## Result

The completed lists contain 1,726 indecomposable occurrences.  Exactly 168
are certified self-orthogonal: in each orbit these are precisely the two
projectives and the two injectives.  The other 1,558 occurrences have a
positive self-Ext obstruction.  No closure is unresolved; the largest
closure used nine syzygy types.

Every compatibility graph consists of the projective pair and the injective
pair.  Thus the aggregate has 84 compatible edges, each orbit has maximum
clique two, and there is no rank-two boundedness counterexample in this
scope.

This is an arbitrary-module exclusion only through total dimension four,
with projective/injective completion.  It does not classify larger modules.

## Reproduction

```bash
uv run python experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py \
  --skip-finite-module-search \
  --nonfinite-closure-module-bound 4 \
  --output data/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-nonfinite-gf2-d4.json
```

The run used `qpa-rust` 0.1.0, Rust 1.88.0, `GF(2)`, and right modules.

