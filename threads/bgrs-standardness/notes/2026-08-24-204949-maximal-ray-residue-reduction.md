Date: 2026-08-24T20:49:49+09:00
Agent: codex
Type: theory

# Maximal-ray residue reduction

## Statement

Let `A` be a finite-dimensional basic distributive `k`-category and let
`P = vec(A)`.  Unless `A` is semisimple, choose a nonidentity ray `mu` which
cannot be extended on either side by a nonidentity ray.  If `m` represents
`mu`, then

```text
I = k m
```

is a one-dimensional square-zero ideal satisfying

```text
rad(A) I = 0 = I rad(A).                                      (1)
```

Moreover `A/I` is again distributive and

```text
vec(A/I) = P/(mu),                                            (2)
```

where every product whose value in `P` is `mu` becomes zero.  Thus a
dimension induction reduces standardness to the following square-zero
extension-orbit problem.  After identifying

```text
C = A/I  ~=  k(P/(mu)),
```

compare the extension cocycle of `A` with the canonical extension cocycle of
`kP`.  The comparison must be made modulo automorphisms of `C`, not merely
modulo a change of linear section.

For a normalized extension cocycle `c:C x C -> I` and composable radical
morphisms `f,g,h`, associativity reduces to

```text
c(fg,h) = c(f,gh).                                            (3)
```

Consequently, if `fg=0` and `c(f,g) != 0`, then the zero product is primitive
in the following precise sense:

- if `f=ab` is a proper factorization, then `bg != 0`;
- if `g=bd` is a proper factorization, then `fb != 0`.

In an arrow presentation, the concatenation producing such a pair is
therefore a minimal ray-zero path.  Equation (3) also says that the residual
coefficient is the same at every cut of that minimal path.

## Proof of the residue statement

The nonzero rays of a Hom space of a distributive category form a finite
uniserial flag.  Choose `mu` maximal in the two-sided factor order among the
nonidentity rays.  If `a` is radical and composable with `m`, a nonzero product
`am` or `ma` would represent a proper extension of `mu`; hence both products
are zero.  Multiplication by a semisimple element only rescales `m` at its two
endpoints.  This proves that `I=km` is a two-sided ideal and proves (1).  Since
`mu` is nonidentity, `I` lies in the radical, so (1) also gives `I^2=0`.

Quotienting the relevant uniserial Hom flag by its last one-dimensional term
deletes exactly `mu`.  All other ray orbits remain unchanged: adding a
multiple of the last flag vector to an earlier vector is multiplication by a
unit, and units in the quotient lift to units in `A`.  Composition changes
only when its former value was `mu`.  This proves (2).  Quotients of the
uniserial Hom bimodules remain uniserial, so `A/I` is distributive.  It is
representation-finite whenever `A` is, since an `A/I`-module is an `A`-module
annihilated by `I`.

## The extension cocycle

Put `C=A/I` and `S=I`.  By (1), `S` is a simple `C`-bimodule on which the
radical acts trivially.  Choose a normalized `k`-linear section `s:C -> A`
which is the identity on objects and define

```text
c(f,g) = s(f)s(g) - s(fg) in S.
```

Associativity in `A` is exactly the Hochschild--Mitchell cocycle identity

```text
f c(g,h) - c(fg,h) + c(f,gh) - c(f,g) h = 0.                 (4)
```

When `f,g,h` are radical, the two outer terms vanish by (1), and (4) becomes
(3).

Changing the section by a one-cochain `q:C -> S` changes `c` by

```text
(dq)(f,g) = f q(g) - q(fg) + q(f) g.
```

Thus, on radical morphisms, `(dq)(f,g)=-q(fg)`.  In particular, the value of
`c` on a zero product is invariant under every change of section which fixes
the quotient.

Now suppose `fg=0`.  If `f=ab` and `bg=0`, apply (3) to `(a,b,g)`:

```text
c(f,g) = c(ab,g) = c(a,bg) = 0.
```

Likewise, if `g=bd` and `fb=0`, then (3) for `(f,b,d)` gives
`c(f,g)=0`.  This proves the primitive-zero assertion.  Repeated use of (3)
along a minimal zero path proves equality of the coefficients obtained from
its different cuts.

## Exact orbit formulation

After the inductive identification `C ~= k(P/(mu))`, both `A` and `kP` are
square-zero extensions of `C` by the same simple bimodule `S`.  The
linearization `kP` has a canonical cocycle `c_P`: on ray-basis morphisms its
zero-product part is nonzero exactly when their ray product in `P` was `mu`
and hence becomes zero after deleting `mu`.

There is an important second possibility for `c_A`.  In a ray category the
product of two rays is declared zero not only when all representative products
vanish, but also in the exceptional case where varying representatives fills a
deeper radical subbimodule.  Thus a pair can have zero ray product in `P` even
though the chosen representatives in `A` multiply to a nonzero element of
`I`.  Such a value contributes to `c_A` but not to `c_P`; it is exactly a
singular-product residual.  The ray category therefore determines the
canonical support of `c_P`, but it does **not** predetermine the zero-product
support of `c_A`.

Square-zero extension equivalence gives the exact criterion

```text
A ~= kP

iff the class of c_A lies in the orbit of the class of c_P
    under compatible automorphisms of C and of S.              (5)
```

Here compatibility permits the induced object/ray permutation and identifies
the transported simple bimodule with `S`.  A fixed-quotient change of section
accounts only for coboundaries.  Formula (5) is stronger and is essential:
positive unitriangular automorphisms of `C` can change the primitive
zero-product residuals even though a section change cannot.  In an arrow
presentation their first variation is precisely the Fox substitution map of
the primitive-presentation reduction.

What remains is to remove the additional singular-product values of `c_A`,
normalize the coefficients on the canonical factorizations of `mu`, and
normalize the values on nonzero quotient products, modulo the full
automorphism orbit in (5).  The primitive-zero argument above proves that
every additional zero-product value is concentrated on a minimal ray-zero
path.  Essential contour defects record the compatibility between different
nonzero factorizations.

## Consequences and limitation

This reduction explains conceptually why singular paths occur and why their
residual is concentrated at a single critical place: both facts are direct
consequences of the simple-socle cocycle identity.  It also explains why a
naive induction which holds `A/I` fixed misses the penny correction.  The
penny uses a positive automorphism of the quotient, and its linearized action
is the coupled determinant-two Fox block already recorded in this thread.

The reduction does **not** prove that the orbit in (5) is transitive when
`char(k) != 2`.  That is now the exact remaining local problem.  A complete
proof must show, without the BGRS non-deep-contour classification, that its
reduced correction support is a forest except for the already identified
bicycle blocks, and then exclude every bicycle except the order-two penny by
finite representation type.

## Canonical implications

- Maximal-ray induction is valid only with the full automorphism orbit of the
  standardized quotient; fixed-quotient Hochschild coboundaries are
  insufficient.
- The difference between the zero-product parts of the actual and canonical
  residue extensions is supported only on minimal ray-zero paths, with one
  common coefficient along all cuts.
- The unresolved port-assembly problem can be studied one simple socle ray at
  a time.
