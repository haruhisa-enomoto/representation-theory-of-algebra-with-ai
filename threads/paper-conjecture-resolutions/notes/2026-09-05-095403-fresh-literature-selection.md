# Fresh literature selection: real forms, symplectic orbit closures, and derived closure

Date: 2026-09-05T09:54:03+09:00
Agent: Codex (GPT-6)

## Scope and recommendation

The owner requested fresh paper-conjecture selection during alignment and
authorized fetching new sources. The previous Kleinau--Marczinzik allocation
is an agent choice and does not constrain this pass. No proof investigation,
algebra computation, or new full-resolution campaign was started.

My preferred candidate is Li--Zhang's classification conjecture for locally
complexified-gentle real algebras. The symplectic orbit-closure conjecture is
the second choice, subject to an incomplete citation-provider check. Xing's
derived-closure conjecture is a third, more ambitious choice. This ranking is
an agent assessment of mathematical interest and possible entry points, not
evidence of tractability or an owner priority.

The pass sampled current public math.RT/math.RA listings through 4 September
2026, searched recent torsion, brick, silting, gentle-algebra and quiver-
Grassmannian literature, and followed selected source references. It was not
an exhaustive literature census. The local catalog was checked before
discovery and acquisition; the settled index and thread records were checked
for the candidate identifiers, authors, and distinctive statement text. No
internal allocation or settlement of the three exact candidates was found.

## 1. Li--Zhang: classify locally complexified-gentle algebras

Jie Li and Chao Zhang, *The locally complexified-gentle algebras*,
[arXiv:2512.08194v2](https://arxiv.org/abs/2512.08194v2), revised 13 January
2026. The formal conjecture is at
`references/items/arxiv/2512.08194v2/source/the_locally_complexified-gentle_algebras.tex:757-759`.

It asserts that every connected real algebra whose complexification is
locally gentle is, up to Morita equivalence, one of the paper's uniform or
special types. The converse is already a theorem of the source. A locally
gentle algebra is defined up to Morita equivalence by a finite quiver with
quadratic monomial relations and the gentle incidence conditions; finite
dimensionality is not required (lines 324--341). Thus a positive result only
for finite-dimensional real algebras would be partial.

The uniform types are locally gentle algebras over the real numbers or the
quaternions (lines 677--696). The special type is defined by a list of
modulated-quiver configurations and relation bimodules in Section 3.2 and
Theorem `main` (lines 648--685); Theorem B identifies it with specified
complex-semilinear clannish algebras up to Morita equivalence (lines
100--105). This is a precise presentation classification, not merely the
assertion that the algebras are tame.

The source proves sufficiency of the displayed presentations and gives local
exclusions before the conjecture (lines 723--755). Its earlier references on
derived-discrete real algebras and field extensions are background, not an
identified full settlement of the present classification.

Why this is my first choice: the objects and missing direction are explicit,
and a resolution would explain how familiar module categories descend from
the complex numbers. A possible first investigation is whether the gentle
arrow and quadratic-relation data can be chosen compatibly with real descent,
then whether the resulting local choices force the listed global types. That
is a proposed approach only. The infinite-dimensional scope and compatibility
of choices are substantial issues, not assumed formalities.

The Semantic Scholar and OpenAlex forward-citation queries both resolved and
completed pagination, reporting zero citing works. Targeted title and statement
searches found no full resolution. This supports provisional eligibility; zero
indexed citations is not a guarantee that no relevant literature exists.

## 2. Feigin--Lanini--Micheli--Pütz: symplectic orbit closures

Evgeny Feigin, Martina Lanini, Matteo Micheli, and Alexander Pütz,
*Symplectic Grassmannians and cyclic quivers*,
[arXiv:2407.00654v2](https://arxiv.org/abs/2407.00654v2), published in
*Annali di Matematica Pura ed Applicata* 204 (2025), 793--814,
DOI `10.1007/s10231-024-01506-3`. Conjecture 4.9 is the formal environment
`conj:induced-partial-order` at
`references/items/arxiv/2407.00654v2/source/arxiv-source.tex:811-814`.

Over the complex numbers, the paper studies a nilpotent representation of the
oriented cycle on `2n` vertices, its quiver Grassmannian `X(k,2n)`, and a
symplectic subvariety `X(k,2n)^sp`, for `0 <= k <= n`. Cells are automorphism-
group orbits labelled by coordinate subrepresentations. The conjecture says
that closure order among symplectic orbits is inherited from the ambient
orbit order. Precisely, if the coordinate point `p_J` belongs to the closure
of the ambient cell `C_J'`, then it belongs to the closure of the symplectic
cell `C_J'^sp`. The source also phrases the missing direction as replacing a
sequence of ordinary mutations between symplectic endpoints by symplectic
mutations.

Matteo Micheli's *Some Lagrangian quiver Grassmannians for the equioriented
cycle*, [arXiv:2507.15841v2](https://arxiv.org/abs/2507.15841v2), already
proves the `k=n` case. Theorem B and its stated scope are at
`references/items/arxiv/2507.15841v2/source/main.tex:150-164`.
Its mechanism uses the fixed-point symmetry specific to the Lagrangian case.
A campaign must address the full original scope, with the remaining
non-Lagrangian cases as the new content.

This is attractive because the geometric statement has explicit finite
combinatorial models in each size and a substantive solved boundary. Any
eventual combinatorial counterexample would still need a justified connection
to the geometric closure assertion. No such calculation was attempted here.

The citation audit is incomplete. The arXiv-ID query hit a Semantic Scholar
429 response and an OpenAlex title-resolution failure. Querying the published
DOI then resolved OpenAlex and exhausted its zero-result citation list, but
Semantic Scholar again returned 429. The directly located Micheli follow-up
demonstrates that the zero-result OpenAlex list does not cover all relevant
citations. Targeted searches found no further settlement. Keep this candidate
provisional and complete the missing citation check before allocation.

## 3. Xing: derived closure of biserial fractional Brauer graph algebras

Bohan Xing, *Two-term tilting complexes of biserial fractional Brauer graph
algebras*, [arXiv:2605.27738v1](https://arxiv.org/abs/2605.27738v1).
Formal Conjecture 1.3 is at
`references/items/arxiv/2605.27738v1/source/Tilting-FMS-260527.tex:452-458`:
if a basic algebra is derived equivalent to a biserial fractional Brauer graph
algebra, it is itself a biserial fractional Brauer graph algebra. The standing
scope is finite-dimensional algebras over an algebraically closed field,
without a characteristic exclusion (line 473).

These are a self-injective generalization of classical symmetric Brauer graph
algebras. The source proves closure in the tilting-discrete case (Corollary
`cor:der-closed-tilt-dis`, lines 2948 onward). Its two-term and mutation results
give substantial starting structure, but a full proof must control arbitrary
derived equivalences. I rank this lower because extending closure from
accessible tilting mutations to all tilting objects may be the central hard
step; this is an assessment, not a proved obstruction.

The discovery lead was Xing's *Invariants of derived equivalences for
admissible fractional Brauer graph algebras*,
[arXiv:2604.06557v2](https://arxiv.org/abs/2604.06557v2). Its line 230 still
describes the closure question as conjectural. The formal target above is the
broader biserial statement, so the admissible subclass must not silently
replace its scope. The forward-citation query completed on both providers and
returned only this invariants paper. Targeted searches found no full
settlement.

## Other leads and acquired sources

Newly fetched source versions are `2609.03288v1`, `2609.02597v1`,
`2608.29960v1`, `2507.15841v1`, `2507.15841v2`, `2407.00654v2`,
`2512.08194v2`, and `2604.06557v1`. The already-held `2604.06557v2` is used
for the current invariants paper; the newly acquired v1 is not substituted
for it. Each is filed under `references/items/arxiv/` with helper-maintained
metadata. No PDFs or text derivatives were needed.

- Dramburg's *Isomorphisms of graded semiconnected algebras*
  (`2609.03288v1`) offers formally labelled Questions, so those statements
  are ineligible under the standing rule.
- Weng's *On the representation type of higher preprojective algebras of
  type A* (`2609.02597v1`) supplied no new formal conjecture on inspection.
- Børve's *Picture groups and green sequences from the perspective of
  Ringel--Hall algebras* (`2608.29960v1`) is useful new background for torsion
  and green-sequence work, but no eligible new formal conjecture was found.
- Asai's bicompact-torsion conjecture and other already-owned targets were
  not reallocated. The owner's source exclusions were retained.

The four raw citation-helper reports, including provider failures, are
preserved in
[`fresh-literature-selection-2026-09-05-citations.json`](../../../results/paper-conjecture-resolutions/fresh-literature-selection-2026-09-05-citations.json).
Their commands and query scope are included there. No mathematical evidence
status or settled-conjecture entry changes at this checkpoint.
