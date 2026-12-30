Date: 2026-07-18T20:41:26+09:00
Agent: codex
Type: synthesis

# Radical-square-zero `A_3` sorting-lattice TeX revision

## Owner request and scope

The owner requested that the self-contained representation-directed graded-OP
TeX report keep the hereditary fork `A_3` example first, add the smallest
nonhereditary representation-directed example

`C = k(1 -> 2 -> 3)/<ba> = kQ/rad^2`

as the second running example, and keep the larger bound-quiver example last.
Because the hereditary Dynkin case is already covered by
Oppermann--Reiten--Thomas, the complete sorting-lattice calculation and Hasse
diagram were to be given only for `C`.

## Revision

The report now treats the five indecomposable `C`-modules in Hom-compatible
order

`C_3, C_23, C_2, C_12, C_1`.

It gives the two almost-split sequences, a paper-style AR quiver, all five
Euler identities, the full trace and joint-monic calculations, and the
quotient and submodule implications.  The AR orbit graph is type `A_3`, with
full word

`R_C = s_2 s_1 s_2 s_3 s_2`.

Its inversion roots are

`alpha_2, alpha_1+alpha_2, alpha_1,
 alpha_1+alpha_2+alpha_3, alpha_2+alpha_3`,

so the word is reduced.  The report works out both a positive and a negative
restriction--defect example and records every left- and right-sorted support in
an 18-row appendix table.

The general exposition now also states explicitly that the quotient-closed
lattice is the opposite of Armstrong's sorting lattice:

`([e,w_A], <=_R)^op ~= QCl(A)`.

For sorted position sets `D(u)` it gives

`D(u join_R v)=D(u) union D(v)` and
`D(u meet_R v)=int_R(D(u) intersection D(v))`,

together with the resulting quotient-closure operator, anti-exchange axiom,
rank, and cover description.  It also distinguishes the word-dependent
sorting lattice from the abstract Bruhat interval and records precisely which
commutation changes preserve the construction.

For `C`, parabolic decomposition gives

`[e,w_C] = W_{1,2} disjoint_union W_{1,2}s_3
                    disjoint_union W_{1,2}s_3s_2`,

and hence

`sum_{u<=w_C} t^ell(u) = (1+t)(1+t+t^2)^2`.

The left-sorted supports are exactly the subsets `D` of `{1,...,5}` satisfying

`3 in D => 2 in D`, and `5 in D => 4 in D`.

Thus Armstrong's sorting lattice is `C_2 x C_3 x C_3`, and the
quotient-closed lattice is its opposite.  The new Hasse diagram has all 18
vertices and 33 covers, with rank sizes `1,3,5,5,3,1`; its top is `mod C` and
its bottom is `0`.  The hereditary fork's previously complete lattice table
was removed so that the nonhereditary example carries the demonstration.

## Audit and compilation

Three independent checks rederived the `C` roots, supports, closure rules,
parabolic interval, all 18 support-table rows, and the 18-vertex/33-edge Hasse
diagram.  A separate global pass checked the order reversal and the sorting
join, meet, closure, anti-exchange, and cover formulas.  No discrepancy was
found.  Two final `pdflatex` passes produced a 42-page PDF with no undefined or
multiply defined reference and no LaTeX error.  The remaining overfull boxes
are the deliberately visible draft labels accepted by the owner.

This is an expository extension and worked verification of claim 124.  It does
not change that claim's `proved/agent` status and is not an owner check.

## Proposed ledger changes

- Update the owner-facing artifact description from two to three running
  examples and from 37 to 42 pages.
- Record the nonhereditary radical-square-zero `A_3` calculation, its
  `C_2 x C_3 x C_3` sorting lattice, and its complete quotient-closed Hasse
  diagram under claim 124.
- Add this note and the revised TeX report to claim 124's evidence without a
  status change.
