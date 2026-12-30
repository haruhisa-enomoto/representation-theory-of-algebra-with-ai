# Path-algebra waist supports

Date: 2026-09-06T07:19:48+09:00
Agent: codex
Status: verified-computationally at the stated finite scope

This supports the
[path-algebra classification](../../threads/finite-waist-type/notes/2026-09-06-071948-path-algebra-waist-classification.md).

## Reproduction and conventions

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/finite-waist-type/path_algebra_waists.py --output data/finite-waist-type/path-algebra-waists.json
```

The QPA preflight passed. The complete run succeeded at
2026-09-06T07:19:32+09:00. Software: the source-faithful Rust QPA port
through Python, qpa-rust 0.1.0. Coefficients are in F_3. Modules are
QPA right modules, equivalently left modules over the opposite algebra;
paths use traversal order and arrow matrices act on row vectors. The
criterion is invariant under reversal of all arrows.

Machine-readable output:
`data/finite-waist-type/path-algebra-waists.json`.

## Graph lemma

The program enumerates every simple DAG whose vertex numbering is
topological, on one through six vertices. It computes directed path
counts and keeps the graphs with at most one path per ordered pair.
For every nonempty proper partition U,W for which all U vertices reach
all W vertices, it checks the cycle count from the two root sets. In
the rectangle-free cases it also checks that the graph is a tree with
a vertex comparable by reachability to every other vertex.

| Vertices | All ordered DAGs | Unique-path DAGs | Qualifying cuts | Rectangle-free qualifying cuts |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 0 |
| 2 | 2 | 2 | 1 | 1 |
| 3 | 8 | 7 | 4 | 4 |
| 4 | 64 | 39 | 16 | 15 |
| 5 | 1,024 | 326 | 72 | 64 |
| 6 | 32,768 | 3,941 | 372 | 320 |

This is a graph calculation, not an enumeration of algebras or modules
up to isomorphism. The parallel-path and rectangle infinite-family
arguments are proved in the note.

## QPA module checks

For each quiver below, take every nonempty vertex subset, put F_3 at
those vertices and zero elsewhere, and set every induced arrow map to 1.
QPA computes the full submodule lattice. It tests each nonzero proper
submodule for comparability with every submodule using factorization
of the inclusion maps. All answers agree with the tree-support and
central-vertex predicate. The JSON records every support and all its
proper waists.

| Quiver | Support modules checked | Modules having proper waists |
|---|---:|---:|
| 0->1->2->3 | 15 | 6 |
| 0->1<-2->3 | 15 | 5 |
| 0->2<-1, 2->3, 2->4 | 31 | 15 |
| 0->1<-2->3<-4<-0 | 31 | 12 |
| 0->1<-2->3<-4->5<-0 | 63 | 12 |
| Total | 155 | 50 |

The proof establishes that, for these quivers, the positive support
representatives exhaust the waist-module classes over any field. The
finite computation independently verifies the displayed F_3 instances;
it does not establish the general field statement or the classification.
