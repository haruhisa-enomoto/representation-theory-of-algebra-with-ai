# Integer mesh elimination verification

Date: 2026-09-15T21:41:16+09:00
Agent: /root
Status: verified-computationally

The integer elimination recognition and closure procedures pass on all
4,240 supports in the following previously certified AR graphs:

| Preserved category | Original field | Indecomposables | Supports checked | Closed supports |
| --- | --- | ---: | ---: | ---: |
| k[x]/(x⁴) | GF(5) | 4 | 16 | 3 |
| A₃: 1→2←3 | GF(5) | 6 | 64 | 35 |
| Two-cycle modulo length-three paths | GF(5) | 6 | 64 | 29 |
| D₄: three arrows into vertex 2 | GF(2) | 12 | 4,096 | 361 |

The original right-module conventions, indecomposable orders, AR graph
certification and QPA extension witnesses are in the
[ENO-011 result](eno011-extension-check.md). This run reads that preserved
certificate; it does not rerun QPA or perform module operations.

For each support, the new Boolean result equals the prior certified result.
Each rejection supplies nonnegative integer coefficients on nonprojective
meshes; direct multiplication verifies that all complementary coordinates
are nonpositive and that the reported forced set consists exactly of the
strictly negative ones. The iterated closure agrees with the intersection
of all previously certified closed supersets. Thus this compares two
recognition procedures and checks all certificates, without using the
new elimination procedure as its own closure oracle.

The scope is these given finite AR graphs. The
[proof](../../threads/enomoto-questions/notes/2026-09-15-214116-integer-mesh-elimination-for-extension-closure.md)
supplies the general representation-finite Artin statement.

## Reproduction manifest

- Program: `experiments/enomoto-questions/finite_ar_mesh_elimination.py`.
- Command: `uv run python experiments/enomoto-questions/finite_ar_mesh_elimination.py`.
- Backend: Python 3.12.11, standard-library integer arithmetic and
  `lib/finite_ar_reconstruction.py`. The new methods do not invoke Z3,
  SymPy, QPA or a determinant routine.
- Input: `data/enomoto-questions/eno011-extension-check.json`; its
  regeneration command is in the linked ENO-011 result.
- Input SHA-256:
  `036b5c39d47c07c4a5226d5cd04ca2dd932b6f68745e844dde656a25d5327877`.
- Output: `data/enomoto-questions/finite-ar-mesh-elimination.json`.
- Run: 2026-09-15T21:40:47.349068+09:00; deterministic inputs and
  enumeration, no random seed or coverage cap. Timing and timestamp
  fields vary between runs.
- Expected invariants: all counts in the table; all 4,240 recognition,
  certificate and closure comparisons pass. The output records the input
  matrices, support masks, closure masks, forced vertices, integer mesh
  coefficients and eliminated vertex orders.

Targeted maintained tests in `tests/test_finite_ar_extension_closure.py`
also compare all supports of a valued B₂ input with the existing exact
weight solver and cover semisimple and linear A₃ cancellation boundaries.
