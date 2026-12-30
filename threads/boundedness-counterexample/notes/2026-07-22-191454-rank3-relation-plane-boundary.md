# Rank-three relation-plane boundary through length seven

Date: 2026-07-22T19:14:54+09:00
Agent: codex

## Result

The 35 two-dimensional subspaces of the quadratic path space
`span_GF(2){ac,ad,bc,bd}` on the quiver

```text
v0 ==(a,b)==> v1 ==(c,d)==> v2
```

form five `GL(2,2) x GL(2,2)` orbits of sizes `3,3,9,18,2`: the two
rulings, tangent, split secant, and nonsplit secant.  The split secant is
gentle, while the nonsplit secant is the earlier quadratic-diamond route.

For the non-gentle tangent and ruling-left representatives, QPA enumerated
all indecomposable right modules through total dimension seven.  Both
algebras have simple projective dimensions `(2,1,0)`.  The tangent row has
73 indecomposables and 21 self-orthogonal types; the ruling row has 187 and
20.  Their all-degree direct compatibility graphs have respectively 28 and
24 edges and maximum clique three.  Ruling-right follows by opposite
duality.

The tangent pool has two non-isomorphic self-orthogonal modules of dimension
vector `(2,3,2)`, whereas ruling has one.  This is a genuine same-root
phenomenon, but it does not amplify: explicit three-colorings are proper on
the complete tensor-square word graphs (441 vertices/13,049 edges and 400
vertices/10,377 edges).  The two-coordinate witness lemma then makes the
coordinatewise coloring proper at every word length, so both pool capacities
are exactly `3^t` for all `t>=1`.

All 26 mixed pair products with the 13 earlier pools are exact at product
rank.  All 55 tangent triples with two old rank-at-most-four pools are also
exact.  The ruling positive table embeds into the induced tangent positive
table and its strong table agrees exactly, so the same triple upper bounds
transfer to ruling.

## Evidence

- `results/boundedness-counterexample/rank3-relation-plane-gf2-d7.md`
- `experiments/boundedness-counterexample/rank3-relation-plane-orbits-python-qpa.py`
- `experiments/boundedness-counterexample/rank3-relation-plane-pool-inclusion.py`
- `data/boundedness-counterexample/rank3-relation-plane-{tangent,ruling}-gf2-d7.json`
- `data/boundedness-counterexample/rank3-relation-plane-{tangent,ruling}-mixed-pairs-gf2.json`
- `data/boundedness-counterexample/rank3-relation-plane-tangent-mixed-triples-gf2.json`

Environment: `qpa-rust 0.1.0`, port base commit
`9d682f42e2074876430dd9cf5924745a818a9bac`, `rustc 1.88.0`, `GF(2)`,
right modules.

## Canonical implications

- The two non-gentle relation-plane types supply no direct witness through
  summand dimension seven.
- No tensor power of either recorded finite elementary pool can be a witness,
  regardless of word length.
- Do not enlarge this stratum without a module outside the recorded pools or
  another mechanism that bypasses the verified product coloring.

