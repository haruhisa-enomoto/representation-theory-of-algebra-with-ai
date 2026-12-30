# Folded anchors and bridge paths normalize together away from two

Date: 2026-08-26T00:35:16+09:00
Agent: codex

## Result

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field with `char(k)≠2`.  Starting from the global
zero-detecting lift of claim 36, one can change only primitive quiver-loop
representatives so that, simultaneously,

1. every order-two folded cycle return is literally the square of its base
   loop; and
2. every unramified bridge has the exact ordinary equality

   ```text
   r_y b=b r_x.
   ```

Ordinary path products remain zero exactly on the zero paths of the ray
category.  Thus all folded and two-port bridge contours are compatible and
normalized outside characteristic two.  The remaining nondeep problem is the
simple-side locus.

The only new structural fact beyond claims 39 and 44 is that one directed
bridge-path component contains at most one folded base.

## 1. A bridge path cannot contain two folded bases

Suppose a directed bridge path joins distinct folded bases `x₀` and `x_m`:

```text
x₀→x₁→⋯→x_m.
```

Every `x_i` carries its bridge loop, and the displayed bridge arrows are
relative arrows by claim 43.  At each endpoint choose one nonbase vertex of
the folded cycle.  Claim 34 supplies full return segments in both directions
between the base and that vertex.

These two endpoint arms remain relative arrows in the corner containing the
bridge path.  If an arm at `x₀` factored through another bridge vertex, insert
that factorization into the folded cycle.  The new competing cycle is
properly interlaced with the old one and passes through a nonbase vertex
which carries a bridge loop.  Claim 34 forbids such a loop.  The argument at
`x_m` is the same.

Pass to the radical-square-zero quotient of this corner.  Its separated graph
has the following shape:

- the loops and directed bridge path form one alternating linear spine;
- the bidirected fold arm at `x₀` attaches one leaf to each of the first two
  spine vertices; and
- the bidirected fold arm at `x_m` attaches one leaf to each of the last two
  spine vertices.

This connected separated graph is a tree with exactly two trivalent
vertices.  A simply-laced Dynkin tree of type `A,D,E` has at most one
trivalent vertex.  Hence the separated graph is not Dynkin, so the
radical-square-zero quotient is representation-infinite.  This contradicts
representation-finiteness of `A`.

Therefore

```text
each bridge-path component contains at most one folded base.       (142.1)
```

Notice also that an internal nonbase vertex of a folded cycle cannot lie on a
bridge path at all: every bridge vertex has a quiver loop, while claim 34
forbids loops at nonbase cycle vertices.

## 2. Anchored propagation

First choose, independently at every folded base, the square-root loop
representative constructed in claim 39.  Pairwise disjointness of folded
carriers makes all folded equalities exact, and only bitransit loops have
changed.

Now take one directed bridge-path component.

- If it contains no folded base, choose an arbitrary loop representative at
  one vertex and propagate it along the path by the bitransit endpoint-ring
  isomorphisms of claim 44.
- If it contains a folded base, keep its already normalized loop fixed.
  Use the transport isomorphisms forward and their inverses backward to
  determine every other loop representative on the path.

By `(142.1)` there is no second anchor and hence no compatibility equation.
The propagation changes no folded loop after it has been fixed, so all fold
squares remain exact.  It makes every bridge equality exact by construction.

Every changed arrow throughout both stages is a primitive corner loop and is
bitransit.  The zero-detecting stability theorem therefore preserves

```text
ordinary product zero  ⇔  ray product zero
```

for every quiver path.

## Exact finite regression

The command

```text
uv run python \
  experiments/normalization-form-theory/
    unramified_bridge_incidence_paths.py
```

now also constructs the separated graph for bridge paths of lengths
`1,…,10` with a fold arm at both endpoints.  It checks exact edge count,
exactly two trivalent vertices, and failure of positive definiteness of the
Cartan matrix in every case.  The unrestricted proof is the preceding Dynkin
tree argument; the finite range is a regression audit.

## Canonical implications

- Close simultaneous folded/bridge normalization when `2` is invertible.
- Preserve the global zero-detecting lift during the combined correction.
- Restrict the remaining characteristic-not-two semi-normalization problem
  to nondeep essential contours with a simple side.
