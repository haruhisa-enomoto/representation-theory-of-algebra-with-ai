# Full signed-defect and intrinsic-weight correction probe

Date: `2026-07-15T10:44:19+09:00`

Command: `uv run python experiments/op-invariance/characteristic_full_defect_correction_probe.py`

The dimension vectors are derived from projective-top equations and
Auslander--Reiten mesh additivity; no fitted weights are used.  Since
the controls are over an algebraically closed field, every `d_C=1`.

## Equioriented hereditary A3

- Full plus defect: `[-1, 0, 1, 1, 0, 1]`.
- Full minus defect: `[-1, 0, 1, 1, 0, 1]`.
- Full difference: `[0, 0, 0, 0, 0, 0]`.
- Plus/minus K0 charges: `[0, 0, 0]` / `[0, 0, 0]`.
- Tangent leakage: `[0, 1, 0, 0, -1, 0]`; total-dimension weighting gives `[0, 2, 0, 0, -2, 0]`.

Thus full source-middle-sink defects cancel exactly on A3.  Weighting
only the tangent leakage doubles its unit path boundary rather than
canonically preserving unit normalization.

## Equioriented hereditary A4 obstruction

- Full plus defect: `[0, -1, 1, 0, 0, 1, -1, 0, 0, 1]`.
- Full minus defect: `[0, -1, 0, 1, 0, 0, 0, 1, 1, 0]`.
- Full difference: `[0, 0, 1, -1, 0, 1, -1, -1, -1, 1]` with augmentation `-1`.
- Plus/minus K0 charges: `[0, 0, 0, 0]` / `[0, 0, 0, 0]`.
- Total-dimension-weighted full difference: `[0, 0, 2, -1, 0, 2, -3, -1, -1, 2]` with augmentation `0`.
- One signed forest current is `[[0, 6, 1], [1, 0, 1], [1, 9, -1], [2, 8, 1], [3, 2, -1], [6, 5, -2], [9, 7, 1]]`.
- Its first positive successor-closed cut is `{'vertices': [4, 5], 'boundary_sum': 2}`.
- Total-dimension-weighted tangent leakage still has augmentation `2`.

The K0/additive-dimension pushforward is conserved, but the unweighted
full defect is not even a signed ambient boundary.  Total-dimension
weighting restores signed augmentation and hence admits the recorded
signed forest current, but the positive closed cut rules out every
nonnegative directed current.

## Checks

`{'A3_intrinsic_dimension_vectors': True, 'A4_intrinsic_dimension_vectors': True, 'algebraically_closed_d_C_normalization_is_trivial': True, 'A3_full_defects_cancel': True, 'A3_shore_K0_charges_vanish': True, 'A3_total_dimension_tangent_doubles_unit_boundary': True, 'A4_full_difference_exact': True, 'A4_full_difference_not_signed_null': True, 'A4_shore_split_augmentations_differ': True, 'A4_shore_K0_charges_vanish': True, 'A4_total_dimension_restores_signed_augmentation': True, 'A4_total_dimension_fails_nonnegative_cut': True, 'A4_K0_vector_weighting_fails_nonnegative_coordinate': True, 'A4_total_dimension_weighted_tangent_still_not_signed_null': True}`
