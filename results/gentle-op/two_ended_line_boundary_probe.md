# Two-ended hereditary-line boundary probe

Date: 2026-07-12 08:50 JST

## Scope and conventions

The fixed verifier uses the ORT sorting-word model for hereditary type `A`,
with right modules and quotient closure under `Fac(add C)`.  It checks every
orientation of `A4` and `A5`, then computes the exact symbolic boundary ranks
for the first full-`A3` read-back reversal pair.

## Reproduction

```text
bash tools/uv-run python experiments/gentle-op/two_ended_line_boundary_probe.py
```

Machine-readable expected output:
`data/gentle-op/two_ended_line_boundary_probe.json`.

## Results

- The two-ended first/last-three-entry formula agrees with the ORT closed set
  on all `960` orientation/permutation rows for `A4` and all `11,520` rows for
  `A5`.
- On all-right `A4`, two rank-eight quotient-closed sets have the same full
  end-`A2` states but disagree on the long interval `[1,3]`.  Thus the two
  six-state ends plus the `q`-degree do not retain the repeated `A3` boundary.
- After enlarging each end to the complete 24-state quotient-closed `A3`
  boundary, the `A4` matrices for `RRL` and its read-back opposite `LRR` have
  generic ranks `18` and `8`; the ranks remain `18` and `8` at `q=1`.
  The JSON gives every identical-row class and pivot minors `q^6` and `q^2`,
  which are compact exact row-reduction certificates.

This is a local transfer obstruction, not an OP counterexample.
