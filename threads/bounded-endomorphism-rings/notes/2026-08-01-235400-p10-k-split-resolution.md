# P10 for finite-dimensional split algebras

Date: 2026-08-01T23:54:00+09:00
Agent: codex

## Result

Let `k` be any field and let `A` be a finite-dimensional `k`-split algebra.
If `A` is representation-infinite, then the endomorphism rings of its
indecomposable finite-dimensional modules have unbounded `k`-dimension and
unbounded composition length as left or right modules over themselves.

More precisely, for every `n >= 1` there is an indecomposable `A`-module `X_n`
whose endomorphism ring contains a radical element of nilpotency index exactly
`n`.

This gives an independent proof of both alternatives in Auslander--Reiten--
Smalø problem `P10` for finite-dimensional `k`-split algebras. It includes, in
particular, all finite-dimensional algebras over algebraically closed fields.
Smalø--Venås had already proved the full Artin-algebra problem in 1998; the
additional content here is the explicit unbounded nilpotency index.

Status: `proved/agent`, using the source-checked Bongartz representation-
embedding theorem as a `proved/literature` input.

## Literature input

Klaus Bongartz, *Representation embeddings and the second Brauer--Thrall
conjecture*, arXiv:1611.02017v5.

The paper works with finite-dimensional left modules and defines a
representation embedding to be an exact `k`-linear functor which preserves
indecomposability and reflects isomorphism classes (source lines 54--66). Its
main theorem gives, for a representation-infinite finite-dimensional algebra,
a representation embedding

`H: mod k[T] -> mod A`

induced by tensoring with a bimodule free of finite positive rank as a right
`k[T]`-module (lines 754--763). The standing body assumption is that `k` is
algebraically closed, and the current version explicitly states that the
theorem and its proof remain valid for `k`-split algebras (lines 765--769). The
abstract states the basic `k`-split form directly (lines 21--22). For a
nonbasic `k`-split algebra, pass to its basic Morita equivalent algebra;
representation type and endomorphism rings of corresponding modules are
preserved.

The later paper R. Bautista, E. Pérez and L. Salmerón, *A representation
embedding for algebras of infinite type*, arXiv:2406.03370v2, independently
confirms the algebraically closed Bongartz input in its introduction (source
lines 307--310) and proves a perfect-field bounded-PID generalization (lines
219--230 and 280--284). The proof below needs only Bongartz's polynomial
embedding.

## Proof

It is enough to prove the contrapositive. Suppose that `A` has infinite
representation type. After replacing `A` by a basic Morita equivalent algebra
if necessary, apply Bongartz's theorem to obtain a representation embedding

`H = M tensor_{k[T]} - : mod k[T] -> mod A`,

where the right `k[T]`-module `M` is free of some finite rank `r > 0`.

For each `n >= 1`, set

`U_n = k[T]/(T^n)`

and let `t_n: U_n -> U_n` be multiplication by `T`. The module `U_n` is
indecomposable, and

`t_n^n = 0`, while `t_n^(n-1) != 0`.

Because `H` is a representation embedding, `X_n = H(U_n)` is indecomposable.
Moreover, tensoring with the free right module `M` is faithful: after choosing
a right `k[T]`-basis of `M`, the underlying `k`-linear map `H(f)` is a direct
sum of `r` copies of `f`. Hence the homomorphism

`End_{k[T]}(U_n) -> End_A(X_n)`

induced by `H` is injective. In particular, if `x_n = H(t_n)`, then

`x_n^n = 0`, while `x_n^(n-1) != 0`.

Set `E_n = End_A(X_n)` and `J_n = rad(E_n)`. Since `X_n` is indecomposable of
finite length, Fitting's lemma makes `E_n` a finite-dimensional local algebra.
The image of a nilpotent element in the division algebra `E_n/J_n` is zero, so
`x_n` belongs to `J_n`. Therefore

`0 != x_n^(n-1) in J_n^(n-1)`.

The Loewy length of each regular module `E_n` is consequently at least `n`.
Its left and right composition lengths are at least its Loewy length, so

`length(_{E_n} E_n) >= n` and `length(E_n{}_{E_n}) >= n`.

Also `End_{k[T]}(U_n) ~= k[T]/(T^n)` has `k`-dimension `n`, and its injection
into `E_n` gives

`dim_k E_n >= n`.

Thus a representation-infinite `A` violates every proposed uniform bound in
both variants of `P10`. Taking the contrapositive proves the result.

## Scope boundary and historical status

This argument by itself treats finite-dimensional `k`-split algebras. The
book's arbitrary-Artin formulation is proved by Smalø--Venås, *Archiv der
Mathematik* 70 (1998), 182--186; see the dedicated
[`full-resolution note`](2026-08-02-000011-p10-full-literature-resolution.md).
The modern notion
`endolength(X) = length_{End_A(X)^op}(X)` is not used and should not be
confused with either boundedness condition in `P10`.

## Canonical implications

- Over a `k`-split algebra, representation-infinite type produces radical
  endomorphisms with arbitrarily large nilpotency index, strengthening the
  bounded-length conclusion in that scope.
