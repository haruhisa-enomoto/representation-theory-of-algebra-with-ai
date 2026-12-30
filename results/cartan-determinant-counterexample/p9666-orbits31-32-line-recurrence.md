# P9666 orbits 31--32 line recurrence

Date: 2026-07-30T20:05:35+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbits 31 and 32 in `D36-S042-(2,4)-P9666`. Each exact flat family has
`2^21` points among `2^43` raw tail assignments.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits31-32-line-recurrence/verify.py`
- Reusable APIs:
  `p9666_line_omega2_record`, `p9666_exact_flat_chart`,
  `gf2_boolean_line_module_omega2`, and
  `gf2_qpa_composition_pairing`.
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits31-32-line-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits31-32-line-recurrence/certificate.json`
- Completed runtime: `294.808` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

On both orbits, the line module `M_(x0+x1)` divides its second syzygy with
constant multiplicity one throughout the exact flat family. Its first two
syzygy dimension vectors are `(7,8)` and `(2,2)`, and Claim 57's three block
ranks are `(1,1,3)` with no residual.

Thus every flat tail in both orbits has infinite global dimension. Four QPA
oracle fibers agree with the symbolic recurrences.

## Canonical implications

Claim 56 now contains 39 exact P9666 recurrence-closed homogeneous orbits,
leaving 36 outside the current certificates. In particular, homogeneous
orbits 1 through 32 are consecutively closed. The hunter recognizes orbits
31 and 32 before ideal-template construction or tail traversal.
