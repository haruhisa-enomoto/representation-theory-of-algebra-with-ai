# Characteristic DM mesh-cut probe

Date: `2026-07-15T11:43:25+09:00`

Command: `uv run python experiments/op-invariance/characteristic_dm_mesh_cut_probe.py`

## Fixed A4 discriminator

For `B={0,1,2,3}` and `C={0,4,5,6}`, the owner shores are
`D={1,2,3}` and `E={4,5,6}`.  Since all six boundary witnesses
are simple modules, degree-zero witness composition means identity
of equal witnesses, in addition to the two direct-contact clauses.

- degree-zero/contact support: `[[1, 0, 0], [1, 0, 0], [0, 1, 1]]`;
- degree-two mesh support: `[[1, 0, 0], [1, 1, 0], [0, 1, 1]]`;
- whole-characteristic support: `[[1, 1, 1], [1, 1, 1], [0, 1, 1]]`.

The degree-zero graph has matching size two and the unique minimal
deficient block `D0={1,2}`, `N(D0)={4}`.  Its deficiency is one.
The missing diagonal edge `(2,5)` is represented by the almost split
mesh `8->9->7`, with `tau(7)=8`.  Its ordinary composite is zero,
but the mesh relation is the nonzero degree-two class in the minimal
projective resolution of the simple functor at `7`.  Adding just this
edge gives the matching `(1,4),(2,5),(3,6)`.

Every one of the six exact singleton hammocks avoids the projective
wall and has zero module-K0 charge.  For the deficient block, the
nonzero split chain is `[-1, 0, 1, 0, 0, 1, 0, 0, 0, 0]`,
while its K0 charge is zero.  Thus ordinary additive charge cannot
detect the defect-one block; the degree-two differential can.

## Mandatory A3 controls

| case | degree-zero support | degree-two support | matching |
|---|---|---|---:|
| inward A3 | `[[1]]` | `[[1]]` | `1` |
| equioriented A3 | `[[1, 0], [1, 1]]` | `[[1, 0], [1, 1]]` | `2` |

The degree-two rule preserves Hall on both discriminators and is a
strict subgraph of the whole-characteristic K2,2 in equioriented A3.
It is therefore not tautologically the complete reachability support.

## Crossing refutes the simple Ext2 mesh-cut candidate

For the actual crossing algebra and masks `B=599`, `C=6246`,
the Hom/contact and Hom-plus-simple-Ext2 supports are both
`[[1, 1, 0], [0, 1, 1], [0, 0, 0]]`.  Owner `9` is an isolated left
vertex, so the singleton block `{9}|empty` has deficiency one.
All its minus witnesses and plus witness `7` are distinct simples,
and none is `tau(7)=11`; both Hom and the semisimple Ext2 top are
therefore genuinely zero on that row.

Whole characteristic reachability is still perfectly matchable.
The first differential-aware repair is the nonminimal relation relay
`[8, 11, 5, 7]`: the arrow `8->11` multiplied by
the mesh relation `11->5->7`.  Adding its `(9,5)` entry gives support
`[[1, 1, 0], [0, 1, 1], [1, 0, 0]]` and matching size three.
Thus the full relation ideal/bar differential, not only simple-functor
Ext2, is forced by an actual A5-positive control.

## Checks

All permanent assertions passed: `{'all_translation_incidence': True, 'all_characteristic_supports_perfect': True, 'degree_two_supports_perfect_on_A3_A4': True, 'A4_degree_zero_has_expected_DM_defect': True, 'A4_mesh_relation_is_exact': True, 'all_A4_boundary_witnesses_are_simple': True, 'all_A4_factor_green_equations': True, 'all_A4_owner_edges_singleton': True, 'all_A4_hammocks_avoid_projectives': True, 'all_A4_kernel_charges_zero': True, 'A4_block_relation_nonzero_but_K0_zero': True, 'equioriented_A3_degree_two_is_strict_subsupport': True, 'crossing_refutes_simple_Ext2_mesh_cut': True}`.
