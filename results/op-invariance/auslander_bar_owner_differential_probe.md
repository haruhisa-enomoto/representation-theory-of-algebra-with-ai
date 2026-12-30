# Actual Auslander bar owner differential probe

Date: `2026-07-15T13:39:35+09:00`

Command: `uv run python experiments/op-invariance/auslander_bar_owner_differential_probe.py`

Scope: only equioriented hereditary `A4` masks `15/113` and
crossing masks `599/6246`, over `GF(2)` with scalar extension to
its algebraic closure for the displayed fixed modules and maps.

## A4

The actual composite `8->9->7` is zero, while `tau(7)=8`.
It therefore gives the genuine line `Ext^2(s_7,s_8)=k`, not a
relation-support placeholder.  The canonical dimension matrix
(contact/Hom in degree zero, simple-functor Ext2 in degree two) is

`[['1 + t^2', '0', '0'], ['1', 't^2', '0'], ['0', '1', '1 + t^2']]`

with determinant `t^2 + 2*t^4 + t^6`.

## Crossing

For `alpha:8->11`, `beta:11->5`, `gamma:5->7`, QPA composition
gives `beta alpha != 0` and `gamma beta = 0`.  Hence the actual
normalized radical bar differential contains

`k[alpha|beta|gamma] --1--> k[(beta alpha)|gamma] -> 0`.

This is a unit contractible pair.  The long relation occurrence
does not survive as a bar-homology/Ext class.  Correspondingly the
canonical dimension matrix is

`[['1', '1', '0'], ['0', '1', '1 + t^2'], ['0', '0', '0']]`

whose owner-9 row is zero and whose determinant is zero.
Adding the complete positive bar homology changes only the first
row, giving `[['1 + t', '1', '0'], ['0', '1', '1 + t^2'], ['0', '0', '0']]`; owner 9
is still zero and the determinant is still zero.

The complete selected endpoint row is stronger.  With ordered
`B2` basis `A=[(beta alpha)|gamma]`,
`B=[alpha_alt|(gamma beta_alt)]` and ordered `B3` basis
`x=[alpha|beta|gamma]`, `y=[alpha_alt|beta_alt|gamma]`,
all other degrees vanish and

`d3 (rows B2, columns B3) = [[1, 1], [0, 1]]`.

Its determinant is `1`.  Hence this full `(8,7)` endpoint complex
is acyclic and has based torsion `1` under either standard
torsion/inverse convention.  Equivalently, cancel `x->A`, then
the reduced pair is `y->B`, again with coefficient `1`.

This is the complete `(8,7)` endpoint complex, not the full
owner-9 chain aggregate.  The other selected endpoints `(3,7)`
and `(4,7)` have nonzero acyclic bar-chain groups even though
their positive homology vanishes.  Their based differentials and
torsions are not computed here; this is exactly where a genuinely
chain-level owner restriction could retain information.

The matrix is a canonical dimension scalarization, not an actual
3x3 scalar differential: the bar differential preserves endpoint
pairs and homological degree.  Turning a relation occurrence into
one scalar owner entry requires additional noncanonical evaluation
and, in crossing, fails chain-homotopy invariance.

At `q=1` the same conclusion applies to any categorical
determinant/Cauchy--Binet zero-locus count: unit-pair deletion
must leave the zero locus unchanged.  A full based bar-complex
torsion mechanism is not ruled out, but this pair then contributes
only the invertible normalization `1`, not the missing owner entry.
Eliminating it can still modify an owner-coupled complementary
differential through the Schur complement; that route remains open.

## Checks

All locked checks passed: `{'A4_mesh_composite_is_zero': True, 'A4_mesh_is_the_expected_Ext2_class': True, 'crossing_prefix_composite_is_nonzero': True, 'crossing_two_mesh_arms_have_same_composite_over_GF2': True, 'crossing_mesh_suffix_is_zero': True, 'crossing_alternative_mesh_suffix_is_nonzero': True, 'crossing_long_composite_is_zero': True, 'crossing_bar_unit_pair': True, 'crossing_endpoint_bar_paths_are_exactly_B2_and_B3': True, 'crossing_endpoint_bar_d3_matrix_is_unitriangular': True, 'crossing_endpoint_bar_d3_determinant_and_based_torsion_are_one': True, 'crossing_other_owner_9_endpoint_bar_rows_have_chain_data': True, 'crossing_all_owner_9_endpoint_bar_profiles_are_acyclic': True, 'crossing_long_owner_9_rows_refute_naive_all_ones_chain_attachments': True, 'A4_canonical_homology_dimension_matrix_is_generically_full_rank': True, 'crossing_canonical_homology_dimension_matrix_is_singular': True, 'crossing_owner_9_row_is_zero': True, 'A4_full_positive_bar_homology_adds_no_Ext1_terms': True, 'crossing_full_positive_bar_homology_owner_9_row_is_zero': True, 'crossing_full_positive_bar_homology_matrix_is_singular': True}`.
