Date: 2026-07-15T10:45:12+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, hammock-flow, exact-euler-characteristics

# Independent audit: kernel charge and natural weighted-current no-go

## Verdict

The kernel-charge identity and the two hereditary-`A4` weighted-current
obstructions in
`2026-07-15-103700-codex-kernel-charge-conservation-and-a4-weighted-flow-no-go.md`
survive independent audit.

Schmidmeier's audited formula gives

```text
Delta_C e/d_C = mult_C(X)-mult_C(Y)+mult_C(Z).
```

Summing in the indecomposable basis is therefore exactly
`[X]_split-[Y]_split+[Z]_split`.  For a right-exact presentation
`X -u-> Y -> Z -> 0`, the two short exact sequences through `ker u` and
`im u` give its ordinary module-`K_0` image as `[ker u]`.  Applying any
additive dimension function yields the stated scalar kernel charge.  This is
an exact-sequence relation and does not imply incidence null-homology in the
ambient AR graph.

On equioriented hereditary `A3`, the complete full shore defects agree
literally.  On the exact hereditary-`A4` packet they are

```text
q+ = -e1+e2+e5-e6+e9,
q- = -e1+e3+e7+e8.
```

Both have zero module-`K_0` class, but their difference has ordinary AR-basis
augmentation `-1`; connectedness therefore rules out even a signed ambient
edge current.  Since every `d_C=1` in this algebraically closed hereditary
control, division normalization cannot repair it.

Total-dimension weighting gives the augmentation-zero chain

```text
2e2-e3+2e5-3e6-e7-e8+2e9.
```

The recorded signed forest current has exactly this boundary.  However
`{4,5}` is successor-closed and carries boundary sum `+2`, so the exact cut
criterion rules out every nonnegative directed current.  Weighting only the
tangent leakage retains augmentation `+2`.  These checks establish the
claimed no-go only for the natural full-defect/division and additive-dimension
proposals, not for kernel-valued or higher-complex currents.

## Independent regeneration

I reran

```bash
uv run python experiments/op-invariance/characteristic_full_defect_correction_probe.py
```

The projective-top/mesh derivation reproduced the intrinsic `A3` and `A4`
dimension vectors; all full defects, module-`K_0` charges, augmentations, the
signed forest boundary, and the positive cut reproduced.  Every permanent
check returned true.

## Proposed ledger changes

- Admit the normalized full-defect/kernel-charge identity at `proved/agent`,
  independently reproved by codex on 2026-07-15.
- Record the `A4` augmentation obstruction to the natural full-defect AR
  current and the `{4,5}` cut obstruction to its total-dimension-weighted
  nonnegative form.
- Retain Characteristic Hall and kernel-valued/higher-presentation routes as
  open, but require any new construction to supply an actual map from
  exact-sequence relations to cut-compatible unit AR currents.
