# Cartan finite-stratum runner v1 validation and handoff

Date: 2026-07-25T20:31:22+09:00
Agent: codex, with independent Route-1, scheduler, and artifact audits by
internal agents
Status: verified-computationally (runner controls, historical replays,
regressions, benchmark, and lifecycle tests)

## Result

A maintained finite-stratum runner now separates checked configuration,
rank-generic Route-1 mathematics, isolated case execution, resource-bounded
scheduling, and compact reporting. Version one accepts live Route-1 profiles
only over `GF(2)`. It checks the applicability of field-scoped bounds and the
evidence that configured terminal-degree tuples are exhaustive, and it records
the exact tuples and bound identifiers used by each decision.

The fresh validation run reproduced all 12 configured cases: eight small QPA
controls over `GF(2)` and `GF(3)`, the complete dimension-22 numerical replay,
the dimension-24 P8/P109 empty-cover replay, the full P142
filtered-isomorphism/QPA replay, and direct Route-1 closure of P2. A separate
full regression reproduced the P18 closure and all 261 P2 Betti projections;
the complete 261-point projection is retained as a machine-readable attempt
artifact.

The scheduler was tested under timeout, disk guard before and after launch,
unexpected parent exception, an interruption immediately after process spawn,
and hard parent death. Requests, work, logs, and worker results are isolated
by attempt. Workers inherit the run lock, stale attempts are rejected, and
parent death kills the entire process group. A checkpointed candidate also
parks queued cases on resume. Timeouts and resource kills are always
inconclusive.

## Method decision

On the fixed binary P2 profile and terminal tuple `(5,4;5,4)`, the final
loaded-host batch measured:

| Method | End-to-end | Route/stage core | Peak RSS |
|---|---:|---:|---:|
| presentation-first Method 0 | 51.522 s | 51.016 s | 103.3 MiB |
| Route 1A full projection | 2.730 s | 2.115 s | 66.1 MiB |
| Route 1B direct certified bounds | 0.556 s | 0.016 s | 22.0 MiB |
| Route 1C lazy certified cuts | 0.667 s | 0.034 s | 25.4 MiB |

Route 1B is the production default; Route 1A remains the exact projection
audit and Route 1C remains useful for a short cut explanation. The roughly
`93x` Method-0/Route-1B ratio measures the downstream value of reusing
relation bounds already certified by the complete P2 cover: Method 0 reruns
that cover, while Routes 1A/B/C have literal same input. The benchmark was
performed under unrelated host load and is not correctness evidence.

Lazy imports removed unrelated binary-orbit, SymPy, and Z3 startup from the
direct route, reducing its earlier isolated-worker wall time from 7.68 seconds
to about 0.56 seconds. No Rust runner code was justified: Route 1 is dominated
by native solver calls and QPA is already Rust-backed.

## Manual frontier boundary

The checked P79/P67 handoff configuration was planned but not run. It contains
only Claim-171 Route-1 necessities followed by an attempted exact Betti
projection capped at 100,000 points and one hour for each of two profiles.
The direct stages are expected to survive. With no presentation fallback,
these jobs can only close numerically or park a surviving/capped projection;
they cannot construct or verify a counterexample.

Completed or normally capped projections retain every enumerated point. A hard
timeout kills the worker before the projection artifact is installed, so the
partial in-memory enumeration is lost and a retry restarts that case. With the
configured 20 GiB budget, 8 GiB per-job guard, and two cases, two workers are
appropriate. More generally a 28 GiB budget with the same per-job guard permits
three concurrent jobs.

## Evidence

- `runner contract`
- [`validation and benchmark report`](../../../results/cartan-determinant-counterexample/cartan-runner-validation-and-benchmark.md)
- `machine-readable validation artifact`
- [`runner configurations and manual commands`](../../../experiments/cartan-determinant-counterexample/runner/README.md)
- [`output-derived verifier`](../../../experiments/cartan-determinant-counterexample/runner/verify.py)
- [`runner library`](../../../lib/cartan_runner/)
- [`shared finite-projective-dimension library`](../../../lib/cartan_search/finite_pd.py)

## Canonical implications

- Use Route 1B first when all configured bounds already have certified scope;
  retain Route 1A when the actual numerical templates are useful downstream.
- The prepared P79/P67 command is a bounded numerical characterizer, not yet
  the proposed indefinite autonomous counterexample hunter.
- The owner, not the agent, launches the prepared frontier configuration.
