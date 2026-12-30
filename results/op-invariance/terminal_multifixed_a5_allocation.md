# Multi-fixed terminal cells in hereditary alternating A5

Date: 2026-07-15T16:10:50+09:00

Command: `uv run python experiments/op-invariance/terminal_multifixed_a5_allocation.py`

Scope: reverse shore of the split hereditary algebra `k(1->2<-3->4<-5)`; all `2^15` killed packets in its exact AR mesh.

## Existence

There are 80 terminal terms and six maximal alternating cells. Every cell fixes both projective wall coordinates `6,8` and varies the three graph-source projectives `5,7,9`. Thus an actual representation-finite module category does have genuinely multi-fixed maximal terminal cells.

The projective boundary is `5->6<-7->8<-9`. Removing fixed projective `6` from a cell base loses vertex `5` from the full zone; removing `8` loses `9`. The fixed coordinates are therefore genuine private-zone locks, not visible varying faces.

## Allocation and relative topology

The fixed reverse-wall coordinates are `6=nu(P3)` and `8=nu(P1)`. After inverse total translation their actual owner projectives are `P3,P1`, and both are simple: `rad(P3)=rad(P1)=0`. Hence both branch maps are identically zero. Either primary allocation gives the same result, without a Cech correction.

Coordinate `5` is a global source-toggle direction and contracts the entire terminal current before branching. There are no reserved anchors. The union of the six maximal cubes has `(beta_0,beta_1)=(3,0)`, and every connected component has current augmentation zero. Hence both relative `H_0` and `H_1` gates pass.

This refutes a universal exclusion of multi-fixed terminal cells, but it is not an OP or weak-OP counterexample: the witness is absorbed by source-coordinate cancellation.

## Source integrity

- `data/op-invariance/ladder_law_full_verification_v1.json`: `561ed7cec5d18c825832729f8d6d735cb1bd0f2a30f668f7a02611bff90a4754`
