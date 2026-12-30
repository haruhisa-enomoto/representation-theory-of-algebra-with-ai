# Computation: three-vertex cyclic one-binomial strata over GF(2)

Date: 2026-07-23T02:05:47+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For `L=3,4`, the computation considered

```text
GF(2)Q / (J^L, p+q),
```

where `Q` is a connected simple directed quiver on three vertices with an
oriented cycle, and `p,q` are distinct parallel paths of lengths between two
and `L-1`.  "Simple" means no loops and at most one arrow for each ordered
pair of distinct vertices.

The presentations were quotiented by vertex isomorphism, quiver
automorphisms, exchange of `p,q`, and passage to the opposite algebra.  This
is an exact finite `GF(2)` screen of the displayed family, not of arbitrary
three-point algebras.

## Conventions and encoding

Paths are stored by their vertex sequences and converted to arrow-index
words after lexicographically sorting the directed edges.  Path products are
read left to right.  QPA's module computations use right modules.  For
`L=4`, relations of path lengths `(2,3)` are included, so the screen contains
genuinely inhomogeneous presentations.

## Implementation

- Program:
  [`three-vertex-one-binomial-python-qpa.py`](../../experiments/cartan-determinant-counterexample/three-vertex-one-binomial-python-qpa.py)
- Backend and version: `qpa-rust` Python binding `0.1.0`
- Field and module side: `GF(2)`, right modules
- Exact command:

```text
uv run python -u experiments/cartan-determinant-counterexample/three-vertex-one-binomial-python-qpa.py --projective-dimension-bound 12 --output data/cartan-determinant-counterexample/three-vertex-one-binomial-gf2.json
```

- Nondeterminism: none

## Output

- Machine-readable artifact:
  `three-vertex-one-binomial-gf2.json`
- The program is the verifier and asserts all raw and symmetry-reduced counts.

## Result

There are 207 raw labeled presentations, 37 orbits under vertex isomorphism,
and 24 classes after opposite reduction.  The split by truncation is:

| `L` | classes | homogeneous | inhomogeneous | determinant distribution |
|---:|---:|---:|---:|---|
| 3 | 3 | 3 | 0 | `{2:2, 4:1}` |
| 4 | 21 | 10 | 11 | `{-6:1,-5:1,-3:2,-2:1,0:10,2:1,4:2,5:2,6:1}` |

No class has determinant `+1` or `-1`.  Since finite global dimension forces
Cartan determinant `+1` or `-1`, none can have finite global dimension and
violate determinant one.  This finite stratum contains no counterexample;
no projective-dimension calculation was needed.

## Canonical implications

The smallest cyclic three-vertex family with one binomial relation and
uniform truncation does not reach the unimodular boundary.  Future
three-vertex strata need richer relation systems rather than merely longer
resolution bounds in this family.
