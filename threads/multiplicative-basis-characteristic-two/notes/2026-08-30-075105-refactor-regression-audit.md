# Regression audit of the three-lemma characteristic-two closure

Date: 2026-08-30T07:51:05+09:00
Agent: Codex
Status: proved/agent; direct regression audit, not independent review

## Verdict

The refactored proof proves the required characteristic-two theorem.  The
audit found and repaired one defect in the earlier assembly: diamond
corrections must be performed before fold corrections.  With the corrected
triangular order, the dependency closure is valid and strictly smaller at its
public interface.

The checked closure is

```text
away-from-two Claims 1--7
  + characteristic-two Claim 1 (fold isolation)
  + characteristic-two Claim 2 (finite standard fibre)
  + relative contour exactness
  ⇒ characteristic-two Claims 3--4.
```

## 1. Isolation interface

The compact statement in the refactored proof is exactly the conclusion of
the detailed isolation theorem.  The human proof supplies:

- direct entrance or terminal factorization `dl`;
- the split according as the one remaining product `ea` is zero or nonzero;
- factor closure of every retained ray set; and
- honest ray-ideal quotients before any multiplicative basis is constructed.

The combined verifier was rerun and returned
`fold_isolation_certificate PASS`.  It checked the two affine four-star
orientations, both direct tables, the external table, and the lateral table,
with all integral retractions and dimension gaps.  The refactor uses only the
four resulting isolation laws and does not enlarge the certified scope.

## 2. Correction order and mixed incidences

The valid order is

```text
diamonds → folds → bridges.
```

Each possible mixed incidence was checked.

1. A private diamond correction may be an internal arrow of a fold cycle.
   It preserves the cycle ray and only changes the cubic coefficient.  The
   following fold step reads the changed coefficient and removes it.
2. The fold step changes the first cycle arrow at the base.  If that arrow
   belonged to a clean diamond, the fold base would be a diamond object, but
   its loop would be a forbidden supplementary arrow in the complete clean
   diamond.  Hence a fold change cannot undo a diamond.
3. A bridge endpoint has a loop, so it is not a diamond object.  A bridge
   path has at most one fold base; propagation keeps the prescribed fold loop
   at that anchor.  Hence the bridge step changes neither earlier family.
4. Different folds have vertex-disjoint supports and different diamonds have
   private selected arrows, so changes inside each family commute.

This proves cross-family compatibility without a global correction matrix or
a claim that every diamond support is disjoint from every fold support.

## 3. Zero products

Diamond corrections use bitransit arrows.  Bridge propagation changes
bitransit corner loops.  Neither can lie in a representative-dependent
singular pair, whose two arrows are one-way.

At a fold, the changed base arrow belongs to at most one singular pair by the
arrow-disjoint matching theorem.  At a critical fold this pair is exactly the
seam being marked; at a noncritical fold the seam is universally zero.
Every other representative-dependent zero factor is therefore unchanged,
and universally zero products remain zero under arbitrary same-ray changes.

Thus the selector leaves precisely the advertised marked seams and no hidden
zero-product changes.

## 4. Intrinsic local defect

The full local gauge, not merely two convenient changes, was checked.  Base
unit insertions move the cycle and seam coordinates by the same scalar `D`.
An outside nonbase insertion is killed by lateral isolation.  An inside
nonbase insertion is a multiple of the inserted return, and completing the
cycle gives `r²rr²=0`.  Higher base terms vanish by `r⁴=δr²β=0`.

After diagonal normalization the action is

```text
(b,z)↦((b+D)/a,(z+D)/a),                 a≠0,
```

so `κ=b−z` changes by multiplication with `a⁻¹`.  Its zero locus is intrinsic
under every ray-preserving change.  Fold supports are disjoint, so the local
defect lines require no global independence theorem.

## 5. Relative contour exactness

The strengthened contour theorem was checked against every local case of the
constructive tackle proof.

- Quotienting by a profound nonirreducible ray preserves every ordinary
  arrow.  An essential contour of the quotient whose common ray survives was
  already essential before quotienting; an interlacement or common context
  cannot be killed while its full ray survives.
- In the one-class case no correction is made.
- In the two-class cases every selected arrow is an exposed first or last
  arrow of either the killed contour or the surviving companion contour.
- In the three-class case both selected arrows are exposed by pairwise
  contours over the killed ray.
- The fixed-target construction is the exact dual.

Therefore a set of arrows never exposed by an essential contour receives
zero correction throughout the induction.

A fold loop is not exposed.  The carrier list handles nondeep contours.  For
a deep contour beginning or ending in one fold loop, external isolation
confines both paths to the completed support, apart from a base-to-base detour
which gives the fixed affine separated tree.  The support normal words leave
only `U∼r²`, where the loop occurs twice.  Relative exactness consequently
fixes all fold loops simultaneously.

## 6. Rewriting, basis, and standardness criterion

Every marked rewrite inserts one loop and therefore raises radical length.
Nilpotence gives termination.  External isolation kills interactions between
different fold supports, and `δr²β=0` kills a second effective insertion in
one support.  Thus the rewrite determines the product of two stable basis
paths independently of the reduction order.

Relative scalar exactness makes all ordinary stable paths in one ray equal
without changing a marked seam.  One value per ray is consequently a normed
multiplicative basis, and endpoint uniseriality supplies every radical-layer
basis.

The local defect set `Y(A)` gives `A≅kP_(Y(A))`.  It is empty precisely when
the table is the ordinary ray table.  An unmarked algebra isomorphism induces
a ray automorphism and transports the local defect lines, so the converse
criterion `A≅kP⇒Y(A)=∅` is also invariant rather than presentation-dependent.

Decorated matrix units preserve the multiplication and radical filtrations in
the split nonbasic scope.

## 7. Circularity and exclusions

The isolation theorem precedes the basis and uses zero-detecting ray-ideal
quotients.  The standard-fibre theorem precedes normalization and uses the AR
radical associated graded category and the allowed Iyama realization.  Its
induction is through strictly smaller algebra quotients.  Neither theorem
assumes the characteristic-two conclusion.

No all-marking finite-type theorem, BGRS conclusion, covering construction,
Gabriel openness, missing-length theorem, common-socle toggle, or mesh
standardness assertion enters the closure.

## Canonical implications

- The three-lemma proof replaces the corrected first assembly as the primary
  evidence for the characteristic-two theorem.
- The old whole-closure audit is not the final audit surface because it missed
  the order-of-corrections issue.
- The theorem remains `proved/agent`; this direct regression is not an
  independent or owner proof check.
