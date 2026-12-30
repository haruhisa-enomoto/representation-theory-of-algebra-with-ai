# The decisive-quotient endpoint-factor lemma

Date: 2026-08-27T10:44:40+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Let `P` be the ray category arising in
the minimal-counterexample setting after zero detection.  Let an essential
nondeep contour have common ray

```text
r = γα = δβ : x → y,
```

where `α:z→y` and `β:t→y` are its distinct terminal arrows.  Suppose the
right endpoint controls the Hom chain.  If `ρ` is the radical parameter at
`y`, choose the orientation so that

```text
μ = rρ ≠ 0.
```

The quotient

```text
P' = P/⟨μ⟩
```

has representation-finite linearization by the mild quotient induction.
Then at least one of the following holds:

1. `ρ` factors through `α` or through `β`;
2. `r` is controlled at the source as well, and the source radical
   parameter `σ` factors through a proper divisor on one contour branch.

This is the precise endpoint-factor lemma needed for the three-shape
reduction.  It is a self-contained reconstruction of the useful content of
Bongartz's factor lemma; the latter is not an input.

## 1. Quotient guards

Two elementary facts keep the proof inside its stated quotient.

First, if `0≠μ=asb` and at least one outside factor is nonidentity, then
`s∉⟨μ⟩`.  Otherwise `s=cμd` would give

```text
μ = (ac) μ (db) ≠ 0,
```

with a radical endoray on at least one side.  Iteration contradicts
nilpotence.  Thus every proper divisor of `μ` survives in `P'`.

Second, an equality between surviving nonzero rays in a Rees quotient is the
same equality in `P`.  Quotienting can turn a ray into zero, but it cannot
create a new equality between two surviving rays.  Accordingly, all finite-
type diagrams below are certified in `P'`, while contradictions involving
`μ≠0` are calculated in `P`.

## 2. The initial four-star leaves two states

The rays `α,β,αρ,βρ` survive in `P'`: each lowered arrow is a proper divisor
of `μ`, since

```text
γαρ = μ = δβρ.
```

If `ρ²` were nonzero in `P'`, unfold two typed copies of `ρ` together with
`α,β` as the four arms of an acyclic four-star.  Its three length-two paths
map to `αρ,βρ,ρ²`.  The coefficient Hom projection is natural: a forbidden
factorization of a maximal branch cancels its final typed `ρ` and reduces to
a factorization of the irreducible `α` or `β`, or to a radical product equal
to an identity.  The central-`2`, leaf-`1` vector has Tits value zero, so the
source is representation-infinite.  This contradicts the finite type of
`kP'`.  Hence

```text
ρ² = 0 in P'.
```

Now unfold the four surviving incoming rays `α,β,αρ,βρ` as a radical-square-
zero four-star.  It cannot have a coefficient Hom retraction.  A table
failure cannot factor the irreducible `α` or `β`; and a factorization of
`αρ` through `βρ` cancels `ρ` and factors `α` through `β`.  Therefore, after
swapping the branches, one of exactly two states holds in `P'`:

```text
(I)   αρ = τα,            or
(II)  αρ = φβ,
```

with `τ` or `φ` nonidentity.  The two states are not assumed exclusive.

## 3. Returning square-zero to `P`

Assume that conclusion 1 of the theorem fails.  Then `ρ²=0` already in `P`.
Indeed, if `ρ²` were killed but nonzero, then

```text
ρ² = a(rρ)b = (ar)ρb.
```

The endorays at `y` are the distinct powers of `ρ`.  Writing
`ar=ρⁱ`, `b=ρʲ`, the equality forces `i=1`, `j=0`; hence `ρ=ar`, which
factors through both `α` and `β`.  This is conclusion 1, a contradiction.

We may therefore use simultaneously

```text
μ=rρ≠0,              ρ²=0
```

in the original ray category.

We also use one source-layer observation.  If a nonidentity source endoray
`u` satisfies `ur=rρ`, then `u` is the first source parameter `σ` and `r` is
source-controlled.  Write `u=σᵐ`.  Since the endpoint subbimodules form a
chain, `σr=rρ`; if `m>1`, the equality `σᵐr=σr≠0` iterates past the
nilpotence index.  Thus `m=1`, and associativity gives
`σⁱr=rρⁱ` throughout the surviving Hom chain.  If this `σ` factors through
`γ` or `δ`, conclusion 2 holds.

## 4. The self-return state

Assume `(I)`, so `αρ=τα`, and assume neither conclusion of the theorem.  The
elementary neighbor factorizations of `τ` against `α` and `γ` either factor
`ρ` through `α`, factor the source parameter through `γ`, contradict
irreducibility, or give `μ=0` through `ρ²=0`.

There are then two possible ways for `βρ` to return to a terminal branch:

```text
βρ=ψα,                  βρ=ψβ.
```

The first makes the four rays `β,ψ,τ,α` a crown in `P'`; the second makes
`β,ψ,δ,γ,τ,α` a crown there.  Every displayed ray is a proper divisor of
`μ`, and every possible neighboring factorization is one of the already
excluded endpoint, irreducibility, source-factor, or `ρ²` alternatives.
Claim 42 excludes both crowns because `kP'` is representation-finite.
Therefore `βρ` factors through neither terminal branch.

Two acyclic trees now finish the state.  The first has arm lengths
`(3,3,1)` and null vector

```text
(4; 3,2,1; 3,2,1; 2).
```

All its paths are proper divisors of `μ`.  Leaf peeling reduces its complete
coefficient table to one possible failure, which must therefore occur:

```text
γτ = ξγ,              hence μ=ξr.
```

The second tree has arms `(2,5,1)` and null vector

```text
(6; 4,2; 5,4,3,2,1; 3).
```

Its four residual branch failures reduce respectively to `μ=0`, `μ=0`, one
of the two excluded returns of `βρ`, and

```text
αρ = ηβ.
```

Thus the last equality is forced.  Unfolding `γτ`, `γη`, and `γα` as a
four-star leaves only `τ=ηq`; cancellation with
`τα=αρ=ηβ` then factors the irreducible `β` through `α`.  The four-star
would otherwise have a coefficient retraction and infinite type.  This
contradiction excludes state `(I)` under the negations of the conclusions.

The full branch tables and their type guards are recorded in
[the repaired self-return proof](2026-08-27-053222-self-return-contour-repaired.md).

## 5. The pure cross state

It remains to assume `(II)`, so `αρ=φβ`, with no simultaneous self-return.
The `(3,3,1)` tree, now with the cross arm `φ`, has only one possible table
failure and forces

```text
γφ=ξδ,               hence μ=ξr.
```

The source-layer observation identifies `ξ` with `σ`; under the standing
negation it factors through neither contour branch.  The `(2,5,1)` tree then
has only two surviving failures: a self-return already treated in Section 4,
or the reverse cross

```text
βρ=ηα.
```

The latter gives `ξγ=δη` by cancellation.  The six proper divisors

```text
γ, δ, φ, α, β, η
```

form a crown in `P'`.  Its six possible neighbor factorizations respectively
interlace the original contour, give conclusion 1, give conclusion 2,
contradict irreducibility, or force `μ=0` using `ρ²=0`.  Claim 42 excludes
the crown in the representation-finite quotient.  This contradiction
eliminates `(II)`.

The exact cross tables are recorded in
[the pure-cross proof](2026-08-27-054536-cross-contour-factor-theorem.md).
Since the initial four-star forces `(I)` or `(II)`, the theorem follows.

## 6. Audit conclusion and literature comparison

The proof uses only:

- endpoint uniseriality and nonzero context cancellation;
- proper-divisor survival in the principal ray quotient;
- coefficient Hom retractions for one four-star and two affine trees;
- their displayed integral null vectors; and
- crown exclusion inside the standard decisive quotient.

In particular it does not use the withdrawn algebra-level crown transfer.
The three crown occurrences in the granular proof all live in `P'`, and all
their rays have explicit proper-divisor certificates.

Bongartz, *On mild contours in ray categories*, arXiv `1201.1434v2`, lines
318--432, supplies the conceptual two-state organization.  The proof above
is more explicit at the two points the printed proof abbreviates: it guards
every passage to `P'`, and it supplies the asymmetric pure-cross branch rather
than saying it is analogous.  For this lemma the active reconstruction is
therefore preferable to adopting the printed proof.

## Canonical implications

- Claims 44--50 attach as one paper-scale endpoint-factor lemma.
- Their former uses of Claim 42 are valid after relocating all three crowns
  to the standard decisive quotient.
- The next comparison begins after this lemma: derive the three contour
  shapes directly, then compare Bongartz's arrow-disjoint normalization with
  the current Claims 51--70 and private-pair selector.
