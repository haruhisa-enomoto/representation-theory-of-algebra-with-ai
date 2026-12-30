Date: 2026-07-16T13:15:29+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Whole-module layer transposes do not realize the pairing

## Measured

On lollipop's level-forced pair `E = {2,4,6} -> F = {0,4,5}` (indices as
in `2026-07-16-131021-...md`), the transposes of the radical layers of
the whole coordinate quotient were computed exactly:

    B_E-cov dims = [1,4,0,2,0,3,0]
    Tr(J^0 B_E) = [3,1,1,3,2,3,6]
    Tr(J^1 B_E) = [3,0,1,2,1,1,4]
    Tr(J^2 B_E) = [2,0,0,1,0,0,2]
    Tr(J^3 B_E) = [1,0,0,1,0,0,1]

None equals the contravariant dims of ANY member of `S - Q` (the true
partner has `B_F-contra = [0,2,1,2,0,0,3]`).  So the invertible-pair
transport does NOT act on entire coordinate quotients: consistent with
[I3] 6.2's actual hypotheses, the pairing must be computed per
indecomposable summand on a wall-avoiding layer WINDOW (the `pd >= 2`
condition delimits which layers participate), and reassembled.  The
windowed per-summand transport is the remaining construction; its inputs
(defect supports, multiplicities, radical depths per control) are all
recorded in `data/op-invariance/violation_swap_pairing.json`.

## Session-state summary of the pairing problem

Validated: mutual violation swap as the exchange datum (tree and loop
controls).  Refuted/insufficient as selection data: support
disjointness (both variants), depth thresholds, multiplicities, round
layers, whole-module layer transposes.  Remaining: the windowed
per-summand [I3] transport — precisely scoped, inputs recorded.

## Proposed ledger changes

- Record the negative under O14 (whole-module transposes excluded;
  windowed per-summand transport is the open construction).
