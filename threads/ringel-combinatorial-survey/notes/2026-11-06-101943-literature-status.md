# Literature status check for Ringel's survey

Date: 2026-11-06T10:19:43+09:00
Agent: Codex

## Scope and outcome

The owner requested on 2026-11-06:

> OKay good. Then next check literatures etc whether these problems are solved or not in literatures

All sixteen numbered questions and the six unnumbered directions were screened.
The present-facing assessment is [STATUS.md](../STATUS.md). No numbered problem
is certified here as fully resolved. Seven have explicit 2023 open-problem
attestations, and the customary stronger form of controlled wildness is still
conjectural in that source. Exact partial results are recorded for Problems 9
and 14. A positive-part Hall realization addresses the final unnumbered outlook.

This is a statement-and-scope literature check, not an independent proof audit.
An unresolved search is distinguished from an explicit source saying a question
is open. Dated openness is not a certification of the entire literature through
2026-11-06.

## A. The 2023 Atlas

Jan Schröer, *Atlas of Finite-Dimensional Algebras*, edition dated December 29,
2023 on its title page, [author URL](https://www.math.uni-bonn.de/people/schroer/fd-atlas-files/FD_Atlas.pdf).
Local original: `references/items/books/schroer-fd-atlas-2023/original/FD_Atlas.pdf`.
Reusable text: `references/derived/text/schroer-fd-atlas-2023.txt`.

Checked exact correspondences:

| Survey problem | Atlas locator | Local text lines |
|---|---|---|
| 1 | Problem 8.4, p. 173 | 8542–8543 |
| 2 | Problem 10.5, p. 204 | 10103–10105 |
| 3 | Problem 10.7, p. 205 | 10116–10136 |
| 5 | Problem 14.38, p. 271 | 13079–13085 |
| 6 | Problem 14.37, p. 270 | 13073–13074 |
| 15 | Problem 15.46, p. 309 | 15319–15320 |
| 16 | Problem 15.50, p. 311 | 15383–15386 |

Conjecture 2.10, p. 41, lines 2138–2157, is related to Problem 10 and the
endomorphism-ring outlook. Its definition includes a radical control ideal,
and its endomorphism-quotient formulation requires a nilpotent ideal. These
extra conditions prevent treating it as a literal reprint of both original
questions. Conjecture 15.45, p. 309, lines 15316–15318, retains tame openness.
The adjacent biserial-deformation theorem is recorded only as Atlas-reported
background; its original proof was not checked in this session.

## B. Tree modules: verified partial resolution of Problem 9

Thorsten Weist, *Tree modules*, [arXiv:1011.1203v3](https://arxiv.org/abs/1011.1203v3),
source `references/items/arxiv/1011.1203v3/source/arxiv-source.tex`.

- Lines 84–89 identify Ringel Problem 9 and explicitly discuss the unsolved
  non-Schur-root cases.
- Line 92 assumes an algebraically closed field; line 84 specifies hereditary
  finite-dimensional algebras, equivalently finite acyclic quivers.
- Lines 422–424 (theorem labelled `isot`) give at least two nonisomorphic
  indecomposable tree modules for every isotropic root.
- Lines 428–430 (theorem labelled `imag`) give a tree module for every Schur
  root and at least two for an imaginary Schur root.
- Lines 447–455 describe a failure of the proposed general construction.
  This is not a counterexample to existence of tree modules.

The claim admitted to CLAIMS.md is exactly this partial theorem. A Schur root
means a dimension vector of a representation whose endomorphism ring is the
base field; isotropic means the Tits form is zero. No assertion about all real
roots or all non-Schur imaginary roots is inferred from the Schur-root theorem.

Ryan Kinser and Thorsten Weist, *Tree normal forms for quiver representations*,
[arXiv:1810.04977v1](https://arxiv.org/abs/1810.04977v1), source
`references/items/arxiv/1810.04977v1/source/tnfarxiv.tex`, lines 1105–1110,
still states the general cellular-tree-normal-form assertion as a conjecture.
The introduction, lines 483–493, describes the additional methods and examples.
This stronger conjecture alone would not prove that Ringel's weaker question
is open; it is recorded as follow-up context, alongside Weist's explicit gap.

Forward citations of Weist v3: Semantic Scholar retrieved all 15 reported
records; OpenAlex retrieved all 12; 16 deduplicated records. Both providers
reported complete pagination. Candidate follow-ups screened on primary arXiv
abstract pages included `1508.04643v2` (three-vertex non-Schurian constructions),
`1310.2757v3` (recursive methods), `1608.03419v1` (Kac-polynomial values), and
`2301.07221v1` (pseudotree representations over F1). These were not promoted to
additional mathematical claims. The directly relevant normal-form source was
fetched and checked as above.

## C. Controlled embeddings and domestic classifications

Lorna Gregory and Mike Prest, *Representation embeddings, interpretation
functors and controlled wild algebras*,
[arXiv:1411.3221v2](https://arxiv.org/abs/1411.3221v2), source
`references/items/arxiv/1411.3221v2/source/arxiv-source.tex`:

- Lines 310–317 define controlled representation embeddings, including the
  radical condition and the separate finite-control condition.
- Lines 334–339 give an inverse interpretation functor for finitely controlled
  embeddings, with an extension under a preenvelope hypothesis.
- Lines 505–508 and 565–567 give wildness/domesticity restrictions for
  interpretation functors with definably generating image.

These statements concern stronger assumptions than Ringel's general control
class; they do not classify the embeddings in Problems 11–12. Right-module
notation in this source is retained when interpreting its statements.

Gena Puninski and Mike Prest, *Ringel's conjecture for domestic string algebras*,
[arXiv:1407.7470v2](https://arxiv.org/abs/1407.7470v2), source
`references/items/arxiv/1407.7470v2/source/arxiv-source.tex`, lines 797–799:
every indecomposable pure-injective over a domestic string algebra belongs to
Ringel's list. Lines 198–207 identify this particular conjecture. This is a
positive development within the broad domestic program, not a solution of
Problems 6 or 7 for arbitrary domestic algebras.

## D. Parametrizations over perfect fields

R. Bautista, E. Pérez, L. Salmerón, *On generically tame algebras over perfect
fields*, Advances in Mathematics 231 (2012), 436–481,
[DOI](https://doi.org/10.1016/j.aim.2012.04.029).
Local derivative:
`references/derived/text/bautista-perez-salmeron-generically-tame-perfect.txt`.
Theorems 1.1 and 1.2, printed pp. 437–438, text lines 93–125, were checked.
For a generically tame finite-dimensional algebra over an infinite perfect
field, Theorem 1.2 supplies bounded-principal-ideal-domain parametrizations
in each bounded dimension, preserving indecomposability and isomorphism
classes. This supplies part of the motivation of Problem 14. It does not
address general Artin coefficient rings or mixed characteristic.

## E. Hall realization of the elliptic outlook

Olivier Schiffmann, *Noncommutative projective curves and quantum loop algebras*,
[arXiv:math/0205267v3](https://arxiv.org/abs/math/0205267v3), source
`references/items/arxiv/math-0205267v3/source/WPLFinal.tex`.
Lines 1285–1289 fix the weighted-projective-line data over finite fields;
1345–1355 define the Hall subalgebra and homomorphism; 1360–1388 define the
generic construction and state Theorem 5.2's isomorphism for finite/affine
star diagrams. Lines 104–120 identify the affine cases giving the elliptic
or two-toroidal types D4, E6, E7, E8. This verifies the positive-part generic
realization, not an arbitrary full specialization: the remark at 1393–1397
retains a separate specialization question.

The existing local source Fu–Liang–Lu, arXiv:2608.07877v1, was also screened:
its introduction discusses a different integral Lie-algebra construction with
elliptic injectivity still conjectural. It does not undo Schiffmann's earlier
positive-part quantum result and was not needed as evidence for that result.

## F. Search coverage and remaining gaps

The local catalog was searched for wildness, domesticity, tree modules,
tameness, the Atlas, weighted projective lines, and elliptic Lie algebras.
Focused public searches used both Ringel problem numbers and mathematical
phrases: minimal Cartan-basis obstructions; ten simples in minimal wild
algebras; Nagase minimality; radical-cube-zero representation type; regular
component shapes; 1-domestic components; faithful homogeneous tubes; basis
entries; tree modules; controlled wildness/equivalence/embeddings; Kronecker
tube realization; combinatorial Artin reconstruction; one-parameter Artin
families; domestic/tame openness; and special-biserial degenerations.
Recent-year queries supplemented the wildness, minimal-wild, tree-module,
and tame-open searches. They did not identify an additional full settlement.

For Problem 4, sources on symmetric/weakly symmetric radical-cube-zero
algebras and on support varieties were screened as narrower leads, not
universal classification theorems. For Problems 7–8, 12–13, no exact modern
resolution source was identified. These entries remain unverified rather
than being upgraded to a confident current-open designation.

The survey title was retried without punctuation in `reference_citations.py`;
both providers again failed exact-title resolution (`complete: false`).
This is not a zero-citation result. No successful Google Scholar citation
inventory was obtained. Raw provider diagnostics are preserved locally under
`references/items/papers/ringel-2002-combinatorial-representation-theory/original/status-check/`.

The local OpenAI mathematics overview was searched for the relevant topic
phrases, with no matching resolution lead. The checkout read was commit
`7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a`; only its overview was screened,
not every manuscript. Search-result publication/crawl dates were not used as
bibliographic dates when source dates were available.

## Canonical implications

STATUS.md separates dated open attestations, verified partial answers, related
results with mismatched hypotheses, and unresolved literature searches.
QUESTIONS.md points to it while preserving Ringel's numbering. CLAIMS.md
records Weist's exact partial theorem. The ledger and thread index reflect
this literature check without assigning a research campaign.
