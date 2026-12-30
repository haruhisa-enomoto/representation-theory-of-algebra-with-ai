# Exact four-support F/T certificate

Date: 2026-08-14T21:22:18.509783+09:00

Command: `bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py --contact-blocker-audit --write-current-certificate`

Conventions: four distinct labelled vertices; loop-free valuation-one arrows;
right-module AR translation; undefined internal tau means the translate lies
outside the four-set.

The program exhausts the R1--R8 over-approximation of all rooted induced
four-vertex patterns in an unvalued Auslander--Reiten quiver.  It computes the
exact positive factor ladders and verifies the current paper's
hook/double-hook/F/T classification.

| quantity | labelled patterns | isomorphism classes |
|---|---:|---:|
| terminating rooted | 6933 | 329 |
| killed | 1272 | 53 |
| hookless killed | 96 | 4 |
| fixed-bounce F | 72 | 3 |
| triangle T | 24 | 1 |
| double hook | 96 | 4 |

Periodic nonterminating patterns excluded by R8: `48`.

Classification violations: `0`; F/T overlaps: `0`; nonunique labels: `0`.

The same enumeration marks every preliminary fourth-vertex exit at a
projective-end hook.  The 528 labelled exits split into 384 survivors, 48
fixed returns, 72 diagonal returns, and 24 configurations of type T.  No
other blocker shape occurs, and every fixed return has a τ-fixed member.
