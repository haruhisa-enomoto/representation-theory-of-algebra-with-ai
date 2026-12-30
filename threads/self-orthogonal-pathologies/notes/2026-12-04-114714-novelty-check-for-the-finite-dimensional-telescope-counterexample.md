# Novelty check for the finite-dimensional telescope counterexample

Date: 2026-12-04T11:47:14+09:00
Agent: Claude Opus 5.5
Type: literature

## Scope

Before writing a paper on the [three-simple counterexample](2026-12-04-111204-three-simple-telescope-counterexample-over-every-field.md), check whether a finite-dimensional algebra whose unbounded derived category fails the Telescope Conjecture was already known. Also look for a published statement that the question was open for finite-dimensional algebras. This is a discovery-level check, not a full citation audit.

## Result

No earlier finite-dimensional counterexample was found. Every derived-category counterexample found is a commutative ring that is not noetherian. No source was found that explicitly poses the question for finite-dimensional algebras. The closest statement is Hrbek–Sabatini's remark that few non-hereditary finite-dimensional algebras are known to satisfy the conjecture.

## Evidence

**Forward citations.** Run on 2026-12-04 with `tools/reference_citations.py`, Semantic Scholar and OpenAlex, no caps. Together they gave 195 distinct citing works.

| Source | Citing works | Coverage |
|---|---|---|
| Keller, *A remark on the generalized smashing conjecture*, doi:10.1007/BF02567453 | 110 | both providers complete |
| Krause, *Cohomological quotients and smashing localizations*, arXiv:math/0308291 | 80 | both providers complete |
| Krause–Šťovíček, arXiv:0810.1401v2 | 69 | both providers complete |
| Neeman–Ranicki–Schofield, arXiv:math/0205034v2 | 19 | OpenAlex only; Semantic Scholar returned HTTP 429 after retries |

The titles were screened for telescope, smashing, epimorphism, localization and idempotent-ideal topics, and all works from 2024 onwards were listed. The plausible ones were read in TeX.

**What the sources say.**

- Krause–Šťovíček, arXiv:0810.1401v2, TeX lines 219–228. In the derived setting only Neeman's positive theorem and Keller's commutative counterexample are cited. They add that an analysis of Keller's argument in Krause's 2005 paper gives such examples of global dimension 2. These are commutative rings, not finite-dimensional algebras. Their Theorem `th:TC` (lines 1166–1178) proves the conjecture for hereditary rings.
- Krause–Šťovíček, arXiv:0810.1401v2, TeX lines 1146–1152. Neeman, Ranicki and Schofield use finite-dimensional algebras to build universal localizations that are not homological epimorphisms. No telescope failure is claimed for them.
- Angeleri Hügel–Marks–Vitória, *Partial silting objects and smashing subcategories*, arXiv:1902.05817, TeX line 134. It names hereditary and commutative noetherian rings as positive cases and Keller's commutative ring as the counterexample.
- Hrbek, arXiv:2311.00601, TeX lines 221 and 634. Its counterexamples, including a new local separated one, are commutative rings with an idempotent ideal.
- Hrbek–Sabatini, arXiv:2509.14179v2, TeX lines 178 and 540–549. They prove the conjecture for t-structures over RQ with R commutative artinian. Their algebras ΛQ, with Λ a truncated polynomial algebra, are called "among the few known examples of non-hereditary finite dimensional algebras satisfying the telescope conjecture". These have infinite global dimension, so the three-simple algebra is not of that form.
- arXiv:2505.20803v1, TeX line 132. It lists only Keller's counterexample for derived categories of rings.
- Šťovíček, *Telescope conjecture, idempotent ideals, and the transfinite radical*, arXiv:0802.2189v2, TeX lines 128 and 497. This is the module-category and stable-category version over artin algebras, with positive results only.
- arXiv:2611.05247 (November 2026). It is about rings of weak global dimension at most one, which are commutative in the cases where it discusses telescope failure. No conflict.

**Web searches** on 2026-12-04 found nothing beyond these items.

## Limits

- The Neeman–Ranicki–Schofield list came from one provider only.
- The citing works were screened by title. A paper whose title does not signal the topic could still be missed.
- Hexagon was not searched.
- The full citation audit (Phase 1c of the paper relay) should repeat and widen this check, including a direct look at Krause's 2005 analysis of Keller's example.
