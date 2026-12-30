# Characteristic tangent null-homology probe

Date: `2026-07-15T10:18:56+09:00`

Command: `uv run python experiments/op-invariance/characteristic_tangent_null_homology_probe.py`

Conventions: complete unweighted singleton hammocks; tangent divisor is
the negative part of each zero-extended factor-Green mesh defect; leakage
is `T+ - T-`. Signed integral edge currents use boundary `out-in`.

## Fixed-control scan

| control | n | cross pairs | null-homology failures |
|---|---:|---:|---:|
| kx4 | 4 | 0 | 0 |
| A3_rad2 | 5 | 6 | 0 |
| kx5 | 5 | 0 | 0 |
| A3_fork | 6 | 22 | 0 |
| A3_line | 6 | 19 | 0 |
| nak2c3 | 6 | 24 | 0 |
| lollipop_dual | 7 | 50 | 0 |
| A4_line | 10 | 472 | 4 |
| A4_mixed | 10 | 538 | 0 |

The first failure in this ordered stored-control list is equioriented
hereditary A4. Its exact cross pair has

- `B=[1, 2, 4, 6, 8]`, `C=[1, 4, 6, 7, 9]`;
- `D=[2, 8]`, `E=[7, 9]`;
- plus tangents `[0, 1, 0, 0, 0, 0, 1, 0, 1, 0]`;
- minus tangents `[0, 1, 0, 0, 0, 0, 0, 0, 0, 1]`;
- leakage `[0, 0, 0, 0, 0, 0, 1, 0, 1, -1]` and component augmentation `[1]`.

The ambient quiver is connected, so augmentation one rules out even a
signed integral current with this boundary. The characteristic support
matrix is `[[1, 1], [1, 1]]` with matching size `2`;
Hall and cross-rank purity still pass.

The four failing A4 pairs have aggregate leakage
`[0, -2, 0, 0, 0, 0, 2, -2, 2, 0]`, whose component augmentation is
`[0]`. It is therefore a
signed integral boundary. One explicit signed current, recorded as
`[source, target, coefficient]`, is
`[[1, 0, -2], [0, 6, -2], [8, 9, 2], [9, 7, 2]]`. Its negative coefficients
are essential: there is no nonnegative directed current, because the
successor-closed cut
`[4, 5, 6]` has positive
boundary sum `2`.

## Checks

`{'all_controls_exact_translation_incidence': True, 'all_controls_connected': True, 'cross_pair_counts_match': True, 'all_pre_A4_line_controls_null_homologous': True, 'A4_line_has_four_failures': True, 'A4_mixed_has_no_failure': True, 'first_A4_line_leakage': True, 'first_A4_line_augmentation_one': True, 'first_A4_line_Hall_support_K22': True, 'A4_line_failure_aggregate_is_signed_null_homologous': True, 'A4_line_explicit_signed_current': True, 'A4_line_failure_aggregate_fails_nonnegative_cut': True}`
