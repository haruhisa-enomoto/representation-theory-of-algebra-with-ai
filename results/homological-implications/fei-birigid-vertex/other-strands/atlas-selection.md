# Bounded Atlas selection handoff

Date: 2026-09-28. Agent: `/root/fresh_candidates`.
This is selection and constructing-route analysis, not an independent audit.
The parent stopped expansion when another strand produced a complete candidate.
No target was resolved, and no algebra computation was run.

## Exact recorded targets and ownership

Read the Atlas thread's LEDGER, QUESTIONS, STATUS and individual dossiers.
FDA23-023, FDA23-042 and FDA23-068 are released unresolved; FDA23-061 remains
separately active, FDA23-064 separately allocated. FDA23-045's previous syzygy
route was explicitly excluded from repetition. No canonical files were edited.

FDA23-023 (Atlas Problem10.5, p204): does a minimal wild finite-dimensional
algebra with more than ten simple modules exist? Minimal means that no nonzero
proper factor remains wild. This is a sharp broad assertion and was the most
concrete possible new route among the three released dossiers.

The proposed route was to subdivide essential paths of a minimal-wild bound
quiver and retain a wild corner, hoping that every proper quotient became tame.
No valid general subdivision-preservation lemma was found. Even the simplest
hereditary attempt fails: subdividing the long arm of the ten-vertex hyperbolic
star T(2,3,7) gives T(2,3,8); removing its new terminal leaf leaves a proper
wild T(2,3,7) quotient. Thus merely increasing path length does not preserve
minimal wildness. This does not exclude bound-quiver constructions whose
relations make the added vertices essential, but no such candidate emerged.
The existing dossier already excludes one-point extensions of a wild base and
all nonzero projective extensions of the tubular canonical C(2,3,6); those
arguments were not rechecked or rerun.

No external current-status query was initiated. The September13 exact Ringel
source check and its incomplete forward-citation coverage remain the last
recorded screen for FDA23-023. Root would need a fresh status check before a
resolution claim.

## Other routes screened without allocation

- FDA23-042: the existing dossier already covers two-vertex monomial cases,
  one-multiple-edge cyclic components, the monomial (2,2,1) triangle, and the
  arbitrary two-vertex four-arrow case. No materially new finite-global-
  dimension family on one fixed quiver was found. Trace-trivial examples in
  the existing thread have infinite global dimension and do not suffice.
- FDA23-068: the existing special-biserial initial-ideal and canonical-parameter
  collision routes are already excluded in its dossier. No new flat family
  reversing a bounded domesticity condition was constructed.
- FDA23-012: the existing twisted-periodic nonperiodic algebra is nonsymmetric;
  its ledger explicitly supplies no finite-global-dimension fractional-CY
  counterexample. It cannot be counted as a resolution of FDA23-012.
- FDA23-065: a possible finite-field loophole was rejected at the source-scope
  stage. The Atlas defines “tame” only over algebraically closed fields;
  the prepared source reiterates this explicitly near text lines2689–2690.
  Therefore finite-field vacuity of fixed-dimension classification cannot
  refute the five-middle-terms assertion. No mathematical proof was audited.

## Output and disposition

Only this scratch handoff was produced. No experiments, certificates or data
outputs; no canonical edits or commits. The bounded Atlas pass is stopped,
with no ongoing allocation and no conjecture-closure claim.
