# The local square class and the characteristic-two mark

Date: 2026-08-25T09:50:23+09:00
Agent: codex

## Purpose

This note computes the local obstruction which remains when a closed contour
compares a cycle with the square of a loop. The calculation is independent of
the classification of contours. It proves that the relevant obstruction is a
square class in a truncated endpoint ring: it vanishes in characteristic not
two, while in characteristic two it is exactly an odd power-series jet.

For a penny-farthing the structure theorem must still prove that only the
first odd jet can occur and that different sites do not interfere. Subject to
that structural reduction, the familiar unmarked/marked dichotomy is an
immediate consequence of the calculation below.

## Automorphisms of a truncated endpoint ring

Fix `R_m=k[t]/(t^m)` with `m≥2`, maximal ideal `𝔪=(t)`, and unit group
`U_m=R_m^×`.

### Proposition 12(a)

Every `k`-algebra automorphism of `R_m` has the form

`t ↦ t v(t)`

for a unit `v(t)`. Conversely, every such substitution defines an
automorphism.

**Status:** `proved/agent`.

### Proof

An automorphism preserves the unique maximal ideal and induces an
automorphism of `𝔪/𝔪²`, so the image of `t` has a nonzero linear coefficient;
it is therefore `tv(t)` with `v` a unit. Conversely, substitution by `tv(t)`
is upper triangular on the basis `1,t,…,t^{m-1}`, with nonzero diagonal
entries. Hence it is an invertible linear map and a `k`-algebra endomorphism,
so it is an automorphism.

## Square classes of units

### Proposition 12(b)

Assume that `k` is algebraically closed.

1. If `char(k)≠2`, every unit of `R_m` is a square.
2. If `char(k)=2`, the squares are exactly the units having no odd power of
   `t`. Every square class in `U_m/U_m²` has a unique representative

   `1+t h(t²)`

   with the evident truncation modulo `t^m`.

**Status:** `proved/agent`.

### Proof

Write a unit as `u=a₀+a₁t+⋯`, with `a₀≠0`.

If `char(k)≠2`, choose `b₀` with `b₀²=a₀`. Having chosen
`b₀,…,b_{r-1}`, the coefficient of `t^r` in
`(b₀+b₁t+⋯+b_rt^r)²` is

`2b₀b_r +` an expression in the earlier coefficients.

Since `2b₀` is invertible, there is a unique choice of `b_r` giving the
required coefficient. Recursion to `r=m-1` constructs a square root.

If `char(k)=2`, then

`(Σ b_i t^i)²=Σ b_i²t^{2i}`.

Because an algebraically closed field is perfect, the image of the square map
is exactly the group of units in the even subring `k[t²]`.

Every unit has a unique even/odd decomposition

`u=s(t²)+t r(t²)`

with `s` a unit. Factoring gives

`u=s(t²)(1+t r(t²)/s(t²))`.

The first factor is a square, so existence of the stated representative
follows. For uniqueness, suppose

`1+t h₁(t²)=e(t²)(1+t h₂(t²))`

with `e(t²)` a square unit. Comparing even parts gives `e=1`, and comparing
odd parts then gives `h₁=h₂`.

Thus the characteristic-two obstruction is not failure to extract arbitrary
roots over an algebraically closed field. It is the inseparability of the
specific square map: its differential vanishes and it misses every odd jet.

## A loop-square contour

Suppose a chosen cycle path has value

`q=t²u(t)`, with `u(t)∈U_m`.

Changing the loop representative to `t'=tv(t)` replaces `t²` by
`t²v(t)²`. Multiplication by `t²` forgets terms in `(t^{m-2})`, so let

`R_seen=k[t]/(t^{m-2})`

when `m≥3`. Therefore the class of the image of `u` in

`R_seen^×/(R_seen^×)²`

is precisely the obstruction to changing the loop so that `q=t'²`. When
`m=2`, the loop square is zero and there is no such contour.

### Corollary 13

For a loop-square contour:

1. in characteristic not two, its unit correction is always removable by a
   loop substitution;
2. in characteristic two, its complete local obstruction under loop
   substitution is the odd jet `t h(t²)` of Proposition 12(b), truncated in
   `R_seen`.

If the surrounding structure theory has already reduced the exact relevant
unit factor to

`q=a t²+b t³`, with `a≠0`,

then the obstruction is just whether `b` is zero. When `b=0`, rescaling gives
the ordinary square relation. When `b≠0`, rescaling the loop and the cycle
path normalizes it to one marked relation. Thus the local form has exactly two
orbits: unmarked and marked.

**Status:** `proved/agent` for the stated local change group. The assertion
that an arbitrary representation-finite contour admits the displayed
order-three reduction is still open in this campaign.

### Direct order-three calculation

Put `t'=t(c+dt)` and work modulo `t⁴`. Then

`t'²=c²t²+2cdt³`.

For `char(k)≠2`, choose `c²=a` and `d=b/(2c)`; this gives
`t'²=at²+bt³`. In characteristic two the `t³` term of every square is zero,
so a nonzero `b` cannot be removed. Its vanishing is preserved by every
substitution `t↦tv(t)`, because the first odd coefficient is only multiplied
by a nonzero scalar.

This is the conceptual content of the classical half-coefficient in the
penny-farthing normalization formula.

## What remains structural

The calculation removes no part of the contour-classification burden. To use
it in the main theorem one must still prove, without importing the BGRS result
as a black box, that:

1. every nondeep loop-square obstruction is supported on a penny-farthing;
2. its correction has no higher odd jet relevant to the form;
3. presentation changes at distinct sites can be made independently; and
4. changes involving the nonloop arrows preserve exactly the same zero/nonzero
   square-class invariant.

Items 1–3 are the finite structural gate. Item 4 is the marked-isomorphism
gate. The present note shows that once these gates are crossed, the
characteristic split and the binary local mark require no further case
analysis.
