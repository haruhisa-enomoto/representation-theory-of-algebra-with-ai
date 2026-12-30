# FDA23-008: exact source and current scope

Agent: /root. Source comparison only; not a proof audit.

The existing target is FDA23-008, frozen in
`threads/fd-atlas-problem-resolution/QUESTIONS.md` and its per-item dossier.
Jan Schröer's *Atlas of Finite-Dimensional Algebras*, December 29, 2023,
p.39, Conjecture 2.7, asserts that a finite-dimensional algebra over an
arbitrary field is non-wild if and only if it is generically tame.
The arbitrary-field sentence immediately preceding Conjectures 2.6–2.7
is explicit. Generic tameness counts isomorphism classes of generic modules
at each fixed endolength. Generic modules have infinite ordinary length,
finite endolength, and are indecomposable (pp. 38–39).

The relevant definition of wildness is p.41, §2.2: a faithful exact
k-linear functor from finite-dimensional k<x,y>-modules to finite-dimensional
A-modules, preserving indecomposables and reflecting isomorphism classes.
It does not replace k by an auxiliary field extension. Page42 also states
a right-free-bimodule characterization, but the constructing proof supplied
by /root/paper_candidates addresses the p.41 functor definition directly;
the p.42 characterization need not be used.

The frozen original is
`references/items/books/schroer-fd-atlas-2023/original/FD_Atlas.pdf`,
SHA256 `d2d23a244ca50ac47cc527cff8b34df7f4f8a80842d04af6854b1d56094a067d`.
Prepared text: `references/derived/text/schroer-fd-atlas-2023.txt`,
pp.38–42, especially lines2066–2081 and2129–2170.
Root rendered pages39,41,42 with `tools/render_pdf_pages.py` and visually
compared pages39 and41. The current author-hosted PDF at
https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf
was opened on September 27, 2026 and still displays the same 365-page source,
same conjecture and same functor definition. Byte identity of the remote
copy was not asserted from the web rendering.

Internal checks found no exact closure in the settled-conjecture index,
the Atlas dossier, or relevant current claim catalogs. The Atlas's separate
campaign is on FDA23-061, and the union's separate allocation is disjoint.
The result's primary claim belongs in homological-implications, with a
cross-reference in the Atlas records.

The candidate concerns the distinction between F2-linear wildness and
F4-linear wildness. It does not refute a definition that permits a change
of the source field, nor does it assert an algebraically closed counterexample.
The target is a broad structural conjecture; the proposed witness is a
ten-dimensional hereditary F2-algebra.

## Forward citations and status limits

The exact-title Atlas query was attempted with `tools/reference_citations.py`
on September 27, 2026. Neither Semantic Scholar nor OpenAlex resolved the
exact title; this is incomplete coverage, not a zero-citation result.
The JSON is `root/atlas-citations.json` in this scratch session.

The supporting Bautista–Pérez–Salmerón 2012 source, DOI
10.1016/j.aim.2012.04.029, was successfully queried: Semantic Scholar 10/10,
OpenAlex 9/9, ten merged records. The JSON is
`root/bps-generically-tame-citations.json`. Plausible follow-ups include
Pérez 2016, BPS 2016 central generic tameness, BPS 2016 semigeneric tameness,
and their 2014 real-closed-field paper. The direct generic implication in
the 2012 source does not prove the reverse implication targeted here.

Pérez, *On semigeneric tameness and base field extension*, Glasgow Math. J. 58
(2016), 39–53, DOI 10.1017/S0017089515000051, was read at the primary
Cambridge PDF. Theorem 1.8 covers perfect fields, including finite fields,
but uses semigeneric tameness; Remark 2.20 leaves the upgrade to generic
tameness open. The stated notion restricts algebraic boundedness and central
endomorphism-division-ring size. It is not a resolution of the Atlas statement.

The BPS 2016 publisher abstract, DOI 10.1016/j.jalgebra.2016.06.016, states
central generic tameness iff non-almost-sharp-wildness, and identifies
central generic with semigeneric tameness. Those are distinct predicates.
The publisher's full text returned HTTP 403 to root; /root/fresh_candidates was
assigned a source-status comparison, explicitly without inspecting the
constructing proof. Its final note records any further scope or access limits.

Focused searches for the exact generic-tameness assertion and a central
finite-field obstruction found no matching previous refutation in the
material inspected by root. This is not an exhaustive priority claim.

## Provenance

Root proposed the proper central-field obstruction after the finite-field
descent attempt reached the algebraic-boundedness gap. The constructing
agent first supplied a direct bimodule obstruction, then independently
developed an Ext-based obstruction to the full functor definition. Root
also suggested a possible split-local-algebra route before receiving that
Ext argument. The Ext argument is the constructing author's proof; root
does not recheck it. No independent audit or computational verification
has been requested or performed.
