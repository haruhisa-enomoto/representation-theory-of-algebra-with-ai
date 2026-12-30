# Thread: g-fan classification

Status: resolved (approved convex rank-four campaign resolved by agent 2026-09-16)
Active mode: none
Last updated: 2026-09-16T20:07:58+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

On 2026-09-06 the owner selected convex rank-four g-fan classification,
requested this thread and its campaign contract, and authorized execution.
The exact mandate is in [CAMPAIGN.md](CAMPAIGN.md). That campaign is now
resolved at `proved/agent` level. The owner has not yet checked the proof.
The owner subsequently requested proof simplification and a standalone HTML
presentation. On 2026-09-16 the owner authorized consolidating the two existing
manuscripts into `paper/convex-g-fans-rank-four/`, preserving the Antigravity
draft under `legacy/antigravity/`, and repairing the Opus draft's mathematical
audit findings. The owner explicitly excluded subagent review for that
revision. The owner then requested a whole-paper exposition refactoring using
the equidistribution paper's style, with shorter, formula-centered arguments
and clearer statement and proof organization. The paper must be self-contained
for a reader without access to local Python files or the repository. The owner
then identified Iyama as the intended reader and allowed routine combinatorics
to be delegated to Python. The completed refactoring therefore includes a
portable computation companion with its finite inputs. No external publication
or campaign in another rank is authorized.

## Conventions

Work with basic finite-dimensional algebras over an arbitrary field k,
right modules, and the ordered indecomposable projective basis of
`K₀(proj A)`. For `T=(T⁻¹→T⁰)`, put `g(T)=[T⁰]−[T⁻¹]`.
Convexity means that the union of the associated g-simplices is convex.
Fan equivalence preserves the unordered positive/negative projective
cone pair; in rank four the group is `S₄×{±1}`, with one simultaneous
sign reversal. The fan's cones remain part of the classification data.

## Established result

[Claim 1](CLAIMS.md#1-rank-four-classification-and-corner-determination)
gives exactly **395 classes over every field**: 307 connected and
88 decomposable. Every class has an explicit elementary realizing algebra.
The four labelled rank-three corner fans determine the full rank-four
fan, and every primitive g-vector has coordinates between −2 and 2.
These are `proved/agent` statements with verified computational premises,
not owner-checked statements.

The [shorter proof](notes/2026-09-06-125954-shorter-rank-four-proof.md)
uses a finite silting family with two-cone incidence at every wall and
field transfer of the specific string witnesses. The
[detailed proof](notes/2026-09-06-113456-classification-of-convex-rank-four-g-fans.md)
retains the full source and algebra-expression transport evidence. The
[classification manifest](../../results/g-fan-classification/rank-four-classification.md)
records exact commands and verification scopes. The standalone local
catalog is `data/g-fan-classification/rank-four-classification.json`,
with all primitive rays, maximal cones, algebra expressions, and
coordinate maps. All 395 expressions have been verified.

The [interactive HTML presentation](../../results/g-fan-classification/rank-four-explorer.html)
contains the proof route and an interactive explorer of the full catalog (LaTeX via the MathJax CDN), corner
fans, mutation graphs, and supplied module witnesses. Its
[artifact record](../../results/g-fan-classification/rank-four-explorer.md)
gives coordinate conventions, regeneration, and presentation checks.

## Manuscript

The canonical paper directory
contains the revised Opus-based 29-page manuscript
and the archived Antigravity draft. All eight findings and seven smaller
corrections from the September 6 mathematical audit have been repaired and
checked by the writer; the repair record
and writing state
identify the exact revision, checks and evidence limits. No independent
review of these repairs was run, in accordance with the owner's instruction.
The paper now distinguishes original module-certificate coordinates from the
opposite/relabelled appendix presentations and states the rank-three numerical
data exhaustion needed by the classification. The mathematical evidence
status and the solver UNSAT dependency are unchanged.

The exposition refactoring
reduces the prose from 14,276 to 8,631 words, separates the principal results
and numerical-data example, and includes explicit quiver diagrams. The
portable companion
passes outside the repository and checks all 8,314 ray reductions against
the 3,756 normalized rank-three presentations, as well as the finite table,
incidence, string-support and numerical-data comparisons. It does not repeat
the module Hom calculations or the solver exclusions.

## Proof structure and reusable results

The literature provides seven rank-two classes and 61 rank-three classes,
reflexivity and convexity criteria, and corner/product/reduction transport.
Exact identities, versions, and locators are in the
[baseline](notes/2026-09-06-063455-classification-baseline-and-rank-four-mandate.md)
and the final proof.

The necessary ray universe and corner join reduce the connected problem
to 1,169 collections. Exact completion and necessary reduction/wall
conditions leave 307 unique candidates and 862 impossibilities. Every
one of the 307 candidates now has a fixed string realization over every
field. The independent product enumeration supplies the remaining 88.
No corner collection or realization case remains uncompleted.

The realization argument needs only the supplied module witnesses. Its
[finite check](../../results/g-fan-classification/rank-four-silting-certificates.md)
verifies two-cone incidence at all 59,844 walls of the catalog and decodes
all 5,786 connected module witnesses as strings. Completeness follows
from the finite fan lemma, and the witnesses transfer individually between
fields. The string-search bound and the full field-independence theorem
for all string g-fans are unnecessary as classification prerequisites.

The [claim catalog](CLAIMS.md) also retains the general finite completion
method, recovery of global arrow indicators from cyclic corners,
necessary reduction/wall conditions, field independence for arbitrary
string presentations, and the finite fixed-string realization test.
It records the labelled global-determination counterexample and the
complete acyclic monomial, gentle, and representation-finite quadratic
string family classifications. Intermediate bounds and closed partial
strata are preserved in the linked proof notes and results.

## Evidence limits and literature coverage

The algebra certificates are computed over GF(5); the stated arbitrary-field
conclusions use the proved string transfer or the explicitly identified
rank-three literature realizations. The finite exclusions rely on exact
enumeration and solver exhaustion with the recorded verification scopes.
The final note records the audit of the load-bearing arguments and data.

The 2026-09-06 search checked current arXiv versions, Iyama's and
Higashitani's paper lists, and targeted rank-four g-fan queries. It found
no existing rank-four classification in that scope. Priority and the
absence of an unpublished result are not certified. General nonconvex
rank-three or rank-four realization remains outside the completed target.
