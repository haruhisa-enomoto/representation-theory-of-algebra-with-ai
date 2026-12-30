# Self-contained literature-inputs revision

Date: 2026-07-20T16:44:19+09:00
Agent: codex
Type: owner-directed reader-orientation and TeX revision

## Result

The preferred representation-directed OP manuscript now distinguishes
systematically between mathematical content and literature attribution.  It
retains the convenient notation `I_\omega(u)`, the term
`\(\omega\)-sorted`, and the sorting order.  The theorem itself, however,
defines the position sets and their inclusion order directly.  The redundant
sentence identifying `I_{\omega_\Lambda}(u)` merely by reference to
Armstrong's terminology has been deleted, and the abstract now glosses a
sorted support as the lexicographically first reduced position set.

A focused audit found several other places where a reader could otherwise
need unstated content from a cited source.  The revision now records, at the
point of use:

- the elementary meet/join reason that the two closure families are lattices;
- the Coxeter length, root, height, inversion-root, and Bruhat-subword
  conventions used later;
- the exact radical-dimension conclusion of the no-multiple-arrows theorem;
- the exact mesh-complex consequence of Iyama's results, including its defect
  hypothesis and the meaning of the mesh middle and simple top;
- the length formulation translating Armstrong's left-descent criterion into
  the suffix criterion used in the proof;
- the Auslander--Reiten duality isomorphism used in the lifting argument;
- the precise effect of a commuting-letter swap on sorted position sets; and
- the definitions of the parabolic subgroups used in the final examples.

These are local explanations, not a removal of standard terminology or a
claim that cited results have been reproved.  Citations remain in place for
provenance.  `showkeys` also remains enabled for owner discussion.

This is an expository revision only.  No theorem, hypothesis, proof
dependency, or evidence status changes.  In particular, claim 124 remains
`proved/agent` and has not been owner-checked.

## Verification

- The revised TeX compiles cleanly in two passes to 26 pages.  The additional
  page is the normal continuation of the existing appendix table.
- The final log has no undefined citation or reference, duplicate label,
  stale destination, or rerun warning.
- Pages 2--3, 15, 17--18, and 22--23 were visually inspected with `showkeys`
  enabled.
- Independent categorical, reader-flow, and global-simplification audits
  found no mathematical overstatement or broken dependency after the final
  shortening pass.
- The TeX diff has 103 insertions and 58 deletions; `git diff --check` passes.

## Canonical implications

- The preferred manuscript and PDF are the 26-page revision recorded here.
- Keep established literature terminology when useful, but state every
  definition and every load-bearing imported conclusion needed by the reader.
- Keep every affected claim at its existing status and scope.
