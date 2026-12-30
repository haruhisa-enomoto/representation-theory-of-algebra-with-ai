# OP census: all cluster-tilted algebras of Dynkin type, rank at most 7

Date: 2026-08-09T09:21:02+09:00
Script: `experiments/op-invariance/cluster_tilted_dynkin_op_census.py`
Backend: Rust QPA port (`import qpa`) over `GF(2)`; AR-knitting enumeration;
Horn extraction (`subcat.qpa_horn`) and the Rust `op_profile` enumerator.

Two runs, two data files:

- Run 1 (full redundancy, rank `<=6` only):
  `data/op-invariance/cluster_tilted_dynkin_op_census.json`,
  log `results/op-invariance/cluster_tilted_dynkin_op_census.log`.
  Every quiver computed, both `A` and an independently built `A^op`
  (4 knits + 6 profiler runs per opposite pair).
- Run 2 (census strategy of the July gentle/string censuses, rank `<=7`):
  `data/op-invariance/cluster_tilted_dynkin_op_census_rank_le7.json`,
  log `results/op-invariance/cluster_tilted_dynkin_op_census_rank_le7.log`.
  Command: `... cluster_tilted_dynkin_op_census.py --out-json
  data/op-invariance/cluster_tilted_dynkin_op_census_rank_le7.json`.
  Interrupted intermediate artifacts are parked in
  `data/op-invariance/partial-run1/` and are superseded by run 2.

## Class and construction

Cluster-tilted algebras of types `A2..A7`, `D4..D7`, `E6`, `E7` over an
algebraically closed field.  By Buan--Marsh--Reiten a cluster-tilted algebra
of finite representation type is determined by its quiver; the quivers are
the Fomin--Zelevinsky mutation class of the Dynkin seed, and the relations
are the BMR full-cycle antipath relations (one antipath: zero relation; two:
commutativity).  The implementation of that rule is validated against the two
recorded cluster-tilted `E6` presentations
(`results/op-invariance/cluster_e6_multisocle_ideal_cage.md`,
`results/op-invariance/cluster_e6_principal_path_cage.md`): both reproduce
`n=36` with matching triple profiles.

Mutation classes up to quiver isomorphism (computed; `E6=67` matches the
literature count):

| type | quivers | computed | rep-directed skip | self-opposite skip | pair partner |
|---|---:|---:|---:|---:|---:|
| A2 | 1 | 0 | 1 | 0 | 0 |
| A3 | 4 | 0 | 3 | 1 | 0 |
| A4 | 6 | 1 | 4 | 0 | 1 |
| A5 | 19 | 3 | 10 | 3 | 3 |
| A6 | 49 | 16 | 16 | 1 | 16 |
| A7 | 150 | 52 | 36 | 10 | 52 |
| D4 | 6 | 0 | 4 | 2 | 0 |
| D5 | 26 | 5 | 12 | 4 | 5 |
| D6 | 80 | 23 | 24 | 10 | 23 |
| D7 | 246 | 94 | 48 | 10 | 94 |
| E6 | 67 | 21 | 20 | 5 | 21 |
| E7 | 416 | 170 | 64 | 12 | 170 |
| total | 1070 | 385 | 242 | 58 | 385 |

Skip justifications: an acyclic quiver carries no BMR relation, so the
algebra is hereditary, hence representation-directed and covered by
`op-invariance:14`; a self-opposite quiver forces `A ~= A^op` (the algebra is
determined by its quiver), so OP is trivial; OP for `A` and `A^op` is the
same statement, so one representative per opposite pair suffices.

## Result

**Every cluster-tilted algebra of Dynkin type with at most 7 vertices
satisfies graded OP** in the verified scope: 242 by the
representation-directed theorem, 58 by self-oppositeness, and the remaining
770 (385 opposite pairs) by computation of `R_Q(A;q) = R_S(A;q)` from one
AR-knitting run per representative.

- Computed representatives: 385; mismatches: 0.
- Per-case certificate on all 385: AR-knitting completes and `n` equals the
  number of positive roots (A7: 28, D7: 42, E7: 63).
- Sampled engine check: the first 3 cases also build `A^op` independently
  from the reversed presentation and verify `R_Q(A^op) = R_S(A)`; all pass.
- Cross-validation: the 69 computed representatives of rank `<=6` agree
  exactly with run 1's full-redundancy profiles (69/69), and run 1 itself
  verified all 258 rank `<=6` cases with independent `A^op` builds and
  found 0 mismatches.
- 315 of the 385 verified polynomials are non-palindromic.
- Largest case: `n=63` (E7) with 64,108,128 closed sets per side.
- Run 2 wall time: 2,300 s; run 1 (258 redundant cases): ~900 s.

## Field scope

`GF(2)`.  The BMR presentations have integer coefficients, but no
field-independence or base-change certificate is recorded for this class;
cluster-tilted algebras are not special biserial, so the string-combinatorics
transfer argument does not apply.  Statements over `overline{F_2}` would
additionally require the residue-field check used by the July `E6` cage
records; it is not part of this census.
