# Abstract mandatory-mark ownership obstruction

Date: `2026-07-15T08:40:18+09:00`

Command: `uv run python experiments/op-invariance/abstract_marked_ownership_obstruction.py`

## Scope

Pure finite marked Boolean interval systems. The endpoint constraints model the mandatory-mark setting, but no categorical or algebra realization of the obstruction is asserted.

## Exact checks

- `boolean_involution_plus`: `True`
- `boolean_involution_minus`: `True`
- `n_le_2_exhaustive_no_counterexample`: `True`
- `n3_common_domain`: `True`
- `n3_cross_rank_pure`: `True`
- `n3_marked_polynomials_differ`: `True`
- `n3_pointwise_ownership_differs`: `True`
- `n3_member_0_multiplicity_2_vs_1`: `True`

The exhaustive searches impose a common admissible top set containing the empty and full packets, with empty marks at both endpoints. They then require equal interval unions and rank-pure plus/minus intersections. No unequal marked polynomial occurs on ground size at most two.

## Ground-three witness

The common admissible tops are `empty`, `{0,1}`, `{0,2}`, and `{0,1,2}`. The two marked systems are:

| side | top | mark | lower |
|---|---|---|---|
| plus | `[]` | `[]` | `[]` |
| plus | `[0, 1]` | `[1]` | `[0]` |
| plus | `[0, 2]` | `[2]` | `[0]` |
| plus | `[0, 1, 2]` | `[]` | `[0, 1, 2]` |
| minus | `[]` | `[]` | `[]` |
| minus | `[0, 1]` | `[]` | `[0, 1]` |
| minus | `[0, 2]` | `[2]` | `[0]` |
| minus | `[0, 1, 2]` | `[]` | `[0, 1, 2]` |

Both interval unions are `[[], [0], [0, 1], [0, 2], [0, 1, 2]]` and every cross-intersection is rank-pure, but the marked polynomials differ:

- plus: `1 + 2 q^2 t + q^3`
- minus: `1 + q^2(1+t) + q^3`

At the member `{0}`, the plus side has two rank-two owners while the minus side has one. Thus overlap ownership, not the common union or rank purity, is the missing datum.

This witness is abstract. No algebra or tau-category realization is claimed.
