# The self-return lowering state forces a contour alternative

Date: 2026-08-27T05:13:30+09:00
Agent: codex
Status: refuted

## Retraction (2026-08-27T05:19:05+09:00)

This note is false.  In the decisive quotient used throughout Claims 44--45,

```text
P'=P/⟨rρ⟩,             r=γα=δβ,
```

so `γαρ=rρ=0` in `P'`.  Sections 3--5 instead assert that this
product is nonzero and use that assertion to model the displayed diagrams by
hereditary trees whose every path survives.  Those applications of Claims 46,
38, 12, and 4 are therefore invalid.  The relevant classical diagrams are
bound quivers with zero relations; their representation-infinite certificates
and typed retraction tables must be reconstructed with those relations kept.

No statement of this note may be used.  It is retained only as a correction
record; the corresponding canonical claim and ledger conclusion have been
removed.

## Statement

Write products from left to right.  In the setup of Claims 44--45, write the
two contour paths as

```text
γα=δβ=r≠0,                                                (0.1)
```

where `α:z→y` and `β:t→y` are the terminal arrows and `γ:x→z`,
`δ:x→t` are the remaining prefix rays.  Suppose the self-return state holds
in `P'=P/⟨rρ⟩`:

```text
αρ=τα                                                   (0.2)
```

for a nonidentity endoray `τ:z→z`.

Then at least one of the following alternatives already holds in `P`:

1. the endpoint radical `ρ` factors through `α` or `β`; or
2. the common ray `r` is also source-controlled and the source radical
   generator factors through a proper divisor on one of the two contour
   branches.

Equivalently, under the negations of 1 and 2, the self-return state `(0.2)`
is impossible.

The proof below is a bounded five-certificate argument.  It rederives the
needed factor implications; no contour theorem or cleaving result is used as
a black box.

## 1. The basic zigzag exclusions

Assume neither alternative 1 nor 2.  Claim 44 gives

```text
ρ²=0 in P'.                                                (1.1)
```

The following factorizations are impossible.

- If `τ=αξ`, then `(0.2)` gives

  ```text
  αρ=τα=αξα,
  ```

  and cancellation of the terminal `α` gives `ρ=ξα`, alternative 1.
- If `α=τξ`, irreducibility of `α` is contradicted.
- If `τ=ξγ`, then the nonzero equality

  ```text
  γαρ=γτα=γξγα
  ```

  transports the source endpoint action through `γα`; the source radical is
  `γξ`, which factors through the branch divisor `γ`.  This is alternative 2.
- If `γ=ξτ`, substituting into `γαρ` and `(0.2)` produces a nonzero product
  through `ρ²`, contradicting `(1.1)`.
- Neither `γ` nor `δ` factors through the other.  Such a factorization,
  inserted into `(0.1)`, cancels to an equality of proper inner paths under a
  nonidentity common context and makes the contour paths interlaced.

These are exactly the neighbor-factor exclusions on the finite zigzag with
successive labels

```text
δ, γ, τ, α, β.                                             (1.2)
```

They will be reused in the tree tables below.

## 2. The lowered second arm cannot return immediately

Consider `βρ`.

### Cross factor through `α`

Suppose

```text
βρ=ψα.                                                     (2.1)
```

The four rays `β,ψ,τ,α` form a cyclic zigzag.  The only possible neighbor
factorizations not already excluded by irreducibility are:

```text
ψ=βξ,             ψ=ξτ,             τ=ξψ.                (2.2)
```

In the first case, substituting in `(2.1)` and canceling gives a
factorization of `ρ` through `α`, alternative 1.  The second and third cases
cancel respectively to a factorization of `β` through `α` and of `α`
through `β`, both impossible for distinct irreducible arrows.  Thus `(2.2)`
is excluded, and Claim 42 makes the cyclic zigzag impossible.  Hence `(2.1)`
does not occur.

### Self factor through `β`

Suppose

```text
βρ=ψβ.                                                     (2.3)
```

Now the cyclic zigzag has successive labels

```text
β, ψ, δ, γ, τ, α.
```

Besides the exclusions of Section 1, only

```text
ψ=βξ,             ψ=ξδ,             δ=ξψ                (2.4)
```

can break the chain condition.  The first gives a factorization of `ρ`
through `β`.  In the second, multiplication around `(0.1)` transports the
source radical through `δ`, giving alternative 2.  In the third, the nonzero
product `δβρ` becomes a product through `ρ²`, contradicting `(1.1)`.
Claim 42 again excludes the resulting closed chain.  Thus `(2.3)` does not
occur.

We have proved:

```text
βρ factors through neither terminal arrow α nor β.         (2.5)
```

## 3. The first affine tree

Consider the oriented tree

```text
v₀ ←δ— v₁ —γ→ v₂ ←τ— v₃ —α→ v₄ ←ρ— v₅ ←β— v₆,
                              ↑
                              γ
                              u
                                                                  (3.1)
```

where the vertical arrow is `u→v₃`; repeated labels denote separate source
arrows mapped to the indicated ambient ray.  Its underlying three arm
lengths are `(3,3,1)`.

All source paths map nontrivially.  The two paths from `u` use `γτ` and
`γα`; the latter is the contour branch and the former stays nonzero because
`γτα=γαρ≠0`.  The right terminal path maps to `βρ`, nonzero by `(2.5)`.

By Claim 46, Sections 1--2 verify every maximal branch condition except
possibly

```text
γτ=ξγ                                                     (3.2)
```

for a residual ray `ξ` at the source side.  If `(3.2)` fails, Claim 46 gives
a Hom retraction from `kP'` onto the path category of `(3.1)`.  That source
is representation-infinite by Claim 12: its null vector has central value
`4` and arm values

```text
(3,2,1),             (3,2,1),             (2),           (3.3)
```

so its Tits value is zero.  This contradicts finite type.  Therefore
`(3.2)` holds.

## 4. The second affine tree

Substitute `(3.2)` into the first tree and unfold the residual factor.  The
resulting oriented tree is

```text
v₀ ←δ— v₁ ←ξ— v₂ —γ→ v₃ ←τ— v₄ —α→ v₅ ←ρ— v₆ ←β— v₇,
                 |
                 δ
                 ↓
                 u.                                       (4.1)
```

Its arm lengths are `(2,5,1)`.  The relations already established make all
source paths nonzero.  Claim 46 reduces its complete typed table to four
possible failures:

```text
δ=ξη,        γ=ξη,        ξδ=δη,        ξδ=γη.            (4.2)
```

This four-item list is the leaf-peeling table at the two branching vertices;
all other maximal comparisons are those of Sections 1--2.

The first two equations in `(4.2)`, substituted into `(0.1)`, `(0.2)`, and
`(3.2)`, give

```text
0≠δβρ=γαρ=γτα=ξγα,
```

and force a nonzero product through `ρ²`, contradicting `(1.1)`.  The third
equation gives `βρ=ηβ`, the self-factor state `(2.3)` already excluded.  The
fourth gives

```text
αρ=ηβ,                                                     (4.3)
```

the cross-branch lowering state simultaneously with `(0.2)`.

If none of `(4.2)` held, Claim 46 would split the occurrence.  Claim 12 again
excludes it: the null vector has central value `6` and arm values

```text
(4,2),              (5,4,3,2,1),              (3).       (4.4)
```

Hence `(4.3)` is the only surviving outcome.

## 5. The simultaneous state is a four-star

Assume `(0.2)` and `(4.3)` together.  The four-arm tree obtained by unfolding
the rays `γ` into the central point and `τ,η,α` out of it has all its source
paths nonzero, because

```text
0≠γαρ=γτα=γηβ.                                            (5.1)
```

Claim 46 and the exclusions in Sections 1--4 reduce its typed table to one
possible wrong-branch factorization, up to swapping `τ,η`:

```text
τ=ηξ.                                                      (5.2)
```

But `(0.2)`, `(4.3)`, and `(5.2)` give

```text
ηξα=τα=αρ=ηβ.
```

Canceling the common nonzero left context `η` yields `ξα=β`, a forbidden
factorization of the irreducible arrow `β`.  Thus the four-star satisfies
Claim 46 and has a Hom retraction.  Its central-`2`, leaf-`1` null vector and
Claim 12 force infinite type, the final contradiction.

The self-return state `(0.2)` is therefore impossible under the negations of
alternatives 1 and 2, as claimed.

## Canonical implications

- The self-return branch of Claim 45 is completely discharged by two crowns,
  two affine trees, and one four-star.
- The only unclosed branch of the contour factor theorem is the pure
  cross-branch lowering state `αρ=φβ`.
- The two tree certificates have explicit null vectors and sparse
  leaf-peeling tables, suitable for independent exact checking.
