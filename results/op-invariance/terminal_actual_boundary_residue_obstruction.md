# Actual-boundary cyclic terminal-residue obstruction

Date: `2026-07-15T11:43:26+09:00`

Command: `uv run python experiments/op-invariance/terminal_actual_boundary_residue_obstruction.py`

Scope: Mandatory two-cycle Nakayama, lollipop, and loop-two-exits actual AR controls, plus the exhaustive four-vertex cyclic binary exact translation-incidence structural discriminator; not a census.

Conventions: algebraically closed/unvalued AR quivers; exact translation incidence; projective wall `V-dom(tau)`; terminal sign `(-1)^(|C|+#sinkSCC(C))`; kept-set grading; full mesh matrix `Phi=I-Theta+Tau` with mesh-endpoint columns.

For an actual AR quiver, composition length satisfies every mesh equality and the strict boundary defects

```text
len(P) - sum_(Y->P) len(Y) > 0,
len(I) - sum_(I->Y) len(Y) > 0.
```

These are the lengths of the top of `P` and the socle of `I`.  They are strictly stronger than a positive additive function on internal meshes.

The earlier self-opposite charge-2 presentation has positive mesh vector `(1,2,1,2)`, but its unique projective and injective boundary defects are both `-4`, and its full mesh-matrix determinant is `-8`.  It is therefore excluded by the actual AR length test independently of its transitive triangles and forbidden two-cycles.

## Four-vertex discriminator

The exact screen has `866` cyclic presentations after exact incidence, nonempty meshes, no transitive triangle, the permitted-two-cycle rules, no sectional bypass, positive mesh additivity, and factor-ladder termination.  Exactly `96` labelled presentations in four isomorphism classes have nonzero full-characteristic terminal residue before the boundary defects are imposed.

| class | labelled copies | mechanism | det Phi | Q/S charge | canonical tau | canonical arrows |
|---:|---:|---|---:|---|---|---|
| 1 | 24 | tau-fixed boundary pinch | 0 | 1/1 | `[[0, 0], [1, 2]]` | `[[0, 1], [0, 2], [0, 3], [1, 0], [2, 0], [3, 0]]` |
| 2 | 24 | tau-fixed boundary pinch | 0 | 1/1 | `[[0, 0], [1, 2]]` | `[[0, 1], [0, 2], [1, 0], [2, 0], [2, 3], [3, 1]]` |
| 3 | 24 | boundary zigzag | 1 | 1/1 | `[[0, 1], [1, 2]]` | `[[0, 1], [1, 2], [1, 3], [2, 0], [3, 0]]` |
| 4 | 24 | boundary zigzag | 1 | 1/1 | `[[0, 1], [1, 2]]` | `[[0, 1], [1, 2], [2, 0], [2, 3], [3, 1]]` |

The first two classes contain a tau-fixed vertex in 2-cycles with distinct projective and injective vertices.  The mesh has length `2 len(w)` while the two boundary summands already have total length strictly greater than `2 len(w)`, an immediate contradiction.  The other two classes are dual boundary zigzags; substituting their two mesh equations makes the projective radical inequality contradict the injective socle inequality.

The two pinch classes have `det Phi=0`, while both boundary zigzags have `det Phi=1`.  Hence determinant one removes the pinches but not the zigzags; the strict two-sided boundary lengths are genuinely stronger on this residue tier.  Determinant one is used here only as a necessary-looking realizability diagnostic, never as a sufficient criterion.

After the full two-sided boundary test, `36` labelled presentations remain.  All have zero wall charge on both shores and perfect full-characteristic matching; reversal mismatches: `0`.  This is an exact four-object result, not an unbounded theorem.

## Mandatory actual controls

| control | lengths | det Phi | minimum boundary defect | Q/S wall charge | canonical total-tau terminal hits |
|---|---|---:|---:|---|---|
| nak2c3 | `[3, 3, 1, 1, 2, 2]` | 1 | 1 | 0/0 | 2/4 (2 charge-preserving) |
| lollipop_dual | `[1, 4, 2, 3, 1, 2, 3]` | 1 | 1 | 0/0 | 1/6 (1 charge-preserving) |
| loop_two_exits | `[4, 1, 1, 2, 2, 2, 1, 5, 3, 3, 3]` | 1 | 1 | 0/0 | 8/192 (0 charge-preserving) |

All three controls satisfy the exact length identities and strict boundary defects and have perfect same-shore characteristic matching. The direct total translation extending tau by the genuine Nakayama bijection does not transport the raw terminal families.  On the lollipop it does capture the single relay `122(+1) -> 107(+1)`; on the two-cycle Nakayama control, perfect raw transport uses either of two genuine TQ anti-isomorphisms, whereas canonical nu fixes the two projectives and transports only two terms.  Thus bare total-tau transport is refuted, while a Nakayama-plus-boundary-relay chain map remains viable.
