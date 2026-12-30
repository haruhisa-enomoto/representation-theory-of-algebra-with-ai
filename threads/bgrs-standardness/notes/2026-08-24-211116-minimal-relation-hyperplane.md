Date: 2026-08-24T21:11:16+09:00
Agent: codex
Type: theory

# A maximal residue is one minimal-relation hyperplane

## Statement

Retain the maximal-ray residue situation of the preceding note.  Thus
`I=k m` is the ideal represented by a maximal nonidentity ray
`mu:x -> y`, and

```text
rad(A) I = 0 = I rad(A),        C=A/I.
```

There are two cases.

1. If `mu` is irreducible, hence an arrow of the ray quiver, then the
   extension is automatically the standard one.
2. If `mu` is not irreducible, then `I` is contained in `rad^2(A)`, so `A`
   and `C` have the same quiver `Q`.  After a presentation of `C`, put

   ```text
   C = kQ/J,                    R = J/(Q^+J + JQ^+).
   ```

   Here `R` is the space of minimal relations.  The algebra `A` is obtained
   by choosing a nonzero functional

   ```text
   lambda : R(y,x) -> k                                      (1)
   ```

   and replacing `J` by the inverse image of `ker(lambda)`.  Equivalently,
   one deletes exactly one minimal relation, namely the direction dual to
   `lambda`.  Under the usual relative-bar identification,

   ```text
   HH^2(C,I) = R(y,x)^*.                                     (2)
   ```

After the inductive identification `C ~= k(P/(mu))`, the standard extension
`kP` supplies a distinguished functional `lambda_P`.  Standardness of this
residue step is exactly the assertion that `lambda_A` and `lambda_P` lie in
the same orbit under compatible automorphisms of `C` and nonzero rescaling of
`I`.

In particular, every primitive residual at this induction step has the same
ordered endpoint pair `(x,y)`.  Singular paths with different endpoints are
handled at different maximal-ray steps.  Thus the global BGRS theorem saying
that two singular length-two paths cannot share an arrow is not needed for
this induction scheme: distributivity gives at most one arrow between any
ordered pair of vertices, so two distinct length-two paths sharing their first
arrow have different termini, and dually two sharing their second arrow have
different origins.

## The irreducible case

Suppose `mu` is an arrow.  Then `I` is not contained in `rad^2(A)`.  A product
of two radical morphisms cannot have a nonzero component in `I`, since such a
component would imply

```text
0 != I intersection rad^2(A),
```

and the one-dimensionality of `I` would force `I` to be contained in
`rad^2(A)`.  A normalized square-zero extension cocycle therefore vanishes on
all radical pairs; it also vanishes whenever an input is an identity.  Hence
the cocycle is zero.  The quotient bimodule structure of `I` is already fixed
by the source and target of `mu`, so the extension is the same split arrow
extension as the linearization of the ray category.  This proves case 1.

## The relation functional

Now assume `I` is contained in `rad^2(A)`.  Choose lifts to `A` of the arrows
of `C`.  They give compatible surjections

```text
kQ -> A -> C.
```

Write `K` for the first kernel and `J` for the composite kernel.  Then

```text
K subset J,                 J/K = I.                          (3)
```

If `r` belongs to `J` and `a` is a positive-length path composable with it,
the images of `ar` and `ra` in `A` belong respectively to `rad(A)I` and
`Irad(A)`, and hence vanish.  Therefore

```text
Q^+J + JQ^+ subset K.                                        (4)
```

Choose the generator `m` of `I`.  For `r in J`, define `lambda(r)` by

```text
image_A(r) = lambda(r) m.
```

Equations (3)--(4) say that `lambda` induces a nonzero functional on `R`,
supported only on `R(y,x)`, and that

```text
K = {r in J : lambda(r)=0} + Q^+J + JQ^+.
```

More invariantly, `K` is the complete inverse image in `J` of the hyperplane
`ker(lambda)`.  This proves (1) and the deleted-relation description.

Conversely, a functional on `R(y,x)` defines a square-zero extension by the
simple bimodule at `(x,y)`: evaluate each minimal relation in the chosen
multiple of `m`, while every radical multiple of a relation remains zero.
The associativity conditions are precisely the relative bar cocycle
conditions.

For completeness, apply `Hom_{C-C}(-,I)` to the normalized relative bar
resolution over the vertex algebra `E`.  Since `rad(C)` annihilates `I` on
both sides, the outer differential terms vanish.  In degrees one and two the
complex is

```text
Hom_E-E(rad C,I)
  -> Hom_E-E(rad C tensor_E rad C,I)
  -> Hom_E-E(rad C tensor_E rad C tensor_E rad C,I),
```

with the differentials given by multiplication of adjacent factors.  Its
degree-two cohomology is the dual of the kernel of the multiplication
presentation modulo left and right radical multiples, which is exactly the
minimal-relation space `R(y,x)`.  This proves (2).

## What the functional records

Choose the familiar primitive generators of `J`:

- a minimal ray-zero path gives a monomial minimal relation;
- an essential contour gives a binomial minimal relation, after redundant
  interlaced relations have been removed.

The value of `lambda_A` on a monomial relation is an ordinary deeper product
in `I`.  It agrees with `lambda_P` when the ray product in `P` is `mu`; it is
an unwanted singular residual when the ray product is zero.  The value on a
binomial relation is the difference, in the `m` direction, between its two
factorizations; it is an essential-contour residual.  Thus the old two-stage
semi-normalization problem is one orbit problem for a functional on `R(y,x)`.

The action can be expressed without choosing relations by the natural action
of `Aut(C)` on `HH^2(C,I)`.  In a quiver presentation it is the action of
vertex-compatible changes of arrows preserving `J`; its first variation is
the Fox substitution matrix.  Rescaling `m` rescales the functional.  The
standardness criterion is consequently

```text
lambda_A in (Aut(C) x k^*) . lambda_P.                        (5)
```

## Consequences and remaining obstruction

This formulation removes one source of BGRS bookkeeping.  Their singular
disjointness theorem is needed when all arrow representatives are normalized
simultaneously in `A`: two residuals with different endpoints may compete for
one arrow.  Maximal-ray induction has already absorbed every other endpoint
pair into the standardized quotient `C`; an automorphism of `C` cannot destroy
its standardness.  Only the single functional (1) remains.

What is not yet proved is transitivity in (5).  The precise next target is now
local: for a representation-finite standard quotient `C` and a simple
bimodule `I`, prove that all relation functionals producing the prescribed ray
extension are in the canonical orbit when two is invertible.  The order-`q`
bicycle calculation says that the only expected failure of separability is
the derivative of a local power map; higher orders are already excluded by
the fixed critical residue.

## Canonical implications

- Maximal arrows require no correction and may be removed immediately in the
  induction.
- Every nontrivial induction step is a hyperplane-orbit problem in the
  minimal relations for one endpoint pair.
- The campaign no longer needs a simultaneous singular-path disjointness
  theorem across different endpoint pairs.
