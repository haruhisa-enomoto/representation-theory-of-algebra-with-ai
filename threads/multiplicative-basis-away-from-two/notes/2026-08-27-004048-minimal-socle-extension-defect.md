# The binary defect of a minimal socle extension

Date: 2026-08-27T00:40:48+09:00
Agent: codex

## Purpose

This note gives an exact induction interface for constructing normed
multiplicative bases.  Passing across a one-dimensional minimal ideal does not
create a large collection of unrelated lifting choices.  It creates one
linear functional on the kernel of the binary multiplication table of the
quotient.  Repeated nonzero products and quotient-zero products are the two
parts of that functional which must be normalized.

The result is characteristic-free.  Characteristic not two will enter only in
the later theorem which puts this functional into the required normal form.

## Setup

Let `k` be algebraically closed, let `A` be a basic finite-dimensional
`k`-algebra, and let

```text
S = kω ⊂ rad A
```

be a minimal nonzero two-sided ideal.  Put `B=A/S` and write `π:A→B` for the
quotient map.  Fix a complete set of primitive orthogonal idempotents `e_x` in
`A`; their images in `B` will be denoted by the same letters.  Set

```text
E = ⊕_x k e_x,       J = rad B.
```

Assume that `B` has a normed multiplicative basis

```text
ℬ = {e_x}_x ⊔ ℬ_J,
```

where `ℬ_J` is a basis of `J`.  Thus every product of two elements of `ℬ` is
either zero or another element of `ℬ`.

Because `A/rad A` is the product of copies of `k`, every simple
`A`--`A`-bimodule is one-dimensional and is supported at a unique ordered
pair of primitive idempotents.  Moreover,

```text
(rad A)S = 0 = S(rad A).                                      (1)
```

Indeed, each expression in (1) is a subbimodule of the simple bimodule `S`.
If, for example, `(rad A)S=S`, then `(rad A)^nS=S` for every `n`, contradicting
nilpotence of `rad A`.  The right-hand assertion is identical.  In particular
`S²=0`.

The map `rad A→J` is onto.  Since `E` is separable, choose an `E`--`E`-bimodule
section

```text
σ:J→rad A
```

of this map.  Put

```text
T₂ = J ⊗_E J,
m:T₂→J,                 m(b⊗c)=bc,
R = ker m.
```

For `r=Σ_i b_i⊗c_i∈R`, the element `Σ_i σ(b_i)σ(c_i)` maps to zero in `B` and
therefore lies in `S`.  Define the **binary defect functional**

```text
φ:R→k
```

by

```text
Σ_i σ(b_i)σ(c_i) = φ(r)ω.                                   (2)
```

## Lemma 1: the defect is intrinsic

The functional `φ`, relative only to the chosen coordinate `ω` on `S`, is
independent of the section `σ`.

### Proof

Any other radical-valued section has the form `σ+u` for an `E`--`E`-bimodule
map `u:J→S`.  For `b,c∈J`, all three correction terms in

```text
(σ(b)+u(b))(σ(c)+u(c)) - σ(b)σ(c)
```

vanish by (1) and `S²=0`.  Hence every product used in (2), not merely its
restriction to `R`, is unchanged. ∎

## The multiplication-table decomposition

The composable columns

```text
[b|c] := b⊗c,       b,c∈ℬ_J,
```

form a basis of `T₂`.  Divide them into the zero columns, for which `bc=0`,
and, for every `d∈ℬ_J` which occurs as a nonzero product, the fibre

```text
F_d = {[b|c] : bc=d}.
```

Let `Z` be the span of the zero columns and let

```text
C_d = {Σ_{z∈F_d} λ_z z : Σ_{z∈F_d} λ_z=0}.
```

Thus `C_d` is spanned by differences of two factorizations of the same basis
element.  Since distinct elements of `ℬ_J` are linearly independent,

```text
R = Z ⊕ ⨁_d C_d.                                             (3)
```

This is simply the kernel of a matrix in which every column is either zero or
a standard basis vector.

## Theorem 2: exact lifting criterion

There is a normed multiplicative basis of `A` of the form

```text
ℬ̂ = {e_x}_x ⊔ {b̂ : b∈ℬ_J} ⊔ {ω′},
π(b̂)=b,             ω′∈S\{0},                              (4)
```

if and only if the following two conditions hold:

1. `φ(C_d)=0` for every nonzero product value `d`;
2. there is a scalar `c∈k×` such that, for every zero column `z`,
   `φ(z)∈{0,c}`.

When these conditions hold one may take `ω′=cω`.  If `φ` vanishes on every
zero column, `c` is arbitrary.

### Necessity

Use the lifts in (4) as the section values.  If two columns belong to the same
fibre `F_d`, both lifted products must equal `d̂`: their quotient is `d`, so no
other basis element is possible.  Their difference therefore has defect zero,
which gives condition 1.

The lifted product attached to a zero column maps to zero in `B`.  In the
basis (4), the only basis element killed by `π` is `ω′`.  Normed
multiplicativity therefore makes that product either zero or `ω′=cω`, giving
condition 2.

### Sufficiency

Start with any section `σ`.  Condition 1 says that all lifted products
`σ(b)σ(c)` with `[b|c]∈F_d` have one common value; denote it by `p_d`.  It is a
lift of `d`.  Replace `σ(d)` by `p_d` for every `d` which occurs as a nonzero
product, and retain the old lift for every other `d`.  These replacements are
by elements of `S`.  Lemma 1 shows that they alter none of the radical--radical
products, so all replacements can be made simultaneously.

Call the resulting lifts `b̂`.  A nonzero quotient product now satisfies

```text
b̂ĉ = d̂       whenever bc=d≠0.
```

For a zero column `z=[b|c]`, condition 2 gives

```text
b̂ĉ = φ(z)ω ∈ {0,cω} = {0,ω′}.
```

Products involving primitive identities have the required values because all
lifts preserve endpoints.  Equation (1) handles products of `ω′` with radical
elements; the unique supporting endpoint identities fix `ω′`, and all other
identity products with it vanish.  Hence (4) is normed multiplicative.  It is
a vector-space basis because its image, apart from `ω′`, is the basis `ℬ` of
`B`. ∎

## Corollary 3: radical compatibility is automatic

Every basis constructed by Theorem 2 satisfies

```text
ℬ̂ ∩ (rad A)^n  is a basis of (rad A)^n       for every n≥0. (5)
```

Indeed, all nonidentity elements of `ℬ̂` lie in `rad A`, and their span has
the same dimension as `rad A`; hence they form a basis of the radical.  The
space `(rad A)^n` is spanned by products of `n` such basis elements.  Normed
multiplicativity reduces every such product to zero or one element of `ℬ̂`.
Thus `(rad A)^n` is spanned by a subset of `ℬ̂`, and that subset is precisely
the intersection in (5).

## Lemma 4: the primitive relation quotient

The defect vanishes after adding an outer radical factor and on associative
bar boundaries.  More precisely, for `a∈J` and `r∈R`, define

```text
a·(b⊗c)=(ab)⊗c,          (b⊗c)·a=b⊗(ca).
```

Both `a·r` and `r·a` belong to `R`, and

```text
φ(J·R)=0=φ(R·J).                                           (6)
```

For `a,b,c∈J`, put

```text
∂(a⊗b⊗c)=ab⊗c-a⊗bc.
```

Then `∂(J⊗_E J⊗_E J)⊂R` and

```text
φ(im ∂)=0.                                                  (7)
```

Consequently `φ` factors through the finite-dimensional quotient

```text
P₂ = R / (J·R + R·J + im ∂).                               (8)
```

### Proof

Write `r=Σ_i b_i⊗c_i`.  The two lifts `σ(ab_i)` and
`σ(a)σ(b_i)` have the same image in `B`, so their difference lies in `S` and
is killed on the right by `σ(c_i)`.  Therefore

```text
φ(a·r)ω
 = Σ_i σ(ab_i)σ(c_i)
 = σ(a) Σ_i σ(b_i)σ(c_i)
 = σ(a)φ(r)ω
 = 0.
```

The right version is symmetric.  Similarly, both
`σ(ab)σ(c)` and `σ(a)σ(bc)` equal `σ(a)σ(b)σ(c)`: the possible discrepancy in
replacing either adjacent product by its chosen lift lies in `S` and is killed
by the remaining radical factor.  This proves (7). ∎

## Inductive consequence and exact remaining theorem

If `A` is representation-finite, so is `A/S`, since every `A/S`-module is an
`A`-module by inflation.  If `A` is not semisimple, a minimal nonzero ideal
inside `rad A` has the form used above.  Thus induction on dimension reduces
the construction of normed multiplicative bases to the following precise
normalization problem:

> Choose the quotient basis, and a coordinate on each successive minimal
> socle kernel, so that the induced functional on `P₂` kills every
> repeated-product space `C_d` and takes one common nonzero value on all
> zero columns on which it does not vanish.

This note does **not** prove that normal-form statement.  It identifies its
complete input and output.  In particular, a separate global
“zero-detecting lift” theorem is unnecessary if the later carrier theorem
normalizes the zero-column part of `φ` directly.  The finite-type toolkit must
still prove that every possible nonzero class in (8) is carried by one of the
allowed local configurations, and characteristic not two must still remove
the order-two fold coefficient.

The ray-representative interpretation also remains a later step: Theorem 2
constructs the normed basis and proves its radical compatibility, while the
endpoint-chain theory must identify its elements with the nonzero rays.

## Canonical implications

- Basis lifting across a minimal radical ideal is governed by one intrinsic
  functional `φ` on the binary multiplication kernel, not by arbitrary
  choices of representatives.
- The exact desired normal form has only two clauses: equality of all lifted
  factorizations of a nonzero product, and a common coefficient for all
  nonzero lifted quotient-zero products.
- Once that normal form is obtained, normed multiplicativity and compatibility
  with every radical layer follow immediately.
- The defect factors through the primitive quotient `P₂` in (8), so later
  contour or carrier arguments need classify only classes which survive outer
  radical whiskering and associativity.
