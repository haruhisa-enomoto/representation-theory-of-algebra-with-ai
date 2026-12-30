# The two contour returns compose to zero

Date: 2026-08-27T07:48:43+09:00
Agent: codex
Status: proved/agent

## Statement

Continue after Claim 69 with the six relative arrows

```text
t --a→ y --b→ x,       t --c→ z --d→ x,
x --λ→ y --κ→ t,
```

and relations

```text
ab=cd=G,       λb=ρ,       bλ=κa=q,       aκ=σ.          (0.1)
```

Then

```text
λκ=0.                                                       (0.2)
```

The proof is the radical-square-zero four-cycle in a two-object corner; no
affine-star coefficient table is needed.

## Proof

Assume `λκ≠0` and take the full two-object subcategory `C` on `t,x`.
The nonzero morphism `λκ:x→t` implies that the relative quiver of `C`
has a cross arrow from `x` to `t`: factor a full generator of `C(x,t)`
until it is relatively irreducible.  The full contour ray `G:t→x` is the
cross arrow in the other direction.

The target parameter `ρ:x→x` is a relative loop in `C`.  Indeed, if its
class vanished in the first categorical radical layer of `C(x,x)`, its
first-layer part could not come from a factorization through `x`, which lies
in `(ρ²)`.  It would therefore factor through the only other object `t`;
absorbing a possible `(ρ²)` term by a corner unit gives an actual such
factorization.  This is exactly the target-through-source return excluded in
Section 2 of Claim 66.

Dually, the source parameter `σ:t→t` is a relative loop in `C`; otherwise
it would factor through `x`, contrary to the source-dual of the same return
obstruction.

Thus the radical-square-zero quotient of `C` has the four relative arrows

```text
ρ:x→x,          σ:t→t,          G:t→x,          H:x→t,   (1.1)
```

where `H` is a chosen relative cross arrow.  In the separated graph they
form the undirected cycle

```text
t⁺ — t⁻ — x⁺ — x⁻ — t⁺.                                  (1.2)
```

Claim 3 gives an explicit one-parameter family for this radical-square-zero
quotient.  Its modules inflate to `C`, contradicting representation-finiteness
of the two-object corner and hence of the original algebra.  Therefore
`λκ=0`.

## Canonical implications

- The six-arrow relative carrier satisfies the three structural relations
  `ab=cd`, `bλ=κa`, and `λκ=0`.
- The zero-return relation follows from the smallest possible separated
  cycle, not a dedicated naturality computation.
- Supplementary relative arrows and long arms are now the only local issues
  before the carrier is the clean diamond needed for overlap control.
