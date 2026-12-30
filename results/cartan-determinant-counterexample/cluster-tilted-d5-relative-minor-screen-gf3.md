# Cluster-tilted D5 relative-minor screen over GF(3)

## Outcome

The explicit cluster-tilted algebra of type `D5`

```text
vertices: c,x,y,z,t
arrows:   a:c->x, b:x->z, d:c->y, e:y->z, f:z->c, g:z->t
relations: bf, fa, ef, fd, ab+de
```

is 15-dimensional and has exactly 20 indecomposable right modules, five of
which are projective.  For every nonempty subset of the 15 nonprojective
indecomposables, the verifier computes the complementary principal block of
the full Auslander--Reiten relation matrix.  The exact determinant
distribution over all `2^15-1=32767` subsets is

```text
-2:     2
-1:    34
 0:   482
+1: 31481
+2:   724
+3:    44
```

The 34 determinant-`-1` subsets occur at omitted-set sizes

```text
size 8:   6
size 9:  14
size 10: 10
size 11:  3
size 12:  1.
```

For every one of these 34 subsets, exact minimal right-approximation kernels
give a nonnilpotent relative transition matrix with an explicit directed
support cycle.  The ideal-quotient Hom matrix has determinant `+1` in every
case, and the verifier checks

```text
I+F=R[J,J]D
```

entry by entry.  Thus every determinant-`-1` partial-generator endomorphism
algebra has infinite global dimension.  All other determinant values are
different from `-1`, except `+1`, and hence cannot produce a Cartan
counterexample.  This completely excludes partial generators of this host.

## Host certification

Starting from the acyclic `D5` quiver

```text
x -> c <- y,   c -> z -> t,
```

mutation of the zero-potential quiver at `c` gives the displayed quiver with
potential

```text
W=abf+def.
```

Its cyclic derivatives are precisely the five displayed relations.  The
Keller--Yang mutation theorem identifies the generalized cluster category
after quiver-with-potential mutation and sends the canonical cluster-tilting
object to its mutation; see Amiot--Oppermann, *Cluster equivalence and graded
derived equivalence*, arXiv:1003.4916v2, TeX lines 979--1005 and 1114--1123.
Hence this Jacobian algebra is cluster-tilted of Dynkin type `D5`.

Buan--Marsh--Reiten identify the module category of a cluster-tilted algebra
with the cluster category modulo the shifted tilting object and prove that a
finite-type cluster-tilted algebra has the same number of indecomposable
modules as its hereditary Dynkin algebra; see *Cluster-tilted algebras*,
arXiv:math/0402075v2, TeX lines 425--439 and 658--674.  Type `D5` has 20
positive roots, so the 20-module QPA catalog is complete.

## Conventions and engine

- coefficient field: `GF(3)`;
- modules: right modules;
- path products are written in traversal order, as in the QPA Python API;
- endomorphism algebras use `End_A(N)^op`, with Cartan matrices equal to the
  corresponding Hom matrices up to transpose;
- engine: QPA Python binding backed by qpa-rust;
- QPA port commit reported by the verifier:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Verification

```text
UV_CACHE_DIR=/tmp/uv-cache-cartan-qpa uv run python \
  tools/research_preflight.py --profile qpa

UV_CACHE_DIR=/tmp/uv-cache-cartan-qpa uv run python \
  experiments/cartan-determinant-counterexample/cluster-tilted-d5-relative-minor-screen/verify.py \
  --output data/cartan-determinant-counterexample/cluster-tilted-d5-relative-minor-screen-gf3.json
```

The ignored machine-readable output is
`data/cartan-determinant-counterexample/cluster-tilted-d5-relative-minor-screen-gf3.json`.
It contains all 34 negative blocks, transition matrices, quotient Hom
matrices, support edges, and explicit directed cycles.
