# A four-layer tail is representation-infinite

Date: 2026-08-25T10:52:50+09:00
Agent: codex

## Purpose

The ramification problem needs explicit local representation-infinite
witnesses, not merely slow enumeration. This note isolates the first such
depth obstruction. Four visible layers of one loop, fed by one unrestricted
incoming arrow, already carry a one-parameter family of indecomposables.

## The tail-loop algebra

Let `B_n` be the path algebra of

`s --a→ x ↻t`

modulo the single relation `tⁿ=0`. Thus a representation of `B_n` is a
nilpotent operator `T` with `Tⁿ=0`, together with an arbitrary linear map from
the space at `s` into the space carrying `T`.

### Proposition 24

If `k` is infinite and `n≥4`, then `B_n` is representation-infinite. More
precisely, `B_4` has pairwise nonisomorphic indecomposable representations
`M_λ`, one for every `λ∈k`.

**Status:** `proved/agent`.

### Proof

Write `R=k[t]/(t⁴)` and, inside its four-dimensional regular module, set

`U_λ=span_k{1+λt²,t}`.

Define `M_λ` by putting `R` at `x`, `U_λ` at `s`, letting the loop act on
`R` by multiplication by `t`, and taking the arrow map to be the inclusion
`U_λ↪R`.

An isomorphism `M_λ≅M_μ` induces an automorphism of the single Jordan block
`R` commuting with multiplication by `t`. Every such automorphism is
multiplication by a unit

`u=u₀+u₁t+u₂t²+u₃t³`, with `u₀≠0`.

It must satisfy `uU_λ=U_μ`. Since `ut` has zero constant term, membership
`ut∈U_μ` forces `u₁=u₂=0`. Membership
`u(1+λt²)∈U_μ` then forces `u₃=0` and `u₀λ=u₀μ`. Hence `λ=μ`.

It remains to check indecomposability. An idempotent endomorphism of `M_λ`
induces an idempotent in the commutant `k[t]/(t⁴)` at `x`. This ring is local,
so that idempotent is `0` or `1`. Because the arrow map is injective, the
component at `s` is then respectively `0` or `1`. Thus `M_λ` is
indecomposable.

For `n≥4`, imposing the additional relation `t⁴=0` gives a quotient
`B_n↠B_4`. Inflation of the displayed family along this quotient proves that
`B_n` is representation-infinite.

## Structural use and exact limitation

Consequently, a representation-finite algebra cannot have `B_4` as a
quotient. In particular, whenever a local reduction really produces one
semisimple source feeding four unrestricted consecutive layers of a loop,
the reduction is finished: the displayed family is the required witness.

This does **not** yet prove the minimal-rectangle ramification bound. A
ramification exponent `q≥3` skips layers under a homomorphism of endpoint
rings; it need not automatically expose a quotient in which one incoming
arrow acts freely on four consecutive layers. The remaining bridge is to
derive exactly such a tail quotient, or another bounded family, from the
minimal competing-factorization hypotheses. No general bound on arbitrary
ramification exponents is asserted.

The proof is entirely symbolic. Small QPA runs on `B_2` and `B_3` helped
locate the threshold but are not evidence for the proposition and are not
needed by it.
