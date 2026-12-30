Date: 2026-07-11 16:38 JST
Agent: codex
Type: proof

# Q11 audit: meet-irreducibles, fringe presentation, and convexity invariants

## Overall verdict

**Pass with two minor repairs.**  The trace-bounded classification of
meet-irreducibles, the canonical fringe presentation, and the selected Helly,
Radon, Caratheodory, independence, and convex-dimension formulas independently
reconstruct.  The repairs are:

1. with the paper's definition of the Caratheodory number, the exact formula is
   `max(1, maximum rooted-circuit stem size)` (or the empty maximum must
   explicitly be declared to be `1`); and
2. the theorem identifying convex dimension with the width of the copoint
   poset is due to Edelman--Saks, not Edelman--Jamison.  Edelman--Jamison supply
   the total-order representation and definition of convex dimension.

The support-envelope theorem and the later exact-structure application were
used neither as inputs nor as targets of this audit.

## I. Trace criterion and copoints

For an indecomposable `x`, let `tau_M(x)` be the image in `top(x)` of the trace
of `M` in `x`, let `Lambda_x` be the finite join-semilattice of sums of such
submodules, and put

```text
K(x,W)={M: tau_M(x) <= W}.
```

The class `K(x,W)` is quotient-closed.  Indeed, if an indecomposable `N` is a
quotient of a finite sum of objects `M_i` in the class, then every map `N -> x`
composed with the epimorphism shows
`tau_N(x) <= sum_i tau_M_i(x) <= W`.

For every set `C`,

```text
x in cl_Q(C)  <=>  tau_C(x)=top(x).
```

The forward implication follows by composing a generating epimorphism with
maps to `x`; the reverse implication is the evaluation epimorphism from a
finite sum of objects of `C` onto `x`.

If `H` is a coatom of `Lambda_x`, then `K(x,H)` avoids `x` and is maximal among
closed sets avoiding `x`: adjoining any `M` with `tau_M(x) not<=H` makes the
new trace equal `top(x)`.  Conversely, if `C` is a copoint attached at `x`,
then `H=tau_C(x)<top(x)` must be a coatom, since any intermediate trace gives
a strictly larger closed `x`-avoider.  Hence

```text
Cop(x) = {K(x,H): H coatom of Lambda_x}.
```

Every meet-irreducible of a finite convex geometry is a copoint with a unique
attaching point, so the pair `(x,H)` is unique.  For
`pi:x -> top(x)/H`, the same class is the map-perpendicular
`{M: Hom(M,pi)=0}`.  If `x` is simple this is the object-perpendicular
`{M:Hom(M,x)=0}`.  If `x` is nonsimple, `rad(x)` and `top(x)` belong to the
class but their extension `x` does not; thus the class is not extension-closed
and cannot be an object-perpendicular.  This also independently proves the
previously inherited copoint/coatom correspondence and the count
`|Cop(x)|=#Coat(Lambda_x)`.

The abstract kappa clause also passes.  A copoint attached at `x` contains
`cl(x)-x`: otherwise adjoining a missing cone point preserves avoidance of
`x`, by the stem--cone lemma, contradicting maximality.  Consequently the
meet-irreducibles fiber disjointly over their attaching points.

## II. Canonical fringe presentation

For closed `C`, let `O(C)={x notin C:C+x is closed}`.  Then

```text
C = intersection_{x in O(C)} K(x,tau_C(x)).
```

Every factor contains `C`.  If their intersection `D` strictly contained
`C`, accessibility of the interval would give `y in O(C)` with `C+y <= D`.
But membership of `y` in its own factor says
`top(y)=tau_y(y) <= tau_C(y)`, hence `y in cl_Q(C)=C`, a contradiction.

The recorded irredundancy test also reconstructs: the factor indexed by `x`
is droppable exactly when some other fringe factor already excludes `x`, i.e.
when some `y != x` in `O(C)` satisfies
`tau_x(y) not<=tau_C(y)`.

## III. Helly and Radon numbers

A set `F` is Helly-independent precisely when the top supports of its members
are pairwise disjoint.  A shared top simple is a common simple quotient lying
in all the closures `cl(F-a)`; pairwise disjoint top supports make such an
intersection empty by top-support containment.  Therefore a largest such set
chooses one module per simple and the Helly number is `s`, the number of simple
modules.  The standard minimal-empty-intersection argument converts this
point formulation to the family-of-closed-sets convention.

The `s` simples have no Radon partition.  Among any `s+1` modules, two share a
top simple; placing one in one part and all remaining modules in the other
gives intersecting closures.  Thus the Radon number is `s+1` in the stated
convention.

## IV. Caratheodory and independence

A minimal witness for `x in cl(X)` is exactly either the singleton `{x}` or a
rooted-circuit stem.  Hence, under the paper's convention that the
Caratheodory number is a positive least integer,

```text
c = max(1, maximum circuit-stem size).
```

An irredundant family spanning `top(x)` has size at most the composition length
of that semisimple top, proving the recorded top-length bound.  The condition
`c=1` is equivalent to absence of junctions and hence, by the independently
audited Boolean dichotomy, to distributivity.

A set `F` is independent exactly when `F=ex(cl(F))`.  Therefore

```text
alpha = max_C |ex(C)| = maximum down-degree of the closed-set lattice.
```

The simples give `alpha>=s`.  The recorded central-source `D_4` example also
passes: its three pair modules together with the three sink simples form a
free six-element set, so `alpha>=6>s=4` and the proposed equality with the
Helly number is genuinely refuted.

## V. Convex dimension and source check

Convex dimension is the least number of total orders whose suffix-closed sets
generate the convex geometry.  By Dilworth applied to the copoint poset, the
Edelman--Saks representation theorem identifies it with

```text
width(MI(L)) = width(Cop(L)).
```

The exact bibliographic source is P. H. Edelman and M. E. Saks,
“Combinatorial representation and convex dimension of convex geometries,”
*Order* 5 (1988), 23--32, DOI 10.1007/BF00143895.  The statement and
attribution are reproduced explicitly in
`references/items/papers/chalopin-chepoi-knauer-geometry-of-convex-geometries/source/geometryofgeometriesR1.tex:883-887`, with the bibliographic identity at
`geometryofgeometriesR1.bbl:91-97`.  The preceding total-order definition is
the Edelman--Jamison input (`geometryofgeometriesR1.tex:855-871`).

The formula therefore passes after correcting the attribution.  Its
representation-theoretic content becomes explicit by substituting the
trace-bounded copoints `K(x,H)` from Part I.

## Proposed ledger changes

- Record Q11 as `pass with minor repair` in `threads/result-audit/LEDGER.md`.
- Mark the selected invariant package and MI/fringe theorem independently
  verified in `threads/two-geometries/LEDGER.md`, with the Caratheodory and
  attribution repairs.
- Mark the copoint/coatom half of `threads/trace-top-peck/LEDGER.md` row 1
  independently verified; this is `proved/agent`, not owner-checked.

