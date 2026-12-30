# A repeated-center four-star has only four cross checks

Date: 2026-08-27T06:52:50+09:00
Agent: codex
Status: proved/agent

## Statement

Let `P` be a finite ray category.  Suppose `G:t→x` and `β:y→x` are the
full rays of their Hom-spaces, and let `ρ:x→x` be the first nonidentity
corner ray.  Assume

```text
ρ²≠0,                 Gρ≠0,                 βρ≠0.       (0.1)
```

Take five occurrence objects and map the arrows of the acyclic four-star

```text
                         x⁻
                          |
                          ρ
                          ↓
             t --G→     x⁰     ←β-- y
                          |
                          ρ
                          ↓
                         x⁺                                      (0.2)
```

to the displayed rays; all three occurrences of `x` have the same image in
`P`.  This functor has the typed coefficient retraction of Claim 38 provided
only that

```text
G∉P(t,y)β,             β∉P(y,t)G,
ρ∉P(x,y)β,             ρ∉P(x,t)G.                       (0.3)
```

Thus the repeated object does not create a large coefficient table.  The
only genuine conditions are the four ways one incoming branch could cross
through another actual object.

## Proof

Let `K` be the path category of `(0.2)`.  Its nonidentity paths map to

```text
ρ, ρ, G, β,             ρ², Gρ, βρ,                    (1.1)
```

so `(0.1)` makes the functor nonzero and injective on each nonzero source
Hom-set.  Define the prospective retraction exactly as in Claim 38: on each
ordered pair of occurrence objects, retain the coefficient of the ray in
`(1.1)` belonging to the unique source path, retain the identity coefficient
on a diagonal, and put every other coefficient equal to zero.

It is enough to check naturality under the four source arrows.  For the
outgoing copy `ρ:x⁰→x⁺`, the required coefficient identities are

```text
[ρ](θρ)=[1](θ),
[ρ²](θρ)=[ρ](θ),
[Gρ](θρ)=[G](θ),
[βρ](θρ)=[β](θ).                                  (1.2)
```

The first follows because `ρ` is the first corner ray; the other three
follow from nonzero context cancellation, Claim 36.  Left naturality gives
the same first two identities and no new branch comparison.

For the incoming copy `ρ:x⁻→x⁰`, multiplication by a radical ray cannot
produce the full ray `G` or `β`, and cannot produce an identity.  Its
remaining coefficient identities are again the first two in `(1.2)`.

For `G:t→x⁰`, right naturality can fail only if an ambient ray makes
`ρ` or `β` factor through `G`; these are the fourth and second exclusions
in `(0.3)`.  Left naturality merely compares `G` with `Gρ`, so Claim 36
settles it.  Similarly, right naturality for `β:y→x⁰` has exactly the first
and third exclusions in `(0.3)`, while its left naturality is cancellation
between `β` and `βρ`.

These checks exhaust the four generating arrows of `K`; functoriality and
linearity give naturality for all source paths.  The resulting coefficient
maps form the Hom-bifunctor retraction of Claim 38.

## Infinite-type certificate

The underlying graph of `(0.2)` has one central vertex and four leaves.
Give the center weight `2` and every leaf weight `1`.  Then

```text
q(2,1,1,1,1)=2²+4·1²-4·2·1=0.                         (2.1)
```

Claim 12 therefore proves directly that `K` is representation-infinite.  In
a standard representation-finite ray quotient, the four nonfactorizations
`(0.3)` cannot all hold.

## Canonical implications

- A repeated-center `D̃₄` residue needs four conceptual factor checks, not a
  machine enumeration of naturality equations.
- The lemma remains valid when a contour relation makes a lower ray such as
  `Gρ` factor through `β`: occurrence typing compares the ray at `x⁰` with
  `G`, while the lower ray belongs to the distinct target occurrence `x⁺`.
- This is the first residue needed to exclude a positive endpoint power on
  the nonsimple side of a simple-side contour.
