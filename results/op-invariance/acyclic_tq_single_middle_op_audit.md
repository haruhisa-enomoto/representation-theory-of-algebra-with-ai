# Acyclic single-middle translation-quiver OP audit

- Date: 2026-07-13
- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`
- Data: `data/op-invariance/acyclic_tq_single_middle_op_audit.json`
- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py --single-middle-op-audit-only`
- Convention: unvalued connected acyclic translation quivers; every nonprojective mesh is nonempty and has one predecessor; profiles grade by kept size.

For each old projective `p`, `d_p` counts nonprojectives whose unique predecessor is `p`. The predicted deleted-set polynomial is `prod_p (1+t(1+t)^d_p)`, equivalently the kept profile is `q^f prod_p ((1+q)^d_p+q^(d_p+1))` with `f` forced-kept vertices.

| n | connected TQs | nonempty meshes | single-middle | branching boundary | subset-side checks | degree misses | formula misses | profile misses |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 | 0 | 8 | 0 | 0 | 0 |
| 3 | 12 | 5 | 5 | 0 | 80 | 0 | 0 | 0 |
| 4 | 156 | 49 | 47 | 2 | 1504 | 0 | 0 | 0 |
| 5 | 3942 | 926 | 865 | 61 | 55360 | 0 | 0 | 0 |
| 6 | 180498 | 32857 | 30447 | 2410 | 3897216 | 0 | 0 | 0 |

**Verdict:** All 31365 connected single-middle presentations satisfy the Q/S root-degree, explicit-formula, and ladder-profile identities; subset-side checks=3954168.

## Hostile AR controls

| control | acyclic | single-middle | theorem applies | formula match | profile symmetric |
|---|:---:|:---:|:---:|:---:|:---:|
| `A3_fork` | True | False | False | False | True |
| `A3_line` | True | False | False | False | True |
| `A3_rad2` | True | True | True | True | True |
| `D4_star` | True | False | False | False | True |
| `lollipop_dual` | False | False | False | False | True |

`A3_rad2` is the applicable positive control, with root degrees `[0,1,1]`. The hereditary A3 fork and line have a two-predecessor mesh; D4 has three-predecessor meshes; the lollipop is cyclic and also has branching meshes. These exclusions are hypotheses, not failed conclusions.

The first object outside the theorem has a branching two-predecessor mesh on four vertices; its full certificate is stored in the JSON. Its profile is still reversal-symmetric, so it is a boundary of the star formula, not an OP counterexample.
The stored boundary profiles are `[1, 4, 5, 3, 1]` and `[1, 4, 5, 3, 1]`.
