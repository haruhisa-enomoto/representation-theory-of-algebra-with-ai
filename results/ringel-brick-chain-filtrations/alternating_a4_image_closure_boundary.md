# Alternating A4 image-closure boundary: computation manifest

Date: 2026-10-03T13:32:52+09:00
Agent: Codex

Exact scope: one right module M over QQ for 1->2<-3->4, with interval
summands [1,2], [2,4], [1,3], [3,4], [2,3], in that order.
Backend: source-faithful QPA Python binding / qpa-rust 0.1.0.
The qpa preflight passed. Hom uses the documented hom_basis_to method;
the generic Hom wrapper rejected an empty-nullspace edge case, so that
wrapper was not used in the saved verifier.

Bit i-1 represents vertex i; the summand masks are [3,14,7,12,6].
A cut is a tuple of successor-closed submasks. Projection invariance
makes these exhaustive for solid submodules. Module Hom spaces and the
explicit image are computed by QPA, not a separate linear-algebra engine.

Regenerate and verify, from the repository root:

    uv run python experiments/ringel-brick-chain-filtrations/verify_alternating_a4_image_closure_boundary.py --write
    uv run python experiments/ringel-brick-chain-filtrations/verify_alternating_a4_image_closure_boundary.py

Local untracked certificate:
data/ringel-brick-chain-filtrations/alternating_a4_image_closure_boundary.json

Expected invariants: 675 candidates, 28 solid cuts, 181 nested compatible
ordered pairs, unique joins and meets for all pairs, explicit missing
image dimension [1,1,1,1] with endomorphism dimension 1.
The JSON includes the cut list, join/meet index tables, Hom table and
vertex matrices. Inputs are fixed and deterministic. Verification repeats
only this small witness, not a search over modules or orientations.

The [all-field symbolic proof](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-133252-alternating-a4-solid-lattice-without-image-closure.md)
is the theorem evidence. This certificate verifies only the stated QQ
instance, is not an independent audit, and is not a novelty certification.
