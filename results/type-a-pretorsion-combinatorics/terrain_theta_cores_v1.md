# Terrain theta-core certificate v1

Date: 2026-08-13T14:27:36+09:00
Agent: codex

## Question and scope

The computation enumerates every simple theta graph on the ordered vertex
set `[n]` for `4<=n<=9`, tests the terrain implication, applies the
outer-to-inner Froese--Renken transpositions, and records the number of
cycles of the resulting permutation.  For `6<=n<=9` it also checks equality
with the proposed all-rank path-template classification separately for every
ordered pair of branch vertices and for each cycle count.

This is a deterministic closed enumeration, not a sample.

## Results

```text
n   all theta   terrain theta   Pi one cycle   Pi three cycles
4          6               5              4                 1
5         70              23             17                 6
6        720              48             34                14
7       7560              76             54                22
8      84000             108             78                30
9     997920             144            106                38
```

For every checked `6<=n<=9`, the branch-template classification gives

```text
# one-cycle terrain theta cores   =2n^2-6n-2,
# three-cycle terrain theta cores =8n-34,
# all terrain theta cores         =2n^2+2n-36.
```

Let the branch vertices be `a<b`, and put

```text
L=a,   M=b-a-1,   R=n-1-b.
```

The checked one-cycle branch multiplicity is

```text
L,R>0:       0 if M=0,  2 if M=1,  4 if M>=2;
exactly one of L,R is zero:
              2 if M=0, 4 if M=1,
              2,4,5 if M>=2 and the nonzero exterior size is 1,2,>=3;
L=R=0:       2.
```

The three-cycle multiplicity is nonzero only for branch pairs

```text
(0,n-1):             4n-16,
(0,n-2),(1,n-1):     2n-9.
```

The machine-readable data retain the complete nonzero branch distribution.

## Method and checks

A theta graph is generated from its unique two degree-three branch vertices
and its unordered triple of internally disjoint branch-to-branch paths.
Permuting the internal vertices and cutting the permutation into three
canonical path words enumerates every simple theta graph once after set
deduplication.  The program then checks:

- the terrain implication directly on every graph;
- the Froese--Renken cycle count directly from its defining transposition
  product;
- that only one and three cycles occur;
- equality, graph by graph, between the complete terrain set and the
  explicit path-template set for every branch pair when `6<=n<=9`;
- the branch multiplicity table and the three closed totals above.

The exact command from repository root was

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_theta_cores.py \
  --through 9 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_theta_cores_v1.json
```

Backend: Python 3.12.11, complete path-triple enumeration.  Runtime recorded
in the JSON artifact: 19.70 seconds.

## Artifacts

- `experiments/type-a-pretorsion-combinatorics/terrain_theta_cores.py`
- `data/type-a-pretorsion-combinatorics/terrain_theta_cores_v1.json`
- `results/type-a-pretorsion-combinatorics/terrain_theta_cores_v1.md`
