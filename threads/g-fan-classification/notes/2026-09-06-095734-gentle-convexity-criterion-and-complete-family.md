# Gentle convexity and the complete rank-four gentle family

Date: 2026-09-06T09:57:34.819879+09:00
Agent: Codex
Status: proved/agent from the exact literature inputs below

For a finite-dimensional gentle algebra over any field, g-convexity in
the campaign's convention is equivalent to representation finiteness.
Consequently the 222-class rank-four census closes the entire convex
gentle family, including 180 connected classes over every field.

## Literature inputs and conventions

Pierre-Guy Plamondon, *τ-tilting finite gentle algebras are
representation-finite*, Pacific Journal of Mathematics 302 (2019), 709–716,
arXiv:1809.06313v3, `arxiv-source.tex:220–222`, states that a gentle
algebra is τ-tilting finite if and only if it is representation-finite.
The base field is explicitly arbitrary at line 238. This exact statement
has status proved/literature.

Jonah Berggren, *Flows on Gentle Algebras*, arXiv:2507.12688v2,
`main.tex:2113–2127`, proves convexity of the g-polyhedron of a gentle
algebra. The field is assumed algebraically closed at line 344.
The distinction between this polyhedron and AHIKM's g-polytope is explicit
at lines 1930–1947: Berggren takes the closure of the union of g-simplices.
For a τ-tilting finite algebra the union is finite and already closed,
so the two notions coincide. Therefore representation-finite gentle
algebras over an algebraically closed field are g-convex in our convention.
This precisely scoped implication has status proved/literature.

The abstract's broader use of g-convexity for representation-infinite
gentle algebras does not apply to the campaign: its completed polyhedron
can be convex while the uncompleted union of g-simplices is not.
AHIKM I, arXiv:2203.15213v4, `arxiv-source.tex:3086–3110`, proves that
our g-convexity implies g-finiteness, and hence τ-tilting finiteness.

## Proof over arbitrary fields

If a gentle algebra is g-convex, AHIKM's theorem gives τ-tilting finiteness
and Plamondon's arbitrary-field theorem gives representation finiteness.

Conversely fix a representation-finite gentle presentation over k.
The [finite-string field-independence lemma](2026-09-06-091746-field-independence-of-finite-string-g-fans.md)
transfers its representation finiteness and full integral g-fan to an
algebraic closure of k. Berggren's theorem makes that fan convex; equality
of the coordinate fans transfers convexity back to k. This direction is
an agent deduction, not a claim that Berggren assumed arbitrary fields.

## Rank four

The [complete finite-gentle census](2026-09-06-094643-finite-gentle-rank-four-classification.md)
enumerates every representation-finite gentle presentation of rank four
up to bound-quiver permutation and opposite, computes all its fans, and
deduplicates by the campaign's projective-cone equivalence. It gives exactly
222 fan classes, with 180 connected classes and 42 decomposable classes.
The criterion just proved shows that no representation-infinite gentle
algebra contributes another convex fan. The same representative presentations
work over every field.

## Canonical implications

The rank-four gentle classification is complete within all gentle algebras.
Convexity of the finite gentle examples is already explained by Berggren's
general theorem; the census and its coordinate classification are separate
computational assertions. No novelty claim is made for either the general
criterion or the finite class count.
