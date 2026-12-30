# All relation dimensions on the two-by-two Loewy-four cycle

Date: 2026-07-22T22:30:00+09:00
Agent: codex

## Result

For `a,b:v0->v1` and `c,d:v1->v0`, let `R0` and `R1` be arbitrary
subspaces of the two four-dimensional quadratic path spaces and kill all
length-four paths.  Over `GF(2)` there are 67 choices on each side.  The
`4,489` ordered pairs reduce to 238 orbits under the coupled arrow-basis
action.

The Cartan and simple-resolution classification is:

- 200 orbits have nonunit Cartan determinant, hence infinite global
  dimension;
- 18 have certified finite global dimension: the 16 `(2,2)` orbits of
  claim 37 have global dimension three, and the two vertex-swapped extreme
  orbits `(0,4)` and `(4,0)` have global dimension two;
- 20 have determinant `-1`; both simple resolutions remain nonterminating
  at projective-dimension bound eight, so finite versus infinite global
  dimension is unresolved for these orbits.

Four new module-search frontiers are exact:

```text
(dim R0,dim R1)  orbits  bound  occurrences  selforth  edges  max clique
(0,4)                 1      6          749         8      5           2
(1,3)                11      5          975        41     22           2
(2,4)                 5      6          362        20     10           2
(3,3)                11      6          537        34     19           2
```

Vertex interchange gives the same results for `(4,0)`, `(3,1)`, and
`(4,2)`.  The finite-global-dimension row includes projective, injective,
and first-AR completion.  The other rows include projective/injective
completion and use finite indecomposable-syzygy closures.  Every positive
Ext degree is controlled and no closure is unresolved.

Thus these scopes contain no compatibility triangle and no boundedness
counterexample.  They are all representation-infinite: their common
radical-square-zero quotient has two Kronecker components in its separated
quiver, so a representation-finiteness prefilter would have added no value.

## Checks and evidence

The QPA Python preflight passed before the run.  The generalized code was
regressed against claims 37--38: it reproduces the 58 `(2,2)` coupled
orbits, their full Cartan determinant distribution, the 16 finite-global-
dimension cases, and simple-pd patterns `(2,3)` and `(3,2)`.

The program, exact commands, conventions, versions, machine outputs, and
aggregate counts are recorded in
[`rank2-two-by-two-all-relation-dimensions-loewy4-gf2.md`](../../../results/boundedness-counterexample/rank2-two-by-two-all-relation-dimensions-loewy4-gf2.md).

## Canonical implications

The paired-plane computation is now situated inside an exact classification
of all relation dimensions.  Relation dimension by itself does not open a
small triangle: the unique new finite-global-dimension orbit and three
selected dense or unimodular slices all stop at rank in the stated scopes.
