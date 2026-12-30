# Binary rank-two bound-five closure through dimension 28

Date: 2026-07-28

Agent: codex

Status: verified-computationally

## Exact scope and result

Let `A` range over split-basic algebras over `GF(2)` with two simple
modules, repository Cartan convention rows=targets and columns=projective
sources, and `det C(A)=-1`. The exact runner closed every numerical profile
with

```text
25 <= dim_GF(2) A <= 28,    gldim(A) <= 5.
```

Together with Claim 19's previously certified dimensions at most 24, there
is no such algebra of dimension at most 28.

The contiguous D25--D28 certificate has this exact partition:

| Algebra dimension | Exact profiles | Closed | Parked/error/candidate |
|---:|---:|---:|---:|
| 25 | 1,299 | 1,299 | 0 |
| 26 | 459 | 459 | 0 |
| 27 | 1,142 | 1,142 | 0 |
| 28 | 4,708 | 4,708 | 0 |
| **Total** | **7,608** | **7,608** | **0** |

## Former D28 frontier profile

The only profile that the preceding production schema had parked was

```text
id: D28-S012-(2,4)-P452
Cartan: ((6,7),(7,8))
arrows: (2,4)
radical layers: ((2,4),(3,5),(3,2),(1,2),(2,1),(1,0))
Loewy length: 7
```

The target-aware quadratic constructor now factors the transverse cover and
tests graph maps by exact quotient ranks. For P452 it visits 97,155 primary
subspaces in 17 primary orbits, 17 quotient fibers, and 557,056 graph maps.
Exactly 43,080 graph maps can support the prescribed cubic layer; they form
530 quadratic orbits of total raw weight 43,614,720. The later homogeneous
stages have

```text
degree 3: 24,472 representative extensions -> 15,360 orbits
degree 4:  1,254 representative extensions ->  1,206 orbits
degree 5:      0 representative extensions ->      0 orbits
```

Thus P452 is nonrealizable with its prescribed radical layers. It closes
before filtered tails or QPA, so its QPA representative count is zero.

## Commands and local data

The finalized P452 fixture was run with

```bash
PYTHONPATH=. uv run python tools/benchmark_cartan_hunt.py optimized \
  --fixture d28-p452-generated --workers 1 \
  --output \
  data/cartan-determinant-counterexample/cartan-hunt-d28-p452-target-aware-benchmark.json
```

It returned `decision=closed`, `complete=true`, with total wall time
75.559 seconds. The production runner then freshly closed D28, reusing 4,707
validated exact profile results and recomputing P452 in 122.0 seconds.
Finally this command assembled and revalidated the contiguous certificate:

```bash
tools/hunt_cartan.sh \
  --min-algebra-dimension 25 \
  --max-algebra-dimension 28 \
  --max-global-dimension 5 \
  --run-dir \
  data/cartan-determinant-counterexample/cartan-hunt-gf2-r2-g5-d25-d28-certified \
  --workers 1 --progress plain --progress-interval 30
```

The local ignored artifacts are:

```text
data/cartan-determinant-counterexample/
  cartan-hunt-d28-p452-target-aware-benchmark.json
  cartan-hunt-d28-g5-target-aware-closure/
  cartan-hunt-gf2-r2-g5-d25-d28-certified/
```

The final summary schema is `cartan-campaign-summary-v2`. It reports four
closed dimensions, 7,608 closed and scan-complete profiles, and zero pending,
parked, error, or candidate profiles. The run used Python 3.12.11, exact
`GF(2)` arithmetic, sequential QPA orchestration with right modules and
left-to-right path multiplication, GLPK 5.0.13 exact-rational audit followed
by Z3 5.0.0 QF_LIA, and the repository's source-faithful `qpa` Python
binding. The CLI's QPA smoke computation passed before both production runs.
The repository `qpa` preflight also passed against port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`. The deterministic manifests and
profile artifacts are locally preserved; no hash is needed because no
transfer, partition ambiguity, or nondeterminism is at issue.
