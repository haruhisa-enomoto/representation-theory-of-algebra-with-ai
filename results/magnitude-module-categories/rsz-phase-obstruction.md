# Radical-square-zero obstruction to the fixed tau phase table

Status: `verified-computationally`

Consider the radical-square-zero algebra over `GF(2)` whose quiver is the
bidirected three-star

```text
1 <-> 0 <-> 2,
      ^
      |
      v
      3
```

with all paths of length two zero.  Its separated quiver is `D4 disjoint
union D4`, so it is representation-finite.  Exact uncapped QPA knitting gives
20 indecomposable modules and one terminal state, with

```text
vertices = 20, arrows = 30, meshes = 16,
chi = 6, rank = 4, surplus = 2,
projective-injectives = 0.
```

The terminal Auslander--Reiten quiver has one linear three-arm block.  Its
type word, transport-gap word, and block surplus are

```text
(03,33,00,03),
(0,3,0),
2.
```

Every contiguous interval satisfies the required transport inequality.  But
the fixed binary potential of Claim 47 assigns phase zero to both
`(03,33,00)` and `(33,00,03)`, so its shift condition at the last gap reads
`0>=1` and fails.  Thus the fixed 25-state table is not a universal proof
target.  This is not a counterexample to the magnitude conjecture or to the
interval transport inequality.

Both the monic and epic incidence graphs have component profiles

```text
(1,0,0), (1,0,0), (1,0,0), (4,3,0), (4,3,0), (7,6,0),
```

where each tuple is `(vertices,edges,cycle rank)`.  Thus all twelve
components are trees.  The two-fold component--orbit Hall graph has two
connected components, each with profile

```text
(labelled demands, resources, edges, cycle rank)=(6,7,30,18).
```

Both components have Hall slack one and the full graph matches all twelve
demands.  Hence even a successful Hall graph can contain many coupled
coloured crowns; crown topology without the deficiency condition is not a
valid obstruction.

Verifier:

```text
uv run python \
  experiments/magnitude-module-categories/verify_rsz_phase_obstruction.py \
  --output data/magnitude-module-categories/rsz-phase-obstruction.json
```

Conventions: QPA Python binding (source-faithful Rust port), right modules,
`GF(2)`, and left-to-right path composition.
