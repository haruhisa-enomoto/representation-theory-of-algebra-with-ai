# Ladder deletability law — full closure-family verification

- **Script:** `experiments/op-invariance/ladder_deletability_law.py`
- **Exact command:** `uv run python experiments/op-invariance/ladder_deletability_law.py` (repo root)
- **Data:** `data/op-invariance/ladder_law_full_verification_v1.json` (algebra
  configs + QPA-extracted AR mesh data embedded; ground-truth closure families
  recomputed by the script from the Rust `op_profile` Horn dumps)
- **Date:** 2026-07-12 (session 9041fb26)
- **Runtime:** ≈ 8 min (dominated by the 2^18/2^19 subset loops of the posets)

## Conventions

Right modules. `C ⊆ ind A` quotient-closed iff `ind Fac(add C) = C` (quotients
of DIRECT SUMS); submodule-closed dually. Deleted set `D = ind A ∖ C`. Mesh
data per algebra (QPA knitting, GF(2), 0-based): proj/inj markers, `τ`,
middle-term summands of the almost-split sequence at each nonprojective
(multiplicity as repetition), `rad P` summands at each projective.

## Law tested

`D` deletable on the Q-side ⟺ for every `w ∈ D` some `n ≥ 0` and some deleted
indecomposable projective `P` have `mult_P(θ̄⁺ₙ w) > 0`, where

```text
θ̄⁺₀w = w,  θ̄⁺₁ = θ̄⁺,  θ̄⁺ₙ = (θ̄⁺ θ̄⁺ₙ₋₁ − τ̄⁺ θ̄⁺ₙ₋₂)₊
```

is the Iyama ladder recursion [I3;7.2] of the factor τ-category
`(mod A)/[add C]`, with mesh data from [I4;1.4(2)]: `θ̄⁺w` = internal AR
in-neighbours of `w`, `τ̄⁺w = τw` if `τw` internal and `θ̄⁺w ≠ 0`, else `0`.
S-side: dual (injective markers, out-neighbours, `τ⁻¹`). Derivation and exact
sources: `threads/op-invariance/notes/2026-07-12-1725-claude-ladder-reading-answers.md`.

## Scope and result

ALL `2^n` deleted subsets `D` (every size `0..n`), BOTH sides (Q and S), for
the 16 battery algebras: A3_fork, A3_line, A3_rad2, D4_star (n=12),
lollipop_dual, crossing (n=13), kx4, kx5, nak2c3, loop_two_exits,
comm_square, A4_line, A4_mixed, A5_zigzag (n=15), poset_n5_a (n=18),
poset_n5_b (n=19).

**Result: 1,676,064 / 1,676,064 subset checks correct, 0 mismatches** (each
side of each algebra exact — the law reproduces both closure families, hence
the full profiles `R_Q` and `R_S`, on this scope). In particular it is exact
on all 143 committed corank-4 pattern classes
(`data/op-invariance/corank4_pattern_recon_v1.json`) and repairs all 15
corank-5 misses of law L4
(`threads/op-invariance/notes/2026-07-12-1712-claude-deletability-law-corank45.md` §2).
