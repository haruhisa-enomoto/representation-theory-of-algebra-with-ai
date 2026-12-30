# Characteristic-flow tangent probe

Date: `2026-07-15T10:06:29+09:00`

Command: `uv run python experiments/op-invariance/characteristic_flow_tangent_probe.py`

Conventions: unvalued exact translation incidence; right-module mesh matrix
`Phi=I-Theta+Tau`, columns indexed by mesh endpoints; factor tau is
retained only with a nonzero internal middle; minus data are computed on
the reversed mesh. Tangent multiplicity is the negative part of the exact
ambient mesh-defect vector of each full singleton hammock.

## Exact results

| case | plus tangents | minus tangents | leakage `T+ - T-` | Hall |
|---|---|---|---|---:|
| inward A3 | `[1, 0, 0, 0, 0, 0]` | `[1, 0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0, 0]` | `1` |
| equioriented A3 | `[1, 1, 0, 0, 0, 0]` | `[1, 0, 0, 0, 1, 0]` | `[0, 1, 0, 0, -1, 0]` | `2` |

The inward A3 tangents cancel. In equioriented hereditary A3 the four
unique singleton hammocks have defect vectors

- plus: `[[-1, 1, 0, 1, 0, 0], [0, -1, 1, 0, 0, 1]]`;
- minus: `[[0, 0, 0, 1, -1, 1], [-1, 0, 1, 0, 1, 0]]`.

Thus `T+=[0,1]` and `T-=[0,4]`: unit-per-owner tangent cancellation
fails by `e_1-e_4`. The characteristic support is still `K_(2,2)` and
has a perfect matching, so this is not a Hall or rank-purity failure.

The A3 leakage is repaired by the base-supported directed path
`[1, 0, 4]`, whose out-minus-in boundary is exactly
`[0, 1, 0, 0, -1, 0]`. The other mesh branch
`[1, 5, 4]` has the same boundary. This is the minimal
chain-homotopy replacement for literal tangent cancellation.

No universal path-current repair is claimed; this fixed probe only isolates
the exact A3 chain-homotopy target.

## Checks

All exact assertions passed: `{'all_translation_incidence': True, 'all_hammocks_nonnegative_integral': True, 'all_owner_witnesses_unique': True, 'all_characteristic_supports_perfect': True, 'inward_A3_tangents_cancel': True, 'equioriented_A3_tangents_do_not_cancel': True, 'equioriented_A3_leakage_is_path_boundary': True}`.
