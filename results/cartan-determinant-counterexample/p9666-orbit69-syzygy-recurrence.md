# Computation: P9666 orbit-69 syzygy recurrence

Date: 2026-07-30T05:22:25+09:00

Agent: codex

Status: verified-computationally

## Scope and conventions

This computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by
`P9666_ORBIT69_HOMOGENEOUS_SIGNATURE` in profile
`D36-S042-(2,4)-P9666`.

- Cartan matrix: `((8,9),(9,10))`.
- Arrow counts: `(2,4)`.
- Radical layers:
  `(2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1)`.
- Path multiplication: left-to-right.
- Module side: right.
- Python: `3.12.11`.
- Algebra/module engine: `qpa-rust 0.1.0` through the Python `qpa` API.
- Nondeterminism: none.
- Coverage caps: none.

The result covers this one orbit, not the other P9666 orbits, another
field, or the complete dimension-36 box.

## Maintained program

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit69-recurrence/verify.py --workers 4
```

To audit already preserved phase outputs:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit69-recurrence/verify.py --workers 4 --reuse
```

The full command runs the QPA preflight and then reconstructs the
homogeneous stabilizer, degree-seven flat chart, degree-eight/nine
flatness, filtered-action cover, all three module-preservation checks, and
the QPA coordinate-module bank.

Ignored machine-readable outputs:

```text
data/cartan-determinant-counterexample/p9666-orbit69-recurrence/
  stabilizer.json
  degree7_flat_chart.json
  degree89_flatness.json
  gauge_over_transversal.json
  coordinate_bank_qpa.json
  certificate.json
```

## Exact result

```text
raw filtered-tail assignments                 2^40
flat assignments preserving dimension 36      2^21
rejected nonflat assignments                   2^40 - 2^21

lower action generators                           27
lower action components                            2
size of each lower component                  65,536
degree-seven top translation rank                  3
residual top classes                                2
over-transversal representatives                    4
set-theoretic weight of each cell                2^19

filtered-action generators                         35
coordinate modules fixed by every generator         3
QPA representatives                                 4
module/representative Omega^2 tests                 12
positive composition-pairing tests                 12
Omega^3 tests                                        0
```

The representative tails are

```text
0, 137438953472, 135184, 137439088656.
```

For `M_x0` and `M_x1`, the uniform second-syzygy data are
`dim Omega^2=(10,11)`, Hom dimensions `(2,2)`, coordinate ranks
`(8,9,18)`, and pairing rank one. For `M_(x0+x1)`, they are
`dim Omega^2=(2,2)`, Hom dimensions `(1,1)`, coordinate ranks `(1,1,3)`,
and pairing rank one. Thus each module is a direct summand of its second
syzygy on all four representatives.

## Verification boundary

The first exact scratch run took approximately 514 seconds across its five
phases. An independent audit repeated the full action computation
(`389.6` seconds under concurrent load), reran QPA on the four
representatives, and passed the final audit and 64 focused tests. The
maintained sources are the audited sources with durable output roots and
the fixture bound directly to the canonical runner signature; its reuse
audit passed. No hash comparison was used or needed.

The mathematical account is
[`2026-07-30-052225-p9666-orbit69-syzygy-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-052225-p9666-orbit69-syzygy-recurrence.md).
