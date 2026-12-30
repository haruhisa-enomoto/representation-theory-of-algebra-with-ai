# P9666 orbits 25--26 recurrence

Date: 2026-07-30T18:59:41+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbits 25 and 26 in `D36-S042-(2,4)-P9666`. Their exact flat families have
respectively `2^21` and `2^22` points among `2^43` raw tail assignments per
orbit.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits25-26-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits25-26-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits25-26-recurrence/certificate.json`
- Completed runtime: `363.417` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

On orbit 25 the coordinate module `M_x1` divides
`Omega^2(M_x1)` throughout the exact `2^21`-point chart. Claim 57's block
bound is

```text
17-(7+1)-8 = 1.
```

On orbit 26, put

```text
p=z3+z6+z7+z8+z14*z19+z16*z21,
q=z0+z9.
```

The `p=0` stratum is closed by `M_x0 | Omega^2(M_x0)`, and `p=1,q=0` by
`M_x1 | Omega^2(M_x1)`. On `p=q=1`, a fixed `(2,2)`-dimensional brick
`B_26` divides its second syzygy; an exact 51-pair splitting atlas covers
the residual `2^20`-point chart.

Thus every flat tail in both orbits has infinite global dimension. Five QPA
oracle fibers agree with the symbolic recurrences.

## Canonical implications

Claim 56 now contains 33 exact P9666 recurrence-closed homogeneous orbits,
leaving 42 outside the current certificates. In particular, homogeneous
orbits 1 through 26 are consecutively closed. The hunter recognizes orbits
25 and 26 before ideal-template construction or tail traversal.
