# P9666 orbit-24 controlled-depth experiment

Date: 2026-07-30

Agent: codex

This experiment reproduces the exact `GF(2)` computation on homogeneous
P9666 census orbit 24 and its filtered tails.  It starts from the literal
homogeneous fingerprint in `fixture.py`; it does not import discovery files
from `.research-scratch`.

## Scope

The program:

1. derives the first nonlinear flatness chart in degree seven;
2. exhausts the degree-eight and degree-nine flatness conditions;
3. restricts the resulting `2^22`-tail flat family to the `2^21`-tail
   stratum

   ```text
   p=z7+z9+z11*z16+z13*z18=1;
   ```

4. constructs the actual Claim-60 minimal presentation of `Omega(M_ell)`
   for all three nonzero functionals `ell` on `span(x0,x1)`;
5. computes the coordinate-module composition pairing at `Omega^2`;
6. constructs the actual minimal projective covers of `Omega^2`, using the
   exact top strata forced by the calculation, and computes the pairing at
   `Omega^3`; and
7. checks seven representative fibers with the source-faithful QPA Rust
   engine through its Python binding.

The coefficient field is `GF(2)`.  Modules are right modules, and paths are
multiplied left-to-right.  The algebra has dimension `36`.

## Result

For every one of the `2^21` tails in the displayed stratum, the
coordinate-module pairing rank is zero at both `Omega^2` and `Omega^3` for
all three nonzero coordinate modules:

```text
M_x0,  M_x1,  M_(x0+x1).
```

The exact second-syzygy tops and third-syzygy dimensions are:

```text
M_(x0+x1):
  top Omega^2=(1,0),       dim Omega^3=(6,7).

M_x1:
  z1+z10=0: top=(4,1),     dim Omega^3=(31,35);
  z1+z10=1: top=(3,1),     dim Omega^3=(23,26).

M_x0:
  on each (z12,z13) chart:
  top Omega^2=(3,2),       dim Omega^3=(24,27).
```

This is an exact failure of this coordinate-module recurrence detector
through depth three.  It does **not** close the family, prove infinite global
dimension, establish finite global dimension, or produce a Cartan
counterexample.

## Reproduction

From the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit24-controlled-depth/verify.py
```

The ignored machine-readable certificate is written to:

```text
data/cartan-determinant-counterexample/
p9666-orbit24-controlled-depth/certificate.json
```

The completed 2026-07-30 run used Python `3.12.11` and `qpa-rust` package
`0.1.0`.  Its recorded verification time was `282.668` seconds; measured
wall time for the command was `295.39` seconds.  The finite work limits in
the certificate are completion-safe: reaching one raises rather than
silently treating an incomplete calculation as closure.
