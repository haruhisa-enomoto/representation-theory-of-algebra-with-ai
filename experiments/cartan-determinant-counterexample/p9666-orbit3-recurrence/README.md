# P9666 orbit-3 coordinate recurrence

Date: 2026-07-30

Agent: codex

This experiment reproduces the exact `GF(2)` recurrence cover of homogeneous
P9666 census orbit 3 and all of its flat filtered tails. It starts from the
literal homogeneous fingerprint in `fixture.py`; it does not import discovery
manifests, scratch files, or another experiment.

## Scope

The program:

1. derives the first nonlinear flatness chart in degree seven from the 49 raw
   same-parity tail coordinates;
2. exhausts degree eight, constructs its second exact Boolean graph chart, and
   verifies that degree nine is flat on the resulting 23-parameter family;
3. constructs the complete symbolic 36-dimensional quotient family;
4. constructs the actual Claim-60 projective presentations for the three
   nonzero coordinate modules;
5. splits the `2^23` flat tails into three explicit strata and proves a
   nonzero composition pairing at `Omega^2` or `Omega^3` on each stratum; and
6. checks representative fibers, including both values of the residual
   `z11` rank term, with the source-faithful QPA Rust engine through its Python
   binding.

The coefficient field is `GF(2)`. Modules are right modules, and paths are
multiplied left-to-right.

## Result

Let

```text
f = z0 + z9 + z15*z19 + z18*z22.
```

The complete 23-parameter flat chart is covered as follows:

```text
z8=0:
  M_x1 has composition-pairing rank 1 at Omega^2
  (2^22 tails).

z8=1 and f=0:
  M_x0 has composition-pairing rank 1 at Omega^2
  (2^21 tails).

z8=1 and f=1:
  top Omega^2(M_x0)=(3,2), dim Omega^3(M_x0)=(24,27),
  and M_x0 has composition-pairing rank 1 at Omega^3
  (2^21 tails).
```

On the final stratum, `M_(x0+x1)` independently gives the same conclusion:
its second-syzygy top is `(2,0)`, its third-syzygy dimension vector is
`(14,16)`, and its composition-pairing rank at `Omega^3` is identically one.

Thus every one of the `2^23 = 8,388,608` flat tails in this homogeneous orbit
has a coordinate module recurring as a direct summand of one of its positive
syzygies. Every algebra in the family therefore has infinite global
dimension; this orbit cannot contain a finite-global-dimension Cartan
counterexample.

## Reproduction

From the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit3-recurrence/verify.py
```

The ignored machine-readable certificate is written to:

```text
data/cartan-determinant-counterexample/
p9666-orbit3-recurrence/certificate.json
```

The completed 2026-07-30 run used Python `3.12.11` and `qpa-rust` package
`0.1.0`. It recorded `154.761` seconds of verification work and `163.12`
seconds of measured wall time. The finite work limits are completion-safe:
reaching one raises rather than treating an incomplete calculation as
closure.
