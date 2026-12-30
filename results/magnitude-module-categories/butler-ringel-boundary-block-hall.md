# Butler--Ringel boundary-block Hall diagnostics

The verifier
[`verify_butler_ringel_boundary_block_hall.py`](../../experiments/magnitude-module-categories/verify_butler_ringel_boundary_block_hall.py)
constructs the actual Butler--Ringel one-arm modules attached to a basis of
the top of every indecomposable summand of `rad P`.  It uses each resulting
nonempty block as the candidate set for one projective-boundary demand and
retains the normalized one-arm labels on the six arms of each three-arm mesh.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_butler_ringel_boundary_block_hall.py \
  --output data/magnitude-module-categories/butler-ringel-boundary-block-hall.json
```

Conventions: the source-faithful QPA Rust port through its Python binding,
right modules over `GF(2)`, left-to-right path composition, and uncapped
Auslander--Reiten knitting.  The run on 2026-08-30 exhausted every terminal
state of all 131 positive-definite incidence algebras of connected unlabelled
posets on five or six points and reran the named counterexamples of Claims 37
and 39, for 133 checked states.

Results:

- the Butler--Ringel blocks were nonempty, pairwise disjoint, consisted of
  one-arm labels, and had total size `|Q_1|` in every state;
- the boundary-block plus three-arm graph had a left-saturating matching in
  133/133 states;
- every Hall subset containing a three-arm demand had slack at least one;
- the numerical strengthening `E_1 >= |Q_1|+E_3` had no failure and minimum
  residual zero in this scope;
- reserving all `|Q_1|` Butler--Ringel labels before matching the three-arm
  meshes failed in exactly two incidence states.

The first residual-only failure is the incidence algebra of the six-point
poset with Hasse arrows

```text
0->1, 0->2, 0->3, 1->4, 1->5, 2->5, 3->4.
```

It has `(E_1,|Q_1|,E_3)=(11,7,4)`.  After all seven Butler--Ringel labels are
removed, the four mesh neighborhoods are

```text
{7,8,9}, {12}, {7,8,9}, {12},
```

so their maximum matching has size three although the residual label set has
cardinality four.  The second failure is the analogous incidence algebra with
Hasse arrows

```text
0->2, 0->4, 1->2, 1->3, 2->5, 3->5, 4->5.
```

Both `GF(2)` algebras were checked to be representation-directed.  The
integral-specialization theorem of Kasjan--Kosakowska therefore preserves
their dimension-labelled Auslander--Reiten data over every field; kernels,
cokernels, and the canonical incidence-arrow Butler--Ringel blocks are
identified by their dimension vectors.  Thus the residual-only matching
proposal also fails over algebraically closed fields.  The numerical
inequality itself is not refuted.

The complete local machine-readable output is
`data/magnitude-module-categories/butler-ringel-boundary-block-hall.json`.
This is exact only in the stated finite scope; universal boundary-block Hall
remains open.
