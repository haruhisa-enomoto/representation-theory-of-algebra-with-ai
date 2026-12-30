# Fei one-point conjecture: four follow-up sources

Date: 2026-09-28. Agent: `/root/paper_candidates`.
Scope: source-status and hypothesis screening only, not a proof audit.

## Outcome and coverage

No matching resolution, retraction, or amended statement of Fei's
Conjecture 4.5 (`conj:onept`) was located in the four current versioned
sources below. This is a bounded negative finding, not a priority
certificate. The frozen constructing proof was not changed during this
literature task.

The lead supplied
`data/homological-implications/fei-one-point/fei-citations.json`:
Semantic Scholar retrieved 17/17 records, OpenAlex 7/7, with 20 merged
records; both resolved the intended 1909.10151 paper and completed
pagination. This note covers only the four assigned Fei follow-ups.
The lead separately screens Cao 2602.07929 and the original publication.
Provider completeness does not imply universal citation coverage.

The catalog already contained 1911.10513v6. The other three were absent.
After the lead assigned an exclusive fetch slot, current versions were
identified on their official arXiv pages and fetched sequentially with
the repository helper. No new conjecture target was selected.

## 1911.10513v6: Tropical F-polynomials and General Presentations

[Official page](https://arxiv.org/abs/1911.10513) confirms v6,
May 28, 2023, marked as the final version for J. London Math. Soc.;
DOI 10.1112/jlms.12734.
Source: `references/items/arxiv/1911.10513v6/source/tropical-F-general-P-2-15-2023.tex`.

- Lines 1215–1221, Proposition `P:vertex`, cite the original Lemma 4.1
  and Proposition 4.7: a vertex dimension has a unique subrepresentation
  L, with Hom(L,M/L)=0. The following sentence says the converse of the
  last statement is false. It does **not** impose the generic-cokernel
  and Jacobian hypotheses of Conjecture 4.5, identify that conjecture,
  or give a matching counterexample there.
- Lines 981–984 state the local QP setup with finite-dimensional
  Jacobian algebra and admissible mutation vertices. In contrast,
  lines 412, 1489, 1704 and 2001 explicitly add nondegeneracy for cluster
  applications. Nondegeneracy is therefore treated as an additional
  hypothesis, not as part of the word Jacobian alone.
- Lines 1372–1374 study generic Newton polytopes for Jacobian algebras;
  no point-to-vertex assertion closing Conjecture 4.5 was found.

This source does not establish an exclusion of degenerate potentials
from the original conjecture. Nor does its general converse warning
establish a previously published refutation of that precise conjecture.

## 2503.12700v5: Hessian Defect, Compatibility Degree, and Canonical Decomposition

[Official page](https://arxiv.org/abs/2503.12700) confirms v5,
September 17, 2026. It records a title change and the removal of earlier
imaginary-weight and skew-symmetrizable material.
Source: `references/items/arxiv/2503.12700v5/source/HD_final.tex`.

- Line 216 explicitly assumes a reduced **nondegenerate** QP with
  finite-dimensional completed Jacobian algebra.
- Lines 369–375 recall the Newton polytope and cite the original
  Theorem 4.2 for **vertex implies point**. They infer that vertex
  coefficients equal one. No converse is asserted there.
- Lines 523–553 introduce a still narrower very-general set of
  Jacobi-finite nondegenerate potentials and fix this standing
  hypothesis for subsequent statements.

No occurrence or restatement of the original point-to-vertex conjecture
was located. These are this later paper's own restrictions, not an
announced correction of Conjecture 4.5.

## 2510.01615v3: On the Orthogonal Projections

[Official page](https://arxiv.org/abs/2510.01615) confirms v3,
May 5, 2026.
Source: `references/items/arxiv/2510.01615v3/source/projection-11-29-25.tex`.

- Lines 285–313 construct projection functors and their effect on
  general/rigid presentations.
- Lines 1519–1522, Theorem `T:perpQP`, identify the projected module
  category with another QP under an extended-reachability hypothesis;
  nondegeneracy is preserved **if it holds** for the input.
- Lines 1608–1614 use the original stabilization results to identify
  dimension vectors of certain images as Newton-polytope vertices.
- Lines 2013–2018, Corollary `C:faces`, give a facet restriction formula
  when the normal weight is extended reachable.

No point-to-vertex equivalence or resolution of Conjecture 4.5 was
located. The source cites `Fcf` in these contexts even though its
bibliography entry at line 2064 is commented out; this does not change
the mathematical scope of the cited statements.

## 2609.10090v1: Syzygy Transformations of Cluster Characters and Geometric Twists

[Official page](https://arxiv.org/abs/2609.10090) confirms v1,
September 9, 2026, with no later revision listed.
Source: `references/items/arxiv/2609.10090v1/source/syzygies_CC-09-09-2026f.tex`.

- Lines 93–138 describe syzygy/cosyzygy and suspension transformation
  formulas for cluster characters in the stated 2-Calabi–Yau settings.
- Lines 1314–1333 discuss tropical support functions and Newton
  polytopes; lines 1518–1526 use that vertex coefficients equal one.
  They do not claim that every coefficient one, or every one-point
  submodule variety, occurs at a vertex.
- The original paper is identified as `FeiC23` in lines 1939–1943.
  No Conjecture 4.5 restatement, counterexample, or correction was found.

The Markov-projective examples at lines 880–921 concern their full
F-polynomials and character involution; they do not assert the required
unique-submodule/nonvertex counterexample.

## Acquisition manifest and limits

Command:

    uv run python tools/fetch_arxiv.py 2503.12700v5 2510.01615v3 2609.10090v1 --source-only

Original source archive SHA256 values:

- 2503.12700v5:
  `55cd275af0f8ab26533f336c474d2b30e2fb062e56b33aaa3298e80c299df06b`
- 2510.01615v3:
  `70fb9efdafaa2925d5f8626c64c4608200e9baf6c54d252d1ece7c7c4fd23541`
- 2609.10090v1:
  `05bf4db119f2897d96bc8cfa759679794b2e9656244ab3059a5b4f2d825fe4d2`

The helper updated the reference catalog for these acquisitions. No
canonical mathematical files, experiments, or new data outputs were
written. Earlier revisions of these follow-ups and journal versions
distinct from the checked sources were not exhaustively compared.
The lead's separate original-journal access limitation remains in force.
