# Computation: P9666 socle-switch transport obstruction

Date: 2026-07-30T05:23:16+09:00

Agent: codex

Status: verified-computationally

## Scope

The maintained verifier reconstructs the exact homogeneous tail-zero
presentations over `GF(2)` for P9666 census orbits 55, 56, 69, and 70 from
their canonical runner signatures. It checks:

- the quadratic/terminal `2 x 2` signature square;
- the displayed minimal relation supports and dimension 36;
- the common dimension-35 quotient after adding `h=y3x0`;
- the composition-pairing and direct-summand data for
  `M_(x0+x1)` at `Omega^2` and `Omega^3`;
- a separately labeled bounded diagnostic through `Omega^5`.

The result concerns these four homogeneous `GF(2)` algebras only. The
arbitrary-field socle calculation is a separate algebraic argument in the
linked note.

## Program and command

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-socle-transport-obstruction/verify.py --max-depth 5
```

The program uses right modules and left-to-right path multiplication. Its
algebra/module engine is `qpa-rust 0.1.0` through the Python `qpa` API.
The QPA preflight passed in the same session. The exact run completed in
under one second, with no caps or nondeterminism.

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  p9666-socle-transport-obstruction/certificate.json
```

## Exact result

```text
orbits 55,56:
  dim Omega^2=(2,2), Hom dimensions=(0,0), pairing rank 0,
  M is not a direct summand;

orbits 69,70:
  dim Omega^2=(2,2), Hom dimensions=(1,1), pairing rank 1,
  M is a direct summand;

all four:
  dim Omega^3=(14,16), Hom dimensions=(0,2), pairing rank 0,
  M is not a direct summand.
```

For terminal pairs `(55,69)` and `(56,70)`, adding the quadratic relation
`h=y3x0` makes the relation components equal and QPA gives quotient
dimensions `(35,35)`. All assertions passed. Depths four and five in the
output are bounded diagnostics and are not promoted to an unbounded
nonrecurrence claim.

The mathematical account is
[`2026-07-30-052316-p9666-socle-square-transport-obstruction.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-052316-p9666-socle-square-transport-obstruction.md).
