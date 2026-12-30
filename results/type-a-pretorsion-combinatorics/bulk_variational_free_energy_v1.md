# Computation: common bulk variational free energy

Date: 2026-08-12T05:31:48.997610+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Compare the finite-rank scaled logarithmic moment generating functions
of the first- and second-kind q-Gandhi path models with the common
variational limit, at the exact ranks and real tilt parameters recorded
in the machine-readable artifact.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/bulk_variational_free_energy.py`
- Backend: floating weighted-Dyck-path transfer plus SciPy quadrature/root solving
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/bulk_variational_free_energy.py`
- Seed: none; the computation is deterministic

## Output

- Machine-readable artifact: `data/type-a-pretorsion-combinatorics/bulk_variational_free_energy_v1.json`
- The program is the re-verifier.

## Result

Both finite-rank families approach the same displayed variational value
throughout the stated grid.  This numerical convergence table is a
bounded sanity check; the all-rank limit is supplied by the path
large-deviation proof.

| `s` | `n` | limit | pretorsion minus limit | image-closed minus limit |
|---:|---:|---:|---:|---:|
| -1 | 40 | -0.195538018 | -1.501e-03 | -9.120e-03 |
| -1 | 80 | -0.195538018 | -7.552e-04 | -4.585e-03 |
| -1 | 160 | -0.195538018 | -3.788e-04 | -2.298e-03 |
| -0.5 | 40 | -0.099521581 | -1.089e-03 | -4.833e-03 |
| -0.5 | 80 | -0.099521581 | -5.448e-04 | -2.427e-03 |
| -0.5 | 160 | -0.099521581 | -2.725e-04 | -1.216e-03 |
| 0.5 | 40 | 0.103165936 | +1.797e-03 | +5.401e-03 |
| 0.5 | 80 | 0.103165936 | +8.949e-04 | +2.708e-03 |
| 0.5 | 160 | 0.103165936 | +4.465e-04 | +1.356e-03 |
| 1 | 40 | 0.210106456 | +4.332e-03 | +1.139e-02 |
| 1 | 80 | 0.210106456 | +2.153e-03 | +5.706e-03 |
| 1 | 160 | 0.210106456 | +1.074e-03 | +2.856e-03 |

The action-integral and integrated-`lambda` formulas agree to at
least the precision recorded in the machine-readable artifact.
