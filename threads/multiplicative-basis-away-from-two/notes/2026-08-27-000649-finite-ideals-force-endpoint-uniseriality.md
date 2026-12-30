# Finite ideals force endpoint uniseriality

Date: 2026-08-27T00:06:49+09:00
Agent: codex
Status: proved/agent

## Result

Let `k` be algebraically closed and let `A` be a basic finite-dimensional
representation-finite `k`-algebra.  For primitive idempotents `e_x,e_y`, put

```text
R_x=e_xAe_x,             R_y=e_yAe_y,
M_yx=e_yAe_x.
```

Then:

1. `A` has only finitely many two-sided ideals;
2. every primitive corner is a truncated polynomial algebra

   ```text
   R_x ≅ k[t_x]/(t_x^n_x);
   ```

3. the `R_y`--`R_x` subbimodules of `M_yx` form a chain; and
4. if `M_yx≠0`, there is `μ∈M_yx` such that

   ```text
   M_yx=R_y μ R_x,
   ```

   and at least one endpoint already generates the whole bimodule:

   ```text
   M_yx=R_y μ             or             M_yx=μ R_x.       (E.1)
   ```

Thus the endpoint ideal-chain input needed in the normalization argument is
a short consequence of representation-finiteness.  No theorem of Jans,
Bongartz--Gabriel, BGRS, or covering theory is used.

Products in this note are ordinary algebra products.  Hence `e_yAe_x` is the
space of morphisms from `x` to `y` in the usual idempotent convention.

## 1. Representation-finiteness gives finitely many ideals

For every two-sided ideal `I`, regard `A/I` as a right `A`-module.  Its
annihilator is exactly `I`: if `(A/I)a=0`, then in particular
`(1+I)a=0`, so `a∈I`.  Therefore

```text
A/I ≅ A/J as right A-modules       ⇒       I=J.            (1.1)
```

Choose representatives `N_1,…,N_s` of the indecomposable finite-dimensional
right `A`-modules.  Every module of dimension at most `dim_k A` is a direct
sum

```text
N_1^(m_1) ⊕ ⋯ ⊕ N_s^(m_s)
```

with every `m_i` bounded by `dim_k A`.  Krull--Schmidt therefore gives only
finitely many isomorphism classes in this dimension range.  All modules
`A/I` lie in that range, and `(1.1)` proves that `A` has finitely many
two-sided ideals.

## 2. Primitive corners are truncated polynomial rings

Let `e` be primitive and put `R=eAe`.  Induction

```text
Ae ⊗_R - : R-mod → A-mod
```

is fully faithful: applying `e` gives

```text
e(Ae ⊗_R V) ≅ eAe ⊗_R V ≅ V,
```

so the adjunction unit is an isomorphism.  In particular, induction preserves
indecomposability and isomorphism classes.  Hence `R` is representation-finite.

The algebra `R` is local with residue field `k`.  Write `m=rad R`.  If
`dim_k m/m²≥2`, choose a two-dimensional subspace of `(m/m²)*`.  Every
nonzero linear functional `ℓ:m/m²→k` defines a two-dimensional `R/m²`-module
with basis `u,v` by

```text
r u=ℓ(r+m²)v,          r v=0                 for r∈m.       (2.1)
```

The module is a nonsplit extension of the unique simple module by itself,
hence is indecomposable.  Two modules `(2.1)` are isomorphic exactly when
their functionals are proportional: the unique radical and socle line is
`kv`, and changing the top and socle bases rescales `ℓ`.  The projective line
over the infinite field `k` therefore supplies infinitely many
indecomposables, contradicting finite type.  Thus

```text
dim_k m/m²≤1.                                             (2.2)
```

If this dimension is zero, Nakayama gives `R=k`.  Otherwise choose
`t∈m∖m²`.  From `m=kt+m²`, multiplication gives, for every `q≥1`,

```text
m^q=kt^q+m^(q+1).                                        (2.3)
```

Nilpotence and descending induction show that `1,t,t²,…` span `R`.  The
surjection `k[T]→R`, `T↦t`, consequently has kernel `(T^n)` for the first
zero power of `t`.  This proves the displayed truncated-polynomial form.

## 3. Endpoint bimodules have only finitely many subbimodules

Fix `x,y` and abbreviate `M=M_yx`.  For an `R_y`--`R_x` subbimodule
`N⊆M`, let

```text
I_N=ANA.
```

The endpoint component recovers `N` exactly:

```text
e_y I_N e_x
 =e_y A e_y N e_x A e_x
 =R_y N R_x
 =N.                                                      (3.1)
```

Thus `N↦I_N` is injective.  Section 1 now implies that `M` has only finitely
many endpoint subbimodules.

By Section 2,

```text
T=R_y ⊗_k R_x^op
```

is a commutative finite-dimensional local algebra with residue field `k`, and
the endpoint subbimodules are precisely the `T`-submodules of `M`.

We use the following elementary observation.  A finite-length module over a
local finite-dimensional algebra with residue field an infinite field has
linearly ordered submodules whenever it has only finitely many submodules.
Indeed, if `U,V` were incomparable, their images in

```text
(U+V)/(U∩V)
```

would be nonzero and disjoint.  Choose a simple submodule in each image.
Both are the unique simple `T`-module `k`, so their direct sum contains the
projective line of diagonal simple submodules.  Pulling these lines back
would give infinitely many submodules of `M`, a contradiction.

Consequently the endpoint subbimodules of `M` form a chain.

## 4. One endpoint controls

Assume `M≠0`.  Since its submodule lattice is a chain, its top
`M/(rad T)M` is one-dimensional.  Nakayama gives an element `μ∈M` with

```text
M=Tμ=R_y μ R_x.                                          (4.1)
```

Evaluation identifies `M` with the regular module of the commutative local
algebra

```text
C=T/Ann_T(μ).                                             (4.2)
```

Let `r` and `s` be the images in `C` of radical generators of `R_y` and
`R_x`.  They generate the maximal ideal of `C`.  Since the ideals of the
regular module `C≅M` form a chain, its maximal ideal modulo its square has
dimension at most one.  If `C≠k`, at least one of `r,s` is nonzero modulo
that square.  Suppose it is `r`.  Nakayama gives

```text
rad C=(r),
```

so `C=k[r]`; equivalently, `R_y→C` is onto.  Equation `(4.1)` then reduces
to `M=R_y μ`.  If instead `s` is nonzero, one obtains `M=μR_x`.  When
`C=k`, both conclusions hold.  This proves `(E.1)`.

## Why this is the right replacement

The normalization proof needs exactly two consequences:

- each endpoint corner has one radical parameter; and
- each nonzero full Hom generator is controlled from at least one endpoint.

The argument above proves both from finite type using only bounded module
decomposition, a two-dimensional extension family, and the elementary ideal
component identity `(3.1)`.  The much stronger ideal-chain theorem of Jans is
therefore not needed in the characteristic-not-two campaign.

## Canonical implications

- Remove Jans's theorem from the prospective dependency closure.
- Use endpoint uniseriality and one-sided control as the foundational input
  for ray factorization, transport, and the folded-corner no-return argument.
