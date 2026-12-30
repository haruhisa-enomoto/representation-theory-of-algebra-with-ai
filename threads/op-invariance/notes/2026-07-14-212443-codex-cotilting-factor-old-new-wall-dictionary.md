Date: 2026-07-14T21:24:43+09:00
Agent: codex
Type: theory

# Cotilting ideal factors give the old/new wall dictionary

## Source and scope

The source is Haruhisa Enomoto, *Classifying exact categories via Wakamatsu
tilting*, J. Algebra 485 (2017), 1--44, DOI
`10.1016/j.jalgebra.2017.04.024`; local arXiv source:
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex`.

The load-bearing statements are:

- Theorem `main1`, source lines 1142--1152: for a functorially finite
  submodule-closed `R` in `mod A`, the ideal quotient `E=(mod A)/[R]`
  carries the exact structure induced by `R`-conflations, has `0`-kernels and
  enough projectives and injectives, with

  ```text
  P(E) = add pi(A, tau^- R),
  I(E) = add pi(DA, tau R),
  ```

  and, under the finite-type condition, is exact equivalent to the
  torsion-free class associated with a `1`-cotilting module.
- The dual quotient-closed statement is explicitly declared immediately
  after the theorem.  Applying ordinary module duality gives an exact torsion
  class, `0`-cokernels, and the analogous old/new wall formulas.
- Proposition `mono`, source lines 1167--1205: for a right noetherian ring,
  `R` is quotient-closed iff it has monic right approximations iff the ideal
  quotient functor preserves epimorphisms (with the stated contravariant
  finiteness).  The submodule/monomorphism statement is dual.

For a representation-finite artin algebra all subcategories are functorially
finite and all wall sets are finite, so the theorem's finiteness conditions
are automatic whenever `R` has the required closure.

## 1. The factor has an exact old/new wall

Let `R` be quotient-closed and put

```text
E_R = (mod A)/[R],       pi: mod A -> E_R.
```

The dual theorem equips `E_R` with a canonical relative exact structure and
an exact equivalence to a torsion class of a module category.  Its exact
projective and injective walls split as

```text
P(E_R) = add pi(A, tau^- R)
       = old projective wall + new projective shell,

I(E_R) = add pi(DA, tau R)
       = old injective wall + new injective shell,
```

where objects already in `R` become zero and overlaps are taken only once.
This is the exact-categorical realization of the marked old-wall/cut state
isolated abstractly in
`2026-07-14-203755-codex-factor-tau-root-rejectivity-deflation-dictionary.md`.

For submodule-closed `R`, the theorem as written gives the torsion-free-class
version with `0`-kernels and the same wall formulas; the handed statements
below dualize.

## 2. Ambient closure versus relative closure

Let `B` be an additive subcategory of `mod A` containing the quotient-closed
`R`, and write `Bbar=pi(B)`.  Ideal-quotient associativity gives

```text
E_R/[Bbar] = (mod A)/[B].                                      (2.1)
```

The module factor-Hom/trace identity therefore gives

```text
B is quotient-closed in mod A
iff for every X outside B, (E_R/[Bbar])(pi A,pi X) != 0.        (2.2)
```

Thus the interval of ambient quotient-closed subcategories above `R` is the
family detected by the **old** projective wall `pi A`.

On the other hand, the exact-category projective-visibility lemma gives

```text
Bbar is deflation-closed in E_R
iff for every X outside B, (E_R/[Bbar])(Q,pi X) != 0
    for some Q in add pi(A,tau^- R).                            (2.3)
```

Thus relative deflation closure allows both old witnesses and witnesses from
the new shell `pi(tau^- R)`.  Consequently

```text
B quotient-closed  =>  Bbar deflation-closed,                  (2.4)
```

but the converse is not formal.  Its exact possible failure is a
**new-wall-only witness**: every old map from `pi A` dies after factoring by
`Bbar`, while some map from `pi(tau^- R)` survives.

Dually, for a submodule-closed `R`, ambient submodule-closed supersets are
detected by the old injective wall `pi DA`, whereas relative
inflation-closure allows the full wall `add pi(DA,tau R)`.

This yields the central dictionary:

```text
old projectives only       <-> ambient quotient closure;
all relative projectives   <-> deflation closure in the factor;
old injectives only        <-> ambient submodule closure;
all relative injectives    <-> inflation closure in the factor.
```

The difference between ambient and relative profiles is supported exactly on
the new `tau^-R`/`tau R` shells.

## 3. Relation with intrinsic rejectivity

The paper's `0`-kernel conclusion gives a useful one-way bridge.  In a finite
exact category with `0`-kernels, every deflation-closed additive subcategory
is right rejective.  Indeed, take a right approximation `f:R_X->X`, factor it
as a deflation `R_X ->> Y` followed by a monomorphism `Y->X`, and use
deflation closure to place `Y` back in the subcategory.  The monomorphism is
then a right approximation.

Therefore, on the theorem's submodule-closed/torsion-free side,

```text
deflation-closed => right rejective.                            (3.1)
```

The converse is not formal: categorical mono-epi morphisms in a torsion-free
class need not be isomorphisms.  Dually, the quotient-closed/torsion-class
factor has `0`-cokernels and

```text
inflation-closed => left rejective.                             (3.2)
```

Thus the paper supplies a partial bridge between the relative exact closure
profiles and the intrinsic rejective profiles, but not their unconditional
identification.

## 4. Inductive use and the first exact discriminator

For a semisimple `S`, `add S` is both submodule- and quotient-closed.  The
paper's corollary realizes `(mod A)/[add S]` by a `1`-cotilting class; when
`S` is simple projective noninjective this is the classical APR factor.  The
one-step projective wall has the explicit coloring

```text
old = pi A,       new = pi(tau^- S).
```

Hence the ambient quotient-closed interval profile above `add S` can be
written schematically as

```text
relative deflation profile
minus new-wall-only profile.                                   (4.1)
```

The dual interval has the analogous `tau S` correction.  A marked relative
OP induction should compare these two shell corrections, not only the full
relative deflation/inflation profiles.  The simple-projective/APR case is the
first exact discriminator; a semisimple packet is the next one.

This does not cover the naked quotient by an arbitrary indecomposable
projective `P`: `add P` is usually neither quotient- nor submodule-closed.
Nor does ordinary OP for the realizing algebra imply relative OP for the
proper torsion(-free) class; relative deflations and inflations retain
kernel/cokernel constraints.

## Proposed ledger changes

- Record the published cotilting ideal-factor theorem as the exact
  realization of the marked old/new factor wall.
- Record equations (2.2)--(2.4): ambient closure is the old-wall-refined
  subfamily of relative closure, and the discrepancy is exactly the
  `tau^-R`/`tau R` new-shell-only sector.
- Record the finite `0`-kernel/`0`-cokernel implications (3.1)--(3.2) as
  one-way bridges to intrinsic rejectivity.
- Refine the marked one-step opportunity: begin with the simple-projective
  APR factor and compare the `tau^-S` and `tau S` shell corrections before
  attempting arbitrary projective deletion.
