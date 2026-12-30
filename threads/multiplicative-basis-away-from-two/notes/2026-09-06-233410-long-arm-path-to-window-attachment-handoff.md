# Long-arm path-to-window attachment handoff

Date: 2026-09-06T23:34:10+09:00
Agent: Codex
Status: open mathematical attachment requested by formalization

## Exact obligation

Supply a natural-language lemma proving the opening reduction of frozen
Proposition 7.1(2), `body.tex:4786–4795`, from the actual Proposition 6.4
output rather than from an already packaged pair of windows.

Let the residual nondeep essential contour be represented by the existing
simple, internally disjoint, full-proper-segment path data. Assume one side
has two successive internal vertices. The proof must construct two exact
four-object bounded diamonds and show that their union gives exactly one of:

1. `A28.OverlappingWindows.DirectedGeometry`, including equality of the four
   shared arrows and the two equations identifying the long-arm entrance and
   exit as composites through the connecting arrow; or
2. `A29.OverlappingWindows.ReturningGeometry`, including equality of the
   shared lower side and the four equations identifying the upper and return
   pieces through the connecting arrow.

It must then derive the branch data needed by
`LongArmObstruction.Alternative`: in the directed orientation the reverse
connecting relative ray is either absent or is the unique isolated reverse
layer with both products zero; in the returning orientation no supplementary
reverse relative arrow occurs.

The proof should explicitly explain:

- which consecutive path cuts define the two four-object windows;
- why the return arrows supplied at the two cuts agree in the shared roles;
- why the return orientation cannot switch between the windows;
- why Proposition 7.1(1) applies to both windows with the retained endpoint
  data, yielding `D01.ExactBoundedDiamond` rather than only six arrows and
  three relations; and
- why every relative arrow invisible to either window is confined to the
  reverse connecting Hom-slot, so that Section 3's reverse-arrow argument is
  exhaustive.

## Known checked inputs

- `LocalShapes.DiamondConfiguration` records the original two simple sides,
  internal disjointness, and fullness of every proper segment.
- The Proposition 7.1(1) six-candidate repair and exact D01 window are Lean
  checked when the required endpoint/control data are supplied.
- Both A28 branches and the returning A29 occurrence are attached to their
  actual common principal quotients.
- `LongArmObstruction.false_of_alternative_of_mild` now checks the final
  contradiction from the packaged alternative.

See the formalization
`checkpoint and gap record`.

## Why the existing repair is insufficient for this attachment

Sections 1 and 3 of
[`clean diamonds and private correction carriers`](2026-08-27-105841-clean-diamonds-and-private-correction-carriers.md)
state that every interior occurrence gives the same exact window and that two
overlapping windows have the two listed orientations. They do not give the
path-cut construction or prove the shared-return and completeness assertions
listed above. Those assertions are precisely what must be converted into Lean
fields; filling them would require new mathematical work rather than routine
formal elaboration.

## Desired return

A proved/agent argument with an explicit dependency order and a statement
close enough to the existing Lean structures that the formalization worker
can implement the path-to-`LongArmObstruction.Alternative` theorem without
inventing additional mathematics.
