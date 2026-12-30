# OP census: all Brauer tree algebras with at most 5 edges and multiplicity at most 3

Date: 2026-08-09T09:21:02+09:00
Script: `experiments/op-invariance/brauer_tree_op_census.py`
Command: `bash tools/uv-run python experiments/op-invariance/brauer_tree_op_census.py --max-edges 5 --max-mult 3`
Backend: Rust QPA port over `GF(2)`; algebras built by QPA's own
Brauer-configuration constructor (`qpa.brauer_configuration_algebra`);
AR-knitting; Horn extraction and the Rust `op_profile` enumerator.
Data: `data/op-invariance/brauer_tree_op_census.json` (paired);
log `results/op-invariance/brauer_tree_op_census.log`.  An interrupted
earlier full-redundancy run is parked in `data/op-invariance/partial-run1/`
(79 of 99 cases, 0 mismatches; superseded).

## Class and enumeration

Brauer trees: planar trees (cyclic edge order at every vertex) with `e <= 5`
edges and at most one exceptional vertex of multiplicity `2 <= m <= 3`
(`m=1` means no exceptional vertex).  One representative per
orientation-preserving isomorphism class of marked planar trees; the mirror
(all cyclic orders reversed) gives the opposite algebra.  Anchor: the
three-edge line reproduces the independently audited 12-indecomposable
profile `[1,3,7,13,18,23,23,21,17,11,6,3,1]`
(`results/op-invariance/chatgpt_counterexample_package_audit.md`).

Convention note: QPA's truncated-vertex convention sends the one-edge
multiplicity-one tree to the semisimple algebra `k`; that case is
mirror-symmetric, so the class statement is unaffected by the convention.

| edges | trees | mirror-symmetric | chiral pairs | computed |
|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 | 0 |
| 2 | 5 | 5 | 0 | 0 |
| 3 | 10 | 10 | 0 | 0 |
| 4 | 23 | 19 | 2 | 2 |
| 5 | 58 | 38 | 10 | 10 |
| total | 99 | 75 | 12 | 12 |

Chirality first appears at four edges and only through the placement of the
exceptional vertex: every multiplicity-free tree in this range is
mirror-symmetric.  The computed pairs sit at `(e,m) =` (4,2), (4,3), and
five each at (5,2), (5,3).

## Result

**Every Brauer tree algebra with at most five edges and exceptional
multiplicity at most three satisfies graded OP** in the verified scope:
75 algebras are mirror-symmetric, hence `A ~= A^op` and OP is forced; the
24 chiral algebras form 12 mirror pairs, and for one representative of each
pair `R_Q(A;q) = R_S(A;q)` was verified from one AR-knitting run.

- Computed representatives: 12; mismatches: 0; errors: 0.
- Per-case certificate on all 12: QPA reports a symmetric algebra,
  AR-knitting completes, and `n = e(em+1)` (up to 80).
- Sampled engine check: the first 3 cases also build the mirrored
  configuration independently and verify `R_Q(A^op) = R_S(A)`; all pass.
- All 12 verified polynomials are non-palindromic.
- Largest case: `n=80` with 88,878,247 closed sets per side (320 s).
- Wall time: 1,127 s.

## Field scope

`GF(2)`.  Brauer tree algebras are special biserial with no bands, so a
string-combinatorics field-independence lemma (same indecomposables, graph-map
Hom bases, basis-spanned traces and rejects over every field) is expected to
upgrade this scope to every field; that lemma is not yet a recorded claim,
so the certified scope remains characteristic two.
