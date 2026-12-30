# Computation: sine-arch Hessian linear response

Date: 2026-08-12T05:46:25.912923+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Compare the closed inverse-Hessian response with a centered finite
difference of the exact tilted variational arch, on the ascending-half
grid recorded in the machine-readable artifact.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/sine_arch_linear_response.py`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/sine_arch_linear_response.py`
- Backend: SciPy quadrature/root solving and closed response formulas
- Seed: none; the computation is deterministic

## Result

- maximum profile-response discrepancy: `2.654e-11`
- inverse-Hessian shape variance: `0.006136970305721`
- closed shape variance: `0.006136970305721`
- shape plus label variance: `0.014580402275916`
- closed total variance: `0.014580402275916`

The response and variance identities agree throughout the stated
bounded numerical scope.  The analytic Hessian and Green-kernel
calculation, rather than this floating check, supplies the proof.

Machine-readable artifact:
`data/type-a-pretorsion-combinatorics/sine_arch_linear_response_v1.json`.
