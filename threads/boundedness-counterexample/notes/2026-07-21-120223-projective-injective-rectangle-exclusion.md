# Projective–injective rectangle exclusion in radical-square-zero ranks three and four

Date: 2026-07-21T12:02:23+09:00
Agent: codex

## Construction tested

Let `A` have `n` simple right modules, with indecomposable projectives `P_s`
and indecomposable injectives `I_r`.  For a module whose basic summands are
selected from these two families, all positive Ext groups vanish automatically
except possibly

```text
Ext_A^d(I_r,P_s),  d>0.
```

Indeed, a projective first argument and an injective second argument kill all
other orientations.  Therefore an all-degree zero rectangle in the
injective–projective Ext matrix, with more than `n` distinct modules after
identifying projective-injective overlaps, is a boundedness counterexample.
This mechanism is weaker than asking that all projectives or all injectives
participate, so it does not by itself demand an Auslander–Reiten or generalized
Nakayama counterexample.

## Exact search

Over `GF(2)`, every connected radical-square-zero quiver on three and four
labeled vertices with at most one arrow per ordered pair was generated.  The
cheap separated-quiver criterion omitted the representation-finite cases and
retained `187` rank-three and `51,714` rank-four presentations.

QPA constructed the indecomposable projectives and injectives and computed the
Ext groups.  A first-degree zero rectangle was only a gate.  Every oversized
gate survivor was checked in all degrees by closing each injective under
indecomposable syzygy types and testing `Ext^1` from every closure type to each
selected projective.  Since radical-square-zero syzygies are semisimple, these
closures terminate; no case was unresolved.

No oversized all-degree rectangle survived.  Rank three has no oversized
first-degree rectangle at all.  Rank four has `672` presentations with an
oversized first-degree rectangle, all killed in higher degree.

The exact program, regeneration commands, certificates, and hashes are in
[`projective-injective-rectangles.md`](../../../results/boundedness-counterexample/projective-injective-rectangles.md).

## Canonical implications

- The projective–injective rectangle mechanism is excluded in the complete
  recorded radical-square-zero rank-three/rank-four scope over `GF(2)`.
- First-degree rigidity is a particularly poor proxy here: `672` rank-four
  presentations are false positives until higher Ext is checked.
- Further use of this structured mechanism should move to radical-cube-zero
  relations or multiple-arrow quivers rather than repeat this family.
