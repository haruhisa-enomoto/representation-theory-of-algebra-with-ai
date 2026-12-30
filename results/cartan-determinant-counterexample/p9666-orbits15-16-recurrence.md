# P9666 orbits 15--16 recurrence

Date: 2026-07-30T18:29:07+09:00

Agent: codex

Status: verified-computationally over `GF(2)`

## Scope

The maintained computation checks every filtered completion of homogeneous
orbits 15 and 16 in `D36-S042-(2,4)-P9666`. Their exact flat families have
respectively `2^21` and `2^23` points among `2^46` raw tail assignments per
orbit.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits15-16-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits15-16-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits15-16-recurrence/certificate.json`
- Completed runtime: `374.141` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

On orbit 15 the coordinate module `M_x1` divides
`Omega^2(M_x1)` throughout the exact `2^21`-point chart. Claim 57's block
bound is

```text
17-(7+1)-8 = 1.
```

On orbit 16, put

```text
a=z10,  c=z0+z8+z15*z20+z17*z21.
```

The `a=0` stratum is closed by `M_x0 | Omega^2(M_x0)`, and `a=1,c=0` by
`M_x1 | Omega^2(M_x1)`. On `a=c=1`, a fixed `(2,2)`-dimensional brick
`B_16` divides its first syzygy; its symbolic composition pairing has
literal unit rank one on the whole residual `2^21`-point chart.

Thus every flat tail in both orbits has infinite global dimension. Five QPA
oracle fibers agree with the symbolic recurrences.

## Canonical implications

Claim 56 now contains 31 exact P9666 recurrence-closed homogeneous orbits,
leaving 44 outside the current certificates. In particular, homogeneous
orbits 1 through 24 are consecutively closed. The hunter recognizes orbits
15 and 16 before ideal-template construction or tail traversal.
