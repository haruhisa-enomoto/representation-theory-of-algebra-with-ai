# Source guide for conjectures around bricks

Date: 2026-09-06T17:50:26+09:00
Agent: codex

Locators below refer to the exact locally held arXiv source versions.
The arXiv landing pages were checked on 2026-09-06 for the principal
current-status sources. Bibliographic availability is not a proof audit;
the statements, conventions, and indicated implications were read.

## MOUSAVAND-PUBLIC

Kaveh Mousavand's [research page](https://kaveh-mousavand.github.io/research.html),
[Brick Lodge](https://kaveh-mousavand.github.io/brick-lodge.html),
[conjectures](https://kaveh-mousavand.github.io/open-conjectures.html), and
[questions](https://kaveh-mousavand.github.io/open-questions.html), accessed
October 4, 2026. The [research statement](https://kaveh-mousavand.github.io/assets/docs/research-statement.pdf)
gives the Hom-orthogonal conjecture on page 5 and spread-directed posets
on page 6. The Mousavand–Paquette
[distribution announcement](https://kaveh-mousavand.github.io/assets/docs/extended-abstract-distribution-of-bricks.pdf)
gives minimal-algebra classification problems on pages 8–9.
Original PDFs: `references/inbox/mousavand-public-2026-10-04/`;
managed text derivatives: `references/derived/text/mousavand-research-statement-2026-10-04.txt`
and `mousavand-distribution-of-bricks-2026-10-04.txt`, with matching metadata.

The [current conjecture page](https://kaveh-mousavand.github.io/brick-lodge/open-conjectures.html) was checked on November 22, 2026. Its eight numbered statements, including the three clauses of item 7, are mapped to the repository findings in the [numbered comparison](MOUSAVAND-QUESTIONS.md#the-eight-brick-lodge-conjectures). The local HTML snapshot has SHA-256 `398cdcd44366f907078efec4d3d594f64b03cf65556626a31f0ebb3c8925766b`.

The [question inventory](MOUSAVAND-QUESTIONS.md) matches these to existing
records and records additions. The actual
[MathOverflow post](https://mathoverflow.net/questions/513923/infinite-semibrick-consisting-of-rigid-modules)
asks for existence of an algebra with an infinite rigid semibrick, followed
by necessity of wildness; the Lodge's universal paraphrase is inaccurate.
The research statement's dated narrative and the Lodge's explanatory
paragraphs are not used to replace checked theorem scopes.

## M-NONDISTRIBUTIVE

Kaveh Mousavand, *Tau-Tilting Finiteness of Non-distributive Algebras and
their Module Varieties*, [arXiv:1910.02251v1](https://arxiv.org/abs/1910.02251v1).
Local source: `references/items/arxiv/1910.02251v1/source/main.tex`.
Conjecture 6.6 at TeX lines 1172–1180 separates dense-orbit brick-finiteness
from second brick BT. Field conventions: 262 and 1081; dense orbit and
Schur-representation-finiteness definitions: 521. Checked October 4.

## M-BISERIAL

Kaveh Mousavand, *Tau-tilting finiteness of biserial algebras*,
[arXiv:1904.11514v1](https://arxiv.org/abs/1904.11514v1).
Local source: `references/items/arxiv/1904.11514v1/source/arxiv-source.tex`.
TeX lines 2294–2300 pose fixed-rank enumeration questions for minimal
representation-infinite and minimal tau-tilting infinite special biserial
algebras. The arbitrary-field scope for special biserial algebras is
explicit at 340–341. Checked October 4.

## MP-MINIMAL

Kaveh Mousavand and Charles Paquette, *Minimal (tau-)tilting infinite algebras*,
[arXiv:2103.12700v2](https://arxiv.org/abs/2103.12700v2).
Local extensionless TeX source:
`references/items/arxiv/2103.12700v2/source/Minimal_tau_tilting_infinite_algebras_Version_2`.
Lines 738–744 separate the unfaithful-brick theorem from the question
whether non-distributivity forces infinitely many unfaithful bricks under
minimality. The latter and the non-distributive classification objective
are included in the October 4 inventory.

## MP-GEOMETRY

Kaveh Mousavand and Charles Paquette, *Geometric interactions between bricks
and tau-rigidity*, [arXiv:2311.14863v3](https://arxiv.org/abs/2311.14863v3).
Local source: `references/items/arxiv/2311.14863v3/source/Third_Version__Dec_2025_.tex`.
TeX lines 892–893 ask for a linear endomorphism bound over minimal
brick-infinite algebras. Line 888, with the Omega_3 example of
MP-E-INFINITE, [already refutes it](notes/2026-10-04-161608-linear-endomorphism-bound-follows-from-the-literature.md);
[brick-semibrick-bicompact:64](../brick-semibrick-bicompact/CLAIMS.md#64-positive-euler-minima-and-quadratic-endomorphism-growth-occur-under-brick-infinitude) add an explicit faithful family.
Lines 1008–1027 define and ask the two-out-of-three component equality
question. The October 4 inventory separates their current statuses.

## AIMP-INFINITE

Sota Asai, Osamu Iyama, Kaveh Mousavand and Charles Paquette,
*Left modularity and extremality for (some) infinite lattices*,
[arXiv:2604.20947v1](https://arxiv.org/abs/2604.20947v1).
Local source: `references/items/arxiv/2604.20947v1/source/Left_modularity_and_extremality_for__some__infinite_lattices__April,_22,_2026_.tex`.
The Remark–Question at TeX lines 1284–1304 asks for 2^|k| maximal
chains of size |k| made of left modular elements in tors A, for
brick-directed brick-infinite A. Checked October 4; this is a
module-category question rather than an arbitrary-lattice target.

## MP-E-INFINITE

Kaveh Mousavand and Charles Paquette, *A Proof of the Second
brick-Brauer-Thrall Conjecture for E-infinite algebras*,
[arXiv:2609.31417v1](https://arxiv.org/abs/2609.31417v1), submitted
September 25, 2026. Version 1 was current on September 28. Local source:
`references/items/arxiv/2609.31417v1/source/ArxiV_Sept2026_1_.tex`.
Lines 87--128 fix algebraically closed fields, left modules, the stability
sign and E-finiteness. Lines 252--355 give the incidence lemma and stable
minimum-image construction; 363--411 prove the component theorem and
Theorems A and B. Lines 166--205 state Corollaries C--F; 416--442 give
the Omega_3 example.

The [proof audit](notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
accepts the main results in arbitrary characteristic, supplies omitted
justifications, and corrects the missing tau-regular qualifier at line 361.
[Claims 4--5](CLAIMS.md#4-minimum-images-of-maps-to-the-auslander--reiten-translate-are-stable-bricks)
record the literature results. E-tameness is no longer needed for a missing
integral g-vector to yield an infinite stable brick family. Demonet and
stable second brick BT are equivalent but remain open in full generality.
The example corroborates
[brick-semibrick-bicompact:64](../brick-semibrick-bicompact/CLAIMS.md#64-positive-euler-minima-and-quadratic-endomorphism-growth-occur-under-brick-infinitude).

## HAFEZI-NASR-ISFAHANI-WEI-COKERNEL

Rasool Hafezi, Alireza Nasr-Isfahani and Jiaqun Wei,
*rICE-closed subcategories induced by the morphism category of projective
modules*, [arXiv:2410.17965v2](https://arxiv.org/abs/2410.17965v2),
revised July 1, 2026. Local source `source/rICE-closed-Final.tex`:
definitions 465–481; augmentation and correspondence 1762–1779;
inclusion 1784–1792; general equality question 1823–1834.

[Claim 43](CLAIMS.md#43-cokernel-lifting-from-projective-morphisms-can-fail) gives a new all-field
refutation. The [proof and source audit](notes/2026-09-11-134004-cokernel-lifting-fails-for-a-cyclic-nakayama-algebra.md)
check admissibility, the extra projective summands and the positive
hereditary/support-τ-tilting boundaries. This explicit question in a Remark
is now excluded from fresh selection. It is not relabelled a formal Conjecture.

Semantic Scholar returned four citing records and completed pagination;
OpenAlex could not resolve the title. All four identified works were
screened in versioned sources. The partial audit is at
`data/brick-conjectures/rice-cokernel-counterexample.citations.json`.
No publication-priority claim is made.

## ENOMOTO-SAKAI-IE-PROJECTIVES

Enomoto–Sakai, *Image-extension-closed subcategories of module categories of
hereditary algebras*, [arXiv:2208.13937v1](https://arxiv.org/abs/2208.13937v1),
`source/arxiv-source.tex`, Question at 509–512; definitions 460–476;
Artin-algebra and right-module conventions 396–397 and 411. Enough
Ext-projectives need not give finitely many indecomposable Ext-projectives:
Claim 9 already provides a semisimple wide counterexample. The
[source crosswalk](notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md) checks the exact
hypotheses and later sources. This is excluded as an existing internal
resolution, with no new campaign count. Both citation providers completed;
the nine returned records contain two bibliographic duplicates. The output
is `data/brick-conjectures/ie-ext-projective-finiteness.citations.json`.

## CONFIGURATION-SPACE-EQUALITY

Nima Arkani-Hamed, Hadleigh Frost, Pierre-Guy Plamondon, Giulio Salvatori
and Hugh Thomas, *Configuration Spaces of Finite Representation Type
Algebras*, [arXiv:2512.24870v2](https://arxiv.org/abs/2512.24870v2),
revised August 31, 2026. Local source `source/uplusu-new.tex`:
Conjecture `U=F`, lines 177–179; definitions 611–619 and 721–777;
the acyclic-AR-quiver theorem 938–972; computed examples 986–998.

The full target is equality of the u-equation and F̂-equation spaces for
every representation-finite C-algebra. [Allocation 53](notes/2026-09-11-122651-configuration-space-equality-allocation.md)
remains open. [Claim 37](CLAIMS.md#37-configuration-equality-for-all-nakayama-algebras)
now proves ideal equality for all Nakayama C-algebras, including arbitrary
cyclic Kupisch series and boundary scheme structure. Claim 38 gives a
general projective-injective socle reduction, leaving a minimal
counterexample with no projective-injective module. The unrestricted
assertion is not settled. The source remains v2; its finite local n≤9
checks are subsumed by the new family theorem. [Claim 39](CLAIMS.md#39-configuration-equality-for-radical-square-zero-branching-algebras)
adds radical-square-zero algebras with incoming degree at most one and
outgoing degree at most two, and their opposites, including full scheme
structure. General algebras without projective-injective modules remain.
Forward-citation coverage is incomplete: Semantic Scholar returned 429
and OpenAlex found no exact title record. No priority claim is made.

## ENOMOTO-STRONG-SPERNER

[Enomoto's public Questions](https://haruhisa-enomoto.github.io/questions/#wide-subcategories)
conjecture the strongly Sperner property and, more strongly, a symmetric
Boolean decomposition for finite wide lattices. The source was checked
September 11, 2026. [Claim 31](CLAIMS.md#31-quadratic-string-wide-lattices-of-rank-four-have-symmetric-boolean-decompositions) now proves symmetric Boolean decompositions for every representation-finite
quadratic string algebra of rank four over every field, using the complete
2,971-presentation certificate and field-transfer argument; the general
conjectures remain open.

[Claim 34](CLAIMS.md#34-simultaneous-zero-node-compatibility-can-fail) refutes
the auxiliary requirement that a Boolean decomposition respect several
zero-node quotient splits simultaneously. The three-vertex witness itself
has a Boolean decomposition, so this is an obstruction to an induction
strategy, not a refutation of either source conjecture.
[Allocation 54](notes/2026-09-11-132410-symmetric-boolean-decompositions-in-rank-four.md) uses Petersen's exact
definition, arXiv:1108.5761v2, source lines 1663–1675.
The related real-rootedness question is formally stated in Aoki et al.,
arXiv:2203.15213v4, `arxiv-source.tex`, lines 1609–1614(a). It is now
refuted by [Claim 32](CLAIMS.md#32-finite-wide-rank-polynomials-need-not-be-real-rooted),
allocation 56, using a representation-finite eight-vertex algebra over C.
[The proof and audit](notes/2026-09-11-162327-finite-wide-rank-polynomials-need-not-be-real-rooted.md) distinguish this assertion from the
strongly Sperner and Boolean questions. Enomoto's current public page states
those latter questions, not explicitly real-rootedness. The same eight-vertex
example now has a [verified Boolean decomposition](notes/2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md);
it does not refute allocation 54. The general Boolean and Sperner
conjectures remain open.

The [related-conjecture check](notes/2026-09-11-195833-related-conjectures-for-the-nonreal-example.md)
proves that this example also satisfies strict h-log-concavity,
Gal/Charney–Davis positivity, and the balanced and flag gamma-realization
predictions of Nevo–Petersen (arXiv:0909.0694v3, source lines 626–628,
653–667). Its g-polytope is nonconvex, so a direct transfer to convex
reflexive Ehrhart assertions is unavailable. These are properties of the
single witness, not resolutions of the general positive assertions.

The subsequent owner-directed positivity attack proves
[radical-square-zero gamma nonnegativity](CLAIMS.md#35-radical-square-zero-gamma-positivity-and-failure-of-gamma-log-concavity)
over every algebraically closed field, with gamma monotonicity under
arrow and vertex deletion. A twelve-vertex algebra in that class has
a non-log-concave gamma-vector, while its h-vector is strictly
log-concave. This auxiliary failure is not part (b) of the Aoki et al.
question. The [proof and finite-search boundary](notes/2026-09-11-202124-radical-square-zero-gamma-positivity.md)
leave both general questions open and rule out radical-square-zero
algebras for the gamma-negative search.

## ENOMOTO-WIDE-DUAL

[Enomoto's public Questions, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories)
ask whether some algebra Γ realizes the order-dual of wide Λ.
The owner explicitly requires τ-tilting finiteness for this target.
[Claim 30](CLAIMS.md#30-finite-wide-lattices-need-not-have-realizable-order-duals) refutes this finite version over every field. Its
[proof and source audit](notes/2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md) distinguishes nonrealizability from failure of
self-duality and records reuse of the existing gentle presentation catalog.

The obstruction uses Aoki–Higashitani–Iyama–Kase–Mizuno,
[arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4), source lines
574–591, and Buan–Hanson,
[arXiv:2107.01141v3](https://arxiv.org/abs/2107.01141v3), source lines
129–130, 319–330, 348–349 and 845. Exact versions, arbitrary-field
hypotheses, reconstruction sources and selection checks are in the note.
The target is a webpage question, with no identified source-paper citation
record. Focused public and internal searches found no exact settlement;
publication priority is not certified.

## KASE-FAITHFUL-TILTING-POSET

Ryoichi Kase, *Taking tilting modules from the poset of support tilting
modules*, Mathematische Zeitschrift (2015), DOI 10.1007/s00209-015-1454-3,
[arXiv:1406.4416v1](https://arxiv.org/abs/1406.4416v1).
`source/kase-4th-1.tex`, 202–219, states the general Question and
the positive theorem requiring both algebras hereditary.
[Enomoto's public questions](https://haruhisa-enomoto.github.io/questions/#torsion-classes) separately ask for order-theoretic detection of faithful torsion
classes and of faithful functorially finite torsion classes.

[Claim 29 and its audit](notes/2026-09-11-105630-torsion-posets-do-not-detect-faithfulness.md) answer these related
faithfulness/classical-tilting questions negatively, as one allocation.
Both forward-citation providers completed for Kase's paper and found
one follow-up: *From support tau-tilting posets to algebras*,
arXiv:1709.05049v2. Its support-reconstruction result does not identify
classical tilting modules. Publication priority remains uncertified.

## HANSON-IGUSA-GENTLE-COMPLETION

The same Hanson–Igusa paper, arXiv:1904.03166v5, asks a separate
classification question at TeX lines 1522–1528: which tau-tilting finite
gentle algebras have pairwise 2-simple minded compatibility when loops
and two-cycles are permitted? The established criterion at 1169–1170
excludes both, and the examples at 1236–1250 prevent a direct extension
of the degree condition. Arbitrary fields and right modules are retained.

[Allocation 50 and partial results](notes/2026-09-11-102953-gentle-completion-wide-embeddings-and-rank-four.md) record the fresh
selection, reuse of the finite gentle catalog and the exact remaining
scope. The [field-transfer and branching theorem](notes/2026-09-11-143807-field-independent-completion-and-branching.md)
now proves a necessary maximum-degree-two condition for the underlying
simple graph in arbitrary rank and over every field. Its full rank-four
outcomes are field independent. The [full classification](notes/2026-09-11-154526-four-vertex-classification-of-gentle-completion.md)
now proves that avoiding the explicit 129 four-vertex obstructions is
necessary and sufficient in every rank and over every field, including
loops and two-cycles. The new zero-node reduction and induction close
allocation 50 at proved/agent status, with owner checking pending.
The [path proof](notes/2026-09-11-150412-pairwise-completion-for-gentle-paths-with-loops.md)
retains the exact Gyoda GLS/Cambrian, intrinsic-label and hereditary-species
inputs used in the base family. These source intakes add no new pool question.
The source and forward-citation audit belong to the same version checked
for the two-path question.

## HANSON-IGUSA-TWO-PATH

Eric J. Hanson and Kiyoshi Igusa, *Pairwise Compatibility for 2-Simple
Minded Collections*, J. Pure Appl. Algebra 225 (2021), no. 6, 106598,
[arXiv:1904.03166v5](https://arxiv.org/abs/1904.03166v5).
The local source `Pairwise_Compatibility_for_2-Simple_Minded_Collections.tex`
under that version's `source/` defines KQ_{i,j}/I at lines 586–596
and asks its pairwise compatibility question at 1514–1520. The relation
identifies the two directed source-to-sink paths; it does not kill
both paths. The property is at 487–501, arbitrary-field/right-module
conventions at 168, and mutation facts at 352–385 and 477–483.

[Claim 24](CLAIMS.md#24-pairwise-completion-fails-for-the-commutative-diamond) gives a negative answer for i=j=2 over every field.
The [proof and source audit](notes/2026-09-11-100805-commutative-diamond-pairwise-completion.md) records the exact distinction from the already resolved
Barnard–Hanson wide-rank conjecture. The September 11 forward-citation
query exhausted both providers' supplied lists (18 and 7 records,
19 deduplicated), with focused follow-up reading and no matching
settlement found. This does not certify publication priority.

## WANG-ONE-POINT

Qi Wang, *On bricks of one-point extension algebras*,
[arXiv:2608.00395v1](https://arxiv.org/abs/2608.00395v1).
Local source: `references/items/arxiv/2608.00395v1/source/3._main-arxiv-v1.tex`.
Line 106 fixes algebraically closed fields and right modules.
The conjecture `conj:critical-to-strict`, lines 1299–1301, asks whether
a brick-infinite one-point extension B[E] admits a realized strict
admissible pair when B is brick-finite and E-visible finite. The latter
means that only finitely many indecomposable B-modules receive a
nonzero map from E. The relevant Grassmannian and scalar-stabilizer
definitions occur at lines 145–180 and 645.

The September 11 [source audit and first proof](notes/2026-09-11-084421-local-nakayama-one-point-extensions.md)
record this as union allocation 48, open in full scope.
[Claim 20](CLAIMS.md#20-brick-finiteness-for-one-point-extensions-of-local-nakayama-algebras)
proves the conjecture for every local Nakayama base and every E, with
a complete brick-finiteness classification. The official source is
still v1; both citation providers resolved and exhausted their lists
with zero results. No publication-priority claim is made.

## HANSON-HALL-INJECTIVITY

Erlend D. Børve and Maximilian Kaipel, with an appendix by Eric J. Hanson,
*Bricks and τ-tilting theory under base field extensions*,
[arXiv:2508.01040v1](https://arxiv.org/abs/2508.01040v1).
Local source: `references/items/arxiv/2508.01040v1/source/main.tex`.
Hanson's formally labelled conjecture at lines 1957–1959 asks whether
the map in Proposition `thm:MapToHall` (1936–1938) is injective.
Its domain is the interval-heart group of the torsion lattice, defined
at 1741–1754; its codomain is the units of the completed finitary
untwisted integral Ringel–Hall algebra, over a finite base field.

[Claim 42](CLAIMS.md#42-hansons-interval-heart-hall-morphism-need-not-be-injective)
refutes it over every finite field using a four-dimensional algebra.
The [source audit and proof](notes/2026-09-11-000156-hanson-hall-injectivity-counterexample.md)
retain the exact conventions, distinguish the earlier Hanson–Igusa
0-Hall existence conjecture, and record the September 10–11 version and
forward-citation checks. OpenAlex resolved and exhausted its list with
zero citations; Semantic Scholar failed with HTTP 429. No publication
priority claim is made.

## ENOMOTO-BRUHAT

Haruhisa Enomoto, *Bruhat inversions in Weyl groups and torsion-free
classes over preprojective algebras*,
[arXiv:2002.09205v2](https://arxiv.org/abs/2002.09205v2),
*Communications in Algebra* 49 (2021), no. 5, 2156–2189,
DOI [10.1080/00927872.2020.1866592](https://doi.org/10.1080/00927872.2020.1866592).
Local source: arxiv-source.tex.
Line 752 fixes right modules. Lines 1098–1129 define reverse ideal
products and identify their successive quotients with brick labels.
Conjecture 4.18 (`binv:conj1`), lines 1452–1459, asks whether an ordered
dimension-vector decomposition in a brick sequence gives the prescribed
short exact sequence. It is refuted by the all-field type-A3 example in
[Claim 41](CLAIMS.md#41-enomotos-root-sum-exact-sequence-conjecture-fails-in-type-a3).
The neighboring Conjecture 4.19 at lines 1464–1472 permits a different
semibrick pair and is unaffected by this example.

The [proof note](notes/2026-09-06-174726-preprojective-a3-root-sum-counterexample.md)
records the incomplete forward-citation search and the relevant Hanson–You
paper [arXiv:2303.11513v2](https://arxiv.org/abs/2303.11513v2), whose arc
formulas give existing Hom and Ext machinery. No publication novelty
verdict is recorded.

## AIMP-BRICK-SPLITTING

Sota Asai, Osamu Iyama, Kaveh Mousavand and Charles Paquette,
*Brick-splitting torsion pairs and left modularity*,
[arXiv:2506.13602v2](https://arxiv.org/abs/2506.13602v2).
Local source: `references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex`.
Lines 1370–1373 ask whether two bricks of the same dimension class
over a brick-directed algebra have a common enlarging semistability
region realized by a brick of that class. Lines 1430–1444 ask for
uniqueness of the brick component at each dimension vector over an
algebraically closed field. The first question retains the source's
arbitrary-field convention. The latest version was checked September 10.
The [source check and partial reduction](notes/2026-09-10-224353-brick-components-and-maximal-semistability-regions.md)
prove the common-component case over algebraically closed fields and
explain the incomplete forward-citation coverage. Both questions remain
unresolved and are distinct from the dedicated four-conjecture campaign.

## Schroll and Treffinger on ordinary composition length

Sibylle Schroll and Hipolito Treffinger, *A τ-tilting approach to the first
Brauer-Thrall conjecture*, arXiv:2004.14221v3. Lines 160, 171–174 and 233–236
give the division-ring brick convention, Conjecture 2, and the right-module
setting over K. The conjecture asks for infinitely many bricks of one
composition length and gives no restriction on the cardinality of K.
[Versioned text](https://arxiv.org/html/2004.14221v3), [finite-field proof](../brick-semibrick-bicompact/notes/2026-11-18-113734-finite-field-kronecker-and-the-second-tau-brauer-thrall-conjecture.md)

The published Conjecture 2 of Schroll–Treffinger–Valdivieso uses ordinary
dimension and says “over a field K” in the introduction. Their §2 fixes
an algebraically closed field, as does their special-biserial theorem.
Mousavand–Paquette's geometric statement also assumes algebraic closure.
[Schroll–Treffinger–Valdivieso, Conjecture 2, Theorem 1.1 and §2](https://link.springer.com/article/10.1007/s00209-020-02687-2), [MP-ORTH](#mp-orth)

The November 18 forward-citation lookup exhausted both provider lists.
Semantic Scholar and OpenAlex returned 16 and 16 records for the two-author
paper (20 distinct records), and 14 and 27 for the three-author paper
(27 distinct records).

## MP-SURVEY

Kaveh Mousavand and Charles Paquette, *On the bricks (Schur
representations) of finite dimensional algebras*,
[arXiv:2508.11789v1](https://arxiv.org/abs/2508.11789v1).
Local source: SurveyBricks_arXiv_1_.tex.
Lines 523–550 state first brick BT, credit Schroll–Treffinger and
Mousavand–Paquette, distinguish the false literal second-BT analogue,
and state second brick BT. The checked theorem uses algebraically
closed fields; the survey also reports Schroll–Treffinger's broader
field result, which is not independently promoted here.

## MP-ORTH

Kaveh Mousavand and Charles Paquette, *Hom-orthogonal modules and
brick-Brauer-Thrall conjectures*,
[arXiv:2407.20877v2](https://arxiv.org/abs/2407.20877v2).
Published in *Journal of Algebra* 686 (2026), 650–676,
DOI [10.1016/j.jalgebra.2025.08.027](https://doi.org/10.1016/j.jalgebra.2025.08.027);
mathematical locators here use the arXiv version, not unexamined published
pagination. Local source: arxiv-source.tex.
Lines 227–241 state the finite-size question: uniqueness of the
semibrick of size n should characterize brick-finiteness. Lines 630–638
give the known forward implication. These were reread on September 10.
Lines 400–452 give the second-BT, semibrick, Demonet, stable-brick, and
stable second-BT statements and their comparisons. Lines 580–607 give
the fixed-dimension Hom-orthogonal equivalence. Lines 671–686 give the
same-component Hom-vanishing criterion. The biserial and
generalized-standard-component applications have existing checked evidence
in [brick-semibrick-bicompact:29](../brick-semibrick-bicompact/CLAIMS.md#29-fixed-dimensions-and-infinite-semibricks).
All these geometric statements use algebraically closed fields.

## MP-GENERIC

Kaveh Mousavand and Charles Paquette, *Biserial algebras and generic
bricks*, [arXiv:2209.05696v2](https://arxiv.org/abs/2209.05696v2).
Local source is the file `Biserial_algebras_and_Generic_Bricks--_Version_May_2025,_Accepted_in_MZ.tex`
in its source directory.
Lines 263–279 and 940–954 state the three-way generic-brick conjecture
and distinguish the known directions. Lines 318–328 prove the biserial
case, including bounds by twice the number of vertices for a brick
family dimension and a generic brick's endolength. The generic-to-family
step is not silently extended to arbitrary division endomorphism rings.
Lines 1295–1297 ask for an explicit numerical test for brick-finiteness
using absence of infinite families of short bricks. The bounds in
[Claim 6](CLAIMS.md#6-brick-finiteness-in-families-and-uniform-bounds)
do not answer that question.

## BPS-GENERIC

R. Bautista, E. Pérez and L. Salmerón,
*On generic bricks over tame algebras*,
[arXiv:2408.16127v2](https://arxiv.org/abs/2408.16127v2), revised
2026-04-14. Local source:
genbricks_up.tex.
Lines 242–260 impose tameness and give the rational realization;
lines 284–296 prove the generic-brick/family equivalence for tame
algebras. The minimal-ditalgebra reduction at lines 701–716 also
requires tameness. It supplies no reduction for an arbitrary generic
brick with a division endomorphism ring of infinite dimension over
its centre. Checked against the versioned source on September 23.

## MP-TAU

Kaveh Mousavand and Charles Paquette, *Brick infinite algebras admit
infinitely many non-tau-rigid bricks*,
[arXiv:2606.27063v2](https://arxiv.org/abs/2606.27063v2), revised
2026-08-19; still the current arXiv version at this check.
Local source: Version_August2026.tex.
Lines 369–424 contain the main theorem, proof, and brick-finiteness
corollary. Lines 439–441 retain ordinary rigid-brick finiteness as open.
Lines 464–488 contain the rank-three examples and the subsequent
question about finiteness of Ext-orthogonal rigid semibricks.
The paper assumes algebraically closed fields. The new corollary does
not replace Ext^1-rigidity by tau-rigidity in the still-open conjecture.
The subsequent semibrick finiteness question is now refuted by the
agent construction in [Claim 8](CLAIMS.md#8-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two).
Its [proof and audit](notes/2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md)
record the incomplete forward-citation checks and the distinction from
ordinary rigid-brick finiteness.

## AGV-WHITEHEAD

Alessandro Ardizzoni, Federica Galluzzi, and Francesco Vaccarino,
*A new family of algebras whose representation schemes are smooth*,
[arXiv:1307.4304v3](https://arxiv.org/abs/1307.4304v3).
Local source: arxiv-source.tex.
Example `psex`, TeX lines 541–548, explicitly applies Whitehead's first
lemma to give Ext^1_U(M,M)=0 for every finite-dimensional module over
U=U(g), with g semisimple and the field of characteristic zero. Taking
M to be a direct sum gives pairwise Ext-one vanishing. This checks the
classical Lie-theoretic ingredient in Claim 8; the proof note also
gives an elementary splitting argument for the exact sl_2 modules
used there. The source does not give the finite-dimensional-algebra
counterexample.

## ENOMOTO

Haruhisa Enomoto, *Monobrick, a uniform approach to torsion-free classes
and wide subcategories*, *Advances in Mathematics* 393 (2021), 108113,
[arXiv:2005.01626v3](https://arxiv.org/abs/2005.01626v3).
Local source: arxiv-source.tex,
lines 1202–1206. The campaign's original coordinate is Conjecture 5.12
in v1, lines 1213–1217. Both state that finiteness of every semibrick
forces brick-finiteness. The field is not assumed algebraically closed.
The v3 landing page identifies the final version and published reference.

## ASAI

Sota Asai's [arXiv:2604.04505v2](https://arxiv.org/abs/2604.04505v2),
versioned source,
lines 216–242 and 464–469, states the bicompactness conjecture for
finite-dimensional right modules over every field. Lines 954–1094
give the numerical disjointness criterion used in the project's
[every-field proof](../asai-bicompact/notes/2026-12-14-110529-asai-bicompactness-over-every-field.md), which is `proved/agent` without
independent audit or owner check.

Sota Asai, *Bicompact torsion classes and conjectures on brick infinite
algebras*, [arXiv:2604.04505v1](https://arxiv.org/abs/2604.04505v1).
Local source: bicompact_tors1_arXiv1.tex.
Lines 242–272 give the bicompactness definitions, conjecture, and
hereditary theorem with its algebraically closed hypothesis. Lines
322–365 give the semistable and numerical-disjointness statements.
Lines 1195–1240 give Demonet's integral formulation and the theorem
that a non-rigid integral g-vector produces an infinite semibrick over
an algebraically closed field. The latter implication is a theorem
without assuming the full bicompactness conjecture.

## ASAI-OPEN

Sota Asai, *Maximal finite semibricks consist only of open bricks*,
[arXiv:2501.13476v3](https://arxiv.org/abs/2501.13476v3).
Local source: max_semibrick4_arXiv3.tex.
Lines 247–283 define open bricks and give the extension theorem for a
finite semibrick containing a non-open brick, over an algebraically
closed field. These results explain the open-orbit obstruction in the
existing campaign; they do not say every open brick is rigid.

## NASR-ISFAHANI

Alireza Nasr-Isfahani, *Semibricks and Brick-finite algebras*,
[arXiv:2511.12198v3](https://arxiv.org/abs/2511.12198v3), revised
2026-07-01. Local source: Semibricks_and_Brick-finite_algebras.tex.
Lines 149–153 expressly state that Enomoto's conjecture remains open.
The arXiv history records withdrawn v2 and restored v3. The exact
ordinary-cover/kappa-cover distinction and the v1 gap are audited in
[the owning correction](../brick-semibrick-bicompact/notes/2026-08-10-103543-withdrawn-proof-and-transfer-gap.md).

## SCHLEGEL

Kevin Schlegel, *Infinite tau-tilting theory*,
[arXiv:2606.23297v1](https://arxiv.org/abs/2606.23297v1).
Local source: preprint.tex.
Lines 681–690 state the generic-brick three-way conjecture. Lines
787–806 prove the family/generic equivalence for tame algebras;
lines 815–822 prove the entire conjecture when Krull–Gabriel dimension
is defined, over an algebraically closed field. The earlier Asai
applications are in the [tame-algebra proof](../brick-semibrick-bicompact/notes/2026-09-09-032455-asai-for-all-tame-algebras.md)
and the [definable-core proof](../brick-semibrick-bicompact/notes/2026-08-11-141759-finite-point-free-definable-core.md).

## HY-JACOBIAN

Mohamad Haerizadeh and Toshiya Yurikusa, *Stable Brauer-Thrall II′
conjecture for finite-dimensional Jacobian algebras*,
[arXiv:2512.06623v1](https://arxiv.org/abs/2512.06623v1).
Local source: sBTh-conj.tex.
Lines 239–247 fix algebraically closed k and right modules. Lines
369–397 fix the integral-weight, common-dimension stable and brick
statements. Lines 751–753 state `thm:conj`; the following lemmas and
proof establish it. Non-degeneracy of the quiver with potential and
finite-dimensionality of its Jacobian algebra are both essential
hypotheses of the recorded theorem. Lines 406–409 also state Pfeifer's
stable-BT-to-Demonet implication and its E-tame converse.

## LRY-SCHUBERT

Changzheng Li, Konstanze Rietsch, and Mingzhi Yang, *An anticanonical
perspective on G/P Schubert varieties*,
[arXiv:2506.18388v1](https://arxiv.org/abs/2506.18388v1).
Local source: Picard_arxiv.tex.
Theorem `t:Factorialsl`, lines 808–818, and Remark `r:Emoto`, lines
820–824, prove Enomoto's Conjecture A.8 in simply-laced type. Remark
`r:G2`, lines 828–838, gives Q-factorial nonfactorial G2 examples
refuting the unrestricted statement. The
[source-match note](notes/2026-09-06-183002-existing-factorial-schubert-closure.md)
records the existing closure; it is not a union-campaign resolution.

## SENTIERI-WIDE

Francesco Sentieri, *Wide subcategories and brick-finiteness for length
categories*, [arXiv:2607.15991v1](https://arxiv.org/abs/2607.15991v1).
Local source: wide_subcategories_finite_bricks.tex.
Lines 169–180 and 209–219 identify relative simples and their maximal
elements; lines 248–256 give the wide-cogeneration criterion. Lines
779–797 prove the finite-rank equivalence of brick-finiteness with WD
and WCD, and lines 879–893 prove that local brick-finiteness implies
both properties. The final Question, lines 901–903, asks for the
converse in arbitrary length categories. Lines 895–899 discuss
bounded brick lengths and connectedness. The
[agent note](notes/2026-09-06-200110-wide-generation-and-infinite-quivers.md)
proves the equivalence for two quiver classes and constructs a
connected locally brick-finite example with unbounded brick lengths.
The general question remains open. The 2026-09-06 current-version and
forward-citation checks found only v1 and zero citing items in both
successfully paginated providers; this is not a novelty certificate.

The same Sentieri source answers Enomoto's finite torsion Hasse-regularity
question: lines 391–393 give the finite-torsion/finite-brick equivalence,
and 708–735 give regularity with degree the number of simple objects.
The scope is arbitrary essentially small abelian length categories.
See the [source correction](notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md).
This is proved/literature and excluded from new resolution selection.

## ENOMOTO-MONOBRICK

Haruhisa Enomoto, *Monobrick, a uniform approach to torsion-free classes
and wide subcategories*,
[arXiv:2005.01626v3](https://arxiv.org/abs/2005.01626v3).
Local source: arxiv-source.tex.
Lines 769–780 identify the F(M)-simples with the cofinal closure of a
monobrick M. Lines 1007–1017 prove preservation of maximal elements
under cofinal closure; lines 1026–1052 characterize wide cogeneration
by cofinal maximal relative simples. These inputs concern arbitrary
length categories. Their use here does not resume the separate
owner-paused Enomoto–Asai campaign.

## AOKI-SIGN

Toshitaka Aoki, *Classifying torsion classes for algebras with radical
square zero via sign decomposition*,
[arXiv:1803.03795v2](https://arxiv.org/abs/1803.03795v2).
Local source: arxiv-source.tex.
Lines 2089–2115 define the separated quiver and single subquivers;
Corollary `tau-tilt-finite`, lines 2117–2148, characterizes finite-dimensional
radical-square-zero tau-tilting finiteness by Dynkin single subquivers.
The [infinite-rank extension](notes/2026-09-06-201700-wide-generation-radical-square-and-socle-reductions.md)
is an agent proof using exact full embeddings and König's lemma;
it is not part of the scope of Aoki's finite-dimensional theorem.

## PAVON-TORSION-SIMPLE

Sergio Pavon, *Torsion-simple objects in abelian categories*,
Journal of Pure and Applied Algebra 229 (2025), no. 1, article 107818,
[arXiv:2312.04384v1](https://arxiv.org/abs/2312.04384v1),
[DOI](https://doi.org/10.1016/j.jpaa.2024.107818).
Local source: torsion-simple.tex.
Lines 442–469 give torsion-simplicity and the Hom criterion for torsion
parts. Proposition 3.6 and its following question, lines 784–818,
ask whether a homogeneous transfinite filtration suffices over an
Artinian ring. [Ringel claim 25](../ringel-brick-chain-filtrations/CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings)
answers this affirmatively for arbitrary modules, with a semiprimary
extension. The [proof note](../ringel-brick-chain-filtrations/notes/2026-09-07-090917-torsion-simple-modules-over-semiprimary-rings.md)
records the exact source match, completed OpenAlex DOI citation check,
Semantic Scholar failure, and published-version comparison limit.

## Existing project evidence

The [brick-finiteness catalog](../brick-semibrick-bicompact/CLAIMS.md) owns
Enomoto and the finiteness network; the [Asai catalog](../asai-bicompact/CLAIMS.md)
owns bicompact torsion pairs and their heart-theoretic reductions. The
[paper-conjecture catalog](../paper-conjecture-resolutions/CLAIMS.md)
owns the Barnard–Hanson, Treffinger, and Gorsky–Williams records. The
[Ringel brick-chain-filtration catalog](../ringel-brick-chain-filtrations/CLAIMS.md)
owns Ringel/Pavón finiteness, growth, refinement, and application results,
including the finite-type multinomial bound. Their evidence links give original paper identities, source
locators, proofs, and computational scope. This overview preserves
their status rather than certifying those arguments again.
