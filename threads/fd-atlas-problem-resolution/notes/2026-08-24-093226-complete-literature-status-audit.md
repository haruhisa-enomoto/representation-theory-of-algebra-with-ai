# Complete initial literature-status audit of the frozen FD Atlas catalog

Date: 2026-08-24T09:32:26+09:00<br>
Agent: codex

## Scope

This note records completion of the first present-day literature audit for all
70 source records frozen in `QUESTIONS.md`.  The source catalog itself was not
rewritten: present status is mutable and lives in `STATUS.md`, one dossier per
item under `status/`, the audited bibliography `SOURCES.md`, and the implication
map `RELATIONS.md`.

The review cutoff is 2026-08-24.  “No general resolution located” is a dated
search result and not a proof that a statement is mathematically open.

## Method

For every `FDA23` record the review:

1. started from the local reference catalog and the Atlas's cited source chain;
2. searched exact-statement and terminology variants in public mathematical
   catalogs and arXiv, including recent 2024--2026 results and citation
   neighborhoods where available;
3. preferred exact versioned arXiv TeX and recorded stable source-line
   locators;
4. used targeted Benson-archive lookup for older/non-arXiv papers and created
   provenance-preserving derivatives through the repository tools;
5. separated exact resolution, refutation, conditional theorem, proper
   subclass theorem, equivalent-strength reduction, open-ended program, and
   negative search outcome; and
6. checked hypotheses, field assumptions, module side, and quantifiers before
   assigning `proved/literature`.

Each dossier records its own search vocabulary and supports arbitrarily many
literature rows.  The shared source register prevents ten partial subclass
papers from being collapsed into a single citation field.

## Outcome

The compact status distribution is:

| Assessment family | Count |
|---|---:|
| Exact `proved/literature` resolution | 3 |
| Partial result (`Partial` or `Partial / open`) | 38 |
| Equivalent-strength reduction | 4 |
| Open-ended program (with or without partial results) | 5 |
| No general resolution located | 18 |
| Open with a disputed claimed proof | 1 |
| Open with later primary-source confirmation | 1 |
| **Total** | **70** |

The three exact resolutions are:

- `FDA23-009`: Geiß--Krause, Theorem 6.3(1), proves that tameness of
  the repetitive algebra implies derived tameness without finite global
  dimension.  This identifies an Atlas erratum: the prose immediately before
  the conjecture box is correct, while the box is already a theorem in its own
  cited source.
- `FDA23-022`: Bardzell--Green give the requested invariant/intrinsic
  characterization of monomial algebras.
- `FDA23-039`: Chen--Iyengar--Marczinzik prove the stronger semiperfect
  noetherian identity `inj.dim_A J(A) = gl.dim A`.

Two negative audit findings are load-bearing:

- the July 2026 claimed proof of `FDA23-018` (Gorenstein symmetry) has a
  separately recorded fatal filtration gap and is not accepted as a
  resolution;
- the claimed proof of `FDA23-038` (Extension/very strong no-loop) is withdrawn
  by its author because a crucial DGA finiteness assertion is wrong.

Recent positive frontiers include all tame blocks for Donovan's conjecture,
perfect-field versions of the generic-module and Auslander--Reiten component
questions, centralizer matrix algebras for a large package of homological
conjectures, and virtually Gorenstein algebras for strong/generalized Nakayama
and Gorenstein symmetry.  Each is retained as a proper subclass result.

## Literature ecosystem

All load-bearing accessible arXiv sources used in the audit are stored by exact
version under `references/items/arxiv/`.  Older sources needed for exact reading
were found by targeted Benson lookup and prepared under
`references/derived/text/`, including Crawley-Boevey on generic modules and
biserial algebras, Geiß--Krause on derived tameness, Geiß on degenerations,
and Bautista--Pérez--Salmerón on generic tameness.  The repository metadata
catalog was refreshed after filing the derivatives.

The Bardzell--Green full text was not located locally; its publisher record,
published abstract, exact journal coordinates, and DOI were checked and are
recorded transparently in `SOURCES.md`.

## Audit guards

- The five open-ended entries do not have a meaningful single terminal
  “solved” flag without first choosing a bounded classification target.
- The four equivalent-strength reductions may change algebra or side and do
  not resolve the corresponding fixed-algebra statements.
- Perfect-field results do not silently become arbitrary-field results.
- A fixed-endolength Brauer--Thrall theorem does not prove the fixed ordinary-
  length statement.
- Geiß's generization theorem along orbit degenerations does not alone prove
  that the whole tame locus is Zariski open.
- Pairwise infinite Ext-orthogonal families do not automatically satisfy the
  maximality and infinite-direct-sum clauses of `FDA23-050`.

## Canonical implications

- `STATUS.md`, all 70 files under `status/`, `SOURCES.md`, and `RELATIONS.md`
  form the completed initial status audit for the frozen catalog.
- `FDA23-009`, `FDA23-022`, and `FDA23-039` have evidence status
  `proved/literature`.
- The other 67 records remain live only in the exact scoped senses stated in
  their dossiers; no negative search is promoted to a proof of openness.
