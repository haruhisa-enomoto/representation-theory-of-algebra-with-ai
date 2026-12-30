Date: 2026-07-18T19:58:12+09:00
Agent: codex
Type: synthesis

# ORT--Armstrong literature relation and TeX revision

## Scope

This note records the owner-directed literature clarification in
`representation-directed-graded-op-categorical-proof.tex`.  The revision
separates what is already due to Armstrong, what is already due to
Oppermann--Reiten--Thomas (ORT), what the present representation-directed
argument adds, and which parts of those papers are not covered here.  It also
removes a duplicated proof of a literature result.  No claim status changes.

## Armstrong source check

Source checked: D. Armstrong, *The Sorting Order on a Coxeter Group*, local
TeX file
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`.

- Lines 304--320 fix an arbitrary Coxeter system, arbitrary finite word, and
  position-set convention for subwords.
- Lines 328--339 define the lexicographically minimal reduced position set.
  This is exactly the manuscript's `left_Q(u)`.  Armstrong's subset lex order
  agrees with increasing-tuple lex order because all reduced supports of `u`
  have cardinality `ell(u)`.
- Lines 347--356 give the left-descent sorting algorithm, and lines 452--455
  give Corollary 3.4, its recognition criterion.
- Lines 595--602 give Theorem 4.4: the sorted position sets of an arbitrary
  finite word form a supersolvable antimatroid.

The manuscript's augmented-suffix formulation is Corollary 3.4 translated:
for a selected position, the augmented selected suffix is an ordinary suffix
of the reduced selected word; for an omitted position `a`, the word is
`s_{j_a}` followed by the selected tail and is reduced exactly when `s_{j_a}`
is not a left descent of the tail element.  The former in-manuscript proof of
this proposition was therefore removed and replaced by the exact citation and
the convention translation.

The colexicographically maximal support is not Armstrong terminology.  It is
the formal reverse-word dual:

`right_Q(u) = {m+1-d | d in left_{Q^rev}(u^{-1})}`.

The TeX now displays this formula.  It also distinguishes Armstrong's sorting
order (inclusion of sorted supports) from Bruhat order and distinguishes a
`Q`-sorted support from Reading's more restrictive `c`-sortable elements.

## ORT source check

Source checked: S. Oppermann, I. Reiten, H. Thomas, *Quotient Closed
Subcategories of Quiver Representations*, local TeX file
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`.

- Lines 417--420 state the Weyl-group bijection for cofinite quotient-closed
  subcategories of an acyclic quiver over an algebraically closed field.
- Lines 469--500 give the explicit dictionary: omitted indecomposables are the
  leftmost reduced positions in `c^infty`.
- Lines 1729--1747 state that Coxeter length equals the number of omitted
  indecomposables.
- Lines 2579--2600 classify Dynkin subclosed subcategories, using duality.
- Lines 3227--3241 state that reading a Dynkin Auslander--Reiten quiver gives a
  reduced word for `w_0` and that the leftmost supports give the
  quotient-closed subcategories.
- Lines 3341--3413 explicitly relate these missing sets to Armstrong and
  recover his supersolvable-antimatroid theorem for the Dynkin AR word.
- Lines 2100--2122 and 2485--2491 exhibit ORT scopes not covered here:
  non-Dynkin hereditary infinite-word/cofinite results and finite-field
  hereditary results.

Consequently, for a hereditary Dynkin path algebra, the quotient-closed part
of the manuscript is precisely ORT's leftmost-word correspondence.  ORT's
Dynkin subclosed theorem, or their quotient theorem for the opposite quiver
followed by duality, already gives the submodule-closed side.  Their length
formula immediately yields the same graded rank polynomial, although they do
not formulate it as graded OP.  The fork example is therefore a worked
recovery of the known ORT case, not a new theorem.

## Exact new and noncovered scope

The part not supplied by Armstrong or ORT is the agent-claimed extension from
hereditary Dynkin path algebras to arbitrary basic finite-dimensional
representation-directed algebras over an algebraically closed field.  Its
specific mechanism is the construction of the orbit graph and full AR word,
the restriction--defect positivity criterion, realization of reduced
restrictions by additive ideal factors, and the occurrence-coefficient bridge
from positivity to Armstrong sorting.  The resulting parameter set is a finite
Bruhat interval `[e,w_A]`, which need not be the whole Coxeter group.  The
nonhereditary bound-quiver working example lies in this additional scope.

The additive factor `(mod A)/[B_D]` is a different object from ORT's
preprojective-algebra ideal `I_w`; no identification is used or asserted.  The
present theorem does not subsume ORT's non-Dynkin hereditary, infinite-word,
finite-field hereditary, preprojective-ideal, or torsion-class results.  It
also does not generalize Armstrong's Coxeter theory; it applies that theory to
the specially constructed AR word.

One genuine consequence is now stated explicitly.  Combining the present
theorem with Armstrong's Theorem 4.4 shows that omitted sets of
quotient-closed subcategories form a supersolvable antimatroid for every
representation-directed algebra in the present scope.  This extends the ORT
Section 13 observation in the nonhereditary finite direction.  It is a
consequence, not an input to the proof.

## TeX changes and verification

- Added a numbered introductory subsection, “Relation with Armstrong and
  Oppermann--Reiten--Thomas.”
- Corrected the status remark so only the nonhereditary
  representation-directed extension is presented as agent-claimed beyond the
  cited hereditary result.
- Replaced the proof of the augmented-suffix criterion by Armstrong's
  Corollary 3.4 plus a short convention translation.
- Added the reverse-left formula for right support.
- Marked the fork example as the ORT case and the bound example as outside its
  hereditary scope.
- Added a detailed ORT/Armstrong ownership audit in the external-input section
  and a minimal author/title ORT bibliography entry.

Independent ORT, Armstrong, and whole-TeX audits found no remaining ownership,
scope, citation, label, or convention error.  The final PDF was built twice
with `pdflatex`; it has 37 A4 pages and no undefined citation, reference, or
LaTeX warning after the second pass.  The intentionally visible `showkeys`
labels retain the draft's expected overfull boxes.

## Status

Claim 124 remains `proved/agent`, not owner-checked.  The hereditary Dynkin
specialization is `proved/literature` through ORT; the nonhereditary
representation-directed extension remains `proved/agent`.  Claims 126 and 127
and universal OP are unchanged.

## Proposed ledger changes

- Advance the synchronization cutoff to this note.
- Update the current-artifact paragraph with the precise Armstrong/ORT/present
  ownership split and the removal of the duplicated Armstrong proof.
- Add this note as literature-position and expository-audit evidence for claim
  124 without changing its nonhereditary `proved/agent` status.
