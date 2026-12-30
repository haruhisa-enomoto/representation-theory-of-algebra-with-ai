# Computation: two universal-extension rounds in the `(0,4)` orbit

Date: 2026-07-22T22:41:02+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let

```text
A = GF(2)Q/(ca,cb,da,db, every path of length four),
Q: a,b:v0->v1 and c,d:v1->v0.
```

This is the global-dimension-two `(0,4)` orbit of claim 39.  Starting with
the eight self-orthogonal types found by the complete dimension-five search,
the computation applies two rounds of universal extensions.

For self-orthogonal `X,Y`, write `r=dim Ext^1(X,Y)` and form the universal
middle term

```text
0 -> Y^r -> E(X,Y) -> X -> 0.
```

The first round takes every ordered seed pair with `1<=r<=5` and
`Ext^{1,2}(Y,X)=0` (14 pairs).  The second takes every pair satisfying the
same gate and involving one of the two new first-round types (six pairs).

## Implementation

- Program: `experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py`
- Backend: Python package `qpa-rust 0.1.0`
- Toolchain: `rustc 1.88.0 (6b00bc388 2025-06-23)`
- Field and side: `GF(2)`, right modules
- Nondeterminism: QPA's characteristic-polynomial splitter uses its fixed
  reproducible default seed; every returned basic type is then checked to be
  indecomposable and repeated parts are checked isomorphic.
- Command:

```text
uv run python -u experiments/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-python-qpa.py --relation-dimensions 0 4 --skip-finite-module-search --universal-extension-depth-two --output data/boundedness-counterexample/rank2-two-by-two-relations-0-4-loewy4-gf2-universal-depth2.json
```

## Result

All 20 universal middle terms are self-orthogonal and each has exactly one
nonisomorphic indecomposable summand type.  The first round creates two new
types, `U1` of dimension vector `(11,4)` and `U2` of dimension vector
`(7,2)`.  The second creates `W1` of dimension vector `(14,5)` and `W3` of
dimension vector `(10,3)`; its other four cells return existing types.

Together with the eight seeds, the 12-type compatibility graph has the nine
edges

```text
M0--M125--U2--W3
M8--I0--tauS1
M20--P0--tau^-S1--U1--W1.
```

Thus it is a disjoint union of paths and has maximum clique two.  Every type
has one-dimensional endomorphism residue over `GF(2)`; the full endomorphism
dimensions and radicals are in the artifact.  Global dimension two controls
all positive Ext degrees, so no assertion is truncated.  This two-round
universal-extension scope contains no boundedness counterexample.

## Output

- Machine-readable artifact:
  `data/boundedness-counterexample/rank2-two-by-two-relations-0-4-loewy4-gf2-universal-depth2.json`
- Decisive invariants: 14 first-round cells, six second-round cells, 12 basic
  self-orthogonal types, nine edges, maximum clique two.

## Canonical implications

The unique new finite-global-dimension orbit does support structured rigid
modules well beyond the exhaustive dimension-six boundary, but the tested
universal-extension lattice grows along rank-two paths rather than producing
a compatibility triangle.
