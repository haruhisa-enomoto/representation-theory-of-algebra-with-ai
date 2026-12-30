Date: 2026-07-18T10:23:05+09:00
Agent: codex
Type: handoff

# Categorical proof TeX rewrite and compilation

The owner authorized a separate TeX rewrite of the representation-directed
graded OP proof after the categorical-and-combinatorial simplification
campaign.  The pre-existing detailed proof was preserved unchanged as
`threads/op-invariance/representation-directed-graded-op-detailed-proof.tex`.
The new manuscript is
`threads/op-invariance/representation-directed-graded-op-categorical-proof.tex`,
with compiled PDF
`threads/op-invariance/representation-directed-graded-op-categorical-proof.pdf`.

The rewrite uses the following proof architecture:

1. simple-functor resolutions give the inverse Hom matrix;
2. the mixed representable/simple basis and restricted Yoneda give the
   quotient-closure criterion;
3. translation orbits and irreducible arrows give a simple orbit graph and
   the full Auslander--Reiten word;
4. for a reduced selected subword, the principal inverse is the Hom matrix of
   the actual ideal factor;
5. Armstrong's sorted-support criterion and an explicit coordinate comparison
   at the first nonreduced prefix identify the nonnegative mixed bases;
6. vector-space duality gives right-sorted supports, and the Bruhat subword
   property gives the graded OP formula.

The manuscript includes the fork orientation of `A3` and a nonhereditary
bound-quiver algebra as running examples.  Their Auslander--Reiten quivers,
Hom and mesh matrices, full trace and joint-evaluation closure calculations,
orbit words, ideal factors, sorted supports, and final rank polynomials are
all displayed.  Labels are visible through `showkeys`.  The section on the
Auslander--Reiten word now uses only defined statements about translation
orbits, directed path order, and occurrences; earlier exploratory terminology
was removed.

Three independent read-only audits were used in the final pass:

- the categorical audit found no remaining gap or circularity in restricted
  Yoneda, the reduced ideal-factor Hom theorem, or the first-nonreduced-prefix
  coordinate calculation;
- the example audit independently verified every Hom/mesh calculation,
  closure table, support table, and both rank polynomials;
- the source audit checked self-contained result statements, terminology,
  visible labels, and references.

The final build command was two consecutive runs of
`pdflatex -interaction=nonstopmode -halt-on-error
representation-directed-graded-op-categorical-proof.tex` in the thread
directory.  The result is a 33-page A4 PDF with no undefined references,
citations, or LaTeX warnings.  The deliberately visible draft labels and long
running title produce overfull boxes, as accepted by the owner for this draft.

This is an expository rewrite of the existing `proved/agent` proof package.
It does not change claim 124 or any supporting claim's correctness status and
is not an owner check.

## Proposed ledger changes

- Record the owner's authorization of the separate TeX rewrite and the two
  new manuscript artifacts.
- Advance the synchronization cutoff to this note without changing any claim
  status.
