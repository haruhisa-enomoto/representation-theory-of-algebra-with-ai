# ENO-018: exact checks of approximation reconstruction

Date: 2026-09-14T07:58:08+09:00
Agent: /root
Status: verified-computationally in the finite scope below

The graph-only algorithm agrees with QPA's actual minimal right
approximations in all 1,180 recorded cases, for both source and kernel
indecomposable multiplicities. This checks the implementation of the
[general proof](../../threads/enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md).

| Algebra | Field | Indecomposables | Supports tested | Approximations |
|---|---|---:|---:|---:|
| k[x]/(x⁴) | GF(5) | 4 | all 16 | 64 |
| k(1→2←3) | GF(5) | 6 | all 64 | 384 |
| k(1⇄2)/(all length-three paths) | GF(5) | 6 | all 64 | 384 |
| k(1→2←3, 4→2) | GF(2) | 12 | 29 specified below | 348 |

The D₄ supports are empty, full, every singleton, every complement of a
singleton, all projectives, all injectives, and all simples. All
indecomposable targets are tested for each support. This is not an
all-support D₄ census. The D₄ cases include source and kernel
multiplicities of two.

## Reproduction and manifest

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/enomoto-questions/eno018_approximation_check.py --out data/enomoto-questions/eno018-approximation-check.json
uv run pytest -q tests/test_finite_ar_reconstruction.py
```

- Engine: qpa-rust 0.1.0 through its Python bindings; the qpa preflight passed.
- Data: `data/enomoto-questions/eno018-approximation-check.json` (ignored).
- Program: [eno018_approximation_check.py](../../experiments/enomoto-questions/eno018_approximation_check.py).
- Graph algorithm: [finite_ar_reconstruction.py](../../lib/finite_ar_reconstruction.py).
- Conventions: right modules, row actions, traversal-order path products and
  map composition. The general proof is written for left modules and
  applies to this computation by passing to the opposite algebra.
- Every named algebra is split; the left arrow multiplicities are therefore
  the transpose of the right ones. Unequal valuations are checked separately
  by the mathematical B₂ fixture in the unit tests.
- QPA AR knitting exhausted the queue in every case and matched the
  independently expected indecomposable count. The input presentation and
  generator order are explicit in the program.
- QPA computes AR sequences, radicals, minimal approximations, kernels,
  decomposition and isomorphism tests. The new algorithm receives only the
  four middle/translation matrices and the chosen support.
- The JSON records the software version, field, module side, completed
  catalogs, ordered dimension vectors, four AR matrices, all support masks
  and every checked source/kernel vector. Required invariants:
  `complete=true`, `total_checks=1180`, four completed catalogs, and no
  vector mismatch.
- Three unit tests pass: unequal B₂ valuations (including a two-generator
  source), local cyclic/projective and non-epic approximations, and
  disconnected semisimple/identity boundaries.

The program checkpoints completed algebra cases and reports an exception
with `complete=false` if a later case fails. There is no random candidate
sampling and no coverage cap on AR knitting or the graph ladders.
