# Computation: P9666 first-orbit syzygy recurrence

Date: 2026-07-30T01:18:46+09:00

Agent: codex

Status: verified-computationally

## Question and exact scope

For the first homogeneous arrow-change orbit of the binary rank-two profile

```text
D36-S042-(2,4)-P9666
Cartan matrix       ((8,9),(9,10))
arrow counts        (2,4)
radical layers      (2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1)
```

decide exactly whether any of its 52-coordinate filtered completions can
have finite global dimension. The orbit is identified by the exact constant
`P9666_FIRST_HOMOGENEOUS_SIGNATURE` in
`lib/cartan_campaign/known.py`.

The result covers every raw tail assignment for this orbit. It does not
cover another homogeneous orbit, another field, or the complete
dimension-36 box.

## Conventions and implementation

- Field: `GF(2)`.
- Path multiplication: left-to-right.
- Module side: right.
- Python: `3.12.11`.
- QPA boundary: Python `qpa` binding to the source-faithful Rust QPA port.
- QPA package: `qpa-rust 0.1.0`.
- QPA port revision:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Nondeterminism: none.
- Coverage caps: none.

Maintained verifier:

```text
experiments/cartan-determinant-counterexample/
  p9666-first-orbit-recurrence/verify.py
```

Exact command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-first-orbit-recurrence/verify.py --workers 4
```

The command first runs the repository QPA preflight. It then reconstructs
the exact flat chart, both filtered-arrow gauge actions, the sequential
transversal, and all QPA module calculations. It also regenerates the
minimal relations and tail slots from the named homogeneous signature and
checks them against the literal replay fixture.

Ignored machine-readable outputs under
`data/cartan-determinant-counterexample/p9666-first-orbit-recurrence/`:

```text
stagewise_linear_flat.json
degree7_active_enum.json
degree7_graph.json
degree8_symbolic_core.json
degree9_symbolic_core.json
full_arrow_orbits.json
degree8_d7_lift_fiber.json
d5_d7_transversal.json
certificate.json
```

## Exact result

```text
raw filtered-tail assignments                 2^52
flat assignments preserving dimension 36      2^24
rejected nonflat assignments                   2^52 - 2^24

degree-five lower translation rank                8
lower complement dimension                        4
degree-seven top translation rank                  2
top complement dimension                           2
gauge-cover representatives                   16,384

QPA quotient dimension                            36 throughout
Hom dimensions (3,3), pairing rank 2            8,192
Hom dimensions (3,2), pairing rank 1            8,192
zero composition pairings                            0
```

The fixed right module has dimension vector `(1,1)` and arrow maps

```text
x0=0, x1=1, y0=y1=y2=y3=0.
```

It is fixed by every arrow lift used in the gauge cover. Its endomorphism
ring is `GF(2)`, so a nonzero composition in

```text
Hom(M,Omega^2(M)) x Hom(Omega^2(M),M) -> End(M)
```

is a splitting. Every flat representative has such a composition; therefore
`M | Omega^2(M)` for every flat tail. Claim 44 then gives infinite
projective dimension. Every raw tail is consequently either nonflat or
defines an algebra of infinite global dimension.

## Verification boundary

The promoted end-to-end run completed in `552.983` seconds on the audit
machine, of which the complete 16,384-representative QPA replay took
`300.980` seconds. The computation is deterministic and exhaustive, not a
sample.

The flat-locus calculation proves that degree-eight flatness excludes the
known recurrence-negative degree-seven prefix direction. The gauge
calculation then covers the full flat family in two ordered steps, retaining
any top-degree change produced by the first step before applying the second.
It does not assume freeness, trivial holonomy, or exactly one tested point
per isomorphism class.

The general implication from syzygy recurrence to infinite projective
dimension is Claim 44. The mathematical account and the boundary with the
withdrawn relation-socle shortcut are in
[`2026-07-30-011846-p9666-first-orbit-syzygy-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-011846-p9666-first-orbit-syzygy-recurrence.md).
