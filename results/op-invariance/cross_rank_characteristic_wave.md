# Cross-rank characteristic-matching wave

Date: `2026-07-15T09:45:52+0900`

Command: `uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py --characteristic-wave`

Runtime: `16.6` seconds.

## Candidate structural lemma

For a cross pair with `B=R union D` and `C=R union E`, let `P_d`
be the plus singleton witnesses of `d in D` and let `M_e` be the
minus singleton witnesses of `e in E`. Join `d` to `e` when `e` is
itself a plus witness, `d` is itself a minus witness, or some
`m in M_e` reaches some `p in P_d` by a directed ambient AR path.
Every tested characteristic graph has a perfect matching.
This is a computational candidate, not a proved Hall theorem.

## Exhaustive exact sector

| n | exact presentations | rank pure | Hall | path transfer nonsingular | chain support | proper tight |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 2 | 2 | 2 | 0 |
| 3 | 12 | 12 | 12 | 12 | 12 | 0 |
| 4 | 156 | 156 | 156 | 156 | 144 | 12 |
| 5 | 3942 | 3942 | 3942 | 3942 | 3179 | 763 |

The same matching check passes on every listed acyclic stored exact
control, including both hereditary `A3` tests.
Every support component is balanced, as is forced by the verified
perfect matching, but stronger matrix and graph forms fail.

## Hall-margin and transfer discriminators

| control | cross pairs | proper tight subsets | noncomplete components | induced 2K2 pairs | singular support | singular path transfer |
|---|---:|---:|---:|---:|---:|---:|
| A2 | 8 | 0 | 0 | 0 | 0 | 0 |
| A3_fork | 64 | 0 | 0 | 0 | 2 | 0 |
| A3_line | 62 | 0 | 0 | 0 | 1 | 0 |
| A3_rad2 | 31 | 0 | 0 | 0 | 0 | 0 |
| D4_star | 3690 | 136 | 136 | 0 | 543 | 0 |
| crossing | 7374 | 848 | 850 | 0 | 630 | 1 |
| A4_line | 942 | 47 | 47 | 0 | 42 | 0 |
| A4_mixed | 985 | 32 | 38 | 4 | 80 | 0 |
| A5_zigzag | 29122 | 4354 | 4098 | 962 | 3924 | 0 |

The exact `D4_star` control first gives a connected balanced but
noncomplete component with support matrix `[[0,1],[1,1]]`; its
singleton first row is a proper tight Hall set. Chain/Ferrers support
already fails in the exact `n=4` sector via the identity support
matrix, and in the A5-positive `A4_mixed` control via an induced
`2K2` inside `[[0,1,1],[1,1,1],[1,1,0]]`.
The `A5_zigzag` control even has a minimal proper tight block whose
induced support is not complete, so tight sets do not reduce to
complete boundary blocks.

The unweighted support matrix is singular in equioriented `A3`.
Weighting each edge by direct boundary contacts plus the number of
directed witness-to-witness paths repairs that example, but is singular
on the A5-positive `crossing` control: the recorded matrix is
`[[1,2,2],[2,6,6],[2,6,6]]`. Thus neither determinant formulation
proves Hall on this scope.

## Mandatory mechanism failures

In inward `A3`, the bare `tau^-` slide is nonadmissible, restricting
the characteristic to the common outside sector gives no edge, and
individual equality orbits have unequal `D/E` counts. The full ambient
characteristic has the required edge. In equioriented `A3`, matching
identical singleton witnesses has size one rather than two, while the
full characteristic graph has a perfect matching.

## Targeted n=7 discriminator

The smallest malformed rank witness misses the equality-orbit arrow
`6->5`. Adding that arrow restores exact translation incidence and rank
purity (the repaired core is disconnected only because vertex `0` was
already isolated). After topological relabelling, all connected
equality-orbit completions containing this repaired three-orbit core give:

| completions | exact | incidence equal | rank pure | Hall | balanced components | A0-A4 | A5 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 120 | 120 | 120 | 120 | 120 | 120 | 13 | 0 |

This is a mechanism-guided completion fibre, not an `n=7` census.
No A5-positive completion occurs, so it supplies no new AR-realizability
claim.

## Checks

- `exhaustive_counts_match`: `True`
- `all_exhaustive_incidence_equal`: `True`
- `all_exhaustive_rank_pure`: `True`
- `all_exhaustive_characteristic_matched`: `True`
- `all_exhaustive_hall_margins_nonnegative`: `True`
- `all_exhaustive_components_balanced`: `True`
- `all_exhaustive_path_transfers_nonsingular`: `True`
- `support_determinant_already_fails_through_n5`: `True`
- `exact_n4_has_induced_2k2`: `True`
- `all_acyclic_controls_rank_pure`: `True`
- `all_acyclic_controls_characteristic_matched`: `True`
- `all_acyclic_controls_hall_margins_nonnegative`: `True`
- `all_acyclic_controls_components_balanced`: `True`
- `D4_has_balanced_noncomplete_tight_component`: `True`
- `A4_mixed_has_induced_2k2`: `True`
- `A5_has_noncomplete_minimal_proper_tight_block`: `True`
- `crossing_path_transfer_is_singular_but_matched`: `True`
- `inward_A3_raw_slide_fails`: `True`
- `inward_A3_F_only_fails`: `True`
- `inward_A3_orbitwise_balance_fails`: `True`
- `inward_A3_full_characteristic_matches`: `True`
- `equioriented_A3_same_witness_fails`: `True`
- `equioriented_A3_full_characteristic_matches`: `True`
- `equioriented_A3_support_matrix_is_singular`: `True`
- `equioriented_A3_path_transfer_is_nonsingular`: `True`
- `malformed_n7_is_not_translation_incident`: `True`
- `malformed_n7_is_rank_mixed`: `True`
- `single_orbit_repair_is_exact`: `True`
- `single_orbit_repair_is_rank_pure`: `True`
- `targeted_n7_completion_count`: `True`
- `all_targeted_n7_exact`: `True`
- `all_targeted_n7_incidence_equal`: `True`
- `all_targeted_n7_rank_pure`: `True`
- `all_targeted_n7_characteristic_matched`: `True`
- `all_targeted_n7_hall_margins_nonnegative`: `True`
- `all_targeted_n7_components_balanced`: `True`
- `targeted_n7_A0_A4_count`: `True`
- `targeted_n7_has_no_A5_positive_case`: `True`
