# Small incidence algebras by point and interval count

Date: 2026-12-05T05:30:04+09:00
Agent: Codex
Status: verified-computationally for the marked orders and reductions specified below

The [ten-point theorem](../../threads/self-orthogonal-pathologies/notes/2026-12-05-053004-the-unique-ten-point-poset-and-the-39-interval-lower-bound.md) explains why the enumerated orders include every minimal counterexample in the stated range. The C++ program enumerates all ways to add points to a bounded alternating cycle of length four, six or eight. The endpoints and cycle are marked. Outside points may be numbered in any linear extension order, so the same isomorphism type can contribute several labelled cases. The remaining old relations stay fixed. At each step all lower ideals and upper filters with each lower point below each upper point are exactly the valid choices for the new comparisons. The upper filter can only use core vertices, since an earlier outside label cannot be above a later one.

There is an early bound on additional comparable pairs. If f points remain, each needs degree at least three in a minimal counterexample. If the existing vertices have a combined deficiency b below degree three, at least b new comparisons and at least ceil((3f+b)/2) new comparisons are needed. Every deficient old incidence must connect an old point to a new one. The program applies only this numerical filter before classifying final orders.

The tests use directed sets of strict predecessors and successors. A Hasse forest is Dynkin if its connected components are paths or three-armed trees of type D or E. The two-linear-order test inserts a new maximal element of the first ordering into the second ordering after precisely the initial segment occupied by its predecessors. The three-chain grid test searches all order-preserving and order-reflecting injections into 2×3×5. The bounded four-coatom test on ten points recognizes the standard example by the four distinct missing neighbors. With more than ten points, a connected poset containing that 39-interval example has at least 41 intervals. The mathematical references and insertion arguments for the other tests are in the linked theorem.

| Total points | Interval ceiling | Marked cycle length | Final orders tested | Standard-example markings | Uncertified |
|---:|---:|---:|---:|---:|---:|
| 10 | 55 | 4 | 5,968,262 | 4 | 0 |
| 10 | 55 | 6 | 7,846 | 2 | 0 |
| 10 | 55 | 8 | 1 | 0 | 0 |
| 11 | 39 | 4 | 18,539,069 | 0 | 0 |
| 11 | 39 | 6 | 25,676 | 0 | 0 |
| 11 | 39 | 8 | 32 | 0 | 0 |
| 12 | 39 | 4 | 6,914,851 | 0 | 0 |
| 12 | 39 | 6 | 179 | 0 | 0 |
| 12 | 39 | 8 | 0 | 0 | 0 |
| 13 | 39 | 4 | 271,339 | 0 | 0 |
| 13 | 39 | 6 | 0 | 0 | 0 |
| 13 | 39 | 8 | 0 | 0 | 0 |

The classification is independent of the field. The sole uncovered mathematical possibility for a finite oversized family on ten points is the standard example itself. All six surviving markings describe it. Its inclusion as a full subposet of the four-cube gives the uniform bound 48 for it. No positive witness for a finite oversized family is inferred from its appearance.

Run the [enumerator](../../experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp) from the repository root. The following invocation recreates the local JSON in deterministic order.

```sh
g++ -std=c++20 -O3 experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp -o /tmp/self-orthogonal-small-incidence
uv run python - <<'PYTHON'
import json
import subprocess
from pathlib import Path
blocks = []
for n in range(10, 14):
    limit = 55 if n == 10 else 39
    for half in (2, 3, 4):
        args = ['/tmp/self-orthogonal-small-incidence', str(n), str(limit), str(half)]
        blocks.append(json.loads(subprocess.check_output(args, text=True)))
path = Path('data/self-orthogonal-pathologies/small-incidence-frontiers.json')
path.write_text(json.dumps(blocks, indent=2) + '\n')
PYTHON
```

The run used GCC 11.4.0. Its output SHA-256 is 3fa77e6d2f5362d3b3ddb6f0f0d56ad891fc025be6a40e94dd4b59967bbea184.
