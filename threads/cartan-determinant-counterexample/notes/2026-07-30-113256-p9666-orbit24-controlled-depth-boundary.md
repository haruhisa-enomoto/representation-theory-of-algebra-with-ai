# P9666 orbit 24 controlled-depth boundary

Date: 2026-07-30T11:32:56+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Scope

For homogeneous census orbit 24 of
`D36-S042-(2,4)-P9666`, the exact flat-tail chart has `2^22` points. The
depth-two `M_x1` recurrence leaves the `2^21`-point stratum

```text
p=z7+z9+z11*z16+z13*z18=1.
```

The durable verifier derives this chart from the literal homogeneous
fingerprint, constructs the actual Claim-60 minimal presentation for each
nonzero coordinate module

```text
M_x0, M_x1, M_(x0+x1),
```

and computes the Claim-57 pairing on `Omega^2`. It then derives the actual
top of each second syzygy, certifies the corresponding minimal projective
cover by complete unit-pivot kernels, computes `Omega^3`, and checks the
pairing again. Seven representative fibers are checked with the
source-faithful QPA Rust engine through its Python binding.

## Exact detector failure

On all `2^21` residual tails, every one of the three coordinate modules has
pairing rank zero at both `Omega^2` and `Omega^3`.

The exact third-syzygy strata are:

```text
M_(x0+x1):
  top Omega^2=(1,0),       dim Omega^3=(6,7).

M_x1:
  z1+z10=0: top=(4,1),     dim Omega^3=(31,35);
  z1+z10=1: top=(3,1),     dim Omega^3=(23,26).

M_x0:
  on all four (z12,z13) charts,
  top Omega^2=(3,2),       dim Omega^3=(24,27).
```

This is a complete failure of the present coordinate-module recurrence
detector through depth three on the displayed stratum. It is not evidence
that any algebra has finite global dimension, does not prove infinite
global dimension, and does not close orbit 24.

The calculation prevents an unproductive generic policy of automatically
building depth-three coordinate-module charts whenever the depth-two excess
vanishes. Future work on this family must use another module, a deeper but
structurally motivated recurrence, or a different obstruction.

## Reproduction

Conventions are `GF(2)`, right modules, left-to-right path multiplication,
and algebra dimension 36.

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit24-controlled-depth/verify.py
```

The completed run used CPython 3.12.11 and `qpa-rust` package `0.1.0`. Its
recorded verification time was `282.668` seconds; measured wall time was
`295.39` seconds. The ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit24-controlled-depth/certificate.json
```

All finite work limits are completion-safe: a limit miss raises and gives no
mathematical conclusion.

## Canonical implications

- Orbit 24 remains outside Claim 56.
- Controlled depth is an exact certificate method, not a default runner
  stage; on this residual the three natural coordinate modules close
  nothing through `Omega^3`.
