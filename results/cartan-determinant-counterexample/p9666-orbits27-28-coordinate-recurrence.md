# P9666 orbits 27--28 coordinate recurrence

Date: 2026-07-30T19:21:26+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbits 27 and 28 in `D36-S042-(2,4)-P9666`. Their exact flat families have
respectively `2^21` and `2^22` points among `2^46` raw tail assignments per
orbit.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits27-28-coordinate-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits27-28-coordinate-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits27-28-coordinate-recurrence/certificate.json`
- Completed runtime: `326.375` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

On orbit 27 the coordinate module `M_x1` divides
`Omega^2(M_x1)` with constant multiplicity two throughout the exact
`2^21`-point chart. The three block ranks are `(7,8,17)`.

On orbit 28 the block unit ranks are `(8,8,18)`, and the only residual block
has one column. Hence `M_x1 | Omega^2(M_x1)` with multiplicity at least one
throughout the exact `2^22`-point chart.

Thus every flat tail in both orbits has infinite global dimension. Four QPA
oracle fibers agree with the symbolic recurrences.

## Canonical implications

Claim 56 now contains 35 exact P9666 recurrence-closed homogeneous orbits,
leaving 40 outside the current certificates. In particular, homogeneous
orbits 1 through 28 are consecutively closed. The hunter recognizes orbits
27 and 28 before ideal-template construction or tail traversal.
