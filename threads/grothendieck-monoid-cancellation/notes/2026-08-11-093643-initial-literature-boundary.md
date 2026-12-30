# Initial literature boundary for the cancellation campaign

Date: 2026-08-11T09:36:43+09:00
Agent: codex
Type: literature synthesis

## Question and terminology

For a torsion class or torsion-free class `E` in a representation-finite
module category, equipped with the induced exact structure, the live question
is whether its Grothendieck monoid `M(E)` is cancellative. The tentative word
“reduced” in the opening conversation is not the target: reduced means that
zero is the only invertible element, and this is automatic for every exact
category Grothendieck monoid.

The natural map `M(E) -> K_0(E)` has image `K_0^+(E)` and its induced map from
the largest cancellative quotient is an isomorphism

```text
M(E)_can  ~=  K_0^+(E).
```

Under the finite-injective-dimension perpendicular realization used for
functorially finite torsion(-free) classes, this positive cone is the monoid of
dimension vectors. Therefore the full monoid is isomorphic to that
dimension-vector monoid exactly when the natural map is injective, equivalently
when `M(E)` is cancellative.

## Exact source check

Primary source: Haruhisa Enomoto, *The Jordan--Hölder property and Grothendieck
monoids of exact categories*, arXiv:1908.05446v3. Local source:
`references/items/arxiv/1908.05446v3/source/arxiv-source.tex`.

- Lines 903--916 prove that `M(E)` is reduced for every skeletally small exact
  category.
- Lines 975--988 identify the group completion with `K_0(E)` and the image with
  `K_0^+(E)`; Appendix lines 3325--3338 identify this image as the largest
  cancellative quotient.
- Lines 1273--1322 give the perpendicular hypothesis and identify the
  cancellative quotient with the dimension-vector monoid.
- Lines 1366--1380 place functorially finite torsion classes and torsion-free
  classes under that hypothesis.
- Lines 2992--3029 give a functorially finite torsion-free Kronecker example
  with noncancellative monoid, but it has infinitely many indecomposables.
- Lines 3031--3168 give a finite-indec noncancellative extension-closed exact
  category, but not a torsion(-free) class.
- Lines 3173--3201 pose exactly the missing intersection: a finite-indec
  torsion-free class with noncancellative monoid, and restate the
  dimension-vector description of the cancellative quotient.

The later Enomoto--Saito paper, *Grothendieck monoids of extriangulated
categories*, arXiv:2208.02928v2, confirms at its introduction lines 431--432
that exact-category Grothendieck monoids are reduced, but it studies a different
localization/intermediate-category direction and does not by itself close the
finite torsion(-free) cancellation problem.

## Campaign boundary

No source presently checked supplies either a representation-finite
torsion(-free) counterexample or a universal positive theorem. The campaign
therefore begins at the exact open boundary stated in the 2019 paper.

## Canonical implications

- The new thread records `reduced` as settled background and `cancellative` as
  the exact target.
- The identification with a dimension-vector monoid is recorded only for the
  cancellative quotient until injectivity is established.
