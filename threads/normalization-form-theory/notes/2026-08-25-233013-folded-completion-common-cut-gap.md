# Folded completion depends on the unproved common-cut bridge

Date: 2026-08-25T23:30:13+09:00
Agent: codex
Status: resolved on 2026-08-26

## Resolution

Claims 40--41 now prove the missing unramified-bridge support and common-cut
theorems; see
`2026-08-26-000042-unramified-bridges-have-no-interior.md`.  The corrected
dependency restores folded completion and full carrier disjointness in
`2026-08-26-001228-folded-completion-and-disjointness-restored.md`.  The
correction below remains as the exact historical record of why the earlier
argument was retracted; it is no longer an active obstruction.

## Correction

The former live Claim 35 asserted that the corner parameter of every
order-two fold is represented by a quiver loop at the fold base. Its
three-point census is exact after four relative arrows have been obtained,
but the proof of those arrows used this statement:

> Two sides of a nondeep essential contour which share an internal object
> are properly interlaced.

The supplied argument said that incomparable prefix and suffix cuts repeat
to an alternating ray chain. This is not established. A `RayChainStep`
requires one intermediate ray simultaneously target-incomparable with the
current state and source-incomparable with the next state; the four cut rays
do not provide such a witness formally. The classical proof of the
common-cut lemma instead first reduces the cut contour to an endpoint bridge
and then uses the full dumbbell support theorem, including the assertion that
the bridge generator is one quiver arrow.

Therefore the three-point reduction in Proposition 133 is not known to be
exhaustive. The former claim has been removed from the live catalog. The
exact four-arm census, leaf-loop contradiction, crossed-arm absorption, and
bare affine-`D̃₆` retraction remain valid conditional branches.

The former full vertex-disjointness claim had the same dependency in its
distinct-base/common-interior case and has been narrowed. What remains
proved is that two already completed folded carriers cannot have the same
base, and that neither base can be a nonbase vertex of the other. Overlap at
a vertex internal to both cycles remains open.

## Exact repair target

It is enough to prove either of the following.

1. **Common-cut theorem.** A nondeep essential contour in a
   representation-finite ray category has no common internal object.
2. **Folded relative-arrow theorem.** In the specific situation of
   Proposition 133, if the parameter path for `ρ` leaves the base and the
   simple competing cycle is cut away from the base, the four resulting
   full morphisms are arrows in the three-object relative quiver.

The first is reusable and also implies that the central path of an
unramified endpoint bridge has length one. A clean reconstruction can follow
the classical logical order without importing its conclusion:

```text
three-object bridge census
  ⇒ unramified bridge has the dumbbell support
  ⇒ common-cut theorem
  ⇒ folded four-arm reduction.
```

The finite part of the bridge census is the natural place for exact
computation. Its human completeness bound must show that an interior point
of a purported bridge generator reduces to a three-object relative quiver;
the machine then needs only decide the finitely many extra-arrow and
factorization patterns and certify a cleaving affine witness for every
survivor.

## Surviving consequences

The following results do not depend on every fold being completed.

- the order-two fold, zero seam, and cubic local form of claims 31--32;
- simple/noiseless support of the competing cycle away from its base in
  claim 34;
- the exact return/seam correction matrix for any completed carrier;
- simultaneous loop-only square completion for the family of completed
  carriers when `2` is invertible; distinct bases suffice for those changes.

No statement currently identifies all order-two folds with completed
penny-farthing carriers.

## Canonical implications

- Remove the former folded-completion claim and narrow all dependent global
  statements to completed carriers.
- Restore the unramified-bridge support/common-cut theorem as the immediate
  structural target.
- Retain the exact three-point computations as conditional certificates,
  not as an exhaustive proof before the repair target is met.
