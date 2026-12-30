# Period-two cyclic-hook obstruction after the valid R9/R10 filters

Date: 2026-07-12 JST

Script:
`experiments/op-invariance/cyclic_hook_law_constrained_check.py`

Command, from repository root:

```text
bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py --through-r10
```

Conventions: four labelled vertices; arrows are AR-quiver arrows; `Pi` is
the internal projective marking; `t` records internal tau values.  The
checker imposes R1--R8, applies Lemma X' only to partner orbits whose period
is not two, and applies R10 only when the extra middle is nonprojective, as
required by the proved statements.

Exact result:

```text
constrained rooted cyclic patterns checked: 5068;
non-terminating excluded (R8): 48;
violations: 24
violation isomorphism classes: 1
non-(B) multi-hook patterns: 0
```

The 24 violations are the 24 relabellings of the single canonical pattern
in `data/op-invariance/cyclic_hook_r2_obstruction_v1.json`.  In intrinsic
labels it is

```text
tau u=u, tau v=w, tau w=v,
u<->v, u<->w, v->P->w, P projective.
```

It is rooted, has no marked hook, and the ladder of `v` is
`v, u, v, 0`; hence it is killed.  R10 is inapplicable because no member
of the pattern has tau equal to `P`.  This is an abstract constrained
pattern, not a certified AR quiver of an algebra.

The later depth-one argument recorded in
`2026-07-12-2156-codex-period2-depthone-exclusion.md` proves the additional
constraint R11 and excludes this abstract pattern from actual finite AR
quivers.  The `--through-r10` switch deliberately stops immediately before
that final filter, so this intermediate audit remains reproducible.
