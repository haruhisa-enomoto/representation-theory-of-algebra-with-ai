# Three-branch acyclic translation-quiver frontier

- Date: 2026-07-13
- Script: `experiments/op-invariance/three_branch_tq_frontier.py`
- Data: `data/op-invariance/three_branch_tq_frontier.json`
- Command: `bash tools/uv-run python experiments/op-invariance/three_branch_tq_frontier.py`
- Conventions: finite acyclic exact multiplicity-free marked TQs; branch = nonprojective mesh with at least two distinct predecessors; profiles grade by kept size.

## Exhaustive equality-orbit enumeration

All connected acyclic binary translation-incidence presentations with nonempty meshes were exhausted through six vertices. Counts retain topological-label duplication.

| n | exactly 3 branches | A0-A4 | A5 | H-simple+dual | asymmetric |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 | 0 | 0 |

## Actual AR controls

| case | n | mesh sizes | A5 | H-simple+dual | profile symmetric | motif |
|---|---:|---|---|---|---|---|
| `comm_square` | 11 | `[2, 2, 3]` | True | True | True | `((2, 2, 3), ((0, 2), (2, 1)), (((0, 2, 1), (2, 2)), ((0, 2, 1), (2, 2))))` |
| `A4_line` | 10 | `[2, 2, 2]` | True | True | True | `((2, 2, 2), ((0, 1),), (((0, 1), (2,)), ((0, 2, 1), (1, 1))))` |
| `A4_mixed` | 10 | `[2, 2, 2]` | True | True | True | `((2, 2, 2), ((0, 1),), (((0, 1), (2,)), ((0, 2, 1), (1, 1))))` |

## All monomial quotients of oriented A4

Scanned `20` orientation/ideal cases. Exactly three branching meshes occurred in `8` cases; these are precisely the eight hereditary orientations. Every proper monomial quotient has at most two branching meshes.

Every exact-three A4 case is A5, H-simple+dual, and profile-symmetric. Their common profile is recorded in the JSON.

## Random knitted hunt

The six deterministic parameter grids made `180000` attempts through ten vertices. They produced `178` unique exactly-three-branch specimens, of which `79` passed A0-A4 and `1` passed A5. Profile asymmetries among the profiled three-branch specimens: `0`.

The sole random A5/H-simple survivor is TQ-isomorphic to a hereditary A4 AR quiver; the typed-arrow/tau isomorphism audit is recorded in the JSON.

## Structural signal

The smallest A5/HS examples in the actual corpus are the ten-vertex hereditary A4 AR quivers. Their canonical motif consists of one sigma rail visiting all three branch meshes consecutively and one bypass rail joining the two outer branch meshes. All eight orientations have this same unoriented motif.

The eleven-vertex commutative-square algebra supplies the next motif: two parallel sigma rails visit the same three branch meshes, with mesh sizes `(2,2,3)`. Its Q profile is not palindromic, so this is a genuine OP control rather than a self-reciprocity artifact.

No A5/H-simple asymmetric counterexample was found. The random negative result is diagnostic only; the exhaustive six-vertex and A4-quotient scopes are exact.
