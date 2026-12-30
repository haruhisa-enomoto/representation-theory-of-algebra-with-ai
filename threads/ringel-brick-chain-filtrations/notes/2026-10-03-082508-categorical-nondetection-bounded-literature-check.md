# Categorical non-detection: bounded primary-literature comparison

Date: 2026-10-03T08:25:08+09:00
Agent: Codex, Windows/WSL source comparison and reviewer handoff
Status: bounded literature check only. Claim 32 remains proved/agent, not independently audited or owner-checked; novelty remains unverified.

## Exact comparison and outcome

The [all-fields three-arrow proof](2026-10-03-081209-a-brick-invisible-to-finite-categorical-torsion-quotients.md) was returned in full in the conversation so a reviewer without WSL access can inspect it. No independent review result has yet been received. No new speculative examples were pursued.

The bounded check located no statement of either:
1. a fixed brick-labelled cover contracted by every surjective complete quotient onto finite tors B, allowing unrelated finite-dimensional B over another field; or
2. failure of separate detectability under a nonsplit extension with brick middle term.

This is a result of the specified search, not an assertion that those statements are new. The known results below account for substantial portions of the argument. The remaining agent contribution to check is the explicit forcing pattern coupled to the obstruction for ALL categorical targets.

## Closest primary statements

### DIRRT: algebraic quotients and nonregular quotients

Demonet--Iyama--Reading--Reiten--Thomas, Lattice theory of torsion classes: Beyond tau-tilting theory, arXiv:1711.01785v4 (12 August 2024), [source](https://arxiv.org/abs/1711.01785v4), [HTML](https://arxiv.org/html/1711.01785v4).

- Theorem 5.12: T -> T intersect mod(A/I) is a surjective complete lattice map.
- Theorem 5.15(a): a brick-labelled arrow is retained by this map precisely when the ideal annihilates its label. The source uses left modules; for the present right-module convention use EI=0 and the opposite algebra.
- Corollary 4.6 and Theorem 4.7: finite whole torsion lattices are Hasse-regular.
- Section 6.2, paragraph immediately before Theorem 6.3: explicit non-Hasse-regular quotients of the weak order of S4. Consequently, failure of finite torsion lattices to be closed under taking lattice quotients is already known.
- Section 4.3, source label 'theorem forcing': forcing equals filtration order under tau-tilting finiteness.
- Theorem 4.30: forcing equals doubleton extension order under tau-tilting finiteness AND the hypothesis that every brick is a k-stone.

Checkable local locators in references/items/arxiv/1711.01785v4/source/arxiv-source.tex:
lines 390--413 (arbitrary-field convention and meaning of algebraic quotient);
1970--1986 and 2054--2073 (forcing hypotheses);
2504--2516 and 2562--2571 (Theorems 5.12 and 5.15);
2911--2933 (known nonregular quotients).

The quantifier distinction is essential. Exhibiting one nonregular quotient does not show that a fixed cover is absent from every finite categorical quotient: another quotient, or a finer one, could retain it. In the finite-source examples the identity map itself already retains every cover in a torsion lattice. Likewise, algebraic quotients in DIRRT mean the specific maps coming from A/I, not all complete maps onto an abstract lattice tors B.

### The narrower algebraic version is already an immediate consequence

For the same three-arrow example, R is annihilated by (y,z), and S by (x,z). The corresponding quotient algebras are one-arrow path algebras, so Theorems 5.12 and 5.15 give the two pentagon quotients retaining R and S directly. This is a simpler proof of their separate detectability than the general restriction argument in the original note; it changes no claim.

The middle term E is faithful: A has basis e_a,e_b,x,y,z. The two idempotents act on separate vertex summands, while X,Y,Z are linearly independent maps between them. Hence an element acting as zero has all five coefficients zero. Thus a quotient A/I retaining E must have I=0 by Theorem 5.15. In particular no proper algebraic quotient retains E. This narrow obstruction is an elementary application of known theory, not the substantive categorical claim. It says nothing by itself about an unrelated B or a complete map not induced by an algebra quotient.

The proof's additional work is the direct forcing R -> E and S -> E, followed by the two-atom regularity contradiction for every allowed target. No algebraic-quotient hypothesis is made there.

### RST and Barkley: arbitrary complete quotients, not categorical targets

Reading--Speyer--Thomas, The Fundamental Theorem of Finite Semidistributive Lattices, [arXiv:1907.08050v2](https://arxiv.org/abs/1907.08050v2), Theorem 6.3 and the definitions in Section 6: restriction to retained forcing-open labels describes cover-determined complete quotients under the image condition. The target is a maximal-orthogonal-pair lattice; it is not asserted to be the torsion lattice of a finite-dimensional algebra.

Grant T. Barkley, [Infinite root systems in algebra and geometry](https://gtbarkley.org/papers/Thesis.pdf), April 2025:
- Proposition 2.4.27, printed p.42: the same quotient correspondence;
- Corollary 2.4.28, p.43: profiniteness via finite forcing-open neighborhoods;
- Proposition 4.4.4 and Lemma 4.4.5, pp.75--76: the brick factorization system has images/coimages; direct forcing requires an actual submodule or quotient;
- Lemma 4.4.6, p.76: profiniteness over the stated finite field;
- Definition 2.4.29 and Lemma 2.4.30, pp.43--44: polygonal finite approximants, without a tors B realization assertion.

These passages provide the general tools and abstract finite approximation. No categorical-target detection assertion was located in them. Local locators: references/items/arxiv/1907.08050v2/source/arxiv-source.tex:2379--2474 and 2686--2703; references/derived/text/barkley-infinite-root-systems-thesis-full.txt, printed-page markers 42--44 and 75--76.

## Search coverage and limits

The local catalog was queried by torsion, distributivity, support tau-tilting/Kase, and the Thomas survey title. The existing same-session forward-citation snapshots were reused rather than issuing another bulk request:
- references/derived/citations/profinite-priority-2026-10-03-075438/rst-citations.json: 22 deduplicated citing records, provider lookup marked complete;
- .../dirrt-citations.json: 149 records, provider lookup marked complete;
- .../barkley-citations.json: 4 records, for the related affine weak-order paper, not the dissertation;
- .../thesis-citations.json: incomplete dissertation lookup, as already recorded.

"Complete" describes provider pagination, not completeness of the mathematical literature. Titles concerning quotients, congruences, realization, bricks, torsion classes and lattices were screened. These papers were not all read in full.

Focused web searches used combinations of torsion classes, finite/lattice quotients, Hasse-regular, Kronecker, brick forcing, realization and residual finiteness. Many results were off-topic, even with an arXiv domain request; that poor precision is a search limitation, not negative evidence of priority. The following nearby author/publisher sources were screened:
- Hugh Thomas, [An introduction to the lattice of torsion classes](https://arxiv.org/abs/2102.08527v1): local Section 'Algebra quotients and lattice quotients', source lines 992--1164, gives the A/I criterion and brick-labelled covers, not the quantified categorical obstruction.
- Luo--Wei, [Distributivity in lattices of torsion classes over finite-dimensional algebras](https://arxiv.org/html/2303.15802v4): introduction and stated main results concern distributivity, under algebraic-closure/basicness assumptions, not single-cover detection.
- Ryoichi Kase, [From Support tau-tilting Posets to Algebras II](https://link.springer.com/article/10.1007/s10468-026-10416-2), published 19 August 2026: the publisher abstract concerns reconstruction of algebras sharing a support tau-tilting poset. Only abstract and references were accessible; full text was not cleared as a possible source.
- Hanson--You, [Morphisms and extensions between bricks over preprojective algebras of type A](https://arxiv.org/abs/2303.11513v3): abstract-level screen only; its stated subject is Hom/Ext bases and weak exceptional sequences, not categorical finite quotients.

No claim of exhaustive searching, a newly solved named conjecture, or priority certification is made. The construction may be a short unpublished consequence familiar to experts; a separate reviewer should first check the exact forcing/quotient implications before assigning significance.

## Canonical implications

Keep the theorem, field scope and evidence grade of Claim 32 unchanged. Link this bounded comparison from its evidence and the existing ledger. Keep finite adaptive completion as the main positive result. Further examples and a classification campaign remain outside this checkpoint.
