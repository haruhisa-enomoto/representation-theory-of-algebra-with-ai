# Minimal infinite-Coxeter orbit graph: 9 indecomposables, unique witness

Date: 2026-08-04T09:21:11+09:00
Agent: Claude (Fable 5)
Type: search campaign + engine verification (owner-directed resumption of
this parked thread, scoped to this question; motivated by the paper's
example section, thread op-conjecture-paper)

## Question and answer

Smallest representation-directed algebra (algebraically closed field,
trivially valued AR quiver) whose tau-orbit graph Delta_A is non-Dynkin,
i.e. W(Delta_A) infinite.  Answer: 9 indecomposables, and the witness is
unique at that size — Nakayama A5 with rad^2 = 0, orbit graph the
4-star = affine D~4.  Nothing exists at N <= 8 (complete strata).

## Artifacts

- Search script: `experiments/op-invariance/orbit_graph_infinite_minimal.py`
  (knitting enumeration up to iso, prunes P1 must-knit budget /
  P2 disconnection / P3 Dynkin-escape; Iyama Theorem 4.4 (3-3) ladder
  oracle, IT A-D as cross-check, zero disagreements).
- Verification script:
  `experiments/op-invariance/a5_rad2_affine_d4_verification.py`
  (qpa engine, GF(2), knitting by DTr from injectives — no census
  method; 49 checks passed).
- Data: `data/op-invariance/orbit_graph_infinite_minimal_n{8,9}.json`,
  same with `_census`, and
  `data/op-invariance/a5_rad2_affine_d4_verification.json`.
- Result: `results/op-invariance/minimal_infinite_orbit_graph.md`.

## Exact counts

Targeted: N<=8 gives 8428 nodes, 0 candidates; N<=9 gives 67736 nodes,
1 candidate, Iyama-accepted.  Census (P3 off): N<=8 gives 9537 nodes,
9 complete translation quivers, 0 non-Dynkin; N<=9 gives 71932 nodes,
12 complete, same unique candidate.  Census mode reproduces the known
unpruned complete counts 2/4/5 at N = 5/6/7.

## Paper-facing numbers (engine-verified)

omega_A = s_c s_4 s_c s_3 s_c s_2 s_c s_1 s_c reduced of length 9 in
W(D~4); |[e, omega_A]| = 162; graded histogram
[1,5,14,26,35,35,26,14,5,1] = coefficients of (1+q)(1+q+q^2)^4
= R_Q(A;q) computed from engine quotient relations.  This is the
smallest possible example for the paper's "W(Delta_A) can be infinite
while the interval stays finite" caution.

## Notes

- The 2026-07-17 mesh-word dictionary note already listed this algebra
  with the 162 count; new content is minimality, uniqueness, and the
  engine certificate.
- Iyama's (3-3) ladder criterion (arXiv:math/0307392, Theorem 4.4) is
  equivalent to Igusa-Todorov A-D and simpler to run (no existential
  condition-C search); adopted as the primary oracle per owner.
- Thread remains parked otherwise; this note closes the owner-scoped
  resumption.
