# The three fixed-rank counts of special biserial algebras

Date: 2026-12-23T15:50:16+09:00
Agent: Codex
Status: verified-computationally

We evaluated the [three formulas](../../threads/brick-conjectures/notes/2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md)
and [node matching sum](../../threads/brick-conjectures/notes/2026-12-23-155016-counting-node-gluings-of-cycles-barbells-and-wind-wheels.md) at
ranks 1 through 40. These are isomorphism classes over any one field,
using the bound-quiver convention. The first two answer columns partition
the minimal representation-infinite classes. The last also includes the
middle column.

| Simple classes | τ-tilting finite | τ-tilting infinite | All minimal τ-tilting infinite |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 3 | 1 | 2 |
| 3 | 14 | 3 | 7 |
| 4 | 70 | 8 | 20 |
| 5 | 442 | 24 | 56 |
| 6 | 3196 | 64 | 141 |
| 7 | 25971 | 177 | 359 |
| 8 | 233480 | 453 | 865 |
| 9 | 2310418 | 1169 | 2096 |
| 10 | 24963252 | 2877 | 4920 |

## Reproduction

CPython 3.12.11 standard library, deterministic integer arithmetic,
no random choices. Both programs count combinatorial data only.
From the repository root run

    uv run python experiments/brick-conjectures/special_biserial_counts.py 40 data/brick-conjectures/special-biserial-counts.json
    uv run python experiments/brick-conjectures/verify_special_biserial_counts.py data/brick-conjectures/special-biserial-counts.json

The local JSON has SHA-256
`ff665b5b1856f319fc1ee0dd356b7034a4a1e14d3a92bf5b94cd60aaeb597387`.
Each row gives n, the three shape counts (cycles, barbells, wheels)
including gluings, the first two without gluing (cycles0, barbells0),
and the three answer columns in table order. The evaluator clears all
denominators and checks integrality and agreement of the unglued
subtotals with the short formulas throughout the computed range.

## Check by switching runs

For n=1,2,3,4 the second program recovers respectively 1,4,17,78 for
the sum of the first two columns by a different enumeration. Use numbered
edges starting at zero and choose ordered endpoint lists of directed
multigraphs up to vertex permutations. Necessary local restrictions
are degree at least two, at most two arrows each way and all four-valent
vertices nodes. These follow from Ringel's node result and the fact
that every arrow must occur in a band. Every mixed vertex of degree two
or three has exactly one permitted incoming-outgoing pair. Indeed if
none is allowed, a lone edge on one side could never occur in a band.

In a shortest band no constant-sign run has a repeated arrow. If an
arrow recurs one can remove the intervening circuit, keeping both end
labels and a permitted shorter run, by unique succession. Every maximal
permitted path must occur up to inversion in every band by the deletion
test. Thus enumerate for each starting arrow the length of the longest
permitted run up to first repetition, requiring length at least two
exactly when there is a successor. For a successor pair i,j require
length(i)≤1+length(j), which makes the list closed under subpaths.
Take the lexicographically least maximal-run list under the remaining
vertex and edge permutations.

To detect bands, alternate forward and backward runs, switching at
a common terminal or initial vertex with different incident arrows.
A directed cycle of these choices gives a cyclic word and conversely.
Require a cycle, lost on removal of any one maximal run in both
orientations. This also rules out disconnected inputs here. This check
does not use the wheel formulas. It verifies only the indicated finite
totals. The general conclusions use the proofs in the two notes.
