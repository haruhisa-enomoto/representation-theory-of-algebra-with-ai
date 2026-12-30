# P9666 orbit 3 coordinate recurrence

Date: 2026-07-30T11:47:04+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Exact family

This is homogeneous census orbit 3 of
`D36-S042-(2,4)-P9666`, with Cartan matrix `((8,9),(9,10))`, arrows
`(2,4)`, and radical layers

```text
((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

The literal homogeneous fingerprint has 49 same-parity tail coordinates,
so its raw tail cube has size `2^49`. Exact stagewise flatness gives a
23-parameter Boolean chart, hence `2^23` flat tails.

The verifier derives the nonlinear degree-seven chart, exhausts the
degree-eight rank condition, recharts its flat locus, and verifies degree
nine. It then constructs the complete symbolic 36-dimensional quotient and
the actual Claim-60 presentations of the three binary coordinate modules.

## Recurrence cover

On the full chart, the Claim-57 blocks for `M_x1` reduce to

```text
C~I8,       D~I9 direct_sum [z8],       T~I18.
```

Therefore `M_x1` occurs once in `Omega^2(M_x1)` on the `z8=0` stratum,
closing `2^22` tails. The residual `z8=1` stratum has `2^22` tails.

Put

```text
f=z0+z9+z15*z19+z18*z22.
```

For `M_x0` on `z8=1`, the second-syzygy blocks are

```text
C~I15 direct_sum [f],       D~I17,       T~I33.
```

Thus `M_x0` occurs once in `Omega^2(M_x0)` when `f=0`, closing another
`2^21` tails.

On `z8=1,f=1`, the actual top of `Omega^2(M_x0)` is `(3,2)`. Its certified
minimal projective cover has third-syzygy dimension vector `(24,27)`, and
the third-syzygy blocks reduce to

```text
C~I20,
D~I21 direct_sum [z11],
T~I42 direct_sum [z11].
```

The residual ranks cancel, so the pairing rank is identically one. This
closes the final `2^21` tails. Independently, on the same stratum
`M_(x0+x1)` has second-syzygy top `(2,0)`, third-syzygy dimension vector
`(14,16)`, and constant blocks `(I12,I13,I26)`, again giving pairing rank
one.

Consequently all `2^23=8,388,608` flat tails have a coordinate module as a
direct summand of one of its positive syzygies. Every algebra in orbit 3 has
infinite global dimension.

## Oracle checks and reproduction

Six representative fibers were checked with the source-faithful QPA Rust
engine through its Python binding. They cover `z8=0`, the depth-two
`z8=1,f=0` stratum, both values of the depth-three `z11` residual on
`z8=1,f=1`, and the independent sum-module detector.

Conventions are `GF(2)`, right modules, and left-to-right path
multiplication.

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit3-recurrence/verify.py
```

The completed CPython 3.12.11 / `qpa-rust` 0.1.0 run recorded `154.761`
verification seconds and `163.12` wall seconds. The ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit3-recurrence/certificate.json
```

All finite work limits are completion-safe.

## Canonical implications

- Claim 56 expands from twelve to thirteen exact P9666 recurrence-closed
  homogeneous orbits; 62 remain outside its certificates.
- The canonical pre-tail registry closes this orbit before constructing
  ideal-row templates or enumerating its `2^49` raw tail cube.
- This realizes Claim 58's controlled-depth route after two successive
  exact rank strata and supplies an independent coordinate-module check on
  the final stratum.
