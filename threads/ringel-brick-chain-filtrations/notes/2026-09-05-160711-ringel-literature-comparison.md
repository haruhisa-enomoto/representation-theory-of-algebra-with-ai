# Literature comparison for finiteness and the factorial counterexamples

Date: 2026-09-05T16:07:11+09:00
Agent: Codex (GPT-6)
Status: literature audit with the scope below; mathematical synthesis proved/agent

The two forward-citation checks completed at both enabled providers. The
returned papers and targeted searches produced no prior resolution of
Ringel's unrestricted finiteness or factorial questions. This is the result
of a specified search, not a guarantee of priority. A substantive attribution
improvement is that Derksen--Schofield--Weyman already supply the simultaneous
genericity statement needed to make all counted factors bricks.

## 1. Exact questions and versions

The current arXiv versions, checked against their official abstract pages
on the date above, are:

- Claus Michael Ringel, *Brick chain filtrations*,
  [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4), June 26, 2026.
  The local file is
  `references/items/arxiv/2411.18427v4/source/bricks5.tex`.
  Lines 597--598 prove the m! bound for **torsional** brick chain
  filtrations. Lines 613--618 ask whether unrestricted brick chain
  filtrations can be infinite, and whether their number can exceed m!.
  The factorial assertion for unrestricted filtrations is posed as a
  question, not stated there as a conjecture.
- Ringel, *The brick chain complexity of an artin algebra*,
  [arXiv:2606.27879v1](https://arxiv.org/abs/2606.27879v1), June 26, 2026.
  Local file `references/items/arxiv/2606.27879v1/source/complexity.tex`.
  Lines 137--139 ask about finiteness of the brick labels appearing in
  filtrations of one module. Lines 140--142 define complexity using the
  minimum filtration length. This is a different invariant from the total
  number of filtrations.

Ringel's [publication page](https://www.math.uni-bielefeld.de/~ringel/publ-new.html)
lists the June 26 versions as preprints. Its internal version name for the
filtration paper is Version 5, corresponding to the controlled arXiv v4
source above; the older PDFs returned by web searches were not substituted.

In the algebraically closed field scope chosen by the owner, the pointwise
finiteness theorem answers the first question negatively, and the Kronecker
examples answer the second positively. The latter do not contradict the
torsional m! theorem. They are bricks, hence already have complexity 1.
We should describe them as an answer to Ringel's factorial question rather
than attribute a formally stated factorial conjecture to his paper.

## 2. Forward-citation coverage and checks of the returned sources

The exact commands were:

```bash
uv run --no-sync python tools/reference_citations.py 'Brick chain filtrations' --json > data/paper-conjecture-resolutions/ringel-preparation-audit/filtrations-citations.json
uv run --no-sync python tools/reference_citations.py 'The brick chain complexity of an artin algebra' --json > data/paper-conjecture-resolutions/ringel-preparation-audit/complexity-citations.json
```

Both Semantic Scholar and OpenAlex resolved the intended titles and
identifiers, and exhausted pagination without a coverage cap.

| Target | Semantic Scholar | OpenAlex |
|---|---|---|
| Brick chain filtrations | 5 citing works, all retrieved | 0 citing works |
| Brick chain complexity | 1 citing work, retrieved | 0 citing works |

The complexity paper's single returned citation is Ringel's filtration
paper. The five other works were checked at their current arXiv versions,
using their introductions, relevant statements, and all passages citing
Ringel or referring to brick chain filtrations. This was an overlap check,
not a full correctness review of those papers.

| Citing source | Checked local source and locator | Relation to our questions |
|---|---|---|
| Sota Asai, Osamu Iyama, Kaveh Mousavand, Charles Paquette, *Brick-splitting Torsion Pairs and Left Modularity*, [2506.13602v2](https://arxiv.org/abs/2506.13602v2) | `references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex`, 1290--1356, especially 1355--1356 | Relates brick-directedness and torsional filtrations containing all bricks for brick-finite algebras; does not give a count of all filtrations of an arbitrary fixed module. The first version's title ended in “Trim Lattices.” |
| Kaveh Mousavand, Charles Paquette, *On the bricks (Schur representations) of finite dimensional algebras*, [2508.11789v1](https://arxiv.org/abs/2508.11789v1) | `references/items/arxiv/2508.11789v1/source/SurveyBricks_arXiv_1_.tex`, 639 | Discusses existence of brick chain filtrations and the preceding brick-directedness work. No resolution of the two counting questions was found. |
| Mousavand, Paquette, *Geometric interactions between bricks and tau-rigidity*, [2311.14863v3](https://arxiv.org/abs/2311.14863v3) | `references/items/arxiv/2311.14863v3/source/Third_Version__Dec_2025_.tex`, 1185--1235 | Uses Ringel's finite-semibrick description of finitely generated torsion classes and studies variation as the module moves in a representation component. Our finiteness fixes the module and varies the torsion class or filtration. |
| Alireza Nasr-Isfahani, *Semibricks and Brick-finite algebras*, [2511.12198v3](https://arxiv.org/abs/2511.12198v3) | `references/items/arxiv/2511.12198v3/source/Semibricks_and_Brick-finite_algebras.tex`, 130--200, 423, 506--508 | Studies category-wide finiteness and chains of wide subcategories or widely generated torsion classes. The uses of Ringel concern semibrick generators, not pointwise counts of brick chain filtrations. |
| Qi Wang, *On bricks of one-point extension algebras*, [2608.00395v1](https://arxiv.org/abs/2608.00395v1) | `references/items/arxiv/2608.00395v1/source/3._main-arxiv-v1.tex`, 104 and introduction | Cites filtrations as background for the role of bricks; studies brick-finiteness of one-point extensions through Grassmannian orbits. No pointwise filtration finiteness or factorial counterexample was found. |

The Nasr-Isfahani version change matters: its first version was titled
*Finiteness of semibricks and brick-finite algebras* and claimed a resolution
of Enomoto's semibrick conjecture. The current v3 explicitly states that
conjecture remains open (introduction, lines 150--157); arXiv records v2
as withdrawn. The revised paper must be used for any comparison. We found
no canonical Ringel-strand claim depending on the superseded assertion.

Targeted web searches supplemented the citation graph. Queries included
`"brick chain filtrations" finiteness factorial`,
`"brick chain" "Ringel" counterexample`,
`"brick chain complexity" finite`,
`"brick chain filtrations" "factorial"`,
`"brick chain filtrations" "finiteness"`, and
`quiver Kronecker "number of subrepresentations" growth`.
The author pages and official arXiv records were also checked. These did
not produce an additional source resolving the stated questions.

The raw filtration-query record contains a DOI that the local metadata
extractor had mistakenly taken from Ringel's bibliography. Both resolved
targets nevertheless have the correct title, author, and arXiv identifier;
those were checked directly. The local item metadata was corrected to the
official arXiv DOI with manual provenance, then refreshed with
`uv run --no-sync python tools/reference_metadata.py --item 2411.18427v4`.
The raw provider record is preserved as returned.

## 3. What the counting literature already provides

The principal source is Harm Derksen, Aidan Schofield, Jerzy Weyman,
*On the number of subrepresentations of a general quiver representation*,
J. London Math. Soc. 76 (2007), 135--147,
[arXiv:math/0507393v2](https://arxiv.org/abs/math/0507393v2),
DOI 10.1112/jlms/jdm043. In the following locators, DSW means the file
`references/items/arxiv/math-0507393v2/source/arxiv-source.tex`.

- **The general enumeration is literature.** DSW lines 140--164 relate
  generic subrepresentation counts to semi-invariant dimensions; lines
  384--443 give the intersection and Schur-function formulas and generic
  reducedness when the Euler pairing is zero.
- **The intersection formula has earlier provenance.** DSW attribute it
  to William Crawley-Boevey, *Subrepresentations of general representations
  of quivers*, Bull. London Math. Soc. 28 (1996), 363--366; see DSW lines
  357--358, 384--400, and bibliography lines 1119--1121. The incidence
  construction is attributed to Schofield's *General Representations of
  Quivers*, Proc. London Math. Soc. 65 (1992), 46--64, at lines 341--355.
  These historical attributions were checked in DSW; the two earlier
  articles were not separately audited in this pass.
- **Simultaneous genericity is also literature.** DSW lines 973--1045
  state and prove that all counted subrepresentations and quotients can
  simultaneously belong to prescribed invariant nonempty open loci.
  Applying this to the two brick loci supplies precisely the condition
  our filtration argument needs.
- **The Hom-vanishing and distinctness have a standard geometric setting.**
  DSW lines 940--972 prove a stronger semi-invariant basis statement using
  `Hom(U_i,M/U_i)=0` and the nonzero cross-Hom spaces for distinct U_i.
  Our direct proof of distinct first brick types is compatible with it.
- **Kronecker examples are already present.** DSW lines 1080--1110
  calculate a binomial count for an even-arrow Kronecker family and relate
  the four-arrow case to six lines on a cubic surface. Thus the connection
  between Kronecker submodules, Schubert calculus, and
  Littlewood--Richardson coefficients is established literature.

Our rectangular sum-of-squares formula is a specialization and simplification
of this enumeration. The additional ingredients for Ringel's question are
the particular dimension vectors and brick constructions, the application
to actual brick chain filtrations, and the estimate that exceeds m! and
has quadratic-exponential growth. We should not present the general
geometric correspondence or the open-locus proposition as new.

For the estimates, Igor Pak, Greta Panova, Damir Yeliussizov,
*On the largest Kronecker and Littlewood--Richardson coefficients*,
[arXiv:1804.04693v2](https://arxiv.org/abs/1804.04693v2), provides the
classical dimension identities and related sum-of-squares estimates.
Its local file `references/items/arxiv/1804.04693v2/source/arxiv-source.tex`
has the hook-length formula at 681--688, the sum of squared Specht
dimensions at 716--718, the restriction identity at 1165--1173, and
unrestricted-output sum-of-squares bounds at 1175--1217. The rectangle
restriction in our application is justified because every nonzero input
is contained in the fixed output partition. The word “Kronecker” in
this paper's title refers to symmetric-group Kronecker coefficients,
not to Kronecker quivers; the relevant part here is its Littlewood--Richardson
theory. Knutson--Tao hives can be omitted from the new proof's dependencies.

## 4. Preparation outcome

The [uniform proof and geometric audit](2026-09-05-160359-uniform-hook-proof-and-geometric-audit.md)
give one route for both growth and the length-244 counterexample, with a
direct check of the required generic conditions and explicit attribution.
No mathematical gap was found in that passage. This remains proved/agent,
and the literature search supports only the scoped conclusion stated above.

The proposed paper can now be organized around pointwise finiteness, the
uniform upper bound, and its quadratic-exponential sharpness in order of
growth, with the length-244 example as a concrete corollary. This provides
a coherent reason to draft without another size hunt. Exact minimality,
optimal leading constants, and the factorial bound under representation
finiteness or tau-tilting finiteness remain separate open questions here.
This note records preparation; it does not initiate manuscript editing.

## Canonical implications

Replace the ledger's incomplete forward-citation status by the completed
provider checks and their limited novelty conclusion. Add the precise DSW
attribution and the unified hook-length route. Do not change the mathematical
evidence status to proved/owner-checked or claim that priority is certified.
