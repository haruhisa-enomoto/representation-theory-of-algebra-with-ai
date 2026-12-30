# Domesticity and initial-ideal degenerations

Date: 2026-09-13T21:32:35+09:00
Agent: /root
Evidence: proved/agent; source dependencies identified below

Let k be algebraically closed. For a tame algebra A let μ_A(r) be the
least number of polynomial one-parameter families needed to cover, up to
finitely many exceptions, its r-dimensional indecomposable modules.
The frozen FDA23-068 asks whether the condition μ_A(r)≤n for every r
is open in the variety of d-dimensional algebras, for each fixed n,d≥1.

The first construction test excludes a natural class of possible witnesses:
an admissible initial-ideal degeneration of a basic special biserial
algebra cannot lower its domesticity bound. This is a route obstruction,
not a proof of openness or a resolution of FDA23-068.

## Quotients and finite exceptions

If C is a quotient of a tame algebra D, then

`μ_C(r) ≤ μ_D(r)` for every r.

To see this, take a minimal list of D–k[t] bimodules free of rank r
over k[t]. In a basis, the D-action is given by polynomial matrices.
For any one family, the condition that the quotient ideal annihilates a
fiber is a finite system of polynomial equations in t. Either every
matrix is identically zero, in which case the entire family is a
C–k[t] bimodule, or only finitely many parameters satisfy the condition.
Discard the latter families and add their finitely many surviving fibers
to the finite exceptional list. Inflation preserves indecomposability
and isomorphism classes, proving the inequality.

Consequently, if all but finitely many isomorphism classes of
indecomposable D-modules are annihilated by the quotient ideal, then
μ_C(r)=μ_D(r): the reverse inequality follows by inflating the C-families.
The statement concerns the actual numbers of families, not just tameness.

## A monomial quotient of a special biserial algebra

Write A=kQ/I, where I is admissible and A is basic special biserial.
Let S₀ be the sum of the socles of the indecomposable projective-injective
modules Ae_i that are not uniserial. The standard associated string
algebra is

`Ā = A/S₀ = kQ/J`,

where J is a monomial ideal containing I. The definitions are checked in
Guo–Liu–Ye, arXiv:2403.06684v2, source lines 265–279.

For completeness, an indecomposable A-module not annihilated by S₀ must
be one of the indicated projective-injectives. Indeed, nonzero action by
soc(Ae_i) gives a map Ae_i→M nonzero on that simple socle. The socle is
essential in the indecomposable injective Ae_i, so the map is injective.
It splits because Ae_i is injective. Indecomposability forces M≅Ae_i.
There are only finitely many such modules. The preceding argument gives

`μ_A(r) = μ_Ā(r)` for all r.

## Initial ideals cannot remove these families

Choose weights on the arrows of Q, and form the initial ideal I_ω using
either consistent extremal-weight convention. Assume I_ω is admissible
and that B=kQ/I_ω is the special fiber of the intended finite-dimensional
flat weight degeneration. Since J is monomial and I⊆J, every monomial
term of every element of I belongs to J. Hence

`I_ω ⊆ J`.

It follows that B surjects onto Ā. If B is tame, quotient monotonicity
therefore gives

`μ_A(r) = μ_Ā(r) ≤ μ_B(r)` for every r.

In particular, if B is m-domestic with m≤n, so is A. Thus such a
degeneration cannot have a special fiber inside the bounded-domestic
locus and a general fiber outside it. This argument does not assume
that every deformation is a weight degeneration, or that every algebra
in a neighborhood of a special biserial point is special biserial.

For Brauer graph algebras, the radical associated graded degeneration
is an explicit instance: Guo–Liu–Ye describe I′ for gr(A) and the
associated string ideal J=I₁ in source lines 416–429 and 454–462;
their formulas show I′⊆I₁. Their classification is not needed for the
inequality above.

## Sources and exact boundary

- Jan Schröer, *Atlas of Finite-Dimensional Algebras*, December 29, 2023
  snapshot, pp. 36–37: definition of μ_A(r) and n-domestic; p. 309,
  Problem 15.46: the frozen target. The existing source transcription
  was visually audited when the catalog was created.
- Claus Michael Ringel, *Combinatorial Representation Theory: History
  and Future*, in Happel–Zhang (eds.), *Representations of Algebras* I
  (2002), pp. 122–144; [author manuscript](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf),
  PDF page 16, Problem 15. This asks the same numerical openness
  question. The current forward-citation attempt for this source remains
  incomplete: Semantic Scholar returned 429; OpenAlex did not resolve
  the exact title. No comprehensive openness audit is claimed.
- Jing Guo, Yuming Liu, Yu Ye, *The associated graded algebras of Brauer
  graph algebras II: infinite representation type*,
  [arXiv:2403.06684v2](https://arxiv.org/abs/2403.06684v2), May 15, 2024.
  Exact local source:
  `references/items/arxiv/2403.06684v2/source/arxiv-source.tex`.
  Lines 248–250 match the numerical domesticity convention; the other
  load-bearing locators are stated above. This version is used instead
  of silently identifying it with the 2025 journal version.

## Canonical implications

FDA23-023 is released after its third-turn review: projective extensions
of C(2,3,6) fail, and no specific nonprojective candidate or general proof
route survived the review. This is an agent allocation decision, not an
owner parking decision.

FDA23-068 is the new target; its first substantive turn includes this
source audit and construction test. A counterexample must leave the
initial-ideal degenerations of special biserial algebras treated above.
The next test should examine an explicit family with genuinely varying
isomorphism classes, rather than another weight degeneration of this kind.
No candidate or full resolution is claimed; the Atlas total stays 13/70.
