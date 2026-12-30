# Residual-amortization gate for syzygy-template harvesting

Date: 2026-07-27T09:15:27+09:00

Agent: Codex, with an independent scheduler design audit by
`harvest_gate_design`

Status: verified-computationally for the stated `GF(2)` benchmark covers;
operational policy rather than a mathematical claim

## Question

The bounded syzygy-summand graph is profitable when one seed can close enough
other presentations in its structural group. It is wasteful on a very small
group because the graph requires Krull--Schmidt decompositions while ordinary
bounded verification of one or two presentations is already cheap.

Introduce a deterministic admission rule that preserves every exact fallback,
and test it on the complete P25 and P78 QPA covers.

## Policy

The maintained `residual-amortization-v1` scheduler does the following in
each production batch:

1. replay every inherited promoted template;
2. recompute each group's unresolved size;
3. harvest a new graph only when at least three rows remain;
4. replay its new templates within that group;
5. if the harvest transfers to no target, stop further harvests in that
   group;
6. otherwise repeat, retaining the existing four-seed hard cap; and
7. send every skipped row, replay miss, or bounded-search miss through the
   exact full-ideal and QPA fallback.

All decisions use exact row and transfer counts. Runtime measurements never
affect a production decision. The private benchmark control
`pre-harvest-gate` restores unconditional bounded harvesting without exposing
another owner-facing runner option.

The scheduler records the post-inherited group-size histogram, harvested and
skipped group counts, stop reasons, source and transfer closures, productive
and zero-transfer harvests, and isolated fallback worker time.

## Why the admission floor is three

Fresh sequential probes showed:

```text
P25 group size 2: ordinary 0.623 s, graph 1.281 s
P25 group size 3: ordinary 0.755 s, graph 0.733 s
P25 group size 6: ordinary 1.912 s, graph 0.889 s
P78 group size 3: ordinary 0.884 s, graph 0.576 s
```

The initial pilot used a four-row floor. It saved more summed worker time on
P25, but it also skipped the three-row P78 group where graph harvesting is
clearly profitable. That rule was rejected. A three-row floor skips only the
observed losing case and retains both neutral and profitable size-three
groups without introducing profile-specific exceptions.

## Complete P25 post-action comparison

The exact fixed cover has `1,037` representatives, of which `269` enter the
template stage. After inherited replay, its nine group sizes are:

```text
2, 3, 3, 13, 21, 23, 24, 53, 107.
```

Five spawned workers and identical production batches `[209,60]` gave:

| Measurement | Always harvest | Residual gate |
|---|---:|---:|
| harvest tasks | 9 | 8 |
| replay attempts | 404 | 403 |
| harvested-template closures | 269 | 267 |
| ordinary simple-recurrence fallbacks | 0 | 2 |
| bounded-resolution residual | 0 | 0 |
| QPA wall | `7.822 s` | `7.797 s` |
| summed QPA worker | `18.678 s` | `17.759 s` |

The two skipped rows close in the existing simple-recurrence fallback.
Summed QPA worker time falls by `4.922%`; the `0.025 s` wall difference is
not material. This is a modest resource saving, not a headline wall-clock
optimization.

## Independent P78 check

The complete 57-row P78 QPA cover has group sizes:

```text
3, 6, 8, 8, 10, 11, 11.
```

The corrected gate and the always-harvest control therefore make the same
seven harvest decisions and close all 57 rows by harvested templates. Their
QPA wall times were `3.547 s` and `3.456 s`; this small difference is run
noise. The important result is that the accepted floor does not discard the
profitable size-three P78 harvest.

The exact counts and timings are included in
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.

## Validation

Focused tests cover:

- a two-row skip and a three-row harvest;
- inherited replay reducing a group below the admission floor;
- terminal stopping after zero target transfers;
- reevaluation and a productive second harvest;
- deterministic ordering and the private always-harvest control;
- spawned-process execution;
- cached-cover fallback after a one-row residual; and
- exact fallback on every skipped or missed row.

## Canonical implications

- Use `residual-amortization-v1` with admission floor `3`.
- Retain the exact always-harvest mode only as a benchmark control.
- Do not describe this gate as a material wall-time improvement on the
  measured covers; its durable value is avoiding known losing graph work
  without sacrificing the P78 size-three win.
