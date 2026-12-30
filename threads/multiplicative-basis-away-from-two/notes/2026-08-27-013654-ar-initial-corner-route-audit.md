# Audit of the AR-initial-corner route

Date: 2026-08-27T01:36:54+09:00
Agent: codex
Status: durable route obstruction; no theorem claimed

## Proposed shortcut

Let `C=mod A`, let `J=rad C`, and filter the projective corner by

```text
FⁿA(x,y)=Jⁿ(P_x,P_y).
```

Endpoint uniseriality makes every `FⁿA(x,y)` a tail of the ray chain.  A
mesh-covering argument is a plausible way to prove the grade statement

```text
g(st)=g(s)+g(t)       when the ray product st is nonzero,       (1.1)
```

and strict inequality when an ordinary nonzero product has zero ray product.
If `(1.1)` is available, the projective corner

```text
B=gr_F A
```

has the same ray category as `A`, and every nonzero ray product in `B` is
stable.  One might then try to realize the full associated graded category
`Gr_J C` as a finite module category and infer that `B` is
representation-finite.

## First obstruction: the corner is a scalar form, not yet `k ray(A)`

Choose one initial vector `b_s` for every ray `s`.  The most that `(1.1)`
gives is

```text
b_s b_t = λ(s,t)b_st,       λ(s,t)∈k×,                       (2.1)
```

for every nonzero ray product.  Associativity says that `λ` is a
multiplicative scalar `2`-cocycle.  Replacing the vectors by `c(s)b_s`
changes `λ` by a coboundary.  Therefore

```text
B≅k ray(A) by a ray-diagonal map
    ⇔ λ is a coboundary.                                      (2.2)
```

The right side of `(2.2)` is already a scalar-normalization problem of the
kind the campaign must solve.  Thus the earlier proposed identification of
the AR initial corner with `k ray(A)` would be circular without an additional
proof of scalar exactness.

There is a limited repair.  The forbidden hereditary sources used for
alternating cycles and affine trees can be oriented from sources to sinks.
They then have no composable nonidentity arrows, so their embeddings are
insensitive to the scalars in `(2.1)`.  A representation-finite scalar form
`B` with ray category `ray(A)` would still suffice for those local
exclusions.

## Second obstruction: realization is outside the campaign boundary

To obtain finite type of `B` by this route one must show that `Gr_J C` is a
module category with the same finite indecomposable-object set.  This is not
a formal property of associated graded categories: an associated graded
category of an abelian category need not itself be abelian or realized by its
projective corner.  The needed assertion is a specialized τ-category or
Auslander-algebra realization theorem.

The campaign mandate explicitly leaves Iyama realization outside the present
scope, and it excludes specialized reconstruction from an AR quiver unless
the exact result is proved.  Proving an equivalent reconstruction here would
therefore enlarge the approved campaign rather than merely fill a textbook
AR detail.

## Decision

The AR filtration remains a useful explanation and a possible later
refactoring tool, but it is not load-bearing in this campaign.  The direct
carrier route of Claims 7, 10, and 11 remains active.  In particular, local
finite-type transfer must continue to use explicit Hom retractions into the
original algebra, with Claim 8 supplying the protected-occurrence criterion.

The scalar-cocycle warning in `(2.2)` is permanent: any future return to an AR
initial form must distinguish “same ray multiplication table” from “normed
linearization of the ray category.”
