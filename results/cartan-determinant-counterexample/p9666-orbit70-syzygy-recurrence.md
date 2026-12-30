# Computation: P9666 orbit-70 syzygy recurrence

Date: 2026-07-30T04:25:46+09:00

Agent: codex

Status: verified-computationally

## Scope

The computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by
`P9666_ORBIT70_HOMOGENEOUS_SIGNATURE` in the rank-two profile

```text
D36-S042-(2,4)-P9666
Cartan matrix       ((8,9),(9,10))
arrow counts        (2,4)
radical layers      (2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1).
```

It covers this one orbit, not the complete P9666 profile, another field, or
the complete dimension-36 box.

## Program and conventions

- Field: `GF(2)`.
- Path multiplication: left-to-right.
- Module side: right.
- Python: `3.12.11`.
- Algebra/module engine: source-faithful Rust QPA port through the Python
  `qpa` binding.
- QPA package: `qpa-rust 0.1.0`.
- Nondeterminism: none.
- Coverage caps: none.

Maintained verifier:

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit70-recurrence/verify.py
```

Exact command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit70-recurrence/verify.py --workers 4
```

The end-to-end run performs the QPA preflight, reconstructs the degree-seven
flat chart, certifies degree-eight and degree-nine flatness, computes the
lower action and top translations, checks module preservation, and replays
QPA on the resulting over-transversal.

Ignored machine-readable outputs under
`data/cartan-determinant-counterexample/p9666-orbit70-recurrence/`:

```text
degree7_flat_chart.json
degree89_flatness.json
gauge_over_transversal.json
qpa_replay.json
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
four-point over-transversal representatives         4
set-theoretic weight of each cell                2^19

filtered-action generators fixing M                35
QPA quotient dimension                             36 throughout
Omega(M) dimension vector                         (7,8)
Omega^2(M) dimension vector                     (10,11)
Hom dimensions                                    (1,2)
coordinate ranks                                (9,9,19)
composition-pairing rank                            1 throughout
zero recurrence pairings                            0
```

The four representative tails are

```text
0, 549755813888, 16900, 549755830788.
```

They form an exact over-transversal and need not be four distinct full
filtered-action orbits. The coordinate module has dimension vector `(1,1)`
and arrow maps

```text
x0=0, x1=1, y0=y1=y2=y3=0.
```

QPA gives a nonzero composite `M -> Omega^2(M) -> M` at every
representative. Because `End(M)=GF(2)`, this splits `M` from
`Omega^2(M)`. Every filtered action generator fixes `M`, so recurrence
holds throughout the four covering cells.

## Verification boundary

The promoted full run completed in `530.020` seconds. Its phase times were
`5.549` seconds for the degree-seven chart, `129.735` seconds for the final
flatness cores, `386.651` seconds for the action cover, and `0.244` seconds
for QPA replay. The exhaustive phases certify the full flat family; QPA is
run on the exact over-transversal, not a sample.

The mathematical account is
[`2026-07-30-042546-p9666-orbit70-syzygy-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-042546-p9666-orbit70-syzygy-recurrence.md).
