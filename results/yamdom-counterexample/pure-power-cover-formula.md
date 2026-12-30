# Finite checks of the pure-power cover formulas

The [proof](../../threads/yamdom-counterexample/notes/2026-09-25-171708-pure-power-cover-bound-and-sign-correction.md)
gives exact self-Ext formulas over every field. Direct calculation
of the listed module resolutions checks the degree conventions; the universal
theorem does not follow from this finite test.

The source-faithful QPA Python binding, `qpa-rust 0.1.0`, computed right
modules over GF(5), with q=2 and path products in traversal order. For
`R=k<x,y>/(x^s,y^t,yx-qxy)`, the cover group is Z/r, x and y have degrees
d and e, and M is the lift of R/x^a R generated at vertex zero.

| r | s | t | d | e | a | Self-Ext dimensions in degrees 1 through 10 |
|---|---|---|---|---|---|---|
| 1 | 4 | 3 | 0 | 0 | 2 | 6,6,6,6,6,6,6,6,6,6 |
| 2 | 5 | 3 | 1 | 1 | 2 | 3,3,3,3,3,3,3,3,3,3 |
| 3 | 4 | 2 | 1 | 0 | 1 | 0,0,0,0,2,2,0,0,0,0 |
| 3 | 5 | 2 | 1 | 2 | 3 | 1,1,1,1,2,2,1,1,1,1 |
| 4 | 6 | 3 | 1 | 2 | 2 | 1,1,2,2,1,1,2,2,1,1 |
| 4 | 5 | 2 | 2 | 1 | 3 | 1,1,1,1,1,1,1,1,1,1 |
| 4 | 5 | 2 | 1 | 0 | 4 | 0,0,0,0,0,0,2,2,0,0 |
| 3 | 4 | 2 | 0 | 1 | 2 | 2,2,2,2,2,2,2,2,2,2 |

Each computed profile agrees with the theorem. All module kernels, projective
covers, and Hom spaces are calculated by QPA. The predicted formula is
evaluated separately from the constructed resolutions.

Regenerate from the repository root:

```
uv run python experiments/yamdom-counterexample/verify_pure_power_cover_formula.py > data/yamdom-counterexample/pure-power-cover-formula.json
```

The program asserts equality in all 80 groups and records the engine version,
parameters, and profiles in the local, untracked JSON output. No randomness
is used. Run date: 2026-09-25. Agent: /root.
