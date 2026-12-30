Date: 2026-07-16T12:27:11+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: mesh-pivots, tau-mesh-calculus

# The invertible-pair transport target, and where to probe it

## The tool (resumed, not new)

Iyama, tau-categories I ([I3], local
`references/derived/text/iyama-tau-categories-i.txt`, section 6, lines
1108--1188): an **invertible pair** `(L, M)` of distance `n` consists of a
`C`-module `L` and a `C^op`-module `M` with `Tr(J^i L) = J^(n-i) M` for
all layers — a transpose-transport along radical layers, legal exactly
when every composition factor of the intermediate layers `J^((0,n)) L`
has projective dimension at least two (6.2.1: away from the projective
wall).  Also 6.1: in a strict tau-category, a mono ladder foot stays
essential and every rung is a mono (with 3.3) — the mono-propagation
statement the knitting gate wants.

This is exactly the "ladder pairing along characteristics" that the
recorded tau-mesh program (`2026-07-12-1352-...md`, section 5) predicted
as OP's intertwiner: distance-graded, configuration-level, Tr-based —
not a vertex map, consistent with the pointwise-freeness of
`2026-07-16-122242-...md`.

## Where to probe it: real controls have the cross-component pairing

Measured today (inline, exact rational arithmetic on QPA Hom matrices):
the slide-component imbalance of `2026-07-16-120443-...md` occurs on REAL
algebras, not only synthetic quivers: inward `A3` has 7 unbalanced
mesh-slide components (already at level 3, imbalances `(1,0)` against
`(0,1)`, and non-unit imbalances at level 4), lollipop 6, loop-two-exits
25 — while linear `A3` is fully componentwise balanced.  So the minimal
transport laboratory is inward `A3` with the full Auslander-category
machinery available (`lib/python/subcat/auslander_category.py`).

## The target statement (next wave)

Design and test: for `E` in the Q-family, a canonical witness module
`L_E` (candidate: the presentation-kernel/boundary datum of the
coordinate quotient, not `B_E` itself — the pair needs `pd >= 2`
composition factors in the middle layers) whose invertible-pair partner
`M` at the ladder distance realizes the S-witness of the paired
component, with the level preserved by the distance bookkeeping
(`Tr(J^i L) = J^(n-i) M` forces the graded match).  Success criteria on
inward `A3`: the seven unbalanced components pair correctly through the
transport; then lollipop.  This would give the reciprocity's mechanism on
real algebras and, if it lifts to the phi-calculus of valid translation
quivers, the valid-mesh conjecture itself.

## Proposed ledger changes

- Record under O14: the invertible-pair transport ([I3] section 6) is the
  active mechanism candidate for the reciprocity, with inward `A3` as the
  minimal real laboratory (cross-component data above); mono-propagation
  (6.1 + 3.3) queued for the knitting gate.
