# Rectangular closure-factor diagnostics

Date: `2026-07-11T16:41:48+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/rectangular_closure_factor_probe.py`

Conventions: right modules over `GF(2)`; exact Fac and independent Sub Horn closures, including direct sums.  The bi-closed profile is the trace produced by the canonical alternating closure factorization.

| case | Q states | S states | bi states | Q->S injective | S->Q injective |
|---|---:|---:|---:|---|---|
| `A3_hereditary_fork` | 24 | 24 | 13 | False | False |
| `D4_hereditary` | 192 | 192 | 35 | False | False |
| `bowtie_cycle` | 126 | 126 | 38 | False | False |
| `crossing` | 504 | 504 | 116 | False | False |
| `auslander_A4_left_cut` | 40320 | 40320 | 3692 | False | False |

## A3_hereditary_fork

Bi-closed rank profile: `[1, 3, 3, 3, 2, 0, 1]`.

Q-to-S closure fibers: `{'source_state_count': 24, 'image_state_count': 13, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 8, 'nontrivial_fiber_count': 5}`.

S-to-Q closure fibers: `{'source_state_count': 24, 'image_state_count': 13, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 8, 'nontrivial_fiber_count': 5}`.

Raw Holant dimensions: `{'Q': '2^7 = 128', 'S': '2^6 = 64'}`.

Flag diagnostic: `{'cover_edge_profile_match': False, 'two_step_profile_match': False, 'first_two_step_difference': {'lower_rank': 2, 'Q': 24, 'S': 28}}`.

## D4_hereditary

Bi-closed rank profile: `[1, 4, 6, 7, 7, 3, 3, 3, 0, 0, 0, 0, 1]`.

Q-to-S closure fibers: `{'source_state_count': 192, 'image_state_count': 35, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 104, 'nontrivial_fiber_count': 19}`.

S-to-Q closure fibers: `{'source_state_count': 192, 'image_state_count': 35, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 104, 'nontrivial_fiber_count': 19}`.

Raw Holant dimensions: `{'unordered_pair': ['2^19 = 524288', '5*2^11 = 10240'], 'orientation_note': 'Holant-note orientation; reversing the quiver swaps the Q/S labels'}`.

Flag diagnostic: `{'cover_edge_profile_match': False, 'two_step_profile_match': False, 'first_two_step_difference': {'lower_rank': 2, 'Q': 141, 'S': 120}}`.

## bowtie_cycle

Bi-closed rank profile: `[1, 3, 3, 5, 6, 4, 4, 4, 4, 1, 2, 1]`.

Q-to-S closure fibers: `{'source_state_count': 126, 'image_state_count': 38, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 8, 'nontrivial_fiber_count': 26}`.

S-to-Q closure fibers: `{'source_state_count': 126, 'image_state_count': 38, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 8, 'nontrivial_fiber_count': 26}`.

Flag diagnostic: `{'cover_edge_profile_match': True, 'two_step_profile_match': True, 'first_two_step_difference': None}`.

## crossing

Bi-closed rank profile: `[1, 5, 10, 14, 17, 17, 16, 12, 8, 8, 4, 1, 2, 1]`.

Q-to-S closure fibers: `{'source_state_count': 504, 'image_state_count': 116, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 32, 'nontrivial_fiber_count': 84}`.

S-to-Q closure fibers: `{'source_state_count': 504, 'image_state_count': 116, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 32, 'nontrivial_fiber_count': 84}`.

Flag diagnostic: `{'cover_edge_profile_match': True, 'two_step_profile_match': True, 'first_two_step_difference': None}`.

## auslander_A4_left_cut

Bi-closed rank profile: `[1, 8, 28, 64, 118, 184, 251, 312, 353, 374, 369, 346, 307, 260, 212, 165, 123, 87, 58, 36, 21, 10, 4, 1]`.

Q-to-S closure fibers: `{'source_state_count': 40320, 'image_state_count': 3692, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 144, 'nontrivial_fiber_count': 3436}`.

S-to-Q closure fibers: `{'source_state_count': 40320, 'image_state_count': 3692, 'injective': False, 'image_equals_bi_closed_family': True, 'maximum_fiber_size': 144, 'nontrivial_fiber_count': 3436}`.

Flag diagnostic: `{'cover_edge_profile_match': True, 'two_step_profile_match': False, 'first_two_step_difference': {'lower_rank': 5, 'Q': 36331, 'S': 36332}}`.

## Interpretation

The canonical cross-closure maps are never injective in these tests. Their alternating cyclic trace retains precisely the bi-closed states, which are far fewer than the one-sided closure states.  Thus the commuting-closure factorization is genuine and independently defined, but computes the already-known bi-closure polynomial rather than OP.
