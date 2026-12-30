# Thread: Characteristic-two multiplicative bases and forms

Status: complete / legacy (`proved/agent`; integrated into the older superseded draft `paper/multiplicative-bases-away-from-two/`, superseded for publication and formalization by [`hexagon:2610.00505v1`](https://hexagonmath.org/2610.00505v1) and `PALOMAR-2026-10-23-000004`)
Active mode: none (legacy)
Last updated: 2026-12-30 (supersession sync; last research work 2026-09-01)
Campaign mandate: [CAMPAIGN.md](CAMPAIGN.md)
Shared transport guards:
PROJECT-FOUNDATIONS.md
Characteristic-not-two backbone:
[multiplicative-basis-away-from-two](../multiplicative-basis-away-from-two/LEDGER.md)
Regression source:
[normalization-form-refactor](../normalization-form-refactor/LEDGER.md)
Completed isolation package:
[human reduction and field-independent certificate](notes/2026-08-29-215816-completed-fold-isolation.md)
Standard-fiber theorem:
[finite AR-grade and contour proof](notes/2026-08-29-221031-standard-ray-fiber-is-finite.md)
General standardness criterion:
[mesh standardness is equivalent to ray standardness](../multiplicative-basis-away-from-two/notes/2026-09-01-194156-mesh-standard-iff-ray-standard.md)
Refactored marked normalization theorem:
[three-lemma closure and corrected change order](notes/2026-08-30-074120-three-lemma-refactored-closure.md)
Relative scalar theorem:
[contour exactness while fixing prescribed arrows](../multiplicative-basis-away-from-two/notes/2026-08-30-074022-relative-contour-exactness.md)
Final regression audit:
[correction order, local gauge, rewriting, and dependency check](notes/2026-08-30-075105-refactor-regression-audit.md)
Manuscript integration:
all-characteristic paper and public fold certificate
Post-review mathematical audit:
last-entrance closure, marked normal-form closure, and certificate verification

## Owner direction

Give a substantially simpler, human-readable, self-contained proof of the
characteristic-two normed multiplicative-basis theorem.  For the given
representation-finite algebra, the proof must identify an intrinsic marked
penny-farthing set `Y`, prove `A≅kP_Y`, and show that `Y=∅` exactly when
`A≅kP`.  Arbitrary-support finite type, a separate local classification proof
of AR-quiver invariance, and deformed mesh theory are deferred.  The general
AR-grade and τ-category package may supply consequences which require no such
new local classification.

The proof may use elementary finite-dimensional algebra, linear algebra,
category theory, finite combinatorics, standard textbook Auslander--Reiten
theory, the agreed Iyama tau-category machinery, and elementary Morita theory.
It may not use covering-theoretic machinery, Gabriel's openness of finite
representation type, comparable geometric transfer theorems, or another
specialized technical theorem as a substitute for the required proof.

Exact computer exhaustion is preferred to long handwritten finite case
analysis when a human theorem first proves that the encoded finite search
space is exhaustive and the resulting certificate is field-independent,
public, deterministic, and mathematically interpreted.

## Target

For an algebraically closed field `k` of characteristic two and a basic
connected finite-dimensional representation-finite `k`-algebra `A`, prove:

- existence of a normed multiplicative basis compatible with every radical
  power;
- an intrinsic marked normal form `A≅kP_Y`, where `P=ray(A)` and `Y` is a
  subset of the exceptional positions of `P`;
- the exact criterion `Y=∅` for `A≅kP`; and
- explicit basis and radical-layer transport to the split nonbasic Morita
  scope.

Equivalent or stronger formulations are welcome, but they must recover all
of these conclusions.  The campaign is not committed to the critical-fold,
Hochschild-cocycle, or any other previously proposed proof architecture.

## Evidence boundary

The characteristic-not-two paper is an available proved/agent backbone, not a
mandatory organization.  Its exact characteristic-free claims may be imported
only after scope checking.

The completed `normalization-form-refactor` characteristic-two proof is a
regression source, not inherited evidence.  In particular, its final
representation-finiteness argument uses the now-excluded Gabriel-openness
input.  Earlier normalization and standardness threads are idea sources only.

BGRS, Bongartz, and related literature may supply concepts and proof ideas,
but no theorem already performing a load-bearing part of normalization,
exceptional-form classification, multiplicative-basis existence,
standardness, or finite-type preservation may be used as a black box.

## Current state

The initial dependency audit and full completed-fold isolation are complete.
The isolation proof has a direct-or-terminal human reduction and one
field-independent certificate for the affine four-star, the two direct
tables, the external table, and the lateral table.  It replaces the former
semi-normed-basis quotient assertion by a zero-detecting ray-ideal quotient,
and replaces the old 30-dimensional module plus missing-length theorem by a
nine-object Hom retract of Tits value zero.  No covering or characteristic
assumption enters this package.

The ordinary ray linearization `k ray(A)` is now also proved
representation-finite without assuming a multiplicative basis.  The proof is
an induction through zero-detecting ray quotients followed by a finite
AR-grade calculation, contour exactness, and finite Auslander realization.
This makes the ray category mild before characteristic-two normalization and
removes the former need to carry an all-marked-support theorem through the
induction.

The same graded τ-category argument proves more than was originally recorded:
for every basic representation-finite `A`, with `P=ray(A)`, it gives
`add k(Γ_A)≃mod-kP`, identifies the projective part with `(kP)ᵒᵖ`, and
preserves the τ-sequences.  Hence `A` and `kP` have the same
Auslander--Reiten quiver and `A` is mesh-standard exactly when `A≅kP`.  For
the marked form this gives the self-contained criterion that `A` is
mesh-standard exactly when `Y=∅`.

The characteristic-two closure is now organized into three lemmas.  The
finite certificate is encapsulated by the four external fold-isolation laws.
A triangular selector corrects diamonds, then folds, then bridges.  Relative
contour exactness removes every remaining scalar while fixing all fold loops.
The exact local defect `κ_F=b−z`, defined up to a nonzero scalar, gives the
intrinsic marked set `Y`.  A terminating rewrite of the marked products then gives `A≅kP_Y`,
the normed basis and radical layers, the criterion `Y=∅` exactly when
`A≅kP`, and the split nonbasic matrix-unit statement.

This refactor corrects the order in the first normalization note.  That note
used folds before diamonds, but a diamond correction may change the nonbase
part of a fold cycle.  The valid order is diamonds, folds, bridges: the fold
step absorbs the earlier coefficient change, and its base-arrow change cannot
belong to a clean diamond.  The earlier whole-closure audit missed this point;
both records now carry correction notices.  The repaired closure remains
complete at `proved/agent` level.  A direct regression audit checked the
isolation interface, every mixed incidence in the triangular selector, all
zero-product classes, the full local gauge, relative contour exactness,
rewriting, circularity, and the exclusion boundary.

The theorem and its finite certificate are now integrated into the 81-page
all-characteristic manuscript.
A later mathematical audit found no unresolved structural obstruction and
verified all four completed-fold dimension estimates, but it also found local
omissions in the manuscript's last-entrance, marked-termination, and
isomorphism-transport arguments.  Their short closures are recorded in the
post-review audit linked above and remain to be inserted before the manuscript
is described as proof-complete.

## Completion boundary

The campaign proves the theorem for the given representation-finite algebra.
It does not prove finite type of every abstract marking, classify all forms,
give a separate local classification of how marked folds preserve almost
split sequences, or construct a deformed mesh category.  The general graded
τ-equivalence nevertheless compares the Auslander--Reiten quiver of the given
algebra with that of its ray linearization.  Do not resume the remaining
parked questions without renewed owner direction.  Paper integration is
complete; Lean formalization remains a separate phase.
