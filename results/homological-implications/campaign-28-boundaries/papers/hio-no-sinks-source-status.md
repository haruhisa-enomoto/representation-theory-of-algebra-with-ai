# HIO no-sink/no-source conjecture: bounded source-status screen

Date: 2026-09-28. Scope: literature status and source hypotheses only. No constructing proof was inspected or audited. This file does not assert a mathematical resolution or certify priority.

## Finding

No exact later settlement was located in the bounded primary-source screen below. The accessible current arXiv version and author-hosted preprint retain Conjecture 4.29. The closest inspected followups concern graded coherence, higher exact embeddings, classification of special regular modules, or n-almost split sequences under n-abelian hypotheses. None of the inspected statements supplies the conjectured absence of ordinary sinks and sources in HIO's category C^0. Some journal full texts were unavailable, so this is a bounded negative finding, not an exhaustive openness claim.

## Exact existing target and conventions

Martin Herschend, Osamu Iyama, Steffen Oppermann, *n-representation infinite algebras*, arXiv:1205.1272v1 (7 May 2012), subsequently Adv. Math. 252 (2014), 292–342, DOI 10.1016/j.aim.2013.09.023.

Local source: `references/items/arxiv/1205.1272v1/source/arxiv-source.tex`; source archive SHA256 `8cf934ceca3304362add8b9191883d149317992154879600535e0e62a80aeb1d`.

- Lines 291–309: K is an arbitrary field; modules are left modules; Λ is a ring-indecomposable finite-dimensional K-algebra, and the standing setup includes global dimension at most n.
- Lines 829–834: U = add{ν_n^i Λ : i ∈ Z}; C consists of derived objects X with Hom(U,X[i]) = 0 for i outside nZ; C^0 = mod Λ ∩ C.
- Lines 969ff define the n-regular category R by Ext vanishing against the n-preprojective and n-preinjective categories. The equivalent description at lines 984ff is that ν_n^i X is a module for every integer i.
- Lines 1105ff define a sink as a right minimal right almost split morphism, and a source dually.
- **Formal conjecture, lines 1281–1283:** for n ≥ 2, no indecomposable X in R has a sink morphism or a source morphism in C^0.
- In the author PDF this is **Conjecture 4.29, printed page 18**.

The immediately following **Observation 4.30**, lines 1287–1305, is important for avoiding a false source match: a sink/source of an indecomposable regular module would give an ordinary almost split sequence in R and C^0; the observation already proves that such a module has no **n-almost split sequence** for n ≥ 2. The conjecture is also distinct from **Conjecture 6.9**, source line 2472, asserting that R is nonzero.

Current/version check: the [official arXiv history](https://arxiv.org/abs/1205.1272) lists only v1. The [author-hosted 40-page PDF](https://opperman.folk.ntnu.no/n-repinf.pdf) retains Conjecture 4.29 and Observation 4.30. This author PDF is treated as a preprint, not as the journal version of record. Journal bibliographic identity is confirmed, but the final journal conjecture text was not compared in this pass.

## Forward-citation coverage

Root supplied `.research-scratch/homological-implications/2026-09-28-twenty-eighth/root/hio-citations.json`, inspected here for identity and closest titles.

- Semantic Scholar: exact HIO work, target `d72b30da9a0f071b44153990f53d810273b47fa4`; reported and retrieved 107, complete.
- OpenAlex: exact HIO journal work, target `W2022777485`; reported and retrieved 74, complete.
- 108 merged records; both provider paginations complete. The merged count is a record count, not necessarily distinct scholarly works: Kvamme's preprint and journal record, for example, both occur.
- Only the closest leads were screened at source level below. The other records were not exhaustively read. Provider completeness does not imply universal citation coverage.

## Closest primary sources and exact boundaries

### Minamoto: graded coherence

Hiroyuki Minamoto, *A criterion of graded coherentness of tensor algebras and its application to higher dimensional Auslander-Reiten theory*, [arXiv:1210.5437v1](https://arxiv.org/html/1210.5437v1). Official history has only v1. Full primary HTML was available; no source archive was fetched in this pass.

Section 3, **Proposition 3.2** (HTML lines 181–198), relates graded coherence of the (n+1)-preprojective algebra to eventual stabilization of natural adjunction maps for finitely generated Λ-modules; the converse is established for n ≤ 2. The preceding context, HTML lines 143–180, explicitly discusses HIO n-preprojective, n-preinjective, and n-regular modules. The paper's full text contains no sink/source or almost split theorem. This is relevant supporting structure, not the no-sink conjecture's resolution.

### Kvamme: higher exact embeddings

Sondre Kvamme, *Higher extension closure and d-exact categories*, [arXiv:2502.21064v3](https://arxiv.org/html/2502.21064v3), 23 May 2026; accepted final preprint for Adv. Math., DOI 10.1016/j.aim.2026.111054. Current v3 was confirmed from the official arXiv record. Full primary HTML was read for the main statements and HIO citation context.

**Theorem A = Theorem 5.3 and Corollary 6.9** states that a weakly idempotent complete d-exact category is a d-cluster tilting subcategory of a weakly idempotent complete exact category, with that ambient category unique up to exact equivalence. HIO is cited in the introduction, HTML lines 78–80, as an example of the reach of d-exact categories; its bibliography entry is [HIO14], linked back only to that introductory context. Full HTML searches for `regular` and `almost` returned no occurrences. This theorem does not assert existence or nonexistence of ordinary sinks/sources in HIO's R or C^0.

### Xie–Lu–Wang: finiteness and n-AR sequences

Zong-Yang Xie, Bo-Han Lu, Li Wang, *Existence of n-Auslander–Reiten sequences via a finiteness condition*, Comm. Algebra 50 (2022), 699–713, DOI [10.1080/00927872.2021.1965616](https://www.tandfonline.com/doi/abs/10.1080/00927872.2021.1965616), online 22 August 2021.

The publisher abstract states that locally finite **n-abelian** categories admit **n-Auslander–Reiten sequences**, with further criteria via Auslander functor categories. Only the primary abstract was accessible in this pass; a subsequent direct browser open failed. No full-text theorem number is claimed. Both the category hypothesis and the kind of sequence differ from the HIO conjecture. This abstract is not a general settlement of Conjecture 4.29.

### Xie–Liu–Yang: determined morphisms

Zongyang Xie, Zhongkui Liu, Xiaoyan Yang, *The existence of n-Auslander–Reiten sequences via determined morphisms*, J. Algebra Appl. 22 (2023), 2350031, 35 pages, DOI [10.1142/S0219498823500317](https://doi.org/10.1142/S0219498823500317).

Direct publisher access failed. A [publisher-provided first-page preview hosted on ResearchGate](https://www.researchgate.net/publication/355438097_The_existence_of_n-Auslander-Reiten_sequences_via_determined_morphisms) was available and is treated as a rehosted primary artifact, not as a checked full paper. Its standing hypothesis is a small Ext-finite Krull–Schmidt **n-abelian** category over a commutative Artinian ring, with enough projectives and injectives. The advertised result characterizes existence of **n-AR sequences** using determined morphisms. These hypotheses and the higher-sequence conclusion do not directly match HIO's ordinary sink/source question. Full-text exclusion is not asserted.

### Mori: regular modules over quantum Beilinson algebras

Izuru Mori, *Regular modules over 2-dimensional quantum Beilinson algebras of Type S*, Math. Z. 279 (2015), 1143–1174, DOI [10.1007/s00209-015-1407-x](https://link.springer.com/article/10.1007/s00209-015-1407-x).

The primary publisher abstract, HTML lines 33–36, studies regular modules over Beilinson algebras of AS-regular algebras; its explicit classification says simple 2-regular modules over 2-representation tame Type S algebras are parameterized by P². The page explicitly limits access to a subscription preview. No no-sink theorem is advertised in the abstract; the full paper was not available, so no claim is made that it contains no relevant special-case result. Its advertised scope is a special class rather than the full conjecture.

### Diyanatnezhad–Nasr-Isfahani: distinguish the nonzero-regular conjecture

Local source `references/items/arxiv/2506.13136v1/source/Coxeter_matrices_and_homological_quadratic_forms_of_n-hereditary_algebras.tex` was already available. Lines 330–333 restate HIO **Conjecture 6.9**, R ≠ 0; lines 347–355 discuss nonzero regular categories and higher-translation periodicity under n-representation tame hypotheses, citing HIO 6.13/6.23. Full-source searches found no almost-split/sink/source-morphism statement. This is progress around a different conjecture. The local v1, rather than a separately refreshed later version, is the scope of this particular screen.

### Mochizuki: almost split conflations in extended dg hearts

*On the Auslander–Reiten theory for extended hearts of proper connective dg algebras*, published 19 June 2026, Bull. Lond. Math. Soc., DOI [10.1112/blms.70413](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.70413).

The primary full HTML introduction and statements were available. For a proper connective dg algebra with cohomology in degrees 1−d through 0, the associated extended heart is extriangulated and has almost split conflations; see **Theorem 1.2, Corollary 1.3, Theorem 3.1 and Corollary 3.3**. These results concern a specified extended dg heart. No identification of HIO R or C^0 with such a heart, with all required hypotheses, is supplied by the inspected statements. This is a nearby general existence theorem, not an exact source match or a claimed deduction.

## Targeted status queries and limits

Focused public searches included exact phrases `Conjecture 4.29` with HIO/arXiv1205.1272, `no indecomposable` with `sink morphism`, and combinations of `n-regular`, `regular modules`, `almost split`, `Herschend`, and `Beilinson`. They returned the original source and related results, but no exact later proof or refutation was identified. Generic AR results and the separate R ≠ 0 conjecture were not counted as settlements.

No source fetch, catalog mutation, canonical edit, computation, data output, or proof review was performed for this source screen. The existing root citation JSON is reused; this scratch note is the only new artifact. Remaining access limits are the HIO journal final comparison and full texts of Mori and the two Xie papers. These limits should accompany any eligibility statement derived from this note.
