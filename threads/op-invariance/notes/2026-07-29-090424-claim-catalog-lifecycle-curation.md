# OP claim-catalog lifecycle curation

Date: 2026-07-29T09:04:24+09:00
Agent: codex
Type: canonical-state curation
Strand: thread records

## Outcome

The OP claim catalog was curated from 43 entries to 28 current,
non-subsumed reusable claims.  This implements the lifecycle policy of
`docs/RECORDS.md`: identifiers are present catalog coordinates, not archival
IDs, and proof-internal stages, bounded exploratory packages, and results
subsumed by stronger theorems no longer occupy live coordinates.

The retained catalog has the following present-facing blocks:

- claims 1--11: proved algebra classes, coefficient results, and general
  categorical tools or obstructions;
- claims 12--14: the representation-directed Coxeter proof;
- claims 15--21: covering reduction, the open signed cyclic character, and
  the degree-one prototype;
- claims 22--28: translation-quiver reduction and the strongest exact solved
  sectors of Problems A, B, and C.

Historical detail remains in the linked notes and Git history.  In
particular, bounded tube/transfer censuses, surgery milestones, conditional
recognizers, and intermediate degree-one certificates were not promoted into
compatibility aliases.  The older `OPEN-PROBLEMS.md` is explicitly marked as
a superseded historical handoff; current citations in
`OPEN-PROBLEMS-EXACT.md` and `LEDGER.md` were updated to the new coordinates.

## Semantic audit

The compression was checked against the pre-curation statements and their
load-bearing notes.  Three wording hazards were corrected:

1. the representation-directed mesh word represents an element `w_A`; it was
   not strengthened to the technical assertion that `w_A` is a Coxeter
   element;
2. the full-cover local-sorting hypotheses remain explicit;
3. equality of translation-quiver ladder layers with graded mesh-category Hom
   dimensions remains computationally verified and conditional on the open
   Full-Rank Mesh Lemma, while the reduction and reversal duality are proved.

The catalog also incorporates the separate cyclic-exterior correction:
degree-one trace reversal is retained only as a prototype and is not used to
deduce the label-separated signed exterior character.

## Validation

The curated catalog passes

```text
uv run python tools/audit_claim_catalog.py --strict threads/op-invariance/CLAIMS.md
```

It contains 28 consecutive claim identifiers.  Its statement paragraphs have
median length 40.5 words and maximum length 73 words, versus 140 and 387
before curation.  `git diff --check` also passes.

## Canonical implications

- `CLAIMS.md` now contains only the strongest current non-subsumed reusable
  claims.
- `LEDGER.md` and `OPEN-PROBLEMS-EXACT.md` cite the new live coordinates.
- `OPEN-PROBLEMS.md` is historical and does not define live coordinates.
- The active cyclic covering target is claim 19's signed virtual character,
  not the degree-one result of claims 20--21.
