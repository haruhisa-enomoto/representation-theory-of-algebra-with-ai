# Split basic minimal wild algebras with radical square zero

Date: 2026-12-23T16:40:16+09:00
Agent: Codex
Status: verified-computationally

The [separated graph list](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-164016-split-minimal-wild-algebras-with-radical-square-zero.md)
and [Nagase test](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-164016-nagase-minimality-from-matchings-and-quadratic-forms.md) reduce
the classification over any field to the following finite calculation.
We count k-algebra isomorphism classes. A nonisomorphic opposite counts
separately. Rank means number of simple classes.

| Rank | Minimal wild | Nagase-minimal wild |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 5 | 4 |
| 3 | 8 | 6 |
| 4 | 94 | 86 |
| 5 | 862 | 816 |
| 6 | 2518 | 2354 |
| 7 | 2220 | 1720 |
| 8 | 728 | 398 |
| 9 | 94 | 24 |
| 10 | 4 | 0 |
| Total | 6534 | 5409 |

To locate the contributions, the vertex numbering and both orientations
where necessary are in the program and JSON output. Vertex 0 is the
center of each star, the branch with the longer pendant in the two-fork
case, and the attachment on a cycle. The parameter h is distance between
the two forks.

| Separated graph | Minimal wild | Nagase-minimal wild |
|---|---:|---:|
| Triple edge | 2 | 1 |
| Double edge with leaf | 6 | 4 |
| Star 11111 | 4 | 2 |
| Star 1112 | 16 | 10 |
| Star 126 | 3092 | 3032 |
| Star 134 | 1002 | 938 |
| Star 223 | 230 | 202 |
| Two forks h=1 | 86 | 58 |
| Two forks h=2 | 170 | 104 |
| Two forks h=3 | 574 | 334 |
| Two forks h=4 | 1254 | 682 |
| Cycle 4 with leaf | 16 | 6 |
| Cycle 6 with leaf | 82 | 36 |

## Reproduction and checks

Run from the repository root with the project environment.

```
uv run python experiments/fd-atlas-problem-resolution/nagase_graphs.py
```

The [script](../../experiments/fd-atlas-problem-resolution/nagase_graphs.py)
uses Python 3.12.11, NetworkX 3.6.1 and SymPy 1.14.0. All inputs are
deterministic. The calculation is on integer forms, undirected graphs
with edge multiplicities, colorings and matchings only. Every edge cut is
checked positive semidefinite and every full determinant negative.
For nonempty matchings the positive unit-value vectors are enumerated
by the unit-coordinate recursion in the proof, stopping for that unmatched
set only on a positive certificate. Multiplication by the negative adjugate
clears the positive denominator −det G in the inverse form. Matchings
are counted as orbits by taking lexicographically least representatives
and separately by the sum of fixed-point counts over the color-preserving
automorphisms divided by their number. The counts agree in every rank
for both outcomes for every oriented graph.

The local output `data/fd-atlas-problem-resolution/nagase-graphs.json`
has SHA256
`8f2141ee9e38784bf9d566a9d8c60d6756efea7cbfe8f745a7bd359b6be21837`.
For each graph it stores the edges with repetitions, the sources for
each orientation, the matching representatives as source-sink pairs
with the test outcome, and the first blocking root for each excluded
nonempty matched vertex set (null on success, coordinates in increasing
order of the listed free vertices). The empty matching is excluded by
strict wildness. The data can be regenerated in full from the script.
