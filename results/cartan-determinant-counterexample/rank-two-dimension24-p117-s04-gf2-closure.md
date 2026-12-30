# Rank-two dimension-24 S04 P117 binary bounded closure

Date: 2026-07-25T13:10:55+09:00
Agent: codex, with exact computation by `d24_six_cost`
Status: proved/agent (complete cover, structural, filtered-isomorphism, and
minimal-resolution implications); verified-computationally (exact finite
censuses, actions, and QPA GSZ resolutions)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P117
layers=(2,2);(3,2);(3,3);(1,3);(1,1);(0,1)
C=[[5,6],[6,7]]
```

has global dimension greater than five.

This is a bounded binary exclusion. It does not address another field or
another dimension-24 profile.

## Complete presentation cover

The 2,421 homogeneous quotient-dual flags form 129 arrow-change orbits.
Their complete same-parity tail cover has 125,440 assignments. Exact staged
ideal ranks retain 34,432 dimension-24 target presentations.

The direct structural partition is:

| Certificate | Presentations |
|---|---:|
| Path-length grading | 13 |
| Positive integral grading | 4,928 |
| Quadratic top-socle recurrence | 232 |
| Saorin guard only | 789 |
| Structural residual | 28,470 |

Thus direct structural implications close 5,962 targets.

## Filtered action and minimal resolutions

The exact filtered-arrow action in `GF(2)Q/J^7` gives 1,880 isomorphism
orbits. Transporting structural certificates closes another 19,478 residual
presentations. The remaining 8,992 tails form 573 filtered-isomorphism
classes.

For every representative, QPA's minimal GSZ resolution of the right simple
at vertex zero has a nonzero projective term in degree six. The terminal
projective multiplicities sum to `[225615,136985]` across the 573 classes.
A nonzero sixth term in a minimal projective resolution proves projective
dimension at least six, so every residual class has global dimension greater
than five. No candidate remains.

The two complete shards cover deterministic work intervals `[0,287)` and
`[287,573)`. The canonical verifier reconstructs the work list from all 129
action files and checks the disjoint exhaustive union, every presentation
identity, every target structure, and every nonzero terminal term.

## Maintained computation boundary

The recurring dimension-24 capacity, staged-census, and filtered-action
workflow is now the configured tested library
[`d24_multitail_cover.py`](../../lib/cartan_rank_two/d24_multitail_cover.py).
P30 remains untouched historical code; new P117 drivers use only `lib/`,
not another experiment.

The complete machine-readable bundle is
`rank-two-dimension24-p117-s04-gf2`.
It contains the homogeneous input, capacity, census, filtered summary, 129
action records, two GSZ shards, and the canonical verification certificate.
The reproducible drivers and verifier are in
[`rank-two-dimension24-p117-s04-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-p117-s04-gf2/).
Run the verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-p117-s04-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, right modules, and left-to-right path
multiplication. Focused library tests, targeted regeneration of the capacity,
first census orbit and first action orbit, Ruff, syntax checks, and the full
cross-artifact verifier pass.

## Canonical consequence

S04 P117 is eliminated from the five binary profiles surviving Claim 172.
Four dimension-24 binary numerical profiles remain: `S04 P1`, `S04 P22`,
`S05 P93`, and `S05 P117`. The 11-profile arbitrary-field frontier is
unchanged.
