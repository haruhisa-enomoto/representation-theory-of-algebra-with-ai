# One-leaf terrain theta-decoration certificate v1

Date: 2026-08-13T14:51:40+09:00
Agent: codex

## Question and exact scope

For every one-cycle terrain theta core on `[n]`, insert one new vertex in a
gap and join it by one edge to an old vertex.  The program counts exactly
which such one-leaf extensions remain terrain-like.  It distinguishes all
`n+1` gaps from the `n-1` internal gaps.

The branch-template formulas were checked for every core size `6<=n<=25`.
The exceptional sizes `n=4,5` were also evaluated exactly.  In the same run,
the underlying complete theta classification was rechecked through `n=9`.

## Results

Let `L_n` count all valid one-leaf extensions and `L_n^int` the internal-gap
extensions.  Then

```text
n                     4     5     6     7      8      9     10
L_n                  56   288   652  1148   1820   2692   3788
L_n^int              40   220   516   932   1508   2268   3236
```

For every checked `6<=n<=25`,

```text
L_n     =4n^3+4n^2-64n+28,
L_n^int =4n^3-4n^2-40n+36.
```

These internal-gap counts are not the complete outer-piece counts; see the
explicit correction note
`2026-08-13-145750-one-leaf-outer-piece-correction.md`.

The JSON artifact retains the complete branch-pair distribution.

## Verification method

For each explicit one-cycle theta path template and each candidate
gap/parent pair, the verifier inserts the leaf edge.  Since the old core is
already terrain-like, it tests exactly the terrain implications involving
the new edge.  For each branch pair it checks the closed linear expression
from the proof note; summation checks the two cubic formulas.

An exterior gap has exactly two valid parents, the two endpoints of the old
core.  Hence all-gap and internal-gap counts differ by four times the number
of one-cycle cores; this identity is also checked separately for every branch
pair.

The exact command was

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_theta_cores.py \
  --through 9 --one-leaf-through 25 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_theta_one_leaf_v1.json
```

Backend: Python 3.12.11, deterministic explicit template enumeration.  The
recorded runtime was 34.52 seconds.

## Artifacts

- `experiments/type-a-pretorsion-combinatorics/terrain_theta_cores.py`
- `data/type-a-pretorsion-combinatorics/terrain_theta_one_leaf_v1.json`
- `results/type-a-pretorsion-combinatorics/terrain_theta_one_leaf_v1.md`
