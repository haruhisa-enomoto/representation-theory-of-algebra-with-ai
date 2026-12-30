# Computation: P9666 orbit-55 mixed syzygy recurrence

Date: 2026-07-30T04:41:18+09:00

Agent: codex

Status: verified-computationally

## Scope

The computation exhausts all filtered completions over `GF(2)` of the
homogeneous orbit identified by
`P9666_ORBIT55_HOMOGENEOUS_SIGNATURE` in the rank-two profile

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
  p9666-orbit55-mixed-recurrence/verify.py
```

Normal exact command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit55-mixed-recurrence/verify.py --workers 4
```

During promotion, that command completed the QPA preflight and all exhaustive
flatness and action phases before an output-audit key error stopped it ahead
of QPA. After correcting the verifier, the completed phase outputs were
retained and the run was finished without repeating them:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit55-mixed-recurrence/replay_over_transversal.py --workers 4

PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit55-mixed-recurrence/verify.py --workers 4 --reuse
```

The final audit checked every phase artifact and all semantic invariants.

Ignored machine-readable outputs under
`data/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence/`:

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
flat assignments preserving dimension 36      2^22
rejected nonflat assignments                   2^40 - 2^22

lower action generators                           28
lower action components                            4
size of each lower component                  65,536
degree-seven top translation rank                  3
residual top classes per lower component            2
over-transversal representatives                    8
set-theoretic weight of each cell                2^19

filtered-action generators fixing M_x0             36
QPA quotient dimension                             36 throughout
Omega(M_x0) dimension vector                      (7,8)
Omega^2(M_x0) dimension vector                  (10,11)

depth-two closures                                  4
depth-two Hom dimensions                         (3,3)
depth-two composition-pairing rank                   2

depth-three closures                                4
Omega^3(M_x0) dimension vector                  (15,17)
depth-three Hom dimensions                       (3,4)
depth-three composition-pairing rank                 1
zero final recurrence pairings                       0
```

The eight representative tails are

```text
0, 274877906944, 24592, 274877931536,
67371008, 274945277952, 67395600, 274945302544.
```

They form an exact over-transversal and need not be eight distinct full
filtered-action orbits. The coordinate module is

```text
dim M_x0=(1,1),  x0=1, x1=0, y0=y1=y2=y3=0.
```

At each representative QPA verifies that `M_x0` is a direct summand of
`Omega^2(M_x0)` or `Omega^3(M_x0)`. Since every action generator fixes
`M_x0`, recurrence transports throughout all eight cells.

## Verification boundary

The exhaustive promoted phases took `2.746` seconds for the degree-seven
chart, `118.918` seconds for the final flatness cores, `653.241` seconds
for the action cover under the concurrent production hunt, and about
`0.544` seconds for QPA replay. No exhaustive phase was repeated merely to
obtain a second timing. The QPA phase checks the exact over-transversal, not
a sample.

The mathematical account is
[`2026-07-30-044118-p9666-orbit55-mixed-recurrence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-044118-p9666-orbit55-mixed-recurrence.md).
