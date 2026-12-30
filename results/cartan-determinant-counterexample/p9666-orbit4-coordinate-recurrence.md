# P9666 orbit 4 coordinate recurrence

Date: 2026-07-30T16:08:16+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbit 4 in `D36-S042-(2,4)-P9666`. Exact flatness leaves `2^21`
dimension-36 quotients among its `2^49` raw tail assignments.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbit4-coordinate-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbit4-coordinate-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbit4-coordinate-recurrence/certificate.json`
- Completed runtime: `167.537` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

Let `M_x0` be the right coordinate module of dimension vector `(1,1)` on
which `x0=1` and every other arrow is zero. Uniform symbolic projective
covers give

```text
dim Omega(M_x0)   = (7,8),
dim Omega^2(M_x0) = (18,20),
dim Omega^3(M_x0) = (32,36),
dim Omega^4(M_x0) = (76,85).
```

Claim 57's coordinate blocks on the fourth syzygy have unit ranks
`(58,67,133)`. Their residual rank caps are `(4,2,0)`, so

```text
mult(M_x0,Omega^4(M_x0)) >= 133-(58+4)-(67+2) = 2.
```

Therefore `M_x0 | Omega^4(M_x0)` on all `2^21` flat tails, and every flat
algebra in orbit 4 has infinite global dimension. Two QPA oracle fibers
independently give composition-pairing ranks `8` and `7`.

## Canonical implications

Claim 56 now contains 23 exact P9666 recurrence-closed homogeneous orbits,
leaving 52 outside the current certificates. The hunter recognizes orbit 4
from its exact fingerprint before ideal-template construction or traversal
of its `2^49` raw tail cube.
