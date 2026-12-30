# Complete dimension-16 exclusion at global dimension at most three

Date: 2026-07-24T13:18:26+09:00
Agent: codex, with coverage and cost audit by `dim16_residual_cost`
Status: proved/agent, with exact profile arithmetic verified computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `16`, Cartan determinant `-1`, and global
dimension at most three. Equivalently, every such algebra has

```text
gldim(A)>3.
```

In particular, this closes the two formerly residual

```text
G=(8,6), Aker=(7,5) and (7,6)
```

cells inside the bounded `G=3` search. It does not prove that those cells
have infinite global dimension.

## Complete dimension-16 frontier

Claim 15 shows that, up to opposition and simultaneous vertex relabeling,
the only Cartan representative is

```text
C=[[3,4],[4,5]]
```

and, up to opposition, the only arrow pairs are

```text
(2,2),       (2,3),       (3,3).
```

Claims 41 and 53 prove that the first two arrow-pair frontiers have infinite
global dimension over every field. It remains only to impose the bounded
global-dimension condition on direct `(3,3)`.

Claim 49 gives exactly five necessary source-indexed radical-layer profiles.
Writing only degrees two through four after the common arrow layer `(3,3)`,
they are

```text
G=(8,7): (1,2 | 1,1 | 1,2)
G=(8,6): (1,3 | 1,1 | 1,1)
G=(8,5): (1,4 | 1,1 | 1,0)
G=(7,7): (2,2 | 1,1 | 0,2)
G=(7,6): (2,3 | 1,1 | 0,1).
```

These profiles cover every compatible actual quadratic-kernel cell and
every quadratic-to-quartic filtered tail.

## Betti lower bound

Use left-simple resolutions. For direct arrow counts `(3,3)`,

```text
C^(-T)=[[-5,4],[4,-3]],       B_1=[[0,3],[3,0]].
```

If `gldim(A)<=3`, then

```text
(I-B_1+B_2-B_3) C^T=I,
```

so

```text
B_2-B_3=[[-6,7],[7,-4]].
```

Entrywise nonnegativity of `B_3` forces

```text
B2_01>=7,       B2_10>=7.                         (1)
```

## Profilewise minimal-relation capacities

For an even radical layer `h_e=(h_(e,0),h_(e,1))`, the initial-degree
filtration and first/last deletion bound the two orientations of minimal
relations in degree `e+1` by

```text
3 min(h_(e,0),h_(e,1))-h_(e+1,i).
```

The degree-three and degree-five terms give:

| Profile | Degree-three cap | Degree-five cap | Total cap |
|---|---:|---:|---:|
| `G=(8,7)` | `(2,2)` | `(3,3)` | `(5,5)` |
| `G=(8,6)` | `(2,2)` | `(3,3)` | `(5,5)` |
| `G=(8,5)` | `(2,2)` | `(0,0)` | `(2,2)` |
| `G=(7,7)` | `(5,5)` | `(0,0)` | `(5,5)` |
| `G=(7,6)` | `(5,5)` | `(0,0)` | `(5,5)` |

Every upper bound is strictly below `(7,7)`, contradicting (1). The
filtered minimal-relation surjection used in claim 85 depends only on these
radical-graded layers, so the contradiction includes all actual-kernel
choices and all allowed inhomogeneous tails. Thus all five profiles force
`gldim(A)>3`.

## Exact arithmetic record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim3-profile-filter.py > data/cartan-determinant-counterexample/rank-two-dimension16-gldim3-profile-filter.json
```

The run used Python `3.12.11` and the maintained Betti-capacity library. It
checks the repository Cartan convention, the five claim-49 profiles, their
two odd-relation capacity terms, and the strict Betti deficit. No new QPA or
finite-field computation is needed.

Evidence:

- `rank-two-dimension16-gldim3-profile-filter.json`
- [`rank-two-dimension16-gldim3-profile-filter.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim3-profile-filter.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- Close the complete split-basic rank-two dimension-16 frontier at
  `gldim<=3` over every field.
- The two `G=(8,6)` cells remain live only for permanent exclusion or a
  later `gldim>=4` search; their large finite-field censuses are unnecessary
  for `G=3`.
- Do not resume parameter-by-parameter dimension-16 computation unless a
  higher global-dimension box specifically selects it.
