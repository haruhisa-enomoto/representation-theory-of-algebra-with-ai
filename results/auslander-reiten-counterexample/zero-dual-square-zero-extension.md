# Exact rational check of the weight decomposition of Ext(S, kQ/J²)

- **Date:** 2026-12-10T10:41:00+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ in degrees 0 to 5, on the two complete strata stated below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_zero_dual_square_zero_extension.py`](../../experiments/auslander-reiten-counterexample/verify_zero_dual_square_zero_extension.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_zero_dual_square_zero_extension.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/zero-dual-square-zero-extension.json`. It contains a run timestamp, so its hash changes on rerun; the run recorded here had 1471 bytes and SHA-256 `3fbcdfa80b5f13b646f2032f85c33346b2c5f944abcc3927f858eb4a103159f1`. The hashes of the two computed tables, which do not depend on the time, are in the table below.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python 3.12.11, Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35, exact rational arithmetic. Runtime 21 seconds (pilot on the largest case: 2.8 seconds). Preflight `uv run python tools/research_preflight.py --profile qpa-python` passed.
- **Conventions:** QPA path products are in traversal order, and QPA right modules encode the note's left modules. So the projective cover of the simple module S_l is spanned by the paths that start at l.
- **Statement checked:** [the note on one-way returning orbits](../../threads/auslander-reiten-counterexample/notes/2026-12-10-103553-one-way-returning-orbits-are-the-self-orthogonal-complexes-of-infinite-grade.md), formula (2.1) in the case B = kⁿ, which is its formula (3.2), and the degree bound of Corollary 4(1).

For Λ = B⋉K with gl.dim B < ∞ the note proves

    dim Extⁿ_Λ(X,Λ) = dim Hom_B(X,K[n]) + Σᵢ dim ker Fᵢⁿ + Σᵢ dim coker Fᵢⁿ⁻¹,
    Fᵢⁿ : Hom_B(FⁱX, B[n]) → Hom_B(Fⁱ⁺¹X, FB[n]),   F = K ⊗ᴸ_B −[1].

For a quiver Q, B = k^{Q₀}, K the arrow bimodule, Λ = kQ/J² and X = S_l this is a path count. Let in(j) be the number of arrows ending at j, p_n(j) the number of paths of length n from l to j, p_n their total number, s_n the number of those ending at a sink, and q_n = Σ_j p_n(j) in(j). Then

    dim Ext⁰(S_l,Λ) = in(l) + s₀,        dim Extⁿ(S_l,Λ) = s_n + q_n − p_{n−1} + s_{n−1}   (n ≥ 1).

The script compares this with the engine (Hom for degree 0, Ext¹ from iterated syzygies for degrees 1 to 5, target the sum of the indecomposable projectives).

| Stratum | Quivers | Simple modules | Degrees | Mismatches | Largest degree of a first nonzero Ext | SHA-256 of the computed table |
|---|---:|---:|---|---:|---:|---|
| 2 vertices, 0 to 2 arrows i → j for each ordered pair (i,j), loops included | 81 | 162 | 0 to 5 | 0 | 1 | `81870dc0b6ea9b930743c98013ad7a22120afb90e1c10a6b4a93e2b69c952dd8` |
| 3 vertices, 0 or 1 arrow i → j for each ordered pair (i,j), loops included | 512 | 1536 | 0 to 5 | 0 | 2 | `92da8d5225d29b88f2781d766a3b9a197e5f821465d22e626ff0393d66dfb38b` |

Both strata are complete: every quiver in the stated range was built and every simple module was tested. No symmetry reduction was used, so isomorphic quivers are counted more than once. In every case some Extⁿ(S_l,Λ) with n ≤ 5 is nonzero, and the first nonzero degree is at most the number of vertices minus one, as Corollary 4(1) of the note predicts for all radical-square-zero algebras.

Convention anchor: for the quiver v0 → v1 the note's formula gives 0,1,0,0,0,0 at the source and 2,0,0,0,0,0 at the sink. These two rows were computed by hand before the first run and the script checks them first.

Which values were fixed before the run: the formula and the anchor were derived before any code was run. The first run (a pilot on three quivers) and both full runs showed no mismatch. The script exits with an error on any mismatch, on a simple module with no nonzero Ext group up to degree 5, or on a first nonzero degree above the bound.

## Scope

This checks the weight decomposition of Ext(X,Λ) and the description of the connecting map in the proof of Theorem 1 of the note, for a semisimple base and X simple, in degrees 0 to 5. It does not check Theorem 1 for a base that is not semisimple. It does not check Theorems 3 and 5 or Proposition 6 of the note. It is not evidence for or against the existence of a one-way returning orbit: by Corollary 4(1) there is none over a semisimple base.
