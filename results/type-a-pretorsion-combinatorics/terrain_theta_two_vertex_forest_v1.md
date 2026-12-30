# Two-vertex theta-forest decoration certificate v1

Date: 2026-08-13T15:07:32+09:00
Agent: codex

## Question and exact scope

For every one-cycle terrain theta core on `[n]`, insert two ordered vertices
and attach them by bridges so that the off-core forest is either two leaves
on the core or one length-two branch.  The verifier counts exactly the
extensions that remain terrain-like.

The complete branch-template formulas are checked for every `8<=n<=14`.
The exceptional sizes `n=4,5,6,7` are evaluated exactly.  In the same run,
the underlying complete theta classification is rechecked through `n=9`.

## Results

```text
n                         4      5      6       7       8       9
two leaves              444   2715   6872   13296   22973   36766
one length-two branch   136    678   1508    2620    4108    6020
total                   580   3393   8380   15916   27081   42786
```

For every checked `n>=7`, the two-leaf and total counts are

```text
Q_n=4n^4+24n^3-58n^2-289n+325,
F_n=4n^4+32n^3-38n^2-453n+369.
```

For every checked `n>=6`, the length-two-branch count is

```text
P_n=8n^3+20n^2-164n+44.
```

The JSON artifact retains every nonzero branch-pair count and the two forest
shapes separately.

## Verification method

For each core template, the verifier chooses the positions of its `n`
vertices among `[n+2]`.  The two complementary positions are the off-core
vertices.  It generates, without duplication:

- every pair of bridge edges joining both new vertices directly to the core;
- both orientations of a length-two branch, with its root joined to a core
  vertex.

Only crossing pairs involving a new bridge edge need checking.  The verifier
tests their forced outer chords directly.  For each branch pair it checks the
linear path formula and quadratic two-leaf formula from the proof note, then
checks the three displayed totals.

The exact command was

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_theta_cores.py \
  --through 9 --two-forest-through 14 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_theta_two_vertex_forest_v1.json
```

Backend: Python 3.12.11, deterministic explicit template enumeration.  The
recorded runtime was 49.21 seconds.

## Artifacts

- `experiments/type-a-pretorsion-combinatorics/terrain_theta_cores.py`
- `data/type-a-pretorsion-combinatorics/terrain_theta_two_vertex_forest_v1.json`
- `results/type-a-pretorsion-combinatorics/terrain_theta_two_vertex_forest_v1.md`
