# P9666 orbit 3 coordinate recurrence

Status: verified-computationally over `GF(2)`.

Homogeneous orbit 3 of `D36-S042-(2,4)-P9666` has `2^49` raw tail
assignments and exactly `2^23` flat tails. The exact recurrence cover is:

```text
z8=0:
  M_x1 divides Omega^2(M_x1), pairing rank 1, 2^22 tails.

z8=1, f=z0+z9+z15*z19+z18*z22=0:
  M_x0 divides Omega^2(M_x0), pairing rank 1, 2^21 tails.

z8=1, f=1:
  M_x0 divides Omega^3(M_x0), pairing rank 1, 2^21 tails.
```

On the final stratum `M_(x0+x1)` independently divides its third syzygy.
Thus every algebra in this homogeneous orbit has infinite global dimension.

The verifier derives both Boolean flat charts, constructs the complete
symbolic quotient and actual minimal covers, and checks six representative
fibers with the source-faithful QPA Rust engine.

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit3-recurrence/verify.py
```

The CPython 3.12.11 / `qpa-rust` 0.1.0 run recorded `154.761` verification
seconds and `163.12` wall seconds. The ignored certificate is

```text
data/cartan-determinant-counterexample/
p9666-orbit3-recurrence/certificate.json
```

The complete argument and block ranks are in
[`2026-07-30-114704-p9666-orbit3-coordinate-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-114704-p9666-orbit3-coordinate-recurrence.md).
