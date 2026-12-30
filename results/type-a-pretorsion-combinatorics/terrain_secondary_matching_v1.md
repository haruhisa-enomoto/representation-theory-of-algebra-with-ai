# Computation: perfect secondary matchings for the first terrain corrections

Date: 2026-08-13T09:02:49+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Claim 23 identifies one sign-opposite correction pair at `m=9` and two at
`m=10` after even-vertex terrain decimation. This computation asks whether
their cancellation can be realized on the terrain cores themselves by
one-edge toggles, rather than only after taking signed cardinalities.

Every object in the three pair unions is enumerated. Their sizes are

```text
m=9,  projections 0 and 4:       81305+51221 =132526;
m=10, projections 72 and 76:    289139+178637=467776;
m=10, projections 584 and 588:  151237+102005=253242.
```

## Conventions and matching

Graphs are path-edge-free terrain graphs. Projection masks use lexicographic
edge order on the compressed even-vertex graph. In every pair, the two
projections differ by `{1,4}`, whose lift is the edge `{2,8}`.

For a fixed ordered list of edge coordinates, the greedy coordinate matching
scans the list and, at each edge, pairs every two still-unmatched graphs which
differ only at that edge. The tested common order is

```text
{2,8} first,
then every non-even-even nonpath edge in reverse lexicographic order.
```

## Implementation

- Program:
  `experiments/type-a-pretorsion-combinatorics/terrain_secondary_matching.py`
- Backend: exhaustive Python bit-mask enumeration and greedy coordinate
  matching
- Python: 3.12.11
- Exact command from repository root:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_secondary_matching.py
  ```

- Deterministic; no seed or sampling.

## Output

- Machine-readable artifact:
  `data/type-a-pretorsion-combinatorics/terrain_secondary_matching_v1.json`
- Verifier:
  `experiments/type-a-pretorsion-combinatorics/terrain_secondary_matching.py`

The artifact records every nonempty matching stage, the number of pairs
created there, the remaining unmatched count, and the positive quotient
coefficients.

## Result

The same coordinate order is perfect on all three unions. It creates exactly

```text
66263, 233888, 126621
```

pairs, respectively, and leaves no critical graph. Each pair differs by one
edge, so if `P_H(q)` denotes the rank polynomial of one decimation fiber, then
the following quotients are coefficientwise nonnegative:

```text
(P_0+P_4)/(1+q),
(P_72+P_76)/(1+q),
(P_584+P_588)/(1+q).
```

Their complete coefficient lists are in the JSON artifact. The exact
`(1+q)`-valuations of the three numerators are `1,2,1`, respectively; the
first matching explains one factor in each case. Thus the first secondary
cancellations are rank-compatible Boolean pairings, not accidental equality
of alternating sums.

The order matters. Scanning the fiber variables before `{2,8}` leaves the
known correction criticals, while placing `{2,8}` first and reversing the
variable order rematches the fibers perfectly. This supplies a concrete
mechanism for an iterated matching theory: a projection-level defect edge must
be exposed before the lower-level fiber coordinates.

## Canonical implications

1. Strengthen Claim 23 from numerical cancellation to a perfect one-edge
   matching of every first correction pair.
2. Use projection-defect edges first, followed by reverse fiber coordinates,
   as the active template for higher secondary cancellations.
