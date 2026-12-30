# Mirror-shift decomposition of the crossed balance

Date: 2026-08-06
Time: 23:55 JST

Script: `experiments/op-conjecture-formalization/mirror_shift_decomposition_test.py`
(plus inline probes recorded here; scope identical to
`outer_local_boundary_index_test.py`: 142 skeletons, 284 sides).

## Target

The remaining crossed obligation, in the surviving-outer-corner form
(`FourVertexSignedStripReduction.lean:319`):

```text
DA(q) + M2c(s) + M3c(s) + RL(s) = DA(s) + M2c(q) + M3c(q) + RL(q)
```

with DA the deep-anchor outer M6 branch, M2c/M3c the unused wall-term
complements, RL the reverse-last stratum.  Mirrored predicates: DA by
anchor statuses (PA: tau u projective; NASB: tau u nonprojective and
tau a projective; DA: both nonprojective), M2c = (M2 wall terms with
projective-injective fourth) minus PA, M3c = (M3 wall terms with
projective-injective fourth and noninjective middle) minus NASB.

## Results, at exactly this scope

- The node-319 identity holds on all 142 aligned pairs with the
  mirrored complements (validates the complement dictionary).
- `DA == DA_clause` on all 284 sides, where `DA_clause` is the
  residual-clause count of the compiled Lean iff
  (`mem_firstPIDeepM6Image_iff` normalized form) — empirical validation
  of the compiled characterization.
- POINTWISE: on all 284 sides the deep witness set equals the mirror
  witness set as sets of labelled pairs; moreover on the refined cell
  (second source nonprojective+noninjective, target noninjective,
  translated target nonprojective, target not tau-fixed) all six clause
  arrows `t->w, w->z, t->z, z->w, z->tau t, w->tau t` are absent in
  every one of the 44 cell elements, and in the 2812 arrow-level
  configurations `(w -> t)` with the same statuses neither `t->w` nor
  `w->tau t` ever occurs.
- Groupwise invariance on all 142 pairs: `DA(q) = DA(s)`,
  `M2c(q)+M3c(q) = M2c(s)+M3c(s)` (the finer M2c<->M3c swap fails on
  12 linear-A cases where an M3c term is self-paired),
  `RL(q) = RL(s)`, and same-side `FR = RL` (both zero throughout).

## Proof mechanism identified (for the Lean formalization)

On the refined cell, with standing arrows `z->t, w->t` and automatic
mesh arrows `tau t->z, tau t->w`:

- `z->w`, `w->z` are excluded unconditionally by the
  no-transitive-triangle lemma against `z->t` resp. `w->t`;
- `t->z`, `z->tau t` are excluded by the projective-two-cycle lemma at
  `z` plus injectivity of the translation and `t != tau t`;
- `t->w  iff  w->tau t`: forward, the two-cycle dichotomy forces
  `tau w = w` (the `tau t = t` branch is excluded), and the two-cycle
  propagation (`arTranslation_two_cycle`) turns `w<->t` into
  `w<->tau t`; backward, the dual (noninjective) propagation turns
  `w<->tau t` into `w<->t`.

Hence deep clauses = mirror clauses pointwise on the cell; with the
compiled unit-1 crossing this gives `DA(q) = DA(s)` with no chain walk
and no periodicity analysis.

## Addendum 2026-08-07: wall-image characterizations (C1/C2)

Probe over the same 142-skeleton suite (284 sides), after fixing the
import path in the test script (`parents[2]`, not `parents[3]`):

- C1: `PA == #(SPN pairs with noninjective target)` on 284/284 sides,
  where SPN = outer pairs with second source projective+noninjective.
- C2: `NASB == #(ITS pairs with noninjective target)` on 284/284
  sides, where ITS = outer pairs with second source
  nonprojective+noninjective and `tau t` projective (two-source).

Hence `M2c = #(SPN, t injective)`, interior `M3c` part =
`#(ITS, t injective)`, and with the compiled status dictionaries the
aligned crossing pairs `M2c(q) ~ SITTP(s)`, `SITTP(q) ~ M2c(s)`,
`ITSc(q) ~ ITSc(s)` — exactly the observed sum invariance and the
failure of the finer swap.

Proof mechanism for C1/C2 (automatic residual clauses):
- SPN: `t = tau t` gives a two-cycle `w <-> t` with `w` projective, so
  `w` injective — contradiction; then `t -> w` and `t -> z` die by the
  projective-two-cycle exclusions and `w -> z` by no-transitive-triangle.
- ITS: `t = tau t` makes `t` projective (two-source dictionary) —
  contradiction; `t -> w` forces `tau w = w`, hence `w <-> tau t` is a
  two-cycle at the projective `tau t`, making `tau t` injective —
  contradicting that translates are noninjective.
