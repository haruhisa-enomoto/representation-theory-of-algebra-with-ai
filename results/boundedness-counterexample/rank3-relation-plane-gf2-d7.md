# Rank-three relation-plane boundary over GF(2)

Status: verified-computationally, with an agent proof of the all-length
tensor-coloring consequence.

## Scope

Let `A_R` be the rank-three algebra on

```text
a,b:v0->v1,    c,d:v1->v2
```

with a two-dimensional relation plane
`R <= span_GF(2){ac,ad,bc,bd}`.  The maintained computation verifies that
the 35 relation planes have five `GL(2,2) x GL(2,2)` orbits:

| orbit | representative masks in `(ac,ad,bc,bd)` | size | rank-one points |
|---|---:|---:|---:|
| ruling-left | `(1,2)` | 3 | 3 |
| ruling-right | `(1,4)` | 3 | 3 |
| tangent | `(1,6)` | 9 | 1 |
| split secant | `(1,8)` | 18 | 2 |
| nonsplit secant | `(6,13)` | 2 | 0 |

The split secant is gentle.  The nonsplit secant is the quadratic diamond
already treated in claims 29 and 33--34.  This computation targets the two
remaining non-gentle types.  Ruling-right is opposite to ruling-left, so
duality transfers the right-module result.

## Exact module boundary

Both representatives have algebra dimension 9, simple projective dimensions
`(2,1,0)`, and hence global dimension two.  QPA enumerated every
indecomposable right module of total dimension at most seven and checked
`Ext^1` and `Ext^2`; higher Ext vanishes formally.

| orbit | indecomposables | self-orthogonal types | compatibility edges | maximum clique |
|---|---:|---:|---:|---:|
| tangent | 73 | 21 | 28 | 3 |
| ruling-left | 187 | 20 | 24 | 3 |

Every listed self-orthogonal type has dimension vector `x` satisfying
`x0-x1+x2=+-1`.  The Euler quadratic form is

```text
q(x) = (x0-x1+x2)^2.
```

Since self-orthogonality and global dimension two give
`q(x)=dim End_A(X)`, all these modules are split bricks.  The tangent orbit
contains two non-isomorphic bricks of dimension vector `(2,3,2)`; the ruling
orbit contains one.  This is the exceptional same-root phenomenon that the
dimension-vector prefilter could not exclude.

## Tensor powers at every word length

For an ordered pair of elementary letters, call it positive when every
positive Ext vanishes and strong when it is positive and Hom also vanishes.
The data record the full positive and strong tables.

The verifier checks every edge of the unrestricted tensor-square word graph:

- tangent: 441 vertices and 13,049 edges;
- ruling-left: 400 vertices and 10,377 edges.

In each case the recorded three-coloring of the elementary letters induces a
proper coordinatewise coloring of the tensor-square graph.

This square check controls every word length.  Indeed, if two compatible
length-`t` words were assigned the same color word, then:

- if positive Ext vanishes coordinatewise in both directions, any coordinate
  (repeated with a diagonal coordinate if necessary) gives a conflicting
  square edge;
- if one direction needs a strong coordinate and the other direction needs a
  different strong coordinate, those two coordinates give a conflicting
  square edge;
- if the two strong witnesses coincide, that single coordinate is mutually
  positive and again gives a conflicting square edge.

Thus every clique has at most `3^t` words.  The `3^t` words made from the
three indecomposable projectives form a basic self-orthogonal clique, so the
capacity is exactly `3^t` for every `t>=1`.  No tensor power of either
recorded elementary pool can violate boundedness.

## Mixed products

Each of the 13 pair products between either new pool and the previously
recorded durable pools has exact unrestricted maximum equal to product rank.
For tangent, all 55 triples with two distinct rank-at-most-four old pools are
also exact: 36 rows at rank 27, 18 at rank 36, and one at rank 48.

The ruling-to-tangent letter injection

```text
0,1,...,15,17,18,19,20
```

preserves dimension vectors and the full strong table; its positive table is
a subset of the induced tangent positive table.  Consequently every ruling
mixed word graph embeds into the corresponding tangent graph.  The same 55
triple upper bounds therefore hold for ruling, while projective words give
equality.

## Reproduction

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/rank3-relation-plane-orbits-python-qpa.py --bound 7 --orbit tangent --output data/boundedness-counterexample/rank3-relation-plane-tangent-gf2-d7.json
uv run python experiments/boundedness-counterexample/rank3-relation-plane-orbits-python-qpa.py --bound 7 --orbit ruling-left --output data/boundedness-counterexample/rank3-relation-plane-ruling-gf2-d7.json
uv run python experiments/boundedness-counterexample/rank3-relation-plane-pool-inclusion.py
uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_pool_scan.py --output data/boundedness-counterexample/rank3-relation-plane-tangent-mixed-pairs-gf2.json --workers 2 --timeout 600 --extra-pool tangent-d7:data/boundedness-counterexample/rank3-relation-plane-tangent-gf2-d7.json --only-extra-pairs
uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_new_pool_triple_scan.py --output data/boundedness-counterexample/rank3-relation-plane-tangent-mixed-triples-gf2.json --workers 2 --timeout 600 --extra-pool tangent-d7:data/boundedness-counterexample/rank3-relation-plane-tangent-gf2-d7.json
```

Environment: `qpa-rust 0.1.0`, adjacent port base commit
`9d682f42e2074876430dd9cf5924745a818a9bac`, `rustc 1.88.0`, coefficient
field `GF(2)`, right modules.

This is a bounded arbitrary-module statement and an all-length tensor statement
for the displayed finite pools.  It does not prove boundedness for either
algebra outside total module dimension seven.
