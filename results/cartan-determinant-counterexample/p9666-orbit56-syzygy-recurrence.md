# Computation: P9666 orbit-56 syzygy recurrence

Date: 2026-07-30T03:05:51+09:00

Agent: codex

Status: verified-computationally

## Scope

The computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by
`P9666_ORBIT56_HOMOGENEOUS_SIGNATURE` in the rank-two profile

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
  p9666-orbit56-recurrence/verify.py
```

Exact command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit56-recurrence/verify.py --workers 4
```

The end-to-end run first performs the QPA preflight. It then reconstructs the
degree-seven flat chart, certifies degree-eight and degree-nine flatness,
computes the lower filtered-arrow action and top translations, checks module
preservation for all action generators, and replays QPA on the resulting
over-transversal.

Ignored machine-readable outputs under
`data/cartan-determinant-counterexample/p9666-orbit56-recurrence/`:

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

lower action generators                           28
lower action components                            2
size of each lower component                  65,536
degree-seven top translation rank                  3
residual top classes                                2
four-point over-transversal representatives         4
set-theoretic weight of each cell                2^19

filtered-action generators fixing M                36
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
0, 68719476736, 66052, 68719542788.
```

They form an exact over-transversal. The computation does not claim that
they are four distinct full filtered-action orbits.

The coordinate module has dimension vector `(1,1)` and arrow maps

```text
x0=0, x1=1, y0=y1=y2=y3=0.
```

For every representative, QPA gives a nonzero composition

```text
M -> Omega^2(M) -> M.
```

Because `End(M)=GF(2)`, this splits `M` from `Omega^2(M)`. Every filtered
action generator fixes `M`, so the splitting transports throughout the four
covering cells. Every flat completion therefore has infinite global
dimension.

## Verification boundary

The promoted end-to-end run completed in about `484.870` seconds under a
concurrent production hunt. The flatness and action phases are exhaustive;
the QPA phase checks the exact four-point over-transversal, not a sample.

The mathematical account and its dependence on the syzygy-recurrence theorem
are in
[`2026-07-30-030551-p9666-orbit56-syzygy-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-030551-p9666-orbit56-syzygy-recurrence.md).
