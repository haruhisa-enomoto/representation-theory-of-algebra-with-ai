# FGLZ target and supporting-source routing

Date: 2026-09-28
Agent: /root

This is source and hypothesis screening, not an independent mathematical
audit of either constructing agent's argument.

## Existing target

Fu, Geng, Liu, Zhou, *On support tau-tilting graphs of gentle algebras*,
arXiv:2108.01925v4 (December 16, 2021), Journal of Algebra 628 (2023),
189–211, DOI 10.1016/j.jalgebra.2023.03.013.

Existing repository inventory: ninth-campaign local-formal-conjectures.json,
zero-based entry 175. The exact source is
`references/items/arxiv/2108.01925v4/source/arxiv-source.tex`, lines 314–318,
formal label `c:conj-reach`. The standing field is algebraically closed.
For a connected finite-dimensional algebra, a path between A and 0 is
conjectured to force connectedness of the entire support tau-tilting graph.
The conjecture is about all connected finite-dimensional algebras; the
paper's gentle-algebra theorem is only a positive subclass.

The DOI landing page could not be opened by the browser tool (internal
error). Therefore the exact conjecture certification in this record is for
arXiv v4; journal bibliographic identity does not certify a complete
version-of-record comparison.

Internal settled-target and allocation screening found no matching closure
or competing allocation. The current arXiv version was checked. No new
external conjecture has been selected.

## Bounded current-literature check

The local citation-helper output `fu-geng-liu-zhou-citations.json` reports
successful resolution and pagination in both providers: Semantic Scholar
22 of 22; OpenAlex 13 retrieved against a reported count of 12; 24 merged
records. Provider completion is not universal citation coverage.

The source-screening agent checked current follow-ups 2401.05158v4,
2212.10880v1, and 2602.17197v3. Its separate note owns the exact locators
and scope comparisons. Targeted public searches for the exact arXiv ID,
the conjecture and counterexamples found no exact general resolution.
This is a bounded negative search, not proof of novelty.

## Terland comparison

Havard Utne Terland, *Reduction Techniques to Identify Connected Components
of Mutation Quivers*, arXiv:2109.11464v2. The local item is named with the
unversioned ID, but both download response filenames identify v2:
`references/items/arxiv/2109.11464v2/item.json`.
The source is `source/mutation_reduction_rev1.tex`.

Lines 309–327 give an additive-functor criterion carrying two-term
presilting complexes to presilting complexes when the differential Hom
space is mapped onto. Line 343 warns that indecomposability does not follow
from that criterion. Lines 464–477 and 525 onward concern known examples
with disconnected mutation graphs; these are not an exact prior resolution
of the endpoint conjecture. The constructing authors must provide the
indecomposability and endpoint-component argument for their own example.

## Supporting GLS source supplied to constructing authors

Geiss, Leclerc, Schroer, *Quivers with relations for symmetrizable Cartan
matrices I: Foundations*, arXiv:1410.1403v5 (November 22, 2016),
Inventiones Mathematicae 209 (2017), 61–158,
DOI 10.1007/s00222-016-0705-1.
Current version checked at the primary arXiv abstract. Source fetched
sequentially by /root/paper_candidates:
`references/items/arxiv/1410.1403v5/source/arxiv-source.tex`.

Source locators supplied as construction tools:

- Lines 667–707 define H(C,D,Omega) over an arbitrary field.
- Lines 3532–3595 define sink/source reflection functors for H.
- Lines 3598–3601, Proposition `prop:reflvp`, say that these functors
  preserve locally free rigid modules.
- Lines 3689–3695 identify the surjectivity at a sink when the corresponding
  vertex-supported summand is absent.
- Lines 3427–3474 give the inverse-reflection and rank-reflection criterion.
- Lines 5293–5330 give Coxeter evolution of ranks.
- Lines 5329–5365, Proposition `prop:12.9`, give local freeness and rigidity
  of preprojective and preinjective modules.

The proposed application to the matrix problem with corner rings k and
k[y]/(y^4), Cartan matrix [[2,-4],[-1,2]] and symmetrizer diag(1,4), is
part of the constructing authors' argument. This source-routing record
does not certify that application independently.

Adachi–Iyama–Reiten, *tau-tilting theory*, arXiv:1210.1036v4, is already
local at `source/TAUTILTING5.tex`. Useful construction locators are lines
1033–1038 (two completions), 1777–1787 (completion of a two-term presilting
complex), 1918–1937 (two complements and graph identification).
