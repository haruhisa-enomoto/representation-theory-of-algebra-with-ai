# Cyclic hook law after the period-two R11 exclusion

Date: 2026-07-12 JST

Script: `experiments/op-invariance/cyclic_hook_law_constrained_check.py`

Command, from repository root:

```text
bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py
```

Conventions: four labelled vertices over an algebraically closed base field;
arrows are induced AR-quiver arrows, `Pi` is the internal projective marking,
and `t` records internal tau values.  Constraints R1--R10 are as documented
in the script.  R11 is the period-two depth-one exclusion proved in
`threads/op-invariance/notes/2026-07-12-2156-codex-period2-depthone-exclusion.md`.

Exact output:

```text
constrained rooted cyclic patterns checked: 5044; non-terminating excluded (R8): 48; violations: 0
violation isomorphism classes: 0
non-(B) multi-hook patterns: 0
```

The single unlabelled period-two pattern surviving through R10 is excluded
by R11, so the constrained cyclic hook-law enumeration has no remaining
violation.  This computation does not address the independent packet
self/fold table or Lemma X''' gates of the corank-four theorem.
