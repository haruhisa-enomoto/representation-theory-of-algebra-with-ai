Date: 2026-07-14T18:35:50+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: maximal-endpoint charge; claimant incidence; weighted seat complex

# Raw-current rank mixing is already forced before maximal reduction

## 1. Addendum

The certificate in
`2026-07-14-182511-codex-maximal-endpoint-rank-mixing-obstruction.md`
has been strengthened to retain the complete unreduced localized current.
Avoiding maximal Hasse reduction does **not** make a same-base-rank
cross-support matching possible.

For every good base `B` in every five-support `D`, the computation records
the established raw weight

```text
w_5(|B|,deg_D(B)):
  (4,1) -> +1,
  (3,1) -> +1/2,
  (2,1) -> +1/6,
  (2,2) -> -1/6,
  (1,2) -> -1/6,                              (1.1)
```

before applying any Hasse boundary.  Summing these support-labelled
occurrences by the cardinality of `B` gives the exact Q-minus-S differences

| control | rank 1 | rank 2 | rank 3 | rank 4 |
|---|---:|---:|---:|---:|
| `D4_hereditary` | `+10` | `-18` | `+6` | `+2` |
| `comm_square` | `0` | `0` | `0` | `0` |
| `loop_two_exits` | `+11/2` | `-19/2` | `+4` | `0` |
| `star_tail` | `+31/2` | `-51/2` | `0` | `+10` |

Each row sums to zero, but three mandatory controls require movement among
raw base ranks.  Their exact-base mismatch counts are respectively

```text
D4_hereditary: 95,
comm_square:    90,
loop_two_exits: 64,
star_tail:     179.                                  (1.2)
```

Thus the global occurrence complex needs rank-changing Hasse/contact
incidence even if its support-exchange or fence generators pair equal-rank
raw seats.  The local bridges `qa<->c_Pc_R` and the two suspended-hook
three-base atoms may remain valid pieces, but they cannot be the whole
differential.

## 2. Reproducibility and scope

The existing artifact trio now contains both unreduced and maximal-endpoint
tables:

```text
script:  experiments/op-invariance/c5_maximal_endpoint_rank_obstruction.py
data:    data/op-invariance/c5_maximal_endpoint_rank_obstruction.json
summary: results/op-invariance/c5_maximal_endpoint_rank_obstruction.md
command: uv run python experiments/op-invariance/c5_maximal_endpoint_rank_obstruction.py
```

The run regenerates the exact FAC/SUB Horn closures for the four existing
controls, asserts their known full Q/S profile equality, and checks all
displayed rational values.  Conventions are right modules over `GF(2)`,
with joint direct-sum traces for FAC and joint kernels for SUB.  Peak RSS
remained below 143 MiB.

This is a no-go for a rank-preserving mechanism, not a proof or refutation
of corank five.  Ordinary Hasse edges already change base rank, so the
result directs the global construction to keep those edges coupled to the
cross-support claimant cells rather than reducing and matching rankwise.
It is five-specific and does not trigger full-OP escalation.

## Proposed ledger changes

- Strengthen the maximal-endpoint no-go by recording that the complete raw
  localized current also fails Q/S matching by base cardinality on three
  mandatory controls.
- Require the global claimant complex to integrate rank-changing actual
  Hasse/contact edges with its equal-rank support-labelled bridges; do not
  seek a rankwise raw-seat bijection.
- Cite the updated matching script, JSON certificate, and result summary;
  keep universal corank five open.
