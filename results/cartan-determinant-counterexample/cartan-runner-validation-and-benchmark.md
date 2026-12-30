# Cartan finite-stratum runner validation and P2 benchmark

Status: verified-computationally in the scopes below.

## Result

The version-one runner is implemented as a resumable, resource-bounded
orchestrator. Its built-in mathematical route couples rank-generic left and
right finite-projective-dimension systems by all-degree Ext transpose.
Historical presentation and QPA workflows are replay-only isolated subprocess
adapters until their profile-specific parameterizations expose a genuinely
common live-frontier API.

The runner has four terminal outcomes: `closed`, `candidate`, `inconclusive`,
and `error`. A timeout, memory or disk guard, capped projection, or surviving
necessary system is always inconclusive. State is installed atomically and a
resume compares the complete normalized configuration directly, without
hashes. Attempts have isolated work/results, workers inherit the run lock and
monitor the scheduler parent, and an unexpected scheduler exit kills and
requeues active process groups. The runner never edits canonical mathematical
state or Git.

The maintained replay suite closed all 12 expected cases:

- eight small QPA controls over `GF(2)` and `GF(3)`;
- the complete dimension-22 numerical box;
- the empty dimension-24 P8/P109 binary homogeneous covers;
- the complete dimension-24 P142 filtered cover and three QPA residuals; and
- the direct optimized Route-1 closure of dimension-25 P2.

For the eight small controls, terminal `closed` means the configured QPA
assertion passed; it is validation evidence, not an exclusion claim about the
example algebra.

The full regression separately reran the P18 filtered-isomorphism transport
and the exhaustive 261-table P2 projection. Both reproduced their exact
expected counts and closures.

## Same-profile comparison

Every row uses the same binary profile
`D25-S12-(2,2)-P2`, terminal tuple `(5,4;5,4)`, and global-dimension bound
five. The complete P2 relation layers derive the supplied-generator upper
matrix

```text
[[4,1],[1,2]].
```

Thus the critical upper bound `beta_2(S1,P0)<=1` is generated from the
configured complete-cover data rather than hardcoded in runner logic.

Method 0 reruns that complete presentation cover. Routes 1A, 1B, and 1C start
after its relation bounds have been certified and therefore have literal
same-input comparisons with each other. Method 0 versus Route 1 measures the
downstream benefit of reusing a certified bound; it is not a claim that both
timings include the same information-discovery work.

| Method | Exact outcome | End-to-end time | Route core | Peak observed RSS |
|---|---|---:|---:|---:|
| Method 0: presentation-first | closed | 51.522 s | 51.016 s stage | 103.3 MiB |
| Route 1A: full Betti projection | closed, 261 projections | 2.730 s | 2.115 s | 66.1 MiB |
| Route 1B: all certified bounds first | closed | 0.556 s | 0.016 s | 22.0 MiB |
| Route 1C: lazy certified cuts | closed after one cut | 0.667 s | 0.034 s | 25.4 MiB |

These were sequential measurements while four unrelated CPU-heavy processes
were active. They are useful for same-batch comparison, not as clean host
benchmarks. The prior clean Method-0 measurement was 47.72 seconds. In the
final loaded batch, Route 1B was about 93 times faster end-to-end than Method
0; Route 1A was about 19 times faster.

Route 1B is therefore the production default. Route 1C remains useful when
many certified bounds are available and an economical cut explanation is
valuable. Route 1A remains the exact projection audit and a way to expose
surviving numerical templates.

## Optimization audit

The first isolated-worker benchmark showed that direct Route 1 spent only
0.022 seconds in its mathematics but 7.68 seconds end-to-end. The cause was
eager loading of unrelated binary-orbit, SymPy, and Z3 layers. Making those
paths lazy reduced direct end-to-end time to 0.56 seconds and observed RSS
from 65.6 MiB to 22.0 MiB, without changing the exported APIs or any
mathematical result.

No Rust runner code was added. Route 1 is dominated by native GLPK/Z3 calls,
and QPA is already Rust-backed. A Rust cover/action kernel becomes worthwhile
only if presentation fallback remains frequent and a prototype improves the
kernel by at least a factor of two and end-to-end time by at least 20 percent
on two stress profiles. The current measurements do not justify that work.

## Resource and handoff policy

The host exposes 20 logical CPUs and 46 GiB RAM, but only about 74 GiB of free
space remained on the mounted drive during validation. The scheduler therefore
uses bounded concurrency, per-job and total observed-memory guards, process-
group termination, and a free-disk guard. An eight-worker ceiling with a 28
GiB runner budget and an 8 GiB per-job guard permits only three concurrent
jobs; three is therefore the effective general starting point at that budget.
The present P79/P67 handoff uses two workers because it has only two cases.

The frontier configuration was validated with `plan` and was not run. It
contains only the certified numerical Route-1 stage for P79 and P67. With no
complete presentation-derived cut or fallback yet configured, it enumerates
or caps their Betti projections and parks survivors; it does not pretend to
close those profiles. It cannot emit a presentation candidate. Its direct
stage only rechecks Claim-171 necessities and is expected to survive; the
substantive work is a projection capped at 100,000 points and one hour for
each of two profiles. Exhausted or normally capped projections are retained as
per-attempt JSON. A hard timeout loses the partial in-memory enumeration and a
retry restarts that case.

## Reproduction

```text
uv run python tools/research_preflight.py --profile qpa

runner_stamp=$(date +%Y%m%d-%H%M%S)
runner_root=.research-scratch/cartan-determinant-counterexample/runner/reproduction-$runner_stamp
mkdir -p "$runner_root"

uv run python tools/cartan_runner.py replay \
  experiments/cartan-determinant-counterexample/runner/configs/replay-v1.toml \
  --run-dir "$runner_root/replay"

uv run python tools/cartan_runner.py replay \
  experiments/cartan-determinant-counterexample/runner/configs/full-regression.toml \
  --run-dir "$runner_root/regression"

uv run python tools/cartan_runner.py replay \
  experiments/cartan-determinant-counterexample/runner/configs/benchmark-p2.toml \
  --run-dir "$runner_root/benchmark"

uv run python tools/cartan_runner.py plan \
  experiments/cartan-determinant-counterexample/runner/configs/frontier-d25-route1.toml

uv run python \
  experiments/cartan-determinant-counterexample/runner/verify.py \
  --replay-run "$runner_root/replay" \
  --regression-run "$runner_root/regression" \
  --benchmark-run "$runner_root/benchmark"
```

The exact validated counts and timing rows are in the
`machine-readable artifact`.
The runner contract is in
`docs/CARTAN-RUNNER.md`, and the manual
configuration commands are in the
[`runner README`](../../experiments/cartan-determinant-counterexample/runner/README.md).
