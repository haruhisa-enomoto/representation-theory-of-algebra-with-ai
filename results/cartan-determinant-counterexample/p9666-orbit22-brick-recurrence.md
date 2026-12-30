# P9666 orbit 22 brick recurrence

Date: 2026-07-30T15:31:51+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Scope

The computation checks every filtered completion of homogeneous census
orbit 22 in `D36-S042-(2,4)-P9666`. The orbit has `2^46` raw tail
assignments. Exact flatness leaves a 23-parameter Boolean chart, hence
`2^23` flat presentations.

The algebras are split basic over `GF(2)`, modules are right modules, and
paths multiply from left to right.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbit22-brick-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbit22-brick-recurrence/verify.py
  ```

- Ignored certificate:
  `data/cartan-determinant-counterexample/p9666-orbit22-brick-recurrence/certificate.json`
- Completed runtime: `163.470` seconds.
- All work limits are completion-safe; a limit miss cannot produce a closure.

## Result

Let `M_22` be the fixed right brick of dimension vector `(2,2)` with

```text
x0=((0,0),(1,0)), x1=((0,1),(0,0)),
y0=((0,0),(0,1)), y1=y2=y3=0.
```

It is cyclic from the row `(1,1)` at vertex zero. Uniform symbolic
projective-cover calculations give

```text
dim P(M_22)=(8,9),   dim Omega(M_22)=(6,7),
dim P(Omega(M_22))=(17,19),   dim Omega^2(M_22)=(11,12).
```

Only 18 of the 23 chart parameters occur in the second-syzygy arrows. An
exact bit-parallel atlas of 288 constant injection-retraction pairs covers
all `2^18` active assignments; each pair is checked by the module-map
identities and has retraction composed with injection equal to the identity
of `M_22`. The remaining five parameters are inactive, so the atlas covers
all `2^23` flat tails. Thus

```text
M_22 | Omega^2(M_22)
```

throughout the family, and every flat algebra in orbit 22 has infinite
global dimension.

Two QPA oracle fibers independently reproduce the quotient, both projective
covers, both syzygies, and positive composition-pairing ranks. Their Hom
dimension/pairing-rank triples are `(5,4,1)` and `(4,4,2)`.

## Canonical implications

Claim 56 now contains 22 exact P9666 recurrence-closed homogeneous orbits,
leaving 53 outside the current certificates. The hunter recognizes orbit 22
from its exact fingerprint before ideal-template construction or traversal
of its `2^46` raw tail cube.
