Date: 2026-07-18T19:31:11+09:00
Agent: codex
Type: synthesis

# Sorted-support notation and abstract type-A TeX revision

## Scope

This note records the owner-directed revision of
`representation-directed-graded-op-categorical-proof.tex` after the
abstract trace/right-rejective rewrite.  The purpose was expository: remove
temporary coordinate notation which concealed canonical maps, define the
important word-theoretic objects precisely, and make both running examples
readable without translating through permutations.  No theorem, hypothesis,
dependency, or evidence status changed.

## Canonical categorical notation

- The restriction--defect operator is now written directly in terms of the
  restricted representable functor and the ambient defect.  One-use names such
  as `F_D(M)`, `F_B`, `eta_D`, and auxiliary coordinate aliases were removed.
- All Grothendieck groups continue to use `K_0`, with `K_0^oplus` reserved for
  the split group.  The Cartan, restriction, and Euler maps are displayed in
  their typed order before any coefficient calculation.
- The proof of the restricted-Yoneda lifting criterion now identifies the
  representing object and counit explicitly.  Its right-minimality argument is
  written objectwise: `Hom_A(U,a)` is the identity for every object of the
  subcategory, and evaluation at the representing object and its identity
  forces `a` to be the identity.
- Temporary names were retained only when they denote recurring mathematical
  objects.  In particular, the selected suffix augmented at `a` is
  `D_{>=a}`, and the canonical segment-to-orbit maps and the enlarged graph in
  the reducedness argument retain concise symbols.

## Precise left and right supports

For a Coxeter system `(W,S)` and a word
`Q=s_{j_1}...s_{j_m}`, the TeX now defines

`RedPos_Q(u) = { {d_1<...<d_r} subset [m] | r=ell(u),
s_{j_{d_1}}...s_{j_{d_r}}=u }`.

Lexicographic order is defined by the first differing coordinate, and
`left_Q(u)` is the lexicographic minimum when this set is nonempty.
Colexicographic order is defined by the last differing coordinate, and
`right_Q(u)` is the colexicographic maximum.  Thus the former tautological
display has been removed, and neither definition depends on ambiguous phrases
such as “the first position set spelling `u`.”  The theorem-level formulation
restricts to `u <= w_A`, where nonemptiness follows from the subword property.

Immediately after the definition, the fork word
`R_A=s_1 s_3 s_2 s_1 s_3 s_2` gives the computation

`RedPos_{R_A}(s_1s_3)
 = {{1,2},{1,5},{2,4},{4,5}}`.

The displayed lex order yields
`left_{R_A}(s_1s_3)={1,2}`; the later colex definition yields
`right_{R_A}(s_1s_3)={4,5}`.  The one-letter control
`RedPos_{R_A}(s_1)={{1},{4}}` is also shown.  Armstrong's suffix criterion is
stated self-containedly for an arbitrary Coxeter system and uses the explicitly
defined recurring set
`D_{>=a}={a} union (D intersection {a+1,...,m})`.

## Abstract type-A examples

All symmetric-group, permutation, one-line, and rank-matrix descriptions were
removed from the two examples.  The fork calculation now lives intrinsically
in `W(A_3)`: the AR word represents the longest element, the interval is the
whole Coxeter group, and its length polynomial is obtained from the standard
type-A parabolic tower.

For the bound algebra, the proof works in `W(A_4)`.  It writes
`w_B=w_J s_4 s_3`, with `w_J` the longest element of the standard `A_3`
parabolic, verifies by inversion roots that `e,s_4,s_4s_3` are minimal left
coset representatives, and obtains

`[e,w_B] = W_J disjoint-union W_J s_4 disjoint-union W_J s_4s_3`

with length additivity.  The resulting Poincare polynomial and the 72-element
count agree with the direct closure calculation.  The appendix now represents
each element by a reduced generator word taken from its left support, rather
than by a permutation.

## Audit and build

Three independent read-only passes checked the categorical sections, the
sorted-support and type-A sections, and the complete source.  The later-section
audit independently enumerated all fork supports in the appendix and verified
the bound interval decomposition, inversion roots, and both Poincare
polynomials.  The final global pass found 148 distinct labels with no duplicate
or undefined references or citations, no stale aliases, no permutation-era
residue, and no whitespace or control-byte defects.

The live PDF was rebuilt from the final source with two `pdflatex` passes.  It
has 35 A4 pages and no LaTeX, package, citation, or reference warnings.  Visible
`showkeys` labels remain intentionally rough, as requested for this review
draft.

## Status

This is an expository and notation revision of claims 124, 126, and 127.  The
representation-directed graded OP theorem remains `proved/agent`, not
owner-checked.  Universal OP is unaffected.

## Proposed ledger changes

- Advance the synchronization cutoff to this note.
- Update the current-artifact paragraph to record the precise `RedPos`/lex/colex
  definitions, immediate fork computation, balanced notation policy, and
  abstract type-A examples.
- Add this note as the latest expository audit evidence for claim 124; do not
  change any claim statement or status.
