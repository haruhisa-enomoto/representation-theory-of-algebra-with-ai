# Exact tensor-square capacity of the explicit v2-transport pair

Date: 2026-07-22T16:04:46+09:00
Agent: codex
Status: verified-computationally

## Result

Over `GF(2)`, consider the rank-two, dimension-20 algebra with arrows

```text
a:v1->v1, c:v1->v2, d:v2->v1
```

and relations `aa`, `dcdc`, and `dc-dac`.  The explicit modules `M1` and
`M2` have dimension vectors `[2,0]` and `[6,2]`; their matrices are recorded
in the machine output.  Finite syzygy closure certifies all positive self-
and cross-Ext groups between them to vanish.  Both are indecomposable,
nonprojective, and noninjective.

Adjoin the two indecomposable projectives and two indecomposable injectives.
All six resulting letters are self-orthogonal and have split endomorphism
residue.  Their exact direct compatibility number is two, attained by
`{M1,M2}`.  The directed table has only two strong arrows:

```text
P2 -> M1,    M1 -> I2.
```

Consequently the three-module pattern in claim 20 does not occur.  The
unrestricted tensor-square word graph has 36 vertices, 114 edges, and exact
maximum clique four, equal to the tensor-square algebra rank.  One maximum
clique is all four words `Mi tensor Mj`, `i,j in {1,2}`.  The unrestricted
graph is already identical to the dimension-or-strong separated graph, so
this conclusion does not rely on an incomplete isomorphism test.

## Computation

Run the explicit verifier with the source-faithful QPA engine through the
Python API (`qpa-rust` 0.1.0, Rust 1.88.0), for right modules over `GF(2)`:

```text
uv run python experiments/boundedness-counterexample/v2-transport-pair-tensor-python-qpa.py --output data/boundedness-counterexample/v2-transport-pair-tensor-gf2.json
```

The verifier reconstructs `M1` and `M2` directly from matrices; it does not
repeat the 25-minute indecomposable enumeration used to extract `M2`.  It
certifies the finite syzygy closures, builds every directed all-degree
positive/strong relation, and decides the six-vertex direct and 36-vertex
word graphs by exhaustive branch-and-bound.

## Limitations

This is exact only for the displayed six-letter pool and its tensor square.
It does not exclude further modules over the v2-transport algebra or other
modules over its tensor square.
