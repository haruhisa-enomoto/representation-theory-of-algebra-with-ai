# Literature for the geometric inputs in the brick chain manuscript

Date: 2026-09-06T16:51:40+09:00
Agent: Codex

Scope: owner-requested literature search against manuscript 099d7960.
No manuscript revision was requested in this turn or performed. This note
records citation coverage and editorial opportunities, not new mathematics.

Update: the owner's downloaded originals were subsequently checked; see
[the Heintz/Schmid source check](2026-09-06-170035-heintz-schmid-source-check.md).
It resolves the original-source limitation below and distinguishes Schmid's
finite-zero-set theorem from the isolated-point formulation.

## Isolated zeros: Lemma 3.1

The exact input is: over an algebraically closed field of arbitrary
characteristic, any common zero set in affine N-space defined by finitely many
polynomials of degree at most e has at most e^N isolated points, including
when it also has positive-dimensional components.

A directly checked statement is Terence Tao, “Bezout's inequality” (23 March
2011), Theorem 5:
https://terrytao.wordpress.com/2011/03/23/bezouts-inequality/ .
The setup assumes an algebraically closed field, with no characteristic-zero
restriction, and orders the degrees D_1 >= ... >= D_s >= 1. For s >= N,
the number of zero-dimensional components is at most D_1 ... D_N. For s < N
there are no zero-dimensional components, by the dimension bound stated
in the same introduction. Constant and zero equations are handled by
discarding them or treating the empty zero set separately. This gives the
manuscript lemma immediately. Coverage: proved/literature for this formulation
in Tao's exposition. His proof uses classical algebraic sets, not schemes.

Tao attributes the inequality to Heintz and his proof approach to Schmid:

- J. Heintz, “Definability and fast quantifier elimination in algebraically
  closed fields”, Theoretical Computer Science 24 (1983), 239–277,
  https://doi.org/10.1016/0304-3975(83)90002-6 .
- J. Schmid, “On the affine Bezout inequality”, Manuscripta Mathematica 88
  (1995), 225–232, https://doi.org/10.1007/BF02567819 .

Their bibliographic identities were located, but their original theorem
statements were not obtained. Do not yet assign either an exact theorem
locator for the full isolated-point formulation. Tao's draft Spending
symmetry also gives this as Theorem 8.4.6; its publication status was not
established and it should not be described as a published book.

The existing Lachaud–Rolland citation is checked and valid: “On the number
of points of algebraic sets over finite fields”, JPAA 219 (2015), 5117–5136,
Theorem 1.1, DOI 10.1016/j.jpaa.2015.05.008. Local source:
`references/items/arxiv/1405.3027v2/source/`, TeX lines 154–228.
It bounds cumulative degree after intersecting hypersurfaces. Applying it
directly to s equations gives e^s, not e^N, so it does not by itself remove
our reduction to N equations. A citation to the isolated-point version above
would remove both that reduction and the preparatory degree discussion.

Two tempting sources have characteristic-zero scope and cannot silently
replace our full-field lemma:

- Bürgisser–Scheiblechner, J. Symbolic Computation 44 (2009), 1114–1136,
  Section 2.1.3, DOI 10.1016/j.jsc.2008.02.009. The exact degree bound is
  stated, but Section 2.1.1 restricts the field to characteristic zero.
- Hashemi–Heintz–Pardo–Solernó, J. Symbolic Computation 106 (2021), 1–22,
  DOI 10.1016/j.jsc.2020.11.003. The theorem labeled `weak` explicitly
  assumes characteristic zero; checked local arXiv source 1701.04341v1,
  lines 757–765. Cite the published article if used.

## Generic submodules and intersection counts: Section 4

H. Derksen, A. Schofield and J. Weyman, “On the number of subrepresentations
of a general quiver representation”, J. London Math. Soc. (2) 76 (2007),
135–147, https://doi.org/10.1112/jlms/jdm043 .

Checked source: `references/items/arxiv/math-0507393v2/source/arxiv-source.tex`,
lines 379–444 and 940–1040. The existing published-version derivative
`references/derived/text/derksen-schofield-weyman-benson-version-comparison.txt`
confirms Proposition 3, Corollary 12 and Proposition 13 with those numbers.

- Section 3 states that the general fiber is finite and reduced when the
  Euler pairing is zero, and defines its cardinality.
- The proof of Corollary 12 identifies the tangent space with Hom(U,M/U)
  and establishes its vanishing for every point in a general fiber.
- Proposition 13 is exactly the simultaneous genericity assertion for
  prescribed nonempty invariant open loci for submodules and quotients.
- Proposition 3 and the subsequent expansion give the Schubert cycle
  formula and translate it into a cardinality formula for the reduced
  general fiber.

These are proved/literature inputs under our acyclic-quiver and complex-field
hypotheses. The manuscript can state their relevant combination and cite it,
removing its repeated incidence-bundle, properness and bad-locus arguments.
It can also remove the square-Jacobian and multiplicity-one argument from
the counting proof: reducedness and the cycle formula are already supplied
by DSW. Keep the specialization to our two rectangles and the subsequent
Littlewood–Richardson algebra, which explain the actual construction.

## Section 2: keep the short translation

The Hom-openness lemma is a kernel-rank condition in local coordinates.
The subsequent open-singleton argument is the short module-theoretic
application that proves our result; it should remain visible. The quadratic
graph-invariance equations also remain necessary to explain why the bound
uses degree two.

Caldero–Reineke's local source math-0611074v2, Section 4, proves the quiver
Grassmannian tangent formula, but its acyclic path-algebra setting does not
directly cover arbitrary finite-dimensional algebras in our Section 2.
Do not use it as an unqualified full-scope replacement for the current short
scheme remark. No exact arbitrary-algebra citation was established here.
