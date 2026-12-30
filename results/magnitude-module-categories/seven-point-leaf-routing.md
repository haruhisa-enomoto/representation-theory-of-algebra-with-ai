# Seven-point incidence stratum: strict leaf routing and supply probes

Date: 2026-08-31T20:08:41+09:00

## Command

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/generate_poset7_pd_classes.py \
  > data/magnitude-module-categories/poset7-pd-classes.jsonl
uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --poset7 data/magnitude-module-categories/poset7-pd-classes.jsonl \
  --spawn-probe --joint-slack-probe --ownership-probe \
  --output data/magnitude-module-categories/poset7-leaf-routing.json
```

The preflight imported the source-faithful QPA Python binding and passed
its smoke computation.  The runs used the QPA Python package 0.1.0,
`GF(2)`, right modules, left-to-right path composition, and uncapped
knitting.  The generator is deterministic pure Python.

## Scope

All connected posets on seven points, up to isomorphism, whose incidence
algebra passes the repository's positive-definite Tits criterion: 328
classes out of 96,428 transitive relations (62,960 connected, 16,451
positive-definite labeled relations).  Each incidence algebra is expanded
into its rejection-terminal states with the same machinery as the
established 748-state corpus.

## Result

```text
terminal states                              328
full-orbit two-copy matching failures          0
leaf-path two-copy matching failures           0
strict two-copy reserve failures               0
spawning / privacy / ownership failures        0
minimum joint mesh-containing Hall slack       2   (6 states; 3 in 148, 4 in 136)
minimum joint flat Hall slack                  0   (47 states; positive otherwise)
```

The machine-readable output
`data/magnitude-module-categories/poset7-leaf-routing.json` records the
full profiles, including the spawn, ownership, and joint-slack payloads.
The companion full-corpus rerun with the same probes is
`data/magnitude-module-categories/factor-order-supply-probes.json`.

This is finite evidence for Claim 80's strict leaf-routing statement and
the joint cut `(JH)` on a stratum disjoint from the established corpus;
it proves nothing universally.

Interpretation and canonical links are in
[`2026-08-31-200841-seven-point-incidence-stress-stratum.md`](../../threads/magnitude-module-categories/notes/2026-08-31-200841-seven-point-incidence-stress-stratum.md)
and
[`2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md`](../../threads/magnitude-module-categories/notes/2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md).
