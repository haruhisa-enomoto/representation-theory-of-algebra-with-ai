# Fei one-point conjecture: target and source screen

Date: 2026-09-28T06:56:47+09:00
Agent: /root
Role: target eligibility and literature comparison, not an independent proof audit.

## Exact existing target

The ninth-campaign inventory already recorded arXiv:1909.10151v3,
zero-based entry 60, formal label `conj:onept`. The entry is preserved in
[existing-target-record.json](existing-target-record.json). Exact thread,
settled-index and author/title/label searches located no internal closure
or separate allocation of this assertion.

Jiarui Fei, *Combinatorics of F-polynomials*, arXiv:1909.10151v3,
`Combinatorics-of-F-polynomials-07-31-21.tex`, lines 790–792, asks whether,
for every finite-dimensional Jacobian algebra and every general-presentation
cokernel M, a submodule variety Gr_gamma(M) is a point precisely when gamma
is a vertex of the convex hull of all submodule dimension vectors.
The official [HTML](https://arxiv.org/html/1909.10151v3#S4) identifies it as
Conjecture 4.5. The [arXiv history](https://arxiv.org/abs/1909.10151)
still lists v3, August 3, 2021, as the latest version on this screen date.

Checkable standing assumptions in that exact TeX source:

- 278–279: finite-dimensional basic algebras; oriented cycles allowed for
  algebras with relations.
- 310–326: complex ground field; Gr is defined as a variety parametrizing
  subrepresentations.
- 338–343: the convex hull of submodule dimension vectors.
- 424–437: general projective presentation and the meaning of Coker(delta).
- 790–792: the exact conjecture has no nondegeneracy assumption.
- 834–845: the tangent-space formula is explicitly about Gr as a scheme;
  the generic-reducedness discussion has already restricted to acyclic
  quivers and general representations of a fixed dimension vector.

The full source has no occurrence of “nondegenerate” or “non-degenerate”.
The abstract studies module representations; its primary MSC is 16G20.
This particular target is about generic presentations and uniqueness of
submodules, independently of the separate cluster-monomial conjectures.
The scope is therefore eligible under the owner's representation-theory
mandate. No cluster algebra conjecture is being selected or resolved.

The frozen construction refutes the variety interpretation as printed.
Its natural Grassmannian scheme is nonreduced, and its potential is
degenerate. A scheme-point formulation or a restriction to nondegenerate
potentials is outside the result. These distinctions concern exact target
scope and must accompany the closure.

## Publication boundary

The [publisher record](https://academic.oup.com/imrn/article/2023/9/7578/6561853)
identifies the publication as *International Mathematics Research Notices*
2023(9), 7578–7615, DOI 10.1093/imrn/rnab365, published online March 31,
2022. It records a revised manuscript received October 30, 2021, later
than arXiv v3. Only publisher metadata/abstract was accessible; no final
journal theorem text was obtained. A targeted Benson lookup found no
matching journal copy. Consequently the certified target formulation is
arXiv v3 only. We do not certify that the published conjecture retained
all of these conventions or the same numbering.

## Forward-citation coverage

The mandatory arXiv query completed both providers: Semantic Scholar
returned 17 citing records, OpenAlex 7, merged to 20. Target identity was
correct on both. The raw output is local at
`data/homological-implications/fei-one-point/fei-citations.json`.
Regenerate with:

    uv run python tools/reference_citations.py arxiv:1909.10151v3 --json

An additional journal-DOI query returned eight Semantic Scholar leads
under the exact DOI but generic title “OUP accepted manuscript”. Its
OpenAlex branch resolved to the WRONG paper: W2544136853,
DOI 10.1093/nar/gkw1000, a 2016 Nucleic Acids Research article with
protein-database authors. All citations from that OpenAlex branch are
rejected as irrelevant. The raw mixed output's `complete: true` certifies
pagination only and must not be represented as a valid complete journal
citation screen. Raw output is preserved at
`data/homological-implications/fei-one-point/fei-journal-citations.json`.
Regeneration command:

    uv run python tools/reference_citations.py doi:10.1093/imrn/rnab365 --json

Metadata screening of the valid leads identified the Fei follow-ups and
Cao's module-polytope papers as the most relevant full-text comparisons.
The remaining titles mainly concern cluster polynomials, saturation,
particular types or distinct torsion-category invariants. This is a
bounded literature screen, not a priority certification.

Root checked these available primary sources:

- Cao, arXiv:2602.07929v2, `main.tex` 280–304 and 831–834. The module
  theorem concerns determination of tau-rigid modules by the whole Newton
  polytope; the cited Fei proposition identifies two definitions of that
  polytope. Neither is a one-point-submodule converse. The official arXiv
  history confirms v2 remains latest.
- Cao, arXiv:2501.07310v2, `main.tex` 185–225 and the introduction's
  main theorem: indecomposable tau-rigid modules and left finite bricks
  are determined by their quotient-dimension polytopes. Again this is a
  different assertion; the official history confirms v2 is latest.
- Asai–Iyama, arXiv:2112.14908v3, source 258–261, 358, 2031 and
  bibliography 3134–3135: the Fei question answered there concerns TF
  equivalence and canonical decomposition, not this submodule-variety
  assertion. The local catalog's extracted DOI belongs to a cited Fei
  paper and was not treated as this paper's identity.
- The official abstract of arXiv:2408.11156v2 concerns dimer face
  polynomials and cluster/Pluecker applications, not a general Jacobian
  module statement. Its full text was not screened.

The complementary [Fei follow-up screen](followup-source-screen.md)
preserves the other constructing agent's literature comparisons.
No matching earlier full resolution was located within the stated coverage.
This is not a claim that every citing work or published final version was
read. No second pass through the constructing proof was commissioned.
