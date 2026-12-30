# Arbitrary-phase rank-four cap degree-drop certificate

Date: 2026-08-13

The exact certificate verifies the finite contracted-kernel identities used to
prove that every equal-length rank-four cap difference has ordinary phase
degree at most four, for an arbitrary number of deviation phases.

For each endpoint type in `{1,2}^2` and each of the four possible first/last
interior sign pairs, it checks:

- the universal order-six value obtained from six unsigned letter
  derivatives;
- the order-five value obtained from five unsigned letter derivatives;
- sign independence of one residue derivative in every one of its six
  positions among five unsigned derivatives;
- sign independence of one ordered alternating-pair derivative in every one
  of its five positions among four unsigned derivatives.

All `16` endpoint/sign cases pass.  The values are recorded in the adjacent
JSON summary.  These identities make the degree-six and degree-five
homogeneous parts depend only on total arrow length, so they cancel between an
arbitrary phase word and the symmetric cap of equal length.

## Reproduction

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_cap_degree_drop.py
```

Machine-readable summary:
`rank_four_cap_degree_drop_v1.json`
