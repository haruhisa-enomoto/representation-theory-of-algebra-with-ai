# Dimension-31 binary profile C closes and profile D reduces

Date: 2026-07-25T00:51:08+09:00
Agent: codex, with exact computation by `d31_equal_outer_pipeline` and
`d31_profile_d_cubic_types`
Status: proved/agent (top-socle and grading implications);
verified-computationally (exact finite censuses)

## Result

For the dimension-31 rank-two `gldim<=4` frontier of Claim 122:

- the equal-outer profile-C census has 174 homogeneous flag orbits and 4,487
  PBW-flat arrow-gauge classes;
- exact top-socle tests close 4,466 classes, and positive integral gradings
  close the 21 residual classes;
- together with Claim 123, this closes the complete profile-C box over
  `GF(2)`;
- the complete profile-D necessary cubic census has 252 orbits;
- all 88 `e`-rank-three types and the 14 types with invariants
  `(2,3,1,0,7)` have infinite global dimension;
- exactly 150 profile-D cubic types remain over `GF(2)`.

The exact tensor conventions, census counts, programs, commands, software,
certificates, and remaining field scope are recorded in
[`rank-two-dimension31-profile-c-profile-d-gf2.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension31-profile-c-profile-d-gf2.md).

## Audit points

The equal-outer count uses the 174 true homogeneous flag orbits, not the 209
upper representatives. The 4,487 PBW-flat gauge classes form an exhaustive
cover; no full filtered-stabilizer quotient is needed because every member of
the cover is already excluded. The interrupted exploratory stabilizer run
produced no artifact and contributes no evidence.

The profile-D cubic census classifies pairs `(a,q)` after fixing the quartic
factor line, rather than bare tensors `q`. Its orbit-size reconstruction
accounts for multiple possible annihilators before forgetting the enhanced
choice.

## Canonical implications

- Add the complete binary profile-C closure as Claim 124.
- Add the complete 252-orbit profile-D cubic census as Claim 125.
- Add the 102-type profile-D infinite-global-dimension closure as Claim 126.
- Replace the two live binary dimension-31 boxes by the 150 remaining
  profile-D cubic types.
