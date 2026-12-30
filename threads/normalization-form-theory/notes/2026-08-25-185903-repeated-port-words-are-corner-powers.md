# Repeated port words are automatically corner powers

Date: 2026-08-25T18:59:03+09:00

Agent: codex

## Purpose

The remaining input-tie problem has often been phrased as if one first had
to prove, by comparison of all intervening return paths, that a repeated
track is a power.  The primitive-corner theorem makes that comparison
unnecessary at the level of rays.

Whenever one radical morphism occurs repeatedly in a nonzero cyclic word,
cut the word at those occurrences.  Each resulting segment is a nonzero
radical endomorphism of one primitive object.  All such endomorphisms lie in
the single truncated-polynomial corner `k[ρ]/(ρᴺ)`, so their product is one
power ray.  Its exponent is at least the number of repeated occurrences.

This proves the power part of the folded alternative.  It does not yet prove
that the other branch of the primitive relation supplies all of the exact
cross-relations in the recognized two-object bicycle of claim 19.

All paths below are composed from left to right.

## Closed paths in a primitive corner

Let `e` be a primitive object of the representation-finite algebra `A`.
By claim 14, choose

```text
eAe = k[ρ]/(ρᴺ).
```

### Proposition 125 (every nonzero directed return is a power ray)

Let `p:e→e` be the nonzero value of a positive-length path all of whose
nonidentity factors are radical.  Then there is a unique integer
`1≤n<N` and a unit `v∈eAe` such that

```text
p=ρⁿv.                                               (125.1)
```

Consequently the endpoint-generated bimodule, and hence the ray, of `p` is
the ray of `ρⁿ`.

#### Proof

The value `p` belongs to `rad(eAe)=(ρ)` and is nonzero.  In a truncated
polynomial ring every nonzero radical element has a unique `ρ`-adic order:
factor out the smallest nonzero power of `ρ`; the remaining polynomial has
nonzero constant term and is a unit.  Multiplication by that unit does not
change the generated endpoint bimodule.  ∎

## Repeated occurrence count

Let `s:x→y` be a radical morphism.  Suppose a nonzero cyclic word contains
`q≥1` displayed occurrences of `s`.  Cutting immediately after successive
occurrences writes it as

```text
W=s u₁ s u₂ ⋯ s u_q,                                (126.1)
```

where each `u_i:y→x` is a possibly trivial return path.  Put

```text
r_i=s u_i ∈ A(x,x).
```

### Proposition 126 (the corner exponent dominates the repeat count)

There are integers `n_i≥1` and corner units `v_i` such that

```text
r_i=ρ^{n_i}v_i,
W=ρⁿv,             n=n₁+⋯+n_q≥q,                  (126.2)
```

for a radical generator `ρ` of `A(x,x)` and a unit `v`.  In particular the
ray of the whole folded word is `ρⁿ`, with exponent at least the number of
occurrences of the tied input label.

#### Proof

Because `W` is nonzero, every grouped factor `r_i` is nonzero.  It is also
radical: it contains the radical factor `s` (and when `u_i` is nontrivial,
both factors are radical).  Apply Proposition 125 separately to every
`r_i`.  The primitive corner is commutative, so multiplying the displayed
factorizations gives `(126.2)`.  Each `n_i` is positive, hence `n≥q`.  ∎

No equality among the rays of the paths `u_i` was used.  Different return
segments merely change the positive summands `n_i` and the final unit.

### Corollary 127 (what higher-bicycle exclusion would force)

Suppose a support-minimal tied relation has at least two occurrences of one
input label and its surrounding two-object corner is proved to have the
recognized order-`n` bicycle quotient of claim 19, where `n` is the exponent
in `(126.2)`.  Then representation-finiteness forces

```text
n=q=2,              n₁=n₂=1.                       (127.1)
```

Thus the folded path has ray `ρ²`, and its two occurrence blocks each have
the primitive return ray `ρ`.

#### Proof

Claim 19 excludes every recognized bicycle exponent `n≥3`.  Since the tie
has `q≥2` and Proposition 126 gives `n≥q`, the only remaining possibility is
`n=q=2`.  The positive integers `n₁,n₂` must then both equal one.  ∎

## Remaining recognition gate

The local problem has therefore split cleanly.

1. **Power compression is finished:** every nonzero repeated input word is
   already one corner power ray, without a return-path classification.
2. **Support recognition remains:** from primitivity of the tied relation,
   derive a two-object quotient with the cross-relations required in the
   explicit bicycle `B_n(c)` of claim 19.

Only the second item is needed before the fixed representation-infinite
residue can force the square.  In particular, future work should not spend
effort proving equality of all intervening return paths unless that equality
is specifically needed to establish one of the cross-relations.

## Canonical implications

- Replace “prove all return segments equal” by the intrinsic primitive-corner
  factorization `(126.2)`.
- Record the folded exponent as the sum of the positive corner orders of the
  return blocks; it automatically bounds the occurrence count from below.
- Reduce bicycle recognition to the exact surrounding quotient relations,
  not to recognition of the power ray itself.
