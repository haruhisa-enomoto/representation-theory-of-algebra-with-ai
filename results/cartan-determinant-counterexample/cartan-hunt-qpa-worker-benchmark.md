# Cartan hunt Python optimization and worker benchmark

Date: 2026-07-26

Agent: Codex

Status: verified-computationally

This benchmark evaluates Python-level optimizations in the autonomous binary
rank-two runner and retunes its process count. It does not extend the
mathematical frontier.

## Workload

Each run was a fresh, uncached replay at algebra dimension 16 and
global-dimension bound 6:

```bash
/usr/bin/time -v -o RUN.time tools/hunt_cartan.sh \
  --dimension 16 \
  --max-global-dimension 6 \
  --recompute-known \
  --no-shared-cache \
  --progress off \
  --workers N \
  --run-dir RUN
```

The exact workload has 22 numerical profiles. Route 1 closes 19 profiles; the
other three require the complete presentation/QPA path and together contain
176 QPA representatives. Every setting finished `closed` and fully scanned
all 22 profiles.

## Python-level changes

The homogeneous-cover hot path now validates a GF(2) linear map once per image
calculation, avoids repeated checked wrappers internally, caches group
inverses, and reuses generator images between orbit traversal and Schreier
construction.

Parallel QPA verification now combines adjacent small homogeneous orbits into
bounded batches. Results are still consumed in deterministic representative
order. A stopped search checkpoints the first ordered candidate once and does
not add later rows from its already-running batch to the partial certificate.
Sequential execution retains the original per-orbit behavior.

## Measurements

The prior four-worker implementation took 110.30 seconds, including 30.03
seconds in homogeneous-cover construction and 53.75 seconds in QPA
verification.

| QPA workers | Wall seconds | Speedup over old default | Homogeneous cover | QPA wall |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 85.27 | 1.29x | 13.01 | 47.56 |
| 5 | 68.65 | 1.61x | 12.18 | 33.85 |
| 6 | 68.99 | 1.60x | 12.29 | 33.32 |
| 8 | 87.77 | 1.26x | 12.28 | 47.52 |

At the same four-worker setting, the Python changes reduced end-to-end wall
time by 22.7%. With the retuned five-worker default, wall time fell by 37.8%,
from 110.30 to 68.65 seconds. Five and six workers were effectively tied;
five was selected because it used fewer processes and had the slightly lower
measured total. Eight workers showed clear scheduling contention.

A structural comparison of all 22 profile artifacts across the previous
implementation and optimized workers 4, 5, 6, and 8 agreed after removing only
timing fields.

The QPA preflight and all 285 repository tests passed. A terminal Ctrl-C during
an optimized five-worker cross-orbit batch exited with code 130, left no worker
or temporary file behind, reported the run as `interrupted`, and preserved all
eight previously completed profiles.

The one-run measurements identify the performance plateau on this machine;
they are not a universal scaling claim. The machine-readable record is
`cartan-hunt-qpa-worker-benchmark.json`.
