# P9666 orbits 43 and 44 recurrence closure

Date: 2026-07-30T13:23:44+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Scope

The computation checks every filtered completion of homogeneous census
orbits 43 and 44 in `D36-S042-(2,4)-P9666`. Each orbit has `2^43` raw tail
assignments. Exact flatness leaves respectively `2^23=8,388,608` and
`2^21=2,097,152` presentations.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbits43-44-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbits43-44-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbits43-44-recurrence/certificate.json`
- Completed runtime: `342.700` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Results

On orbit 43, the fixed right brick `M` of dimension vector `(2,2)` has

```text
x0=[[0,1],[0,0]], x1=[[0,1],[1,0]], y0=0,
y1=[[1,0],[0,0]], y2=y3=0.
```

Its projective cover has dimension vector `(8,9)`, its first syzygy has
dimension vector `(6,7)`, and the symbolic composition pairing has a literal
unit on the entire 23-parameter flat chart. Hence `M | Omega(M)` on all
`2^23` flat tails.

On orbit 44, the coordinate module `M_x1` has
`dim Omega^2(M_x1)=(10,11)`. Its exact block reductions are

```text
C ~ I6 direct_sum [c], D ~ I8, T ~ I16,
```

so the recurrence multiplicity is `2-c`. Exactly `2^20` flat tails have
multiplicity one and `2^20` have multiplicity two. Thus
`M_x1 | Omega^2(M_x1)` on all `2^21` flat tails.

Four QPA oracle fibers reproduce the quotient, cover, syzygy, brick, and
composition-pairing data, including both orbit-44 rank strata.

Consequently every raw tail assignment in either homogeneous orbit is
outside the profile or defines an algebra of infinite global dimension.

## Canonical implications

Claim 56 now contains sixteen exact P9666 recurrence-closed homogeneous
orbits, leaving 59 outside the current certificates. The hunter recognizes
orbits 43 and 44 from their exact homogeneous fingerprints before ideal
template construction or traversal of either `2^43` raw tail cube.
