# Xin–Zhang Question 4.17: source and current-status screen

Date: 2026-09-28. Literature-only task by `/root/paper_candidates`. No candidate construction or proof was inspected or audited.

## Finding

The current official arXiv source still poses **Question 4.17**, asking whether the sufficient condition in Theorem 4.16 is necessary. No later resolution, revised version, or journal version was located in this bounded search. Both citation providers resolve the correct paper and report zero citing records. This is a source/status finding, not a proof of openness or a priority certification.

## Existing record and identity

The target was already recorded in `threads/paper-conjecture-resolutions/LEDGER.md:967–970`. That historical entry released it solely because it is a Question rather than a formally labelled Conjecture. The parent reports that the current owner mandate now admits this recorded Question; this source screen does not independently change allocation policy or canonical state.

Zheng Xin and Lingchun Zhang, *On Geometric Models of String Algebras: Uniqueness of Surfaces and Existence of Red Punctures*, arXiv:2608.14360v1.

- [Official abstract and version history](https://arxiv.org/abs/2608.14360): only v1, submitted 14 August 2026, 15:00:51 UTC; 37 pages, 24 figures; primary classification math.RT.
- [Official full HTML](https://arxiv.org/html/2608.14360v1): Question 4.17 at HTML lines 968–970; Theorem 4.16 immediately precedes it. The next paragraph says the question has not been fully resolved.
- Local versioned source: `references/items/arxiv/2608.14360v1/source/main.tex`.
- Existing original source archive: `references/items/arxiv/2608.14360v1/original/source.tar.gz`, SHA256 `f10e10838be6ede0a2352e37bec708edf8c694345b7b72a2fb847bdaf9820276`.
- The DOI `10.48550/arXiv.2608.14360` is the arXiv-issued DataCite DOI, not a journal DOI. The official page has no journal-reference field. No separate journal publication was identified by exact-title searches.

The local TeX statement and official HTML agree in the portions compared below. No distinct version of record was available for comparison.

## Exact target and conventions

**Theorem 4.16**, TeX 3134–3138 (`thm: all-red puncture`): if the quiver of a string algebra contains an essential cycle, a shuttle cycle, or a multi-coupled cycle, every geometric model contains a red puncture.

**Question 4.17**, TeX 3146–3148: asks whether that sufficient condition is also necessary. Thus the target is the converse implication for the disjunction of all three configurations. It is not the separately proved characterization of a *common* red puncture.

Standing conventions that must accompany any answer:

- TeX 260: the field is algebraically closed; quivers are finite and connected.
- TeX 260–268: paths compose in their written order; primitive oriented closed walks may revisit vertices but are not proper powers. A J-permitted cycle has every cyclic adjacent length-two composition outside J.
- TeX 276–302: string algebras are finite-dimensional monomial bound-quiver algebras satisfying the two-in/two-out and unique permitted successor/predecessor conditions. Locally gentle covers may be infinite-dimensional.
- TeX 495: all models are reduced, meaning labels are nonredundant and correspond to minimal monomial generators.
- **Definition 1.13**, TeX 566–571 (`def:saturated_model`): J is a quadratic ideal contained in I, maximal among those for which kQ/J is locally gentle. All models considered are saturated. It is maximality of J, not minimality.
- The essential-cycle definition is TeX 2405–2407; the shuttle definition starts at 2539; the coupled-cycle definition has source label `def:couple_cycle`; the multi-coupled definition starts at 3051.
- TeX 3015–3019: a coupled skeleton satisfies the prescribed coupled-cycle overlap pattern, but non-shared vertices need not be stable. The finite indexing set of skeletons is nonempty, and each common-vertex region is pairwise disjoint from the others.
- TeX 3034–3040 and Remark 4.13 (3070ff): formal contraction is only a diagram recording intertwining, not a quotient/contraction of the bound quiver. No relations or permitted compositions are defined at the formal marked vertices. These notions remain in the original bound subquiver.

These are source semantics only; no application to a proposed witness is checked here.

## Source ingredients for the algebra–surface passage

The exact source already supplies the following statements, so a result note can cite them without reconstructing a surface.

1. **Theorem 1.15**, TeX 605–612 (`string algebra--labelled tiling algebra`), quoted from Baur–Coelho Simões, Theorem 3.1: for a finite-dimensional monomial algebra, being a string algebra, being a quotient of a locally gentle algebra on the same quiver, and being a labelled tiling algebra are equivalent.
2. Opening of Section 4, **TeX 1785–1787**: red punctures correspond to infinite cyclic straight walks; for the saturated models in this paper, they correspond to J-permitted cycles of the saturated locally gentle cover. The source cites Palu–Pilaud–Plamondon, Remark 4.11(i).
3. Opening of Section 4.2, **TeX 2234**: all models contain red punctures precisely when the locally gentle algebras obtained by the allowed transformations are infinite-dimensional. Quantification is over all saturated covers, as fixed globally.
4. **Lemma 4.18**, TeX 3152ff: under the all-covers premise, a permitted primitive cycle can be chosen avoiding Type (III) non-gentle vertices. The text presents this as supporting evidence for Question 4.17, not as a solution of it.

Original supporting references, identified from the bibliography but not fetched or independently rechecked in this task:

- Karin Baur and Raquel Coelho Simões, *A geometric model for the module category of a string algebra*, [arXiv:2403.07810v1](https://arxiv.org/abs/2403.07810v1), cited as BC24 at TeX 4621–4625.
- Yann Palu, Vincent Pilaud, Pierre-Guy Plamondon, *Non-kissing and non-crossing complexes for locally gentle algebras*, J. Comb. Algebra 3 (2019), no. 4, 401–438, cited as PPP19 at TeX 4692–4695.

## Forward citations and public status

Parent-generated query, read here for identity and completeness:
`.research-scratch/homological-implications/2026-09-28-twenty-eighth/continuation/root/xin-zhang-citations.json`.

- Semantic Scholar resolves exact title and arXiv identifier, target `ff269623f45f8e16d9c9c60df2182a696562457b`; zero reported/retrieved citing records, complete.
- OpenAlex resolves exact title and arXiv-issued DOI, target `W7203619354`; zero reported/retrieved citing records, complete.
- Merged count zero; no citation followups were available from these providers. The Semantic Scholar author-name order differs in metadata, but title, identifier and date match the work.

Targeted searches used the exact paper title and identifier, author names with `red puncture`, `string algebra` with `red punctures` and `4.17`, and `multi-coupled`. They found the original arXiv work, mirrors/automated summaries, earlier general string-algebra surface material, and unrelated matches. No exact earlier or later answer to Question 4.17 was identified. Automated summaries were not used as mathematical evidence.

## Limits and artifacts

This is a bounded primary-source status screen. Zero citation counts for a recent preprint do not rule out unpublished work or gaps in indexing. No journal-final comparison or direct reading of the two original surface-construction dependencies was performed. Exact source statements above are taken from Xin–Zhang's current version.

No new fetch, catalog mutation, provider job, canonical edit, computation, or data/ output was performed here. This scratch note is the only new artifact; the existing parent citation JSON is reused. No independent mathematical audit was performed.
