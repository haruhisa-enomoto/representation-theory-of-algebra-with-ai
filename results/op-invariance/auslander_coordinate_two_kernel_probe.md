# Auslander-coordinate second-syzygy defect atlas

Script: `experiments/op-invariance/auslander_coordinate_two_kernel_probe.py`
Command: `uv run python experiments/op-invariance/auslander_coordinate_two_kernel_probe.py`
Date: 2026-07-16T07:14:06+09:00
Conventions: GF(2); zero-based QPA indecomposable indices; hom bases from the QPA oracle as source-dim x target-dim matrices; covariant modules use post-composition, contravariant use pre-composition; minimal covers via category radical (cross homs + non-invertible endomorphisms); m(E) = top multiplicities of Omega^2(B_E); closure families from the direct-sum-safe trace/joint-kernel oracles; scope is exactly the listed fixed algebras over GF(2)

For every subset E of ind(mod A), the coordinate quotient B_E of the Auslander category has a second syzygy on each side; its vanishing is the closure dictionary and its top multiplicities are the canonical defect vector.  The handedness column records which module variance detects which closure side on each control; the distribution column reports whether the (|E|, total defect) bivariate distributions agree between the two sides.

| case | n | covariant side | contravariant side | (size, defect) distributions equal |
|---|---:|---|---|---|
| A2_linear | 3 | submodule | quotient | True |
| kx2_selfinj | 2 | quotient | quotient | True |
| A3_linear | 6 | submodule | quotient | True |
| A3_zigzag | 6 | submodule | quotient | False |
| lollipop_r3 | 7 | submodule | quotient | False |
| nak_A4_rad2 | 7 | submodule | quotient | True |
| res7_k2 | 6 | submodule | quotient | True |
