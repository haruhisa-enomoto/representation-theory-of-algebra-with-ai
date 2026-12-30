# Computation: hierarchical canonical-lift half-cancellation

Date: 2026-08-13T09:38:52+09:00
Agent: codex
Status: verified-computationally

## Question and exact scope

Let `K_r=L(RCT_r)` be the canonical sparse lifts of the right-covered terrain
graphs, viewed inside the path-edge-free terrain graphs `TLbar_(2r)`.  This
computation certifies a perfect one-edge matching on

```text
TLbar_(2r)\K_r
```

for every `1<=r<=5`.  The largest closed stratum contains `15366524` graphs.

The matching has two levels. First scan all nonpath edges with odd one-based
left endpoint, then those with even left endpoint, using lexicographic order
inside each block. At each coordinate, match all still-unmatched graphs that
differ there. Then repair the small critical set by alternating-path
augmentation.

## Exact symbolic implementation

The program represents the entire terrain class by a reduced ordered binary
decision diagram (BDD). Each terrain implication

```text
{a,c},{b,d} => {a,d}       (a<b<c<d)
```

is a Horn clause in the nonpath-edge variables. Canonical lifts are removed
as exact singleton cubes.

If `F` is the current BDD family at a coordinate `e`, the paired contexts are
the intersection of the two cofactors `F_(e=0)` and `F_(e=1)`. Removing both
copies realizes exactly the greedy coordinate matching. The final critical
graphs are enumerated from the BDD. Breadth-first search in the original flip
graph then finds alternating paths, and flipping every path augments the
matching.

- Program:
  `experiments/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation.py`
- Backend: exact reduced ordered BDD, exact model counting, and deterministic
  alternating-path search
- Python: 3.12.11
- Exact command from repository root:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation.py
  ```

- Deterministic; no sampling or seed.

## Results

The hierarchy is extremely sparse after the first matching:

```text
 r   complement       greedy pairs   criticals   augmentations
 1            0                  0           0               0
 2            6                  3           0               0
 3          292                146           0               0
 4        42254              21126           2               1
 5     15366524            7683236          52              26
```

For `r=4`, the unique augmenting path has length `3`. For `r=5`, the
augmentation-length distribution is

```text
length 3: 22 paths;
length 5:  1 path;
length 7:  3 paths.
```

Every path edge toggles exactly one nonpath edge. The verifier checks the
alternation against the current matching, flips the paths sequentially, and
checks that the resulting matching is symmetric, one-edge, and covers the
whole complement. The full critical masks, coordinate-stage counts, and all
augmenting paths are stored in the machine artifact.

### The full critical section

Running the same parity-first matching before removing `K_r` gives additional
structure. For `r<=4`, it leaves exactly one critical graph over every
right-covered projection and no other projection. At `r=5`, it leaves `157`
critical graphs in `156` projection fibers:

- all `155` right-covered projections occur;
- `155` fibers are singletons and one right-covered fiber has size two;
- the only non-right-covered fiber is a singleton;
- `156` criticals have even rank and one has odd rank, giving signed sum
  `155`.

The exceptional projections are

```text
right-covered:     {15,25,35,45}, with two criticals;
non-right-covered: {15,25},       with one odd critical.
```

Of the `154` singleton right-covered representatives, `129` are already the
canonical lifts, `22` differ from their canonical lift by two edges, and
three differ by four edges; every replacement preserves rank. The complement
augmentations reflect this exactly: the `25` same-projection paths have
lengths `3` and `7`, while one length-five path joins the two exceptional
projection fibers.

The rank-five BDD has fewer than `800000` nodes and counts exactly

```text
#TLbar_10=15366679,   #K_5=155,
```

independently recovering the known second-kind and ordinary Genocchi counts.

## Output

- Machine-readable artifact:
  `data/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation_v1.json`
- Re-verifier:
  `experiments/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation.py`

This proves only the stated finite boundary. The all-rank perfect matching
remains open.
