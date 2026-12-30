# P9666 orbit 24 controlled-depth boundary

Status: verified-computationally over `GF(2)`.

The exact P9666 orbit-24 flat family has `2^22` tails. After the ordinary
depth-two recurrence screen, the unresolved stratum

```text
z7+z9+z11*z16+z13*z18=1
```

has `2^21` tails.

On this entire stratum the three nonzero coordinate modules
`M_x0`, `M_x1`, and `M_(x0+x1)` all have zero Claim-57 composition-pairing
rank at both `Omega^2` and `Omega^3`. Their actual second-syzygy tops and
minimal projective covers are derived symbolically, and seven representative
fibers agree with the source-faithful QPA Rust engine.

This is an exact detector failure, not a global-dimension conclusion. Orbit
24 remains open.

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit24-controlled-depth/verify.py
```

The CPython 3.12.11 / `qpa-rust` 0.1.0 run recorded `282.668` seconds. The
ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit24-controlled-depth/certificate.json
```

The detailed scope and interpretation are in
[`2026-07-30-113256-p9666-orbit24-controlled-depth-boundary.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-113256-p9666-orbit24-controlled-depth-boundary.md).
