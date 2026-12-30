# P9666 orbit 8 coordinate recurrence

Date: 2026-07-30T16:36:36+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbit 8 in `D36-S042-(2,4)-P9666`. Exact flatness leaves `2^22`
dimension-36 quotients among its `2^46` raw tail assignments.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits7-8-coordinate-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits7-8-coordinate-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits7-8-coordinate-recurrence/certificate.json`
- Completed combined runtime: `304.042` seconds; orbit-8 component:
  `158.148` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

Let `M_x1` be the right coordinate module of dimension vector `(1,1)` on
which `x1=1` and every other arrow is zero. Its actual second syzygy has
dimension vector `(10,11)`. Claim 57's coordinate blocks reduce to

```text
C=I_8,  D=I_8 direct_sum S_D,  T=I_18,
```

where `S_D` has only one column. Hence

```text
mult(M_x1,Omega^2(M_x1)) >= 18-8-(8+1) = 1.
```

Therefore `M_x1 | Omega^2(M_x1)` on all `2^22` flat tails, and every flat
algebra in orbit 8 has infinite global dimension. Two QPA oracle fibers
independently give composition-pairing ranks `2` and `1`.

## Canonical implications

Claim 56 now contains 25 exact P9666 recurrence-closed homogeneous orbits,
leaving 50 outside the current certificates. The hunter recognizes orbit 8
from its exact fingerprint before ideal-template construction or traversal
of its `2^46` raw tail cube.
