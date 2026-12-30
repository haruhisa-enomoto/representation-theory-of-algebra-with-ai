# Heintz and Schmid: checked scope of the affine Bezout inputs

Date: 2026-09-06T17:00:35+09:00
Agent: Codex

Checked the published papers of Heintz and Schmid for Lemma 3.1.

## Canonical sources

- Joos Heintz, *Definability and fast quantifier elimination in algebraically
  closed fields*, Theoretical Computer Science 24 (1983), 239–277.
  DOI: 10.1016/0304-3975(83)90002-6.
  `references/items/papers/heintz-1983-definability/original/paper.pdf`.
- Joachim Schmid, *On the affine Bezout inequality*, Manuscripta Mathematica
  88 (1995), 225–232. DOI: 10.1007/BF02567819.
  `references/items/papers/schmid-1995-affine-bezout/original/paper.pdf`.

Each item has bibliographic metadata and the
original's hash. The source catalog was regenerated. Reusable page-delimited
derivatives are `references/derived/text/heintz-1983-definability.txt`
(PDF pages 1–15), `heintz-1983-definability-remainder.txt` (pages 16–39), and
`schmid-1995-affine-bezout.txt` (all eight pages), with extraction metadata.
The two principal theorem statements were checked against rendered page images,
since the extracted mathematical symbols are unreliable.

## What the published theorems actually say

**Heintz, Theorem 1, printed p. 251 (PDF p. 13):** for constructible subsets
X,Y of affine n-space, deg(X intersect Y) <= deg X * deg Y.
His degree for closed reducible sets is the sum of the degrees of all
irreducible components, including those of lower dimension (Definition 1
and Remark 2(1), printed p. 246, PDF p. 8). The geometric argument is not
restricted to characteristic zero. Evidence: proved/literature for this
intersection-degree inequality. It covers improper intersections, and therefore
is suitable for varieties having both positive-dimensional components and
isolated points.

**Schmid, Theorem 3.1, printed p. 230 (PDF p. 6):** if the *entire* common
zero set of f_1,...,f_m in algebraic closure of k is finite, its cardinality
is at most the product of the largest n degrees. The arbitrary-field notation
is on printed p. 226. Evidence: proved/literature for this finite-zero-set
statement. Section 1 introduces a U-resultant; Section 2 gives specialization
and regular-sequence lemmas; Section 3 proves the inequality.

Thus Schmid's theorem is not a direct citation for our lemma, whose zero set
can have positive-dimensional components. In particular, do not attribute
Tao's isolated-component formulation verbatim to Schmid's Theorem 3.1.
Heintz's theorem is also not verbatim our e^N formulation: it is the general
inequality from which that formulation follows.

## Short deduction from Heintz

The following deduction is proved/agent; the imported degree inequality is
proved/literature. For an irreducible affine variety W of dimension r and
degree delta, and a common zero set Z of polynomials of degrees at most e,
the number of isolated points of W intersect Z is at most delta * e^r.

Induct on r. For r=0 the assertion is immediate. If W is contained in Z
and r>0 there are no isolated points. Otherwise choose one defining
polynomial f that does not vanish identically on W. Every irreducible
component W_j of W intersect V(f) has dimension at most r-1, and Heintz
gives sum_j deg W_j <= e * delta. Every isolated point of W intersect Z
is an isolated point of W_j intersect Z for some j. Apply induction and sum:

    # isolated points <= sum_j deg(W_j) * e^(r-1) <= delta * e^r.

Take W to be affine N-space. This yields precisely Lemma 3.1. This deduction
avoids the manuscript's choice of N generic linear combinations and the
argument preserving isolated components through that choice.

## Editorial assessment

Heintz is the preferable primary citation. State the isolated-zero bound as
a consequence of the affine Bezout inequality, with `[Heintz, Theorem 1]`,
rather than presenting it as a verbatim quoted theorem. The detailed existing
proof can be replaced by this citation and, if desired, a short induction
paragraph. The full deduction above remains available as internal evidence.
Schmid is useful as an elementary account of the finite-zero-set case, but
need not be added to the manuscript merely because it was downloaded.

This source check resolves the previously unchecked Heintz/Schmid locators
in the earlier geometric-literature note. It does not change the brick-chain
theorems or their evidence status, and does not authorize manuscript revision.
