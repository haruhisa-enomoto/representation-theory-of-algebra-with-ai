# Global JHP thread extraction and catalog curation

Date: 2026-10-03T17:31:18+09:00
Agent: /root (GPT-6 / Codex)

The owner requested an independent topic thread and concise claim/ledger
records. This is an organizational checkpoint, not a mathematical audit.

## Canonical implications

`threads/global-jordan-holder/` now owns the topic. The manuscript remains
at `paper/global-jordan-holder/`. 15 evidence notes were moved with
filenames, dates, provenance, and mathematical content preserved; only paths
and linked catalog coordinates were adjusted. Historical unlinked claim
numbers inside dated notes refer to the former umbrella catalog.

Eleven umbrella entries become nine current claims. The general brick and
Schur equivalences are combined; the split criterion is not repeated as a
separate weaker theorem. Its explicit brick description is retained together
with two-sided reduction. The early global-JHP special cases are subsumed by
the Artin theorem; their JHP-free extension criterion remains separately.
Proof-internal local observations and polynomial descriptions from old Claim
38 remain in the Artin proof note, not in the present-facing catalog.

| Former umbrella claim | Current global-jordan-holder claim |
|---|---|
| 12 | 9 |
| 26 | 8 |
| 38 | 3 |
| 39 | 5 |
| 44 | 2 |
| 45 | 6 |
| 46 | 4 |
| 47 | 4 |
| 48 | 1 |
| 49 | 7 |
| 50 | 1 |

The surviving umbrella claims were renumbered consecutively, and links to
those coordinates were updated. The umbrella ledger's repeated JHP history,
including an obsolete statement that the Schur converse was unresolved,
was replaced by ownership and campaign-outcome pointers. Other mathematical
threads and their directions were not reorganized.

## Data and originals

The following existing ignored data files were relocated without recomputation:

- `data/global-jordan-holder/jhp-artin/gorsky-williams-title-citations.json` (formerly `data/paper-conjecture-resolutions/jhp-artin/gorsky-williams-title-citations.json`).
- `data/global-jordan-holder/jhp-artin/gorsky-williams-citations.json` (formerly `data/paper-conjecture-resolutions/jhp-artin/gorsky-williams-citations.json`).
- `data/global-jordan-holder/global-jhp-citation-audit/jhp-citations-2026-10-03.json` (formerly `data/paper-conjecture-resolutions/global-jhp-citation-audit/jhp-citations-2026-10-03.json`).
- `data/global-jordan-holder/global-jhp-citation-audit/monobrick-citations-2026-10-03.json` (formerly `data/paper-conjecture-resolutions/global-jhp-citation-audit/monobrick-citations-2026-10-03.json`).

Reference originals
and manuscript TeX/PDF are unchanged. No claim status is upgraded.

## Validation

Both claim catalogs pass `tools/audit_claim_catalog.py --strict`.
All 147 repository Markdown links to the two catalogs resolve to current
anchors. The new thread's local links resolve, and no tracked Markdown file
retains a raw old path to a moved note. Comparison with the pre-migration
revision found no changes to the moved mathematical text after normalizing
link targets and thread/data path prefixes. The new ledger has 84 lines;
the curated catalog has nine entries in 167 lines. The umbrella ledger's
JHP extraction removes 169 lines net; unrelated campaign history remains.
