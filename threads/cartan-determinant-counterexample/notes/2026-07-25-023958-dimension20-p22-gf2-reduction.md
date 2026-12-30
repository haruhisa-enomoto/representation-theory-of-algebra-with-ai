# Dimension-20 P22 `GF(2)` presentation reduction

Date: 2026-07-25T02:39:58+09:00
Agent: codex, with exact computation by `d20_p22_gf2`
Status: verified-computationally

## Result

The complete P22 homogeneous source has 837 flags in 41 arrow-space orbits.
Allowing all required quartic and sextic filtered tails gives 24,320
normalized raw presentations. Exact ideals leave 3,296 flat points;
top-socle, grading, and guard criteria close 1,293 and leave 2,003 QPA
residuals.

A separate five-case QPA pilot certifies recurrences in all five. The
attempted opaque complete run reached its one-hour cutoff without a written
checkpoint, so it contributes no evidence and P22 is not closed. The exact
counts, audit, and next restartable strategy are recorded in
[`rank-two-dimension20-gldim5-frontier-gf2-closures.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension20-gldim5-frontier-gf2-closures.md).

## Canonical implications

- Keep P22 as the only binary dimension-20 `gldim<=5` profile.
- Record the exact remaining workload as 2,003 raw QPA residual
  presentations.
- Continue with per-homogeneous-orbit checkpointed QPA runs; do not infer
  anything from the terminated opaque batch.
