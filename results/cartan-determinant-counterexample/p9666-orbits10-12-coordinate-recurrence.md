# P9666 orbits 10--12 coordinate recurrence

Date: 2026-07-30T17:57:48+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbits 10, 11, and 12 in `D36-S042-(2,4)-P9666`. Their exact flat families
have respectively `2^21`, `2^22`, and `2^21` points among `2^43` raw tail
assignments per orbit.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits10-12-coordinate-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits10-12-coordinate-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits10-12-coordinate-recurrence/certificate.json`
- Completed runtime: `459.124` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

Let `M_x0` be the right coordinate module of dimension vector `(1,1)` on
which `x0=1` and every other arrow is zero. Its actual second syzygy has
dimension vector `(18,20)` in all three orbits. Claim 57's coordinate blocks
reduce to

```text
orbit 10: (I_14 direct_sum S_C, I_16, I_32),
orbit 11: (I_15 direct_sum S_C, I_16, I_33),
orbit 12: (I_14 direct_sum S_C, I_16, I_32),
```

where `S_C` is scalar. The recurrence multiplicity is therefore at least one
everywhere. Thus `M_x0 | Omega^2(M_x0)` on every flat tail, and all three
orbits have infinite global dimension. Two QPA oracle fibers per orbit give
composition-pairing ranks `2` and `1`.

## Canonical implications

Claim 56 now contains 29 exact P9666 recurrence-closed homogeneous orbits,
leaving 46 outside the current certificates. The hunter recognizes orbits
10--12 from their exact fingerprints before ideal-template construction or
tail traversal.
