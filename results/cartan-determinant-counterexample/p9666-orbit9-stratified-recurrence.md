# P9666 orbit 9 stratified recurrence

Date: 2026-07-30T17:27:01+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbit 9 in `D36-S042-(2,4)-P9666`. Exact flatness leaves `2^22`
dimension-36 quotients among its `2^43` raw tail assignments.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbit9-stratified-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbit9-stratified-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbit9-stratified-recurrence/certificate.json`
- Completed runtime: `270.720` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

On the exact 22-parameter flat chart put

```text
p=z3+z7+z8+z14*z18+z17*z21,  q=z2+z6.
```

The coordinate modules give exact second-syzygy pairing formulas

```text
mult(M_x1,Omega^2(M_x1)) = 1-p,
mult(M_x0,Omega^2(M_x0)) = 2-p-q.
```

They close the `2^21` points with `p=0` and the `2^20` points with
`p=1,q=0`. On the remaining `2^20` points, a fixed `(2,2)`-dimensional
brick `B_9` divides `Omega^2(B_9)`. An exact 136-pair constant splitting
atlas covers that whole residual chart.

Thus all `2^22` flat tails are recurrence-closed and every corresponding
algebra has infinite global dimension. Three QPA oracle fibers independently
give composition-pairing ranks `1`, `1`, and `2`.

## Canonical implications

Claim 56 now contains 26 exact P9666 recurrence-closed homogeneous orbits,
leaving 49 outside the current certificates. The hunter recognizes orbit 9
from its exact fingerprint before ideal-template construction or traversal
of its `2^43` raw tail cube.
