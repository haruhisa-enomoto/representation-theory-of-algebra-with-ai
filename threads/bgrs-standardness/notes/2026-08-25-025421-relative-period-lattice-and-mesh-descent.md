Date: 2026-08-25T02:54:21+09:00
Agent: codex
Type: theory

# The remaining obstruction is a relative period lattice

## Purpose

This note replaces two apparently different open problems by one exact
relative problem.  It also explains why passing to the Auslander--Reiten mesh
category is not an independent shortcut: the universal-cover functor exists,
but making it descend asks for the same positive periods as preserving the
critical zero products in the ray presentation.

No contour classification or contour-disjointness theorem is used below.

## Stable normalization and the affine period class

Fix one layer of the ray-lowering filtration after the centered normalization
of all critical singular pairs.  Work first in one marked monomial coefficient
component and write its additive coefficient group as `Z`.  Circuit
stabilization permits us to use arrow corrections without changing the
cokernel of the correction map.

Let

```text
C^1 --d_st--> C^2_st
```

be the stable-contour part of the first-variation map.  The remaining defect
`c_st` is a contour function.  On a saturated no-fold marked component,
Roiter's theorem on the corresponding cover gives

```text
d_st a_0 = c_st.                                           (1)
```

All stable primitives are therefore

```text
a_0 + z,        z in Z^1_st := ker(d_st).                  (2)
```

Let `W` be the free abelian group on the critical-wall rows met by this marked
component, and let

```text
R : C^1 -> W                                                (3)
```

be the wall boundary.  The centered presentation has zero wall defect, so a
stable primitive is admissible precisely when

```text
R(a_0+z)=0.                                                (4)
```

Consequently the obstruction is the well-defined affine period class

```text
[R(a_0)] in coker(R|Z^1_st).                               (5)
```

Changing `a_0` changes `R(a_0)` by `R(Z^1_st)`, so (5) is independent of the
chosen Roiter primitive.  This is just the exact relative problem already
seen in matrix form, but (5) identifies its correct invariant: it is a period
class of stable one-cocycles, not another stable `H^2` class.

For an honest scalar contour complex, BGRS 8.2 identifies `Z^1_st` with
functions on the arrows whose sums agree on all contours; modulo object
coboundaries this is `Hom(H_1(P),Z)`.  In a marked monomial component the same
description holds on its cover.  Since the relevant fundamental groups are
free, the period lattice is free abelian.

Evidence status: **proved/agent**, using the marked-cover reduction and BGRS
8.2--8.3 for the stable exactness.

## The exact integral target

Put

```text
T = coker(R|Z^1_st).                                       (6)
```

At each filtration layer, standardness in characteristic different from two
will follow if the following two assertions hold for the actual affine class
(5):

1. its image in `T tensor Q` is zero (balanced-period compatibility);
2. the torsion order of the class is a power of two.

Indeed, tensoring (4) with a field in which `2` is invertible then kills the
class.  The finite filtered conjugacy criterion integrates the resulting
layer corrections.  This formulation is deliberately weaker than proving
that the whole matrix is signed-graphic: only the actual associative affine
class, rather than every possible wall right-hand side, has to vanish.

The order-`q` bicycle is the terminal test.  Its two primitive equations have
Fox block

```text
[ 1  0 ]
[ 1  q ],
```

so its relative period group is `Z/q`.  The terminal-fold lemma proves that a
support-minimal repeated period is a genuine power return, and the fixed
two-object residue excludes `q>=3` in finite representation type.  Thus the
only already known nonzero terminal period group is `Z/2`.

What remains is now the following precise assembly statement.

> **Relative period theorem (target).**  In a representation-finite marked
> component, the associative affine period class is rationally zero, and any
> finite order it has is a power of two.  More sharply, after unit comparison
> chords, an odd-primary period forces a terminal repeated return.

The second sentence, together with the terminal power-fold and higher-bicycle
lemmas, would prove the first formulation and finish the campaign.

## Why the universal abelian cover helps

Bautista gives an exact description of the universal abelian cover in terms
of arrow one-cocycles.  For a locally representation-finite ray category, the
grade function is a positive integral cocycle.  It follows that the universal
abelian cover has no nontrivial oriented closed path.  Equivalently:

> the homology class of every nontrivial oriented closed path in `P` is
> nonzero in `H_1(P,Z)`.

Thus a terminal positive return cannot disappear as a commutator before the
period calculation.  Its multiplicity is visible in the integral period
lattice.  This justifies using the universal abelian rather than merely the
universal cover when extracting the power coefficient.

Evidence status: **proved/literature**; R. Bautista, *On algebras of strongly
unbounded representation type*, Comment. Math. Helv. 60 (1985), section
3.1--3.2, pp. 396--398.  The page-delimited derivative is
`references/derived/text/bautista-strongly-unbounded.txt`.

## Mesh descent gives the same period problem

Let `Gamma_A` be the Auslander--Reiten quiver.  A Riedtmann functor from the
mesh category of the universal cover of `Gamma_A` to `ind A` exists, and it
induces isomorphisms on every associated radical layer.  This supplies a
universal-cover comparison between the mesh standard form and `A`.

The missing step is equivariant descent.  Two layerwise choices of the
universal-cover functor differ by a stable one-cocycle.  Requiring the choice
to be invariant under deck transformations imposes its periods on the closed
walks downstairs.  On the projective vertices, the periods contributed by a
critical absorption relation are exactly the wall values in (3)--(5).
Therefore mesh descent and ray standardization have the same first unresolved
relative class.  The mesh category removes the stable `H^2` calculation, but
it does not remove the wall-period calculation.

This explains the logical relation:

```text
universal mesh equivalence
          +
equivariant descent
          =
ray standardness,
```

and the descent summand is precisely the hard part left after the
multiplicative base has been chosen.

Literature input for existence and associated-graded comparison: V. Chust
and F. U. Coelho, *On Riedtmann's well-behaved functors and applications to
composites of irreducible morphisms*, arXiv:2507.03121v1, sections 5.4--5.5;
the source is filed at
`references/items/arxiv/2507.03121v1/source/ChustCoelhoRiedtmannFunctors.tex`.
The identification of the projective part of the mesh category with the
standard form is Bretscher--Gabriel, *The standard form of a
representation-finite algebra*, section 3.1, pp. 36--38.

Evidence status for the existence and radical-layer comparison:
**proved/literature**.  Evidence status for the identification of the
first descent period with (5): **proved/agent** at the filtered linear level;
an exact nonlinear mesh descent is not being used as a new theorem.

## Canonical implications

- Do not pursue mesh standardness as a second proof obligation.  The
  universal mesh comparison is available; its descent obstruction is the
  same relative period class as the ray calculation.
- It is enough to prove rational compatibility and absence of odd-primary
  relative periods.  Full signed-graph normal form is stronger than the main
  theorem needs.
- Bautista's positive cocycle makes every oriented terminal return visible in
  the abelian period lattice, so an odd-primary terminal return has a genuine
  winding coefficient and is covered by the power-fold analysis.
