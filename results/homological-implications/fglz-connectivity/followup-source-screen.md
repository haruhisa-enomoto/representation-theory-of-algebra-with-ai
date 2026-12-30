# FGLZ endpoint connectivity: bounded follow-up source screen

Date: 2026-09-28. Agent: `/root/paper_candidates`.
Scope: source identity, current versions, printed theorem hypotheses, and
comparison with the author's supplied candidate presentation. This is not
a mathematical audit of a candidate or of another agent's proof. No general
resolution of the FGLZ conjecture was located in the three screened works.

## Existing target and citation coverage

Fu–Geng–Liu–Zhou, *On support tau-tilting graphs of gentle algebras*,
arXiv:2108.01925v4, DOI10.1016/j.jalgebra.2023.03.013. Local
`references/items/arxiv/2108.01925v4/source/arxiv-source.tex:315–318`,
formal label `c:conj-reach`: for a connected finite-dimensional algebra A,
a path between A and 0 in its support-tau-tilting graph should imply that
the entire graph is connected. The standing field is algebraically closed
and modules are finite right modules. Existing repository record: entry175
of ninth-campaign `papers/local-formal-conjectures.json`; earlier work is
in twentieth-campaign `papers/HANDOFF.md`.

Root supplied the current graph at
`../root/fu-geng-liu-zhou-citations.json`: Semantic Scholar22/22;
OpenAlex12 reported,13 retrieved;24 merged records. Both providers report
complete pagination and resolve the intended paper. This note screens
three specifically assigned continuations, not all24 records. Root owns
the original target's current-source comparison and Terland screen.

## Dai–Fu–Geng–Liu, quasi-silted graphs

[Official current page](https://arxiv.org/abs/2401.05158) lists **v4**,
June18,2026; earlier versions concerned quasi-tilted rather than the full
quasi-silted class. Fetched current source:
`references/items/arxiv/2401.05158v4/source/2026-6-13.tex`.

- Standing conventions285–289: basic finite-dimensional algebras over an
  algebraically closed field, right modules.
- Definitions452–454 and theorem464–472: quasi-silted is equivalent to
  shod; shod algebras have global dimension at most3.
- Theorem `thm:connected of quasi-silted algebra`,590–592: every
  quasi-silted algebra has connected tau-tilting graph.
- Corollary `cor:reachable-in-face`,623–625: quasi-silted algebras also
  have the reachable-in-face property.
- Proposition `p: B is connected if A is connected when A=B`,674–685:
  quotient connectivity when each quotient chamber contains a source
  chamber and the source graph is connected.
- Theorem `t:connectness preserving under quotient`,735–738: if A is
  g-tame and has connected graph, then every quotient B has connected
  graph. Both conditions on A are hypotheses.
- Corollary `c:connectness of some algebra`,764–772: quotients of
  skew-gentle algebras, tame cluster-tilted algebras, and the stated surface
  2-CY-tilted algebras have connected graphs. The next corollary,783–786,
  includes quotients of tame hereditary algebras.

These are class theorems and conditional quotient criteria. They do not
state that connectivity of A and0 suffices for arbitrary algebras.

## He–Zhou–Zhu, skew-gentle and surface-rigid graphs

[Official current page](https://arxiv.org/abs/2212.10880) lists **v1**,
December21,2022, with no later arXiv revision. Fetched source:
`references/items/arxiv/2212.10880v1/source/arxiv-source.tex`.

- Convention187ff: algebraically closed field; Hom-finite Krull–Schmidt
  categories.
- Definition590–598: the marked surfaces used here have nonempty boundary.
- Definition `def:surf alg`,913–916: surface-rigid algebras are
  endomorphism algebras of rigid objects in these surface categories.
- Definition `def:sg`,1498–1507: skew-gentle presentations use quadratic
  path relations together with special-loop relations epsilon²−epsilon.
  The associated gentle presentation replaces those by epsilon².
- Theorem `thm:sg is end`,1573–1577: skew-gentle algebras are surface-rigid.
- Theorem `thm:connect`,1854–1856, proves the relevant dissection graph
  connected under its connecting-to-boundary hypothesis.
- Corollary `cor:main`,1862–1864, explicitly states connectedness for
  surface-rigid algebras, hence for skew-gentle algebras.

The published version is *Forum of Mathematics, Sigma*13 (2025), e113,
DOI10.1017/fms.2025.49, published July10,2025. The
[publisher's indexed primary page](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/mutation-graph-of-support-tau-tilting-modules-over-a-skewgentle-algebra/DD2EDD034C69DB5EFF3046E09B443105)
retains the surface-rigid/skew-gentle abstract and Definition4.12's same
skew-gentle presentation. Direct full-HTML opening exceeded the browser
content-length limit; no complete version-of-record comparison is claimed.
The current arXiv full source supplies the locators above.

This source does not state the general FGLZ endpoint implication.

## Dai–Fu–Peng, hereditary silting endomorphism algebras

[Official current page](https://arxiv.org/abs/2602.17197) confirms the
locally available **v3**, March11,2026. Source:
`references/items/arxiv/2602.17197v3/source/On_endomorphism_algebras_of_silting_complexes.tex`.

- Introduction299–309 and Theorem `t: introduction_1`: the class E of
  endomorphism algebras of silting complexes in hereditary abelian
  categories is closed under idempotent quotients and corners; so is the
  quasi-silted subclass.
- Theorem `t: introduction_2`,316–323: closure under tau-tilting reduction.
- Theorem `t: introduction_3`,330–339: closure of laura, glued, weakly shod
  and shod classes under idempotent quotients.
- Standing notation347ff allows arbitrary fields and Hom/Ext-finite
  hereditary categories.
- Lemma `l:HR-exceptional`,502–504: an indecomposable rigid object in the
  hereditary category has a division endomorphism algebra. This applies
  to indecomposable summands of a silting complex after shifting.
- Theorem `t: shod and quasisilted`,635–637, gives the shod/quasi-silted
  equivalence over an algebraically closed field.
- The FGLZ reference at293 is to the existing gentle-algebra connectivity
  proof; it does not assert a new general connectivity theorem.

## Comparison with the supplied loops candidate

Fresh supplied the presentation, over an algebraically closed field:
loops x at1 and y at2, arrow g:1→2, relations x⁴=y⁴=xgy=0.
This note takes that presentation as supplied. It does not check the
author's presilting, mutation, endpoint-path, or separation assertions.

Its primitive corners are k[x]/(x⁴) and k[y]/(y⁴). Therefore the candidate
cannot belong to E, or its quasi-silted subclass: the hereditary rigid
endomorphism result above requires division primitive corners. The same
corner observation excludes a realization as a quotient of an algebra in
E, since a quotient of a division primitive corner is division or zero.

The displayed presentation is also not a skew-gentle presentation: its
ordinary nilpotent loops have nonzero squares, and its defining nilpotency
relations have length4 rather than the quadratic loop relations in
Definition `def:sg`. At the level of basic Gabriel presentations, a
nilpotent loop in a finite-dimensional skew-gentle algebra has square zero;
the special idempotent loops instead split vertices. Thus the supplied
length-four nilpotent loops rule out the direct skew-gentle class.

No surface-rigid realization of this candidate, or presentation as a
quotient satisfying the broader g-tame connected-source criterion, has
been supplied or established in this screen. The absence of such a
realization here is not a theorem excluding all such realizations. In
particular, failure to belong to the named quasi-silted/skew-gentle classes
does not prove that its tau-tilting graph is disconnected.

## Fetch manifest and limits

Catalog queries found2401.05158 and2212.10880 absent, and2602.17197v3
already present. Root released the fetch slot; acquisitions were serialized
with the repository `tools/fetch_arxiv.py` helper. Original source hashes:

- `2401.05158v4/original/source.tar.gz`:
  `6c15431cc6ffe3e808c4a1ede288c527335a39708198cbd54164db9d6598253e`.
- `2212.10880v1/original/source.tex.gz`:
  `08d1ee064130c8d1b43512eab2c7781f0f0ee55393612bc58416dec7b2c4b200`.
- At root's separate request, source-only supporting item1410.1403v5
  was fetched, without a mathematical screen by this agent:
  `references/items/arxiv/1410.1403v5/source/arxiv-source.tex`;
  original source SHA256
  `a0d35d42ab6e08d100bbb664b31f8572b73f7030c8a916f309ae1ca9e35a5668`.

The helper updated the shared references catalog as part of these authorized
acquisitions. No mathematical canonical files, experiments, computation
data outputs, or Git state were edited. Source status coverage is bounded;
no priority certification or exhaustive novelty claim is made.
