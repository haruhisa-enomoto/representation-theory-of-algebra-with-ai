# Recent arXiv attributions for recorded questions

Date: 2026-10-01T23:00:25+09:00
Agent: Codex /root

This record assumes familiarity with the repository's named conjectures. It records paper statements and their relation to existing results and questions. Keller's split theorem is a direct match; the delooping papers answer already-recorded questions and report stronger examples; the self-orthogonal tau-tilting paper adds a conditional ambient criterion. Other entries identify restricted results or prevent mistaken attribution.

## Coverage and evidence

The acquisition corpus covers 2025–2026 through 1 October 2026: 7,945 unique arXiv metadata entries from math.RT, math.RA, math.CT and math.KT were screened, with 713 selected and 711 available. Selection included representation theory of finite-dimensional algebras and related dg, exact and triangulated categories, without requiring a conjecture keyword. Existing local references were also searched. Discovery records are in `references/inbox/rep-theory-2025-2026-20261001/`; the local inventory is `references/CATALOG.json`.

All real thread ledgers and claim/question headings were screened for topics. Plausible overlaps below received focused statement, hypothesis, convention and version checks. The coverage table distinguishes these from a metadata-only screen. This is not an exhaustive search of all papers or a forward-citation audit for every claim, and a blank match is not evidence that a problem remains open in the literature.

**Evidence in this update: paper-reported statements; proofs not audited in this session.** Existing `proved/agent`, `proved/literature`, refuted, owner-checked, and finite-computation evidence remains attached to its original source. No proof status is upgraded, prior audit is extended to a revised version, or proof dependency is certified here. The linked statement locators allow a later reader to check applicability. No manuscript, owner direction, or campaign status is changed.

The version-sensitive official pages checked include Keller 2609.35363, semibricks 2511.12198, AR components 2607.24466, Igusa–Todorov ARC 2609.14453, delooping 2609.35849, nonstandard equivalences 2608.09062, relative delooping 2609.39011/2609.36444, Gorenstein symmetry 2608.15974, Darpö–Iyama follow-up 2607.18497, and Pan 2608.06696. Other citations are pinned local versions, not blanket claims to be the latest version. Li's withdrawn [2607.28011v2](https://arxiv.org/abs/2607.28011v2) is not used as a proof source.

<a id="keller"></a>

## Keller singular Hochschild cohomology

Xi–Zhang state the strong canonical-map theorem for every split finite-dimensional algebra over an arbitrary field, including split nonbasic algebras. This covers the split-basic target of `keller-singular-hochschild-proof`, Claim 6, and the result recorded in `homological-implications`, Claim 66. The paper uses left modules and singular cochains of the opposite algebra; retain that convention when translating the right-module campaign statement. The paper reports a resolution of the split-nonbasic boundary too, but gives no general nonsplit descent theorem. Formalization completeness is separate.

The [dedicated attribution note](../../keller-singular-hochschild-proof/notes/2026-10-01-224835-xi-zhang-paper-attribution.md) gives the exact match. The September 5 no-collision search predates this September 28 preprint and cannot support a current novelty assertion.

Sources checked:

- Changchang Xi, Jinbi Zhang, *Keller's conjecture for split finite-dimensional algebras*, [arXiv:2609.35363v1](https://arxiv.org/abs/2609.35363v1). `references/items/arxiv/2609.35363v1/source/sk-2.tex`, 75–81, 103–143: Canonical versus weak formulation, split convention, and main theorem.

<a id="delooping"></a>

## Derived delooping comparisons and counterexamples

Liang Chen's ordinary comparison matches `paper-conjecture-resolutions`, Claim 9: ddell M ≤ sub-ddell M for finite modules over Artin algebras. His eight-dimensional example over any field gives k-sub-ddell = 0 < 1 = k-ddell for every k ≥ 2. It answers the same higher-k question as Claim 10, with a different witness and broader field scope; it is not attribution of our six-dimensional finite-field calculation.

Chen also reports an eleven-dimensional monomial algebra with Findim(A^op)=1<ddell A=dell A=2 and a monomial family with Findim(B_r^op)=1 and ddell B_r=2r+1. Gao–Liu–Xu report another one-point-extension construction with the strict inequality. These answer the same Guo–Igusa equality question as `homological-implications`, Claim 70, but do not identify our fifteen-dimensional witness with theirs. Chen's unbounded gap goes beyond the fixed gap in that claim. The opposite-algebra convention on Findim is essential.

Lam reports failure of tensor additivity of ordinary delooping levels. This is relevant to Claims 71 and 73, but does not refute their specific infinitely-deloopable-factor or torsionless-factor statements.

Sources checked:

- Liang Chen, *Counterexamples and gap phenomena for derived delooping levels*, [arXiv:2609.35849v1](https://arxiv.org/abs/2609.35849v1). `references/items/arxiv/2609.35849v1/source/addf6.tex`, 392–409, 463–489, 1071–1076, 1401–1413: Ordinary comparison, higher-k counterexample, strict and unbounded gaps.
- Hanpeng Gao, Dajun Liu, Ruomu Xu, *Derived Delooping Levels of One-Point Extensions and Finitistic Dimensions*, [arXiv:2609.32744v1](https://arxiv.org/abs/2609.32744v1). `references/items/arxiv/2609.32744v1/source/second_syzygies_one_point_extensions_revised_v2.tex`, 833–844, 1094–1121: One-point-extension dichotomy and concrete classification.
- Ryan Lam, *Tensor Product Does Not Behave Additively on Delooping Level*, [arXiv:2609.39745v1](https://arxiv.org/abs/2609.39745v1). `references/items/arxiv/2609.39745v1/source/main.tex`, 59–78: Tensor nonadditivity statements.

<a id="selftau"></a>

## Self-orthogonal tau-tilting: a matching conditional criterion

**Scope correction:** Gao–Liu–Zhang’s representation-theoretic results assume a finite-dimensional basic algebra over an algebraically closed field (source lines 184–189). The match with Claim 11 below is restricted to that scope; the full Artin-algebra statement is not attributed to this paper. See the [explicit correction](../../self-orthogonal-tau-tilting/notes/2026-10-01-232622-relative-delooping-paper-scope-correction.md).

Gao–Liu–Zhang's relative criterion matches the module-theoretic consequence of `self-orthogonal-tau-tilting`, Claim 11: finite derived delooping inside Fac T of the dual of A/Ann(T) implies that a self-orthogonal tau-tilting module is 1-tilting. Their ambient criterion adds a useful reported bridge: with right A-modules and B=End_A(T), finiteness of 2-ddell_B(DT) suffices; a finite self-Ext range also suffices. This goes beyond the recorded warning that no ambient transport was available. It does not establish that this ambient invariant is always finite, and hence does not settle the universal conjecture.

Xu–Zhang compare relative higher delooping to ordinary higher delooping with a shift from k to k+1; their examples rule out an unshifted comparison in general. They also report tensor-induction and twisted Nakayama applications. These are relevant to the higher-double-Ext and Nakayama programs; no identification with the full higher double-Ext triangle identity is claimed. Left-module records must be translated before applying the paper's right-module conventions.

Sources checked:

- Hanpeng Gao, Dajun Liu, Houjun Zhang, *Relative Derived Delooping Levels and tau-Tilting Modules*, [arXiv:2609.39011v1](https://arxiv.org/abs/2609.39011v1). `references/items/arxiv/2609.39011v1/source/Relative_derived_delooping_tau_tilting_submission_1_.tex`, 1609–1616, 1672–1692: Relative-to-ambient comparison and tilting criteria.
- Mingfei Xu, Xiaojin Zhang, *Relative Suspension and Higher Delooping for Support tau-Tilting Modules*, [arXiv:2609.36444v1](https://arxiv.org/abs/2609.36444v1). `references/items/arxiv/2609.36444v1/source/relative_suspension_and_higher_delooping_level.tex`, 237–242, 290–297, 317–324, 661–696, 868–908: Adjunction, index shift, comparison gaps, tensor induction.

<a id="arc"></a>

## Auslander–Reiten conjecture on specific classes

Xia reports ARC and Tachikawa II for all finite-dimensional quantum complete intersections over arbitrary fields, with the test Ext¹(M,M)=Ext²(M,M)=0 ⇒ M projective. This overlaps `homological-implications`, Claim 164, but does not source its stronger Ext¹-only criterion or its general bicharacter-twist invariance assertion. The paper also treats the eight-dimensional Liu–Schulz algebra.

Zhang–Zhou report ARC for Igusa–Todorov Artin algebras. If a witness has t nonprojective indecomposable summands, their criterion tests self-Ext in degrees 1 through 2t+1 for M with Ext^{>0}(M,A)=0. Their radical-cube-zero paper uses a split finite-dimensional hypothesis and the bound 3s+1, where s is the number of simples. The latter is already attributed in `homological-implications`, Claim 97; it is not a new repository resolution.

These are restricted positive results for AUS-020 and ARS C10. They do not settle general ARC, the Extension Conjecture, or the Auslander–Gorenstein conjecture.

Sources checked:

- Weiheng Xia, *The Auslander-Reiten conjecture for quantum complete intersections*, [arXiv:2609.24007v1](https://arxiv.org/abs/2609.24007v1). `references/items/arxiv/2609.24007v1/source/ARCforqci.tex`, 474–481, 590–592, 605–619: Two-degree criterion, ARC/TC2, Liu–Schulz corollary.
- Xiaojin Zhang, Panyue Zhou, *Igusa-Todorov Algebras and the Auslander-Reiten Conjecture*, [arXiv:2609.14453v2](https://arxiv.org/abs/2609.14453v2). `references/items/arxiv/2609.14453v2/source/igusa_todorov_arc-revised.tex`, 373–402: Igusa–Todorov finite self-Ext test.
- Xiaojin Zhang, Panyue Zhou, *The Auslander-Reiten Conjecture for Algebras with Radical Cube Zero*, [arXiv:2609.08679v1](https://arxiv.org/abs/2609.08679v1). `references/items/arxiv/2609.08679v1/source/ARCfor-radical-cube-zero-algebras.tex`, 141–154: Split radical-cube-zero main theorem; existing source attribution in Claim 97.

<a id="periodicity"></a>

## Periodicity counterexample on arXiv

Enomoto's preprint reports a 36-dimensional algebra whose simple right modules have period four, while the algebra is twisted periodic and not periodic. The stated field is algebraically closed and contains an element of infinite multiplicative order. This matches the resolved target in `periodicity-conjecture-proof`, Claim 7, and FDA23-017. It is a public paper attribution for the recorded result, not evidence that every field admits this counterexample. No authorship, priority or independence inference is made from the local chronology.

Sources checked:

- Haruhisa Enomoto, *A counterexample to the periodicity conjecture for finite-dimensional algebras*, [arXiv:2609.09732v1](https://arxiv.org/abs/2609.09732v1). `references/items/arxiv/2609.09732v1/source/main.tex`, 99–106, 709–716: Main theorem and field hypothesis.

<a id="cartan"></a>

## Representation-finite Cartan determinant theorem

Enomoto states det C(A)=1 for every representation-finite finite-dimensional algebra A of finite global dimension over an algebraically closed field, in all characteristics. This covers the characteristic-not-two mathematical scope of the Cartan formalization thread. It also gives the endomorphism-algebra statement under the paper's standardness/characteristic hypotheses.

The currently allocated two-simple, global-dimension-four problem does not assume representation finiteness. Therefore the preprint is not a resolution of that entire allocation, of general FDA23-028, or of general ARS C6. Nor does a paper establish the completion of a Lean formalization.

Sources checked:

- Haruhisa Enomoto, *The Cartan determinant conjecture for representation-finite algebras*, [arXiv:2608.23132v1](https://arxiv.org/abs/2608.23132v1). `references/items/arxiv/2608.23132v1/source/main.tex`, 79–85, 278–287, 408–436: Main theorem and endomorphism-algebra scope.

<a id="brickchain"></a>

## Ringel and Pavón questions in the brick-chain paper

Enomoto's v2 paper records finiteness of the values of the torsion radical on a fixed module, finiteness of brick-chain filtrations, and the bound 2^(d²) for a d-dimensional module. It also reports a tau-tilting-finite multinomial bound and super-factorial growth over the three-arrow Kronecker algebra over an algebraically closed field. These are direct paper attributions for the Ringel/Pavón questions and results owned by `ringel-brick-chain-filtrations`. The earlier paper-review thread concerns a frozen older manuscript; its review verdict does not automatically cover this enlarged v2 paper.

Sources checked:

- Haruhisa Enomoto, *Finiteness and growth of brick chain filtrations*, [arXiv:2609.10217v2](https://arxiv.org/abs/2609.10217v2). `references/items/arxiv/2609.10217v2/source/main.tex`, 464–475, 571–574, 691–697, 1808–1832: Torsion radicals, finiteness, uniform bound, and growth theorem.

<a id="equivalences"></a>

## Global homological equivalences are now in a paper

Enomoto–Marczinzik v2 reports the global equivalence of ARC, GNC, NC, TC1 and TC2 over each fixed commutative artinian base ring. Over a fixed field it also equates universal NC with the asserted derived invariance of NC. These match the implication work in `homological-implications`, especially Claims 181 and 182, and the Tachikawa-I reduction.

Use v2's expanded title and two-author attribution, not v1's title and sole-author metadata. These are global equivalences, not fixed-algebra equivalences and not proofs that any of the universal conjectures is true. The parked Tachikawa-I campaign stays parked and unresolved.

Sources checked:

- Haruhisa Enomoto, Rene Marczinzik, *On the homological conjectures for Artin algebras*, [arXiv:2609.19172v2](https://arxiv.org/abs/2609.19172v2). `references/items/arxiv/2609.19172v2/source/main.tex`, 136–143, 172–182, 229–238: Meaning of global implication and both main theorems.

<a id="bricks"></a>

## Brick finiteness: partial theorem and a revised claim

Mousavand–Paquette prove the second brick–Brauer–Thrall conclusion for E-infinite algebras over algebraically closed fields. This is already attributed in `brick-conjectures`, Claim 53, and its September 28 status record. It is not a proof for every brick-infinite algebra.

Nasr-Isfahani's 2511.12198v1 claimed a solution of Enomoto's semibrick conjecture; that claim must not be imported from the cached abstract. The current v3 restores the conjecture as open and states equivalent criteria. This agrees with the existing correction in `brick-semibrick-bicompact`, Claim 1. Keep the v1 original for provenance but cite v3 for the current position. No upgrade of the general semibrick or brick-BT target follows.

Sources checked:

- Kaveh Mousavand, Charles Paquette, *A Proof of the Second brick-Brauer-Thrall Conjecture for E-infinite algebras*, [arXiv:2609.31417v1](https://arxiv.org/abs/2609.31417v1). `references/items/arxiv/2609.31417v1/source/ArxiV_Sept2026_1_.tex`, 139–142: E-infinite theorem.
- Alireza Nasr-Isfahani, *Semibricks and Brick-finite algebras*, [arXiv:2511.12198v3](https://arxiv.org/abs/2511.12198v3). `references/items/arxiv/2511.12198v3/source/Semibricks_and_Brick-finite_algebras.tex`, 149–153, 440–443, 532–547, 569–583: Open conjecture and equivalent conditions.

<a id="arcomponents"></a>

## Infinitely many Auslander–Reiten components

Chang–Tang v2 states that a representation-infinite finite-dimensional algebra over a perfect field has infinitely many Auslander–Reiten components. This updates the version pointer for the restricted positive answer to ARS C3 (and the corresponding C2 boundary). The same source still states the full Artin-algebra assertion as a conjecture. Neither an arbitrary-Artin resolution nor a resolution of FDA23-061's distinct AR-orbit-growth question follows.

Sources checked:

- Wen Chang, Quanyu Tang, *Infinitely many components in Auslander-Reiten quivers of representation-infinite algebras over perfect fields*, [arXiv:2607.24466v2](https://arxiv.org/abs/2607.24466v2). `references/items/arxiv/2607.24466v2/source/C3-perfect-field-v7.tex`, 153–164: Full conjecture contrasted with perfect-field theorem.

<a id="gorenstein"></a>

## Gorenstein symmetry and virtual Gorensteinness

Li's 2607.28011v2 is withdrawn for an error in the proof. The official version history corroborates the need to preserve the existing negative v1 review; it is not a resolution of Gorenstein symmetry.

Shen's v2 theorem proves symmetry of finite self-injective dimension for module-finite algebras over a commutative Noetherian ring satisfying the Auslander condition. This is a restricted positive source, not a proof for every finite-dimensional algebra or every algebra with one self-injective dimension equal to two.

Li's different paper, 2608.10049v3, reports that virtually Gorenstein Artin algebras are weakly Gorenstein, including the stated infinitely generated module scope. This does not refute the separate weak-Gorenstein-symmetry counterexample, which is not asserted to be virtually Gorenstein. Existing counterexamples to other conjectures in older versions of that paper are not erased by citing its main theorem.

Sources checked:

- Dawei Shen, *Symmetry of self-injective dimensions under the Auslander condition*, [arXiv:2608.15974v2](https://arxiv.org/abs/2608.15974v2). `references/items/arxiv/2608.15974v2/source/selfinjective_dimension_symmetry_revised.tex`, 173–177: Symmetry theorem with Auslander-condition hypothesis.
- Weiqing Li, *Virtually Gorenstein Artin algebras are weakly Gorenstein*, [arXiv:2608.10049v3](https://arxiv.org/abs/2608.10049v3). `references/items/arxiv/2608.10049v3/source/2026-6.tex`, 182–184: Virtually Gorenstein main theorem.

<a id="armap"></a>

## Auslander–Reiten bijection and Coxeter revision

Klász–Kleinau–Marczinzik–Marquardt v2 retains the Auslander–Reiten-bijection characterization of Auslander–Gorenstein algebras already audited in v1. Its additional Coxeter/Bruhat theorem assumes a naturally labelled algebra satisfying property ⊛. That assumption must be checked before using the result for the bounded-poset converse; this pass does not declare that entire target settled. The finite-lattice Auslander–Gorenstein ⇒ distributive theorem is also retained.

Record the new version without transferring the v1 proof audit to v2 or initiating a revision audit.

Sources checked:

- Viktória Klász, Markus Kleinau, René Marczinzik, Judith Marquardt, *A new characterisation of Auslander-Gorenstein algebras*, [arXiv:2608.03856v2](https://arxiv.org/abs/2608.03856v2). `references/items/arxiv/2608.03856v2/source/mainfileversion2.tex`, 218–250: AR characterization, conditional Bruhat converse, and lattice theorem.

<a id="purity"></a>

## Pure injective coresolutions: source conjectures still distinguished

Gottesman–Klász–Kleinau–Marczinzik v2 classifies pure minimal injective coresolutions within distributive lattices: the lattice must be the ideal lattice of an upward-linear poset. It still asks whether purity plus finite global dimension forces Auslander regularity, and still states purity ⇒ distributivity for lattice incidence algebras as a conjecture.

Thus this version is a source for the targets, not a later paper proving the agent result in `pure-injective-lattice-distributivity` or settling the parked general `pure-coresolution-auslander-regularity` question. The existing agent proof retains its provenance. The AR-bijection paper's Auslander–Gorenstein hypothesis is not interchangeable with purity.

Sources checked:

- Tal Gottesman, Viktória Klász, Markus Kleinau, René Marczinzik, *Pure minimal injective resolutions and perfect modules for lattices*, [arXiv:2511.03385v2](https://arxiv.org/abs/2511.03385v2). `references/items/arxiv/2511.03385v2/source/main.tex`, 224–241, 468–477: Restricted classification and the two still-posed targets.

<a id="tilting"></a>

## Tilting-completion counterexamples: version update

Chang–Tang v2 states full-rank and almost-full-rank pretilting counterexamples over finite-dimensional basic connected quasi-hereditary complex algebras, and a nonfaithful full-rank self-orthogonal finite-projective-dimension module. These retain the paper-reported conclusions already recorded from v1 about tilting completion, self-orthogonal Wakamatsu tilting, and self-orthogonal faithfulness.

The source does not add the tau-tilting hypothesis needed to refute the self-orthogonal tau-tilting conjecture. The existing v1 audit remains version-specific; this is a statement and attribution update only.

Sources checked:

- Wen Chang, Quanyu Tang, *Tilting Completion and Full-Rank Self-Orthogonal Modules*, [arXiv:2608.20722v2](https://arxiv.org/abs/2608.20722v2). `references/items/arxiv/2608.20722v2/source/Tilting-completion-self-orthogonal.tex`, 239–245, 278–293, 306–313: Three counterexample statements.

<a id="hochschild"></a>

## A symmetric Snashall–Solberg counterexample

Wang–Zhou report that the trivial extension of the Xu–Snashall algebra has Hochschild cohomology modulo nilpotents that is not finitely generated, over a field of arbitrary characteristic. This strengthens the algebra class of the already-refuted Snashall–Solberg assertion in `homological-implications`, Claim 43, to a symmetric example. It is a different conjecture from Han's homology-vanishing conjecture and from Keller's singular-cochain comparison.

Sources checked:

- Kai Wang, Guodong Zhou, *A Symmetric Counterexample to the Snashall-Solberg Conjecture*, [arXiv:2608.17706v1](https://arxiv.org/abs/2608.17706v1). `references/items/arxiv/2608.17706v1/source/Counterexample.tex`, 106–112: Symmetric counterexample theorem.

<a id="dg"></a>

## Exact dg structures and extriangulated quotients

Ogawa classifies exact dg structures on a connective additive idempotent-complete dg category by bi-Serre subcategories. This supplies a relevant exact-dg classification source for ENO-022 and the exact/extriangulated threads, but does not assert that every extriangulated category has a dg enhancement or embeds in a triangulated category.

Zhang–Zhou characterize two-sided maximal n-orthogonality of a strongly functorially finite n-rigid subcategory by nilpotence of the canonical suspension/loop on its quotient. This is a restricted recognition theorem, not general triangulated realization or a complete answer to intrinsic CE/silting recognition.

Sources checked:

- Yasuaki Ogawa, *Exact dg structures are classified intrinsically by bi-Serre subcategories*, [arXiv:2609.25583v1](https://arxiv.org/abs/2609.25583v1). `references/items/arxiv/2609.25583v1/source/arXiv.tex`, 330–341, 368–380: Exact-dg classification.
- Yixia Zhang, Panyue Zhou, *Higher orthogonality and truncation in canonical pretriangulated quotients*, [arXiv:2609.34289v1](https://arxiv.org/abs/2609.34289v1). `references/items/arxiv/2609.34289v1/source/9.28_Extriangulated_Truncation_Stability.tex`, 139–183, 217–221: Quotient recognition and sharp nilpotence.

<a id="dg-boundary"></a>

## Proper dg cogeneration is a different Keller question

Hu–Shende–Wang exhibit a finite-dimensional proper dg algebra that does not cogenerate its derived category. The source concerns a different Keller conjecture from the singular Hochschild conjecture. Its dg counterexample does not itself refute injective generation for ordinary finite-dimensional algebras, nor supply the ordinary-algebra realization missing from the phantom campaign. This is a useful scope boundary for `homological-implications`, Claim 13.

Sources checked:

- Mingyuan Hu, Vivek Shende, Dinglong Wang, *A proper dg algebra which does not cogenerate*, [arXiv:2609.34193v1](https://arxiv.org/abs/2609.34193v1). `references/items/arxiv/2609.34193v1/source/main.tex`, 128–130, 1216–1230: Ordinary-algebra conjecture and proper-dg counterexample.

<a id="derived-boundaries"></a>

## Derived-equivalence and tilting questions with similar names

Hu–Xi–Zhang report nonstandard derived equivalences; Jinbi Zhang reports examples over every field using truncated polynomial algebras with an exponent at least seven. These concern whether a given triangle equivalence is standard. They do not refute the existence of a standard equivalence between derived-equivalent algebras, and must not be substituted for Sauter's Strong Rickard or Rickard-Lemma assertions in `homological-implications`, Claims 184 and 185.

He–Zhou answer Yang's presentation-functor Question 3.15 negatively via a silting presentation of a tilting object that is not a tilting complex. This is adjacent to CE/silting recognition, not automatically a counterexample to each recorded recognition criterion.

Sources checked:

- Wei Hu, Changchang Xi, Jin Zhang, *Rickard's question on standard derived equivalences*, [arXiv:2608.09062v2](https://arxiv.org/abs/2608.09062v2). `references/items/arxiv/2608.09062v2/source/arX-hxz-2060902.tex`, 232–256: Rickard question and nonstandard-equivalence theorem.
- Jinbi Zhang, *Non-standard derived equivalences over arbitrary fields*, [arXiv:2608.15031v1](https://arxiv.org/abs/2608.15031v1). `references/items/arxiv/2608.15031v1/source/rqn.tex`, 141–157: Arbitrary-field examples.
- Jing He, Panyue Zhou, *A negative answer to a question on tilting objects and two-term complexes*, [arXiv:2609.02023v1](https://arxiv.org/abs/2609.02023v1). `references/items/arxiv/2609.02023v1/source/tilting-silting.tex`, 135–166: Yang question and counterexample.

<a id="xing"></a>

## Xing: newer invariants, not unrestricted derived closure

Xing's September preprint lifts compatible A-infinity structures through prescribed covers and proves derived equivalence for admissible fractional Brauer graph algebras with equivalent geometric data. Its lifting theorem assumes a compatible group grading. It does not state that every algebra derived equivalent to a biserial fractional Brauer graph algebra belongs to that class. Thus it is relevant new literature for the existing Xing campaign and Claim 42, without settling the unrestricted descent/ascent boundary.

Sources checked:

- Bohan Xing, *Lifting A_ -structures through coverings with applications to fractional Brauer graph algebras*, [arXiv:2609.27660v1](https://arxiv.org/abs/2609.27660v1). `references/items/arxiv/2609.27660v1/source/main-260920.tex`, 36–58, 81–115: Compatible covering lift, geometric equivalence, and remaining conjecture.

<a id="op"></a>

## Quotient–submodule equidistribution preprint

Enomoto v2 is the public paper for the quotient–submodule equidistribution work. It explicitly leaves the universal equality of the two size-generating polynomials as a conjecture. Its stated positive cases include Nakayama, radical-square-zero and representation-directed algebras, and the five smallest/largest sizes. Those results do not automatically settle the general gentle, incidence, or representation-infinite programs. This is paper attribution for the established OP work, not an audit of the paper or its formalization.

Sources checked:

- Haruhisa Enomoto, *An equidistribution conjecture for quotient-closed and submodule-closed subcategories*, [arXiv:2608.18024v2](https://arxiv.org/abs/2608.18024v2). `references/items/arxiv/2608.18024v2/source/main.tex`, 164–172: Universal conjecture; positive cases listed in the abstract and introduction.

<a id="near-misses"></a>

## Other screened papers that must not be misattributed

Kringeland's non-orbit 3-representation-finite symmetric examples answer Darpö–Iyama Question 6.3 in characteristic zero. The repository's `paper-conjecture-resolutions`, Claim 27, instead refutes their Conjecture 6.2 about the number of possible d. These are different targets; no matching attribution to Claim 27 is made.

The magnitude paper 2607.07555v1 is the original Børve–Horiatakis–Kalck conjecture source, not a new paper proving our magnitude result. Marczinzik's 2511.21785v1 answers the 2-reflexive-versus-reflexive question, not the reflexive-category lattice-finiteness question. Schlegel's 2507.22192v1 concerns constructible subcategories and relative Brauer–Thrall statements; it is not an attribution of the repository's entire BT-II or no-gap proof. Pan's 2608.06696v2 was additionally fetched with a pinned version; its rational-Dyck derived-equivalence theorem does not settle OP equidistribution or arbitrary extriangulated realization.

These distinctions are recorded because title/keyword matching alone produced plausible but incorrect matches. No new campaign targets are created from them.

Sources checked:

- Tor Kringeland, *Cyclic covers and non-orbit 3-representation-finite symmetric algebras*, [arXiv:2607.18497v1](https://arxiv.org/abs/2607.18497v1). `references/items/arxiv/2607.18497v1/source/main.tex`, 84–101, 121–126: Question 6.3 and characteristic-zero main theorem.
- Erlend D. Børve, Daniel Horiatakis, Martin Kalck, *Magnitude of module categories*, [arXiv:2607.07555v1](https://arxiv.org/abs/2607.07555v1). `references/items/arxiv/2607.07555v1/source/magnitude.tex`, abstract/introduction: Original conjecture source; existing thread attribution.
- René Marczinzik, *On a question of Auslander and Bridger on 2-reflexive modules*, [arXiv:2511.21785v1](https://arxiv.org/abs/2511.21785v1). `references/items/arxiv/2511.21785v1/source/main.tex`, abstract/introduction: 2-reflexive question.
- Kevin Schlegel, With an appendix by Andres Fernandez Herrero, *Constructible Subcategories and Unbounded Representation Type*, [arXiv:2507.22192v1](https://arxiv.org/abs/2507.22192v1). `references/items/arxiv/2507.22192v1/source/main.tex`, abstract/introduction: Constructible-subcategory scope.
- Shengyong Pan, *Relative interval tilting, higher Auslander staircase corners and rational Dyck posets*, [arXiv:2608.06696v2](https://arxiv.org/abs/2608.06696v2). `references/items/arxiv/2608.06696v2/source/New-revised-5.tex`, 97–122, 159–188: Rational-Dyck scope.

## Thread coverage

“No new exact attribution” below describes this bounded screen, not the state of the literature. The tutorial thread is excluded.

| Thread | Result of this pass |
|---|---|
| [ar-map-characterization-paper-review](../../ar-map-characterization-paper-review/LEDGER.md) | [armap](#armap) |
| [ar-map-counterexample](../../ar-map-counterexample/LEDGER.md) | [armap](#armap) |
| [auslander-questions](../../auslander-questions/LEDGER.md) | [arc](#arc); [equivalences](#equivalences) |
| [auslander-reiten-smalo-book-problems](../../auslander-reiten-smalo-book-problems/LEDGER.md) | [arc](#arc); [cartan](#cartan); [equivalences](#equivalences); [bricks](#bricks); [arcomponents](#arcomponents) |
| [beligiannis-nakayama-audit](../../beligiannis-nakayama-audit/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [bgrs-standardness](../../bgrs-standardness/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [bh-campaign](../../bh-campaign/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [boehmler-marczinzik-counterexample-campaign](../../boehmler-marczinzik-counterexample-campaign/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [bounded-endomorphism-rings](../../bounded-endomorphism-rings/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [bounded-poset-coxeter-converse](../../bounded-poset-coxeter-converse/LEDGER.md) | [armap](#armap); [purity](#purity) |
| [boundedness-counterexample](../../boundedness-counterexample/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [boundedness-counterexample-claude](../../boundedness-counterexample-claude/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [brauer-thrall-ii-simpler-proof](../../brauer-thrall-ii-simpler-proof/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| brick-chain-filtration-finiteness-paper-review | [brickchain](#brickchain) |
| [brick-conjectures](../../brick-conjectures/LEDGER.md) | [bricks](#bricks) |
| [brick-semibrick-bicompact](../../brick-semibrick-bicompact/LEDGER.md) | [bricks](#bricks) |
| [cartan-determinant-counterexample](../../cartan-determinant-counterexample/LEDGER.md) | [cartan](#cartan) |
| cartan-determinant-formalization | [cartan](#cartan) |
| [cartan-determinant-proof](../../cartan-determinant-proof/LEDGER.md) | [cartan](#cartan) |
| ce-ke-t-structures | [dg](#dg); [derived-boundaries](#derived-boundaries) |
| [enomoto-questions](../../enomoto-questions/LEDGER.md) | [bricks](#bricks); [tilting](#tilting); [dg](#dg) |
| [enumeration](../../enumeration/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [extension-closed-subcategories](../../extension-closed-subcategories/LEDGER.md) | [dg](#dg) |
| [extension-conjecture-proof](../../extension-conjecture-proof/LEDGER.md) | [arc](#arc) |
| [extriangulated-triangulated-embedding](../../extriangulated-triangulated-embedding/LEDGER.md) | [dg](#dg) |
| [fac-minimal-polynomial](../../fac-minimal-polynomial/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [faithful-coefficient](../../faithful-coefficient/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [fd-atlas-problem-resolution](../../fd-atlas-problem-resolution/LEDGER.md) | [periodicity](#periodicity); [cartan](#cartan); [equivalences](#equivalences); [arcomponents](#arcomponents); [tilting](#tilting) |
| [finite-stage-auslander-gorenstein-proof](../../finite-stage-auslander-gorenstein-proof/LEDGER.md) | [arc](#arc); [gorenstein](#gorenstein) |
| [finite-waist-type](../../finite-waist-type/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| fontaine-plamondon-lemma-3-3-audit | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [g-fan-classification](../../g-fan-classification/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [g-fan-rank-three-realization](../../g-fan-rank-three-realization/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [gentle-op](../../gentle-op/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [gorenstein-symmetry-counterexample](../../gorenstein-symmetry-counterexample/LEDGER.md) | [gorenstein](#gorenstein) |
| [gorenstein-symmetry-paper-review](../../gorenstein-symmetry-paper-review/LEDGER.md) | [gorenstein](#gorenstein) |
| [gorenstein-symmetry-proof](../../gorenstein-symmetry-proof/LEDGER.md) | [gorenstein](#gorenstein) |
| [grothendieck-monoid-cancellation](../../grothendieck-monoid-cancellation/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [han-counterexample-paper-review](../../han-counterexample-paper-review/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [higher-double-ext-duality](../../higher-double-ext-duality/LEDGER.md) | [delooping](#delooping); [selftau](#selftau) |
| [homological-conjecture-proof-campaign](../../homological-conjecture-proof-campaign/LEDGER.md) | [keller](#keller); [selftau](#selftau) |
| [homological-conjecture-proof-campaign-claude](../../homological-conjecture-proof-campaign-claude/LEDGER.md) | [keller](#keller) |
| [homological-implications](../../homological-implications/LEDGER.md) | [keller](#keller); [delooping](#delooping); [selftau](#selftau); [arc](#arc); [periodicity](#periodicity); [cartan](#cartan); [equivalences](#equivalences); [arcomponents](#arcomponents); [gorenstein](#gorenstein); [armap](#armap); [tilting](#tilting); [hochschild](#hochschild); [dg-boundary](#dg-boundary); [derived-boundaries](#derived-boundaries) |
| [image-closed](../../image-closed/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [incidence-op](../../incidence-op/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| keller-singular-hochschild-formalization | [keller](#keller) |
| keller-singular-hochschild-paper-review | [keller](#keller) |
| [keller-singular-hochschild-proof](../../keller-singular-hochschild-proof/LEDGER.md) | [keller](#keller) |
| [large-indecomposable-modules](../../large-indecomposable-modules/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [linear-nakayama-enumeration](../../linear-nakayama-enumeration/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| linear-nakayama-enumeration-paper-review | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| magnitude-conjecture-formalization | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [magnitude-module-categories](../../magnitude-module-categories/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [multiplicative-basis-away-from-two](../../multiplicative-basis-away-from-two/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| multiplicative-basis-away-from-two-formalization | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [multiplicative-basis-characteristic-two](../../multiplicative-basis-characteristic-two/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [multiplicative-basis-conceptual-proof](../../multiplicative-basis-conceptual-proof/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [nakayama-algebras](../../nakayama-algebras/LEDGER.md) | [selftau](#selftau) |
| [no-gap-indecomposable-lengths](../../no-gap-indecomposable-lengths/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [normalization-form-refactor](../../normalization-form-refactor/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [normalization-form-theory](../../normalization-form-theory/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [odd-ext-nakayama](../../odd-ext-nakayama/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| op-conjecture-formalization | [op](#op) |
| op-conjecture-paper | [op](#op) |
| [op-invariance](../../op-invariance/LEDGER.md) | [op](#op) |
| [paper-conjecture-resolutions](../../paper-conjecture-resolutions/LEDGER.md) | [delooping](#delooping); [brickchain](#brickchain); [xing](#xing); [near-misses](#near-misses) |
| [periodicity-conjecture-proof](../../periodicity-conjecture-proof/LEDGER.md) | [periodicity](#periodicity) |
| [phantom-counterexample](../../phantom-counterexample/LEDGER.md) | [dg-boundary](#dg-boundary) |
| [pretorsion-partner](../../pretorsion-partner/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [pretriangulated-counterexample-paper-review](../../pretriangulated-counterexample-paper-review/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [proj-inj](../../proj-inj/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [pure-coresolution-auslander-regularity](../../pure-coresolution-auslander-regularity/LEDGER.md) | [purity](#purity) |
| [pure-injective-lattice-distributivity](../../pure-injective-lattice-distributivity/LEDGER.md) | [purity](#purity) |
| [qh-bridge](../../qh-bridge/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [reflexive-categories](../../reflexive-categories/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [reflexive-lattice-finiteness-claude](../../reflexive-lattice-finiteness-claude/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [relative-program](../../relative-program/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [rep-infinite-op](../../rep-infinite-op/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [residual-cambrian](../../residual-cambrian/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [result-audit](../../result-audit/LEDGER.md) | Review infrastructure; no mathematical proof audit performed. |
| [ringel-brick-chain-filtrations](../../ringel-brick-chain-filtrations/LEDGER.md) | [brickchain](#brickchain) |
| [ringel-zhang-computation](../../ringel-zhang-computation/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [self-orthogonal-tau-tilting](../../self-orthogonal-tau-tilting/LEDGER.md) | [selftau](#selftau); [tilting](#tilting) |
| [stable-simple-rank](../../stable-simple-rank/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [syzygy-dynamics-counterexamples](../../syzygy-dynamics-counterexamples/LEDGER.md) | [delooping](#delooping); [tilting](#tilting) |
| [tachikawa-i-proof](../../tachikawa-i-proof/LEDGER.md) | [equivalences](#equivalences) |
| [tau-hochschild](../../tau-hochschild/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [tau-hochschild-derived-invariance](../../tau-hochschild-derived-invariance/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [td-interpolation](../../td-interpolation/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [terminal-ideas-campaign](../../terminal-ideas-campaign/LEDGER.md) | [armap](#armap); [purity](#purity) |
| [tilting-completion-paper-review](../../tilting-completion-paper-review/LEDGER.md) | [tilting](#tilting) |
| [trace-top-peck](../../trace-top-peck/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [two-geometries](../../two-geometries/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [type-a-pretorsion-combinatorics](../../type-a-pretorsion-combinatorics/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [weak-gorenstein-symmetry-counterexample](../../weak-gorenstein-symmetry-counterexample/LEDGER.md) | [gorenstein](#gorenstein) |
| [wide-sperner](../../wide-sperner/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [yamdom-counterexample](../../yamdom-counterexample/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |
| [zfc-independence](../../zfc-independence/LEDGER.md) | Metadata/topic screen only; no new exact attribution promoted in this pass. |

## Canonical implications

Affected ledgers link to the relevant statement comparison. Claim evidence receives attribution pointers only where the exact overlap is identified; the original statements, evidence statuses and witness provenance are retained. In particular, the Keller split-nonbasic theorem is now paper-reported, the relative-to-ambient tau-tilting criterion has a paper source, and earlier no-collision searches must be read at their recorded dates. Neither global equivalences nor nearby restricted theorems are universal resolutions.

Acquisition artifacts remain in ignored `references/`. The machine-readable attribution and coverage record is `data/homological-implications/literature-attributions-2026-10-01.json`.

Catalog identity corrections made during attribution: Li’s v3 author list excludes affiliation fragments; DOI fields accidentally extracted from cited references were cleared for 2609.10217v2, 2609.36444v1 and 2608.06696v2. Originals were preserved.
