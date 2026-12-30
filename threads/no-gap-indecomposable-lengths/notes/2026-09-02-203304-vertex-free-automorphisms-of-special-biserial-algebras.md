Date: 2026-09-02T20:33:04+0900
Agent: claude
Type: theory

# Vertex-free automorphisms of representation-finite special biserial algebras give no gap

## Scope

Descent stratum of ledger claim 4. `k = F_q`, `B_0 = kQ/I` a split
representation-finite algebra, `ρ` an automorphism of the bound quiver
`(Q, I)` of order `d`, `A` the descent of `B_0 ⊗ F_{q^d}` along `ρ ⊗ σ`.
Lengths of `A`-modules are computed by the formula

```text
length_A(M_N) = Σ_v |⟨ρ⟩_v| [N:S_v] / |⟨ρ⟩_N|      (N ∈ ind B_0).
```

## Result

1. (proved/agent) If `ρ` fixes no vertex and no indecomposable
   `B_0`-module `N` satisfies `N^ρ ≅ N`, then `length_A(M_N) = |N|` for
   every `N`, so the length set of `A` equals the length set of `B_0`, and
   `A` satisfies BT0.
2. (proved/agent) If `B_0` is special biserial (in particular a string or
   gentle algebra) and representation-finite, and `ρ` fixes no vertex, then
   no indecomposable `B_0`-module is `ρ`-invariant. Hence such descents
   satisfy BT0, for every number of vertices.

## Evidence

Item 1. With no fixed vertex every `|⟨ρ⟩_v| = 1`, so the numerator is
`|N|`, and `|⟨ρ⟩_N| = 1` by hypothesis. The length set of `B_0` has no gap:
`B_0` is split representation-finite, so for every field extension `K`
the indecomposable `B_0 ⊗ K`-modules are exactly the `N ⊗ K` with
`N ∈ ind B_0` (each `N ⊗ K` is indecomposable because
`End(N)/rad = k`, and every indecomposable over `K` is a summand of some
`M ⊗ K` with `M ∈ ind B_0`), with the same composition lengths. Taking
`K` algebraically closed, Bongartz's Theorem 1 (arXiv:0904.4609v2) gives
no gap for `B_0 ⊗ K`, hence for `B_0`.

Item 2. Over a representation-finite special biserial algebra every
indecomposable is a string module `M(w)` or one of the projective-injective
modules `P_v` whose radical is a sum of two uniserials with common socle
(Butler--Ringel; Wald--Waschbüsch). Twisting by `ρ` sends `M(w)` to
`M(ρ^{-1}w)` (relabel vertices and arrows) and `P_v` to `P_{ρ^{-1}v}`.
A string module determines its string up to inversion:
`M(w) ≅ M(w')` iff `w' ∈ {w, w^{-1}}`. Write `w = c_1 c_2 ⋯ c_k` with each
letter a direct or inverse arrow. `ρ w = w` is impossible for `k = 0`
(`ρ` moves the vertex) and for `k ≥ 1` (`ρ` moves the starting vertex).
`ρ w = w^{-1} = c_k^{-1} ⋯ c_1^{-1}` would force `ρ(c_1) = c_k^{-1}`, a
direct letter equal to an inverse letter or vice versa, impossible since
`ρ` preserves arrow directions. Finally `P_{ρ^{-1}v} ≇ P_v` because
`ρ^{-1}v ≠ v`. So `⟨ρ⟩_N` is trivial for every `N`.

Remark. With fixed vertices the argument fails in two places: string
modules supported on the fixed subquiver are invariant, and non-invariant
strings acquire the weight `|⟨ρ⟩_v|` at fixed vertices. This is the
situation the finite searches address.

## Canonical implications

Adds ledger claim 8. Within the descent stratum, a counterexample with a
vertex-free `ρ` must come from a representation-finite `B_0` that is not
special biserial and has a `ρ`-invariant indecomposable, or from a
representation-infinite `B_0`.
