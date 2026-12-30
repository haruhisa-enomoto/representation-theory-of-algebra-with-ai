# Exact checks of the wedge law for twisted stages with several classes

- **Date:** 2026-12-10T13:40:20+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ and over the prime fields stated below, in the stated finite ranges.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_twisted_stage_wedge_law.py`](../../experiments/auslander-reiten-counterexample/verify_twisted_stage_wedge_law.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_twisted_stage_wedge_law.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/twisted-stage-wedge-law.json`, 42657 bytes, SHA-256 `e4af86a7cbab3c84cd4f1868c0ce1bba6cb33a9a6235afb3e4303cf724f6fd98` (the same on two runs; it has no timestamp).
- **Engine:** the operator part is plain exact linear algebra in Python (fractions over ℚ, integers modulo p). The stage part uses `qpa-rust 0.2.1` through `import qpa`, exact arithmetic. Runtime 226 seconds on the first run and 172 on the second (pilot: operator part 64 seconds; the largest stage case 11 seconds). Preflight `uv run python tools/research_preflight.py --profile qpa-python` passed earlier in the session.
- **Conventions:** paths are in traversal order. Extᵈ(M,N) is computed as Hom for d = 0 and as Ext¹ of the (d−1)-st syzygy of M for d ≥ 1.
- **Statements checked:** Theorem 1 and Proposition 2 of [the note on twisted stages with several classes](../../threads/auslander-reiten-counterexample/notes/2026-12-10-134020-a-twisted-stage-with-several-classes-contracts-a-wedge-exactly-off-the-roots-of-unity.md), on the family of its Section 5.

## Operator part

For m letters and words of length r, D_r(w) = Σ_j Q^{j−1}·(w with letter j moved to the front) and κ_r(Q) is its corank. The operator preserves the multiset of letters, so the rank is computed on each block.

Strata, all complete: m = 2 with r ≤ 9, m = 3 with r ≤ 6, m = 4 with r ≤ 5; for each, Q ∈ {1, −1, 2, −2, 3, −3, 1/2, −1/2} over ℚ and every Q ∈ 𝔽_p^× for p ∈ {2, 3, 5, 7, 11, 13}. That is 3 × (8 + 35) = 129 cases. SHA-256 of the table: `dace7d8ee18e932c160609e52491b9b1ae9b945077412cc07b98d00d77842e92`.

Checked in every case, 0 mismatches:

1. If Q^{k(k−1)} ≠ 1 for 2 ≤ k ≤ r, then κ_r(Q) = 0. For 2 ≤ r ≤ m also the converse. (Consequences of Zagier's determinant.)
2. Over ℚ, Q ≠ ±1: κ_r(Q) = 0 for all r in the range.
3. Q of order d ≥ 2 in the range: κ_d(Q) ≠ 0. Q = 1: κ₂(Q) ≠ 0.
4. Q = 1 over ℚ: 1 + Σ κ_r s^r = (1−s)^m/(1−ms). Q = −1 over every field in the list: 1 + Σ κ_r s^r = 1/((1−ms)(1+s)^m).

Some values for m = 2, r = 1, …, 9:

| Field, Q | κ₁, …, κ₉ |
|---|---|
| ℚ, Q = 1 | 0, 1, 2, 4, 8, 16, 32, 64, 128 |
| ℚ, Q = −1 | 0, 3, 2, 9, 12, 31, 54, 117, 224 |
| 𝔽₃, Q = 1 | 0, 1, 4, 4, 10, 23, 40, 83, 170 |
| 𝔽₅, Q = 2 (order 4) | 0, 0, 0, 5, 4, 8, 16, 45, 74 |
| 𝔽₇, Q = 2 (order 3) | 0, 0, 4, 3, 6, 20, 30, 60, 134 |
| 𝔽₇, Q = 3 (order 6) | 0, 0, 0, 0, 0, 7, 6, 12, 28 |

All values are taken from the certificate.

## Stage part

Base A_m: vertices 1, v₁, …, v_m, arrows a_i: 1 → v_i, b_i: v_i → 1, relations a_i b_i = 0; dimension 1 + 3m + m² (11 for m = 2, 19 for m = 3). Stage Γ_{m,ν}: loops l_{i,v} at v_v and relations (a_i b_i)a_v = a_v l_{i,v}, b_v(a_i b_i) = ν·l_{i,v} b_v, (a_i b_i)(a_j b_j) = 0, l_{i,v} l_{j,v} = 0; dimension 33 for m = 2 and 76 for m = 3. S is the simple module at vertex 1.

Predicted: dim Extᵈ(S,S) over Γ_{m,ν} equals κ_d(−ν) + κ_{d−1}(−ν) for d ≥ 1 (with κ₀ = 0).

| m | Field | Values of ν | Degrees | Cases with no Extᵈ(S,S), 1 ≤ d ≤ top | First nonzero degrees that occur |
|---|---|---|---|---:|---|
| 2 | ℚ | 1, −1, 2, −2, 3, −3, 1/2, −1/2 | 0 to 7 | 6 (all but ν = ±1) | 2 (ν = ±1) |
| 2 | 𝔽₂ | 1 | 0 to 8 | 0 | 2 |
| 2 | 𝔽₃ | all 2 | 0 to 8 | 0 | 2 |
| 2 | 𝔽₅ | all 4 | 0 to 8 | 0 | 2, 4 |
| 2 | 𝔽₇ | all 6 | 0 to 8 | 0 | 2, 3, 6 |
| 2 | 𝔽₁₁ | all 10 | 0 to 8 | 0 | 2, 5 |
| 2 | 𝔽₁₃ | all 12 | 0 to 8 | 0 | 2, 3, 4, 6 |
| 3 | ℚ | 1, −1, 2, −2 | 0 to 5 | 2 (ν = ±2) | 2 (ν = ±1) |
| 3 | 𝔽₂ | 1 | 0 to 6 | 0 | 2 |
| 3 | 𝔽₃ | all 2 | 0 to 6 | 0 | 2 |
| 3 | 𝔽₅ | all 4 | 0 to 6 | 0 | 2, 4 |
| 3 | 𝔽₇ | all 6 | 0 to 6 | 0 | 2, 3 |

60 cases, 0 mismatches. SHA-256 of the table: `1f261609c631b4fc4a76e7a7777dfd8d3162ec3e6d81b52f45ec8d07e85a378e`.

The script also checks in every case: the dimension of the base and of the stage; Ext*(S,S) = k ⊕ k^m[−2] over the base (degrees 0 to 5); and dim Extᵈ(S,Γ_{m,ν}) for 0 ≤ d ≤ 5 against the coefficients of g(t)·(m−t)/(1−mt), where g is the series of Ext*(S,A_m) over the base (0, 3, 4 for m = 2 and 0, 8, 9 for m = 3). The values are 0, 6, 17, 30, 60, 120 for m = 2 and 0, 24, 91, 264, 792, 2376 for m = 3, for every ν. This product formula is an observation; the note does not prove it.

## Which values were fixed before the run

The formula of Theorem 1 and the criterion were derived before the first computation. The first pilots (m = 2: ν = 2, 1, −1, 1/2 over ℚ; ν over 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇) agreed with it. The product formula for Ext*(S,Γ) was read off from a pilot and then added to the script as a check. A first version of the script had a wrong field constructor name; no case failed after that fix.

## Scope and limits

- These are checks in finite ranges of degrees and word lengths. They do not prove the theorems of the note.
- Over ℚ the parameter is sampled at 8 values (4 for m = 3). Over the listed prime fields every nonzero ν is used.
- Only stages of degree 2 were computed. The base pairs are not of infinite grade and not pure boundary; the algebras Γ_{m,ν} are not claimed to fail the Auslander–Reiten conjecture.
- Zagier's determinant is cited from memory in the note. Item 1 above tests its consequences only in the stated ranges.
- The script exits with an error on any mismatch.
