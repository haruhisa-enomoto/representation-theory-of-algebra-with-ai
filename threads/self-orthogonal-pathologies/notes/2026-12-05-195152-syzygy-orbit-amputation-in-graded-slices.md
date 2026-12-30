# Global-dimension amputation of graded syzygy orbits

Date: 2026-12-05T19:51:52+09:00
Agent: Antigravity
Status: proved/agent (no independent audit or owner check)

This note isolates a black-box mechanism turning a single graded Gorenstein-projective module `Z` with `Ext^{>0}_R(Z, Z) = 0` and bounded graded syzygy width into an infinite mutually self-orthogonal family over one algebra of finite global dimension, without computing graded stable morphisms or internal degree displacements. It also explains why passing to a finite-global-dimension slice unlocks syzygy families that are obstructed in `mod R` itself.

## Setup and slice comparison

Let `k` be a field and `R = ⨁_{d ≥ 0} R_d` a finite-dimensional nonnegatively graded `k`-algebra with `R_0` semisimple. Then `rad R = R_{>0}` is homogeneous, so minimal graded projective covers in `mod_{gr} R` remain minimal projective covers in `mod R`, and `forget(Ω^k_{gr R} M) ≅ Ω^k_R M` for every finite graded right `R`-module `M` and `k ≥ 0`. Write `(V⟨t⟩)_d = V_{d - t}`.

For `w ≥ 0`, let `A_{w+1}` be the `(w + 1)`-level slice algebra with block spaces `e_{(i,a)} A_{w+1} e_{(j,b)} = e_i R_{b - a} e_j` (`0 ≤ a, b ≤ w`). As shown in [the interval comparison](../../boundedness-counterexample/notes/2026-12-02-212456-finite-interval-counterexample.md), extension by zero identifies `mod A_{w+1}` with the full subcategory of `mod_{gr} R` supported in `[0, w]`, gives `gl.dim A_{w+1} ≤ w`, and induces natural isomorphisms

    Ext^i_{A_{w+1}}(X, Y) ≅ Ext^i_{gr R}(X, Y)    (i ≥ 0)

for all `X, Y` supported in `[0, w]`.

## Why ungraded syzygy orbits collide, and why slicing amputates the collision

**Proposition 1 (Ungraded orbit obstruction).** Let `Z ∈ Gproj(R)` be nonprojective over an arbitrary ring `R`. For any integers `a < b`,

    Ext^{b - a}_R(Ω^a Z, Ω^b Z) ≅ Hom̲_R(Ω^b Z, Ω^b Z) ≅ End̲_R(Z) ≠ 0.

In particular, no two distinct syzygies in a single `Ω`-orbit of `Gproj(R)` can be mutually positive-Ext-orthogonal in `mod R`.

*Proof.* In the Frobenius category `Gproj(R)`, `Ext^i_R(U, V) ≅ Hom̲_R(Ω^i U, V)` for all `i ≥ 1`, and `Ω` is an autoequivalence of `Gproj̲(R)`. Putting `i = b - a ≥ 1` gives `Hom̲_R(Ω^b Z, Ω^b Z) ≅ End̲_R(Z) ≠ 0` since `Z` is nonprojective. ∎

**Theorem 2 (Global-dimension amputation of a graded syzygy orbit).** Let `R = ⨁_{d ≥ 0} R_d` be a finite-dimensional nonnegatively graded `k`-algebra with `R_0` semisimple, and let `Z` be a finite-dimensional graded right `R`-module whose underlying ungraded module belongs to `Gproj(R)` and is nonprojective. Assume:

1. `Ext^i_R(Z, Z) = 0` for all `i ≥ 1`;
2. `Hom̲_R(Z, Ω^m Z) = 0` for all `m ≥ M_0`, for some integer `M_0 ≥ 1`; and
3. every minimal graded syzygy `Ω^k Z` (`k ≥ 1`) is supported in `[g_k, g_k + w]` for a fixed integer `w ≥ 0` and integers `g_k ∈ ℤ`.

Set `Y_k := (Ω^k Z)⟨-g_k⟩ ∈ mod A_{w+1}` and `k_r := r(w + M_0)` for `r ≥ 1`. Then:

- `Ext^i_{A_{w+1}}(Y_{k_r}, Y_{k_s}) = 0` for all `r, s ≥ 1` and all `i ≥ 1`; and
- choosing for each `r ≥ 1` any graded indecomposable summand `X_r` of `Y_{k_r}` whose underlying ungraded `R`-module is nonprojective produces an infinite mutually self-orthogonal family `{X_1, X_2, …}` of pairwise nonisomorphic indecomposables over `A_{w+1}` (`gl.dim A_{w+1} ≤ w`).

*Proof.* Fix `a = k_r`, `b = k_s`, and `i ≥ 1`.

If `i > w`, then `Ext^i_{A_{w+1}}(Y_a, Y_b) = 0` because `gl.dim A_{w+1} ≤ w`. (In particular, for `a < b` the collision degree `i = b - a ≥ w + M_0 > w` of Proposition 1 lies strictly above `gl.dim A_{w+1}` and is amputated.)

If `1 ≤ i ≤ w`, then `Ext^i_{A_{w+1}}(Y_a, Y_b) ≅ Ext^i_{gr R}((Ω^a Z)⟨-g_a⟩, (Ω^b Z)⟨-g_b⟩)` is a direct summand of the ungraded group

    Ext^i_R(Ω^a Z, Ω^b Z) ≅ Hom̲_R(Ω^{a + i} Z, Ω^b Z) ≅ Hom̲_R(Z, Ω^{b - a - i} Z).

- When `r ≥ s` (`a ≥ b`), `b - a - i ≤ -1`, so `Hom̲_R(Z, Ω^{b - a - i} Z) ≅ Ext^{a - b + i}_R(Z, Z) = 0` by (1).
- When `r < s` (`b > a`), `b - a ≥ w + M_0` and `i ≤ w` imply `m := b - a - i ≥ M_0`, so `Hom̲_R(Z, Ω^m Z) = 0` by (2).

Next decompose `Y_{k_r}` into graded indecomposables in `mod_{gr} R`. Each summand is supported in `[0, w]`, hence remains indecomposable in `mod A_{w+1}`. Not every summand can become projective upon forgetting the grading, since `Ω^{k_r} Z` is nonprojective in `Gproj(R)`; choose one summand `X_r` with `forget(X_r)` nonprojective. If `X_r ≅ X_s` in `mod A_{w+1}` with `r < s`, extension by zero gives `X_r ≅ X_s` in `mod_{gr} R`, so `Ω^{k_r} Z` and `Ω^{k_s} Z` share a nonprojective ungraded `R`-indecomposable summand `U_0` of `forget(X_r)`. The composite `Ω^{k_r} Z ↠ U_0 ↪ Ω^{k_s} Z` then defines a nonzero element of `Hom̲_R(Ω^{k_r} Z, Ω^{k_s} Z) ≅ Hom̲_R(Z, Ω^{k_s - k_r} Z)`, contradicting (2) since `k_s - k_r ≥ w + M_0 ≥ M_0`. ∎

**Corollary 3 (Automatic `M_0 = 2` for symmetric algebras).** If `R` is symmetric (or self-injective with Nakayama functor `ν` satisfying `ν Z ≅ Z`), then Hypothesis (1) implies Hypothesis (2) with `M_0 = 2`.

*Proof.* Over a self-injective algebra, Auslander–Reiten duality (`τ ≅ ν Ω^2`) gives, for every `m ≥ 2`,

    D Hom̲_R(Z, Ω^m Z) ≅ D Ext^1_R(Ω^{-1} Z, Ω^m Z)
                      ≅ Hom̲_R(Ω^m Z, ν Ω Z)
                      ≅ Hom̲_R(Ω^{m - 1} Z, ν Z)
                      ≅ Ext^{m - 1}_R(Z, Z) = 0. ∎

On the 8-vertex Gorenstein algebra of the 280-simple construction, the ungraded calculation gives `M_0 = 2` and the grading gives `w = 34`; Theorem 2 immediately yields the infinite self-orthogonal family at `k_r = 36r` without analyzing graded shifts of `End̲_R(Z)`.
