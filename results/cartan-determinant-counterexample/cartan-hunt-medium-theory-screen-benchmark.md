# Completed D20/P17 Cartan-hunt theory-screen achievement

Date: 2026-07-27

Agent: codex

Status: verified-computationally

## Purpose and scope

This record preserves the successive gains of the general relation-socle and
shallow syzygy-recurrence screens. The fixture is now a quick full-pipeline
regression and completed achievement, not the current Presentation/QPA
benchmark frontier.

It forces the exact binary dimension-20 profile

```text
C=[[4,5],[5,6]],       arrows=(2,2),
layers=(2,2);(2,2);(2,2);(1,2);(1,1);(0,1)
```

through the presentation pipeline at `G<=5`. Claim 18 already excludes this
box, so the forced replay is a performance fixture rather than a new
frontier computation. The exact cover has 41 homogeneous orbits, 3,296 flat
tails and equal-ideal classes, and 236 filtered-isomorphism representatives.

## Comparison

All rows use the same cover and five spawned QPA workers. `baseline` disables
theory closures. The quadratic-only row ended with the quadratic
relation-socle test; the next row added the defining-section and complete
arbitrary-lift stages.

| Measurement | Baseline | Quadratic only | General relation-socle |
| --- | ---: | ---: | ---: |
| External wall time | 78.50 s | 60.37 s | 60.87 s |
| Internal pipeline time | 68.86 s | 51.90 s | 49.65 s |
| QPA-stage wall time | 58.40 s | 41.24 s | 37.80 s |
| Sum of QPA worker time | 119.52 s | 46.96 s | 36.34 s |
| Presentations entering QPA | 236 | 36 | 5 |
| Presentations reaching bounded homology | 236 | 20 | 3 |
| Peak resident memory | 212,772 KiB | 172,224 KiB | 133,744 KiB |

Before the shallow syzygy screen, the exact partition was:

```text
positive grading       175
quadratic top-socle     25
general relation-socle  31
reduced Saorin guard     2
bounded homology         3
```

Relative to the former optimized row, the general relation-socle screen
reduces QPA entry from `36` to `5`, QPA worker time by `22.6%`, QPA-stage wall
time by `8.3%`, and internal pipeline time by `4.3%`. Its combined
defining-section and arbitrary-lift work takes `1.21` seconds. The external
one-run timing is flat within machine noise because the five survivors are
the expensive QPA cases.

As a bounded QPA consistency check, all `31` new closures were also sent
through the former QPA funnel: `14` independently closed by the completely
reduced Saorín guard and `17` exceeded the requested global-dimension bound.
There were no bounded contradictions, and no old quadratic closure was lost.

The subsequent depth-three QPA recurrence screen closes all three bounded-GSZ
residuals. The final partition is:

```text
positive grading          175
quadratic top-socle        25
general relation-socle     31
reduced Saorin guard        2
shallow syzygy recurrence   3
bounded homology            0
```

Relative to the immediately preceding optimized implementation, external
wall time falls from `60.87` to `23.52` seconds, internal time from `49.65`
to `15.10` seconds, QPA wall time from `37.80` to `3.17` seconds, and summed
QPA worker time from `36.34` to `1.13` seconds.

Replay this completed fixture explicitly with:

```bash
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  optimized --fixture d20-p17 --workers 5
```

These are one-run measurements on an Intel i5-13500 under WSL2, not universal
scaling claims. The machine-readable record is
`cartan-hunt-medium-theory-screen-benchmark.json`.
The current benchmark frontier is
[`cartan-hunt-presentation-qpa-benchmark-frontier.md`](cartan-hunt-presentation-qpa-benchmark-frontier.md).
