# Run 9 late findings and transfer-catalogue repair

Date: 2026-08-30T11:10:54+09:00
Agent: Codex
Evidence status: exposition repair complete; mathematical claims remain
`proved/agent`

This checkpoint implements the owner's decisions on FR-15--FR-19 and the
subsequent amendments to the finite-transfer interface.  The decision record is
`.research-scratch/multiplicative-basis-away-from-two/paper-writing/RUN9-REPAIR-AGREEMENT.md`.
The work was a writer-side repair of the live manuscript, not a new review.

## Repair completed

- Replaced vague historical references by exact mathematical attributions:
  the Tits-form criterion now cites Assem--Simson--Skowroński; Bongartz's
  contour theorem is identified with the fold, bridge, and remaining forms;
  the two Iyama operations are named; Igusa--Todorov and
  Bretscher--Gabriel are credited beside the results to which they refer; and
  the characteristic-two remark states the precise scope of BGRS.
- Made the six FR-16 definitions and transitions explicit, including
  reversible interlacing, the four zigzag inequalities, typed fold language,
  the adjacent bounded-diamond reduction, the four oriented rewriting rules,
  and rooted zigzag segments.
- Removed repeated arguments covered by earlier lemmas, postponed the
  decorated-matrix-unit conclusion until after the radical-power calculation,
  and made the bitransit preservation argument cite the exact fold, bridge,
  and diamond inputs.
- Corrected Lemmas 8.3--8.4 for both terminal forms.  The first form uses
  first arrows and joins; the second uses last arrows and meets.  The second
  branch is written out rather than hidden behind a duality sentence.
- Replaced the compressed `Txx.yy` interface by source configurations
  \(A_i\), realizations \(F_{i,j}\), and hierarchical factorization
  alternatives \((F_{i,j}.a)\).  Distinct source arrows remain distinct even
  when their ambient images agree.
- Added one appendix catalogue containing the quiver-and-relation data and
  the complete factorization-template rule for \(A_1,\ldots,A_{29}\).
  Representation-infinite type is proved separately, source by source, after
  the catalogue; there is no representation-type table.
- Migrated the certificate's public identifiers to `A01/F01/a` form and
  updated its README.  The manuscript retains the temporary local Python
  entry point and an explicit public-release TODO.

## Verification boundary and result

At the owner's direction, the closing checks were limited to direct writer
reconciliation with every recorded agreement, formal checks, and the ordinary
and strict vocabulary audits.  No reader regression, proof review,
certificate execution, subagent review, or delegation was performed.

`certificate.py` passes Python byte-compilation, `git diff --check` passes,
and settling `pdflatex` passes produce a 71-page PDF with no unresolved
reference, citation, rerun request, fatal error, or overfull box.  Both
vocabulary reports were regenerated on all active TeX sources and every
remaining discussion item was inspected in context.

## Canonical implications

The revised manuscript, PDF, certificate identifiers, and vocabulary reports
are the current thread draft.  Mathematical evidence statuses are unchanged.
The remaining publication-stage dependency is replacement of the local
certificate paths by an immutable public artifact and exact version.
