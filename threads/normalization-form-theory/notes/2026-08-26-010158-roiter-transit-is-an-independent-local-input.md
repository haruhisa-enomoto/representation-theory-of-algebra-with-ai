# Roiter transit is available as an independently proved local input

Date: 2026-08-26T01:01:58+09:00
Agent: codex
Status: proved/agent (fresh Lean audit)

## Result

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field, and work in its split-basic primitive-projective
category.  For composable morphisms

```text
X --f→ Y --g→ Z,
```

suppose that `f` prohibits cotransit and `g` prohibits transit.  Then

```text
f rad(End Y)² = 0              or              rad(End Y)² g = 0.       (146.1)
```

Moreover the middle-sandwich space has dimension at most one:

```text
dimₖ f End(Y) g ≤ 1.                                             (146.2)
```

This is the exact Roiter transit interface used in the small contour
arguments.  It is not being imported from BGRS as a black box.  The repository
formalization reconstructs the Figure-13 finite-type contradiction, proves
`(146.1)`, and derives `(146.2)` by a separate endpoint-socle argument.

## Why the proof is independent of the campaign target

The formal proof uses only the already formalized distributive-Hom structure,
primitive-corner commutativity, radical filtrations, and an explicit bound
source.  Its last reduction is short:

1. replace `f` and `g` by full generators of their principal Hom spaces;
2. use commutativity of primitive corners to pass the two prohibited transit
   directions to those generators;
3. failure of both alternatives in `(146.1)` supplies the two nonzero square
   arms of the Figure-13 residue;
4. the exact occurrence-level Hom retraction transfers its known infinite
   family, contradicting representation-finiteness; and
5. under either square-annihilation alternative, every middle sandwich lies
   in a one-dimensional endpoint socle, which gives `(146.2)`.

No normed-basis theorem, nondeep-contour classification, disjointness theorem,
standardness theorem, or characteristic-two form theorem occurs in this
dependency chain.

## Fresh verification

From `formalization/cartan_determinant` the command

```text
lake build CartanDeterminant.RepresentationTheory.ScalarPresentation.RoiterTransitSquareAlternative
```

completed all 3,246 jobs.  A fresh scratch audit then printed the axioms of

```text
CartanDeterminant.RoiterFigure13EAmbient.roiterTransitSquareAlternative
CartanDeterminant.RoiterFigure13EAmbient.hasRoiterTransitRankBound
```

and obtained exactly

```text
[propext, Classical.choice, Quot.sound].
```

The proof source is
`formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
ScalarPresentation/RoiterTransitSquareAlternative.lean`, with the literal
square alternative at lines 97--154 and its rank package at lines 321--328.
The earlier construction and its provenance are recorded in
`threads/cartan-determinant-formalization/notes/
2026-08-23-024220-universal-roiter-square-alternative.md` and
`2026-08-22-153300-roiter-square-to-rank-reduction.md`.

## Campaign use

The simple-side analysis may now use `(146.1)`--`(146.2)` as a compact local
finite-type lemma.  This avoids repeating the Figure-13 argument inside every
diamond-window calculation while respecting the campaign rule that BGRS's
load-bearing normalization and contour conclusions are not black boxes.

