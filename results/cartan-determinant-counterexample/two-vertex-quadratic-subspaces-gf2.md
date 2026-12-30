# Computation: two-vertex quadratic-subspace strata over GF(2)

Date: 2026-07-23T02:05:47+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `Q` have arrows `a,b:v0->v1` and `c,d:v1->v0`.  For `L=4,5`,
the computation considered every algebra

```text
A(R0,R1,L) = GF(2)Q / (R0,R1,J^L),
```

where `R0` is an arbitrary subspace of
`span(ac,ad,bc,bd)` and `R1` is an arbitrary subspace of
`span(ca,cb,da,db)`.  There are 67 subspaces of each four-dimensional
space, hence 4,489 raw pairs for each value of `L`.

This is an exact finite statement over `GF(2)` for these two quivers with
these homogeneous relation spaces and truncations.  It is not a statement
about arbitrary two-point algebras.

## Conventions and encoding

Path products are read left to right.  QPA computes finitely generated right
modules.  A four-bit mask uses the displayed path order.  Relation subspaces
are reduced under the coupled action of
`GL(2,2) x GL(2,2)` on the two pairs of opposite arrows.  This leaves 238
orbits for each `L`; vertex interchange and opposite algebra were not needed
for completeness and were not factored out.

For a determinant-negative orbit, the verifier computes `Omega^2(S)` for
each simple right module, decomposes it, and tests summands with QPA module
isomorphism rather than dimension vectors alone.  If
`S | Omega^2(S)`, then `pd(S)=infinity`: finite projective dimension would
strictly drop after two syzygies, contradicting the direct-summand inclusion.

## Implementation

- Program:
  [`two-vertex-quadratic-subspaces-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-vertex-quadratic-subspaces-python-qpa.py)
- Backend and version: `qpa-rust` Python binding `0.1.0`
- Field and module side: `GF(2)`, right modules
- Exact command:

```text
uv run python experiments/cartan-determinant-counterexample/two-vertex-quadratic-subspaces-python-qpa.py --output data/cartan-determinant-counterexample/two-vertex-quadratic-subspaces-gf2.json
```

- Nondeterminism: none

## Output

- Machine-readable artifact:
  `two-vertex-quadratic-subspaces-gf2.json`
- The program is the verifier and contains assertions for the orbit counts,
  determinant-negative counts, and recurrence certificates.

## Result

For `L=4`, the 238 orbits contain 20 with Cartan determinant `-1`.  For
`L=5`, they contain 12.  Every one of these 32 orbits has a simple module as
a direct summand of its second syzygy, so every determinant-negative algebra
has infinite global dimension.  No determinant-negative case is unresolved.

All remaining orbits have determinant different from `-1`.  An algebra of
finite global dimension has Cartan determinant `+1` or `-1`; consequently,
the determinant values outside `+1` and the now-certified `-1` cases cannot
be counterexamples, while determinant `+1` already satisfies the conjectural
conclusion.  Thus this entire finite stratum contains no counterexample.

## Canonical implications

This closes the homogeneous double-Kronecker relation-subspace strata at
truncations `J^4` and `J^5`.  The recurring-simple obstruction supplies a
cheap filter for nearby inhomogeneous deformation searches.
