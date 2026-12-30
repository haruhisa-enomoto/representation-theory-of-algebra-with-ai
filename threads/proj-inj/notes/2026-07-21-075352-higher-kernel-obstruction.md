# Higher-kernel obstruction to a Proj=Inj witness

Date: 2026-07-21T07:53:52+09:00
Agent: codex

## Scope

This note isolates a broad region in which the exact-category formulation of
Proj=Inj is forced: finite higher-kernel structure makes the category
cotilting, and cotilting gives equal projective and injective ranks. It also
records the resulting infinite-global-dimension requirement on any module
counterexample. The argument narrows the counterexample search; it does not
prove the conjecture in the remaining case.

## 1. Exact-category statement

Let `E` be a Hom-finite Krull--Schmidt exact category over a commutative
Artinian ring. Assume that `E` is idempotent complete, has a projective
generator `P`, and has an injective cogenerator `I`. Suppose there is a full
additive subcategory `M` of `E` which contains `add(P)` and has
`(n-1)`-kernels for some integer `n>=0`, in Enomoto's convention.

Haruhisa Enomoto, *Classifying exact categories via Wakamatsu tilting*,
arXiv:1610.07589v3, proves that these hypotheses are equivalent to an exact
equivalence

```text
E  ~=  ^perp U
```

for an `n`-cotilting module `U` over an Artin algebra `B`. The precise
criterion is TeX lines 1084--1105; the construction through the Morita
embedding and higher kernels is at lines 1032--1073.

In `^perp U`, the relative projectives are exactly the ordinary projective
`B`-modules. Indeed, a projective cover of any relative projective has kernel
again in the resolving category `^perp U`, so the cover splits. The relative
injectives are `add(U)`. Therefore the equivalence identifies

```text
|P|=|B|,                 |I|=|U|.
```

A basic cotilting module has one indecomposable summand for each simple
module, so `|U|=|B|`. Hence

```text
|P|=|I|.                                             (1)
```

This proves PIC for every exact category satisfying the displayed
higher-kernel hypothesis. Consequently, a counterexample category in
Enomoto's universal exact-category formulation cannot contain any subcategory
containing its projectives and having `(n-1)`-kernels for a finite `n`.

For orientation, `(-1)`-kernels mean the exact category is abelian with its
usual exact structure; `0`-kernels are the deflation--monomorphism
factorization property; and positive values are higher weak-kernel
conditions. The definitions and their relation to global dimension are at
TeX lines 979--1007.

## 2. Module-side consequence

Let `T_A` be Wakamatsu tilting and let `X_T` be its associated exact category.
If `T` violates PIC, then `T` cannot be cotilting, because every cotilting
module has `|T|=|A|`. Enomoto proves that for a Wakamatsu tilting module which
is not cotilting,

```text
gl.dim End_A(M)=infinity
```

for every `M in X_T` with `A in add(M)`; see arXiv:1610.07589v3, TeX lines
1076--1082. Thus every PIC counterexample satisfies this condition. In
particular, no finite-global-dimension generator enlargement inside `X_T`
can certify or produce a witness.

This obstruction explains why standard finite-resolution and Grothendieck
group arguments stop short. If a finite resolution theorem were available,
the higher-kernel/cotilting criterion would apply and force (1). A witness
must live precisely where projective and injective resolutions remain
genuinely infinite.

## 3. Why the finite-type count does not pass automatically

When an extension-closed subcategory `E` has finitely many indecomposables,
relative Auslander--Reiten translation gives a bijection

```text
ind(E) minus ind(projectives)
    <--> ind(E) minus ind(injectives).
```

Cancelling the finite common set gives equal boundary ranks. With infinitely
many indecomposables, the same bijection does not permit cardinal
subtraction: a bijection between two cofinite subsets of an infinite set can
have a nonzero finite boundary index. Thus an infinite-type counterexample
would appear as a nonzero index of relative AR translation. A proof must
force that index to vanish by additional homological structure; mere
existence of almost-split sequences is insufficient.

This is a diagnosis of the finite-counting route, not an asserted existence
theorem for a nonzero-index exact category.

## Canonical implications

- Add the higher-kernel and infinite-global-dimension obstruction as
  `proj-inj:3`, status `proved/agent`.
- Restrict exact-category counterexample construction to categories with no
  finite higher-kernel subcategory containing the projectives.
- Treat finite-global-dimension generator enlargements in `X_T` as a proof of
  cotilting, hence as an exclusion rather than a source of counterexamples.
- Record the relative AR boundary index as the precise point at which the
  finite-type counting proof loses force.
