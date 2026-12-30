# Computation: all relation dimensions on the two-by-two Loewy-four cycle

Date: 2026-07-22T22:26:28+09:00
Agent: codex
Status: verified-computationally

## Question and scope

On the quiver with `a,b:v0->v1` and `c,d:v1->v0`, choose arbitrary
relation subspaces

```text
R0 <= span(ac,ad,bc,bd),   R1 <= span(ca,cb,da,db),
```

over `GF(2)` and kill every path of length four.  The computation classified
all `67^2 = 4,489` ordered pairs under the coupled
`GL(2,2) x GL(2,2)` arrow-basis action.  It then searched the following new
relation-dimension slices; the vertex-swapped slices have the same result.

| `(dim R0, dim R1)` | coupled orbits | module bound | occurrences | self-orthogonal | compatible edges | maximum clique |
|---|---:|---:|---:|---:|---:|---:|
| `(0,4)` | 1 | 6 | 749 | 8 | 5 | 2 |
| `(1,3)` | 11 | 5 | 975 | 41 | 22 | 2 |
| `(2,4)` | 5 | 6 | 362 | 20 | 10 | 2 |
| `(3,3)` | 11 | 6 | 537 | 34 | 19 | 2 |

The `(0,4)` row includes projectives, injectives, and first positive and
negative Auslander--Reiten translates of the simples in addition to all
indecomposables within the bound.  The other rows include projective and
injective completion.  Every positive Ext decision in the `(0,4)` row uses
global dimension two; the other rows use exact finite syzygy closures.  No
closure was unresolved.

## Conventions and encoding

Modules are right modules.  A mask in `0..15` records coefficients in the
ordered path bases displayed above.  Subspaces are represented by their full
sets of masks and written to the artifacts by deterministic binary bases.
All presentations have the same representation-infinite radical-square-zero
quotient, whose separated quiver contains two Kronecker components; no
representation-finiteness prefilter was used.

## Implementation

- Program: `experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py`
- Backend: Python package `qpa-rust 0.1.0`, source-faithful Rust QPA port
- Toolchain: `rustc 1.88.0 (6b00bc388 2025-06-23)`
- Field: `GF(2)`
- Nondeterminism: none
- Commands from the repository root:

```text
uv run python -u experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py --all-relation-dimensions --classification-only --projective-dimension-bound 8 --output data/boundedness-counterexample/rank2-two-by-two-all-relation-dimensions-loewy4-gf2-classification.json
uv run python -u experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py --relation-dimensions 0 4 --module-bound 6 --output data/boundedness-counterexample/rank2-two-by-two-relations-0-4-loewy4-gf2-d6.json
uv run python -u experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py --relation-dimensions 1 3 --skip-finite-module-search --nonfinite-closure-module-bound 5 --output data/boundedness-counterexample/rank2-two-by-two-relations-1-3-loewy4-gf2-d5.json
uv run python -u experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py --relation-dimensions 2 4 --skip-finite-module-search --nonfinite-closure-module-bound 6 --output data/boundedness-counterexample/rank2-two-by-two-relations-2-4-loewy4-gf2-d6.json
uv run python -u experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py --relation-dimensions 3 3 --skip-finite-module-search --nonfinite-closure-module-bound 6 --output data/boundedness-counterexample/rank2-two-by-two-relations-3-3-loewy4-gf2-d6.json
```

## Output and result

The `4,489` presentations reduce to `238` coupled orbits.  Two hundred have
nonunit Cartan determinant and hence infinite global dimension.  Eighteen
have certified finite global dimension: the sixteen `(2,2)` orbits already
recorded in claim 37 have global dimension three, while `(0,4)` and `(4,0)`
each contribute one global-dimension-two orbit.  The remaining twenty have
Cartan determinant `-1`; both simples still have unresolved projective
dimension after eight steps, so their global dimension is not classified
here.

Across the four searched slices there are `2,623` module occurrences, `103`
self-orthogonal occurrences, and `56` compatible edges.  Every compatibility
clique has size at most two.  Thus no boundedness counterexample occurs in the
stated scopes.

## Canonical implications

The earlier paired-plane boundary is now embedded in an exact classification
of every relation-subspace dimension.  The most promising new finite-pd slice
is negative through dimension six, and three additional dense or unimodular
slices are negative at the stated exact closure bounds.
