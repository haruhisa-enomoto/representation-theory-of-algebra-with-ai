Date: 2026-07-17T13:53:52+09:00
Agent: codex
Type: correction
Strand: representation-directed Coxeter sorting
Related strands: positive unit forms, Hom--Schur criterion

# A positive E6 root-basis cone need not be an inversion set

## Statement and certificate

The proposed abstract shortcut from a root-lattice basis to a Coxeter
inversion set is false, even in simply laced finite type.  In the standard
simple-root coordinates for `E6`, with edges

```text
1--2--3--4--5
      |
      6
```

consider the six roots

```text
b1 = (1,2,2,1,1,1)    b2 = (0,0,0,1,0,0)
b3 = (1,1,1,1,1,1)    b4 = (1,1,1,1,0,0)
b5 = (1,2,3,2,1,1)    b6 = (1,1,2,1,0,1).
```

They all have squared norm two and their column determinant is `-1`, so they
form a lattice basis by roots.  The roots in their nonnegative cone are
exactly

```text
(0,0,0,1,0,0)       (1,1,1,1,0,0)
(1,1,1,1,1,1)       (1,1,2,1,0,1)
(1,2,2,1,1,1)       (1,2,2,2,1,1)
(1,2,3,2,1,1).
```

The exact computation enumerates all `51,840` Weyl chambers.  There are
`2,578` positive systems which contain all seven cone roots.  In every one,
the complement is not closed under addition when the sum is a root.  Since
both an inversion set and its complement must be closed under root addition,
the seven roots are not an inversion set relative to any positive system.

The re-verification artifacts are

- `experiments/op-invariance/e6_root_basis_inversion_counterexample.py`,
- `data/op-invariance/e6_root_basis_inversion_counterexample.json`, and
- `results/op-invariance/e6_root_basis_inversion_counterexample.md`.

The exact command is

```text
SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/e6_root_basis_inversion_counterexample.py
```

The environment variable only avoids a sandbox path-casing issue on this
checkout; outside that sandbox the script locates the repository itself.

## Consequence for the OP route

This is not an OP counterexample and not an algebra-realizable example.  It
refutes the unrestricted statement

> roots in the nonnegative cone of any root-lattice basis form a Coxeter
> inversion set after a choice of chamber.

Thus positive-definite unit forms and Gabrielov/Ovsienko basis reduction alone
cannot prove representation-directed OP.  The proof must use the additional
fact that the basis is the complete Auslander--Reiten mesh basis of an actual
module category.  In particular, the successful nonhereditary D5 sorting
model cannot be generalized by forgetting realizability and retaining only
its root basis.

The most concrete surviving target is now categorical: identify the inverse
principal mesh minor `G_D=(K_DD)^{-1}` with the ordinary Cartan matrix of a
finite-dimensional idempotent quotient (or with actual Hom/approximation
multiplicities) when the selected subword is reduced.  Such an identification
would force `G_D>=0`; the E6 example explains why this identification must use
the mesh category rather than the quadratic form.

## Proposed ledger changes

- Record the unrestricted root-basis-cone inversion lemma as refuted by the
  certified E6 basis above.
- Preserve the realizable complete-mesh sorting theorem as open; the witness
  does not address that statement.
- Refocus the representation-directed proof route on categorical positivity
  of inverse mesh minors, not on abstract positive-unit-form reduction.
