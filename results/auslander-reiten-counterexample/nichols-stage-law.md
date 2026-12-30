# Exact checks of the Nichols law for stages with several twists

- **Date:** 2026-12-10T19:17:34+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ and over the prime fields stated below, in the stated finite ranges.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_nichols_stage_law.py`](../../experiments/auslander-reiten-counterexample/verify_nichols_stage_law.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_nichols_stage_law.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/nichols-stage-law.json`, 1321590 bytes, SHA-256 `210a838289de166d62e963ae6d703ee8dc13e04123645e1c746374387acc1ddb` (the same on two runs; it has no timestamp).
- **Engine:** the operator part is plain exact linear algebra in Python (fractions over ℚ, integers modulo p). The stage part uses `qpa-rust 0.2.1` through `import qpa`, exact arithmetic. Runtime 108 seconds on the first run and 106 on the second (pilots of each stratum were timed first; estimate 2 minutes).
- **Conventions:** paths are in traversal order. Extᵈ(M,N) is computed as Hom for d = 0 and as Ext¹ of the (d−1)-st syzygy of M for d ≥ 1.
- **Statements checked:** Theorem 1 (for classes of degree two), Propositions 2 and 3 of [the note on stages with several twists](../../threads/auslander-reiten-counterexample/notes/2026-12-10-191734-stages-with-several-twists-are-governed-by-a-nichols-algebra-and-homogeneous-bases-give-no-input-in-characteristic-p.md), on the family of its Section 6.

## Operator part

For an m×m matrix Q of non-zero scalars and words in m letters: D(w) = Σ_j (∏_{i<j} Q_{w_i w_j})·(w with letter j moved to the front), and S is the quantum symmetrizer, S_r = (1 ⊗ S_{r−1})D_r. For a content μ, κ_μ is the corank of D and β_μ the rank of S on the words of content μ.

Strata, all complete (every matrix with entries in the units of the field, every content up to the stated length):

| Letters | Field | Matrices | Word length |
|---|---|---:|---:|
| 2 | ℚ | 16 listed in the script | ≤ 8 |
| 3 | ℚ | 10 listed in the script | ≤ 5 |
| 2 | 𝔽₂ | 1 (all) | ≤ 8 |
| 2 | 𝔽₃ | 16 (all) | ≤ 8 |
| 2 | 𝔽₅ | 256 (all) | ≤ 7 |
| 2 | 𝔽₇ | 1296 (all) | ≤ 6 |
| 3 | 𝔽₂ | 1 (all) | ≤ 6 |
| 3 | 𝔽₃ | 512 (all) | ≤ 5 |
| 2 | 𝔽₇ | the matrix with all entries 2 | ≤ 9 |

2109 cases. SHA-256 of the table: `8cfb821faf7f4edc6d1032fb91cad81899e7aaf5f6993ef54222b3a47d23e107`.

Checked in every case, 0 mismatches:

1. The identity Σ_{μ′+μ″=μ} κ_{μ′}β_{μ″} = number of words of content μ, for every content μ in the range.
2. κ_μ(Q) = κ_μ(Q′) for the matrix Q′ of the inverses of the entries.
3. If Q_aa has order d ≥ 2 (or Q_aa = 1 in characteristic p, with d = p) and d is in the range, then κ = 1 on the content d·a. For a ≠ b: κ = 1 on the content a+b exactly when Q_ab·Q_ba = 1.
4. Over ℚ, for the primes ℓ ≤ 11 and for Q and Q′: if all entries are ℓ-integral and the operator of the residue matrix on the letters whose column is not divisible by ℓ has no kernel in the range, then D has no kernel in the range (Proposition 3).
5. If Q_ab = (−1)^{g_a g_b}: β_μ is 1 or 0 as in Proposition 2(4), in characteristic 0 and p.
6. For two letters and all Q_ab = 2 over 𝔽₇ (order three): β = 1, 2, 4, 4, 5, 4, 4, 2, 1, 0 in lengths 0 to 9, total 27.

No kernel in the range: 31 cases (8 and 5 of the matrices over ℚ, 18 matrices over 𝔽₇ for two letters). Over a finite field this is an effect of the range.

Some values over ℚ:

| Q | κ in lengths 1, 2, … | β in lengths 1, 2, … |
|---|---|---|
| (1 1; 1 1) | 0, 1, 2, 4, 8, 16, 32, 64 | 2, 3, 4, 5, 6, 7, 8, 9 |
| (−1 −1; −1 −1) | 0, 3, 2, 9, 12, 31, 54, 117 | 2, 1, 0, 0, 0, 0, 0, 0 |
| (1 1; 1 −1) | 0, 2, 2, 6, 10, 22, 42, 86 | 2, 2, 2, 2, 2, 2, 2, 2 |
| (1 1 1; 1 1 1; 1 1 −1) | 0, 4, 8, 28, 80 | 3, 5, 7, 9, 11 |
| (1 1 1; 1 −1 −1; 1 −1 −1) | 0, 5, 8, 33, 88 | 3, 4, 4, 4, 4 |
| (1 1 7; 1 1 7; 1 1 49) | 0, 1, 3, 9, 27 | 3, 8, 21, 55, 144 |
| (1 2 2; 1 2 2; 1 2 −2), (1 7 7; 1 7 7; 1 7 −7) | 0, 0, 0, 0, 0 | 3, 9, 27, 81, 243 |

## Stage part

Base A_m: vertices 1, v₁, …, v_m, arrows a_i: 1 → v_i, b_i: v_i → 1, relations a_i b_i = 0. Stage Γ_{m,ν} for an m×m matrix ν: loops l_{i,v} at v_v and relations (a_i b_i)a_v = a_v l_{i,v}, b_v(a_i b_i) = ν_{iv}·l_{i,v} b_v, (a_i b_i)(a_j b_j) = 0, l_{i,v} l_{j,v} = 0. Dimension 33 for m = 2 and 76 for m = 3 (checked in every case). S is the simple module at vertex 1.

Predicted: dim Extᵈ(S,S) over Γ_{m,ν} equals κ_d(−ν) + κ_{d−1}(−ν) for d ≥ 1, where κ_d is the sum of the κ_μ over the contents of size d.

| m | Field | Matrices ν | Degrees | No Extᵈ(S,S) for 1 ≤ d ≤ top |
|---|---|---:|---|---:|
| 2 | ℚ | 16 listed | 0 to 6 | 6 |
| 2 | 𝔽₂ | 1 (all) | 0 to 7 | 0 |
| 2 | 𝔽₃ | 16 (all) | 0 to 7 | 0 |
| 2 | 𝔽₅ | 256 (all) | 0 to 6 | 0 |
| 2 | 𝔽₇ | 1296 (all) | 0 to 6 | 18 |
| 3 | ℚ | 6 listed | 0 to 4 | 0 |
| 3 | 𝔽₂ | 1 (all) | 0 to 5 | 0 |
| 3 | 𝔽₃ | 512 (all) | 0 to 4 | 0 |

2104 cases, 0 mismatches. SHA-256 of the table: `8393221b956797150b5bfb8689f0d79b0dd7e9d9812f9597b4f69c31608744e0`.

Values over ℚ for m = 2, degrees 0 to 6:

| ν | dim Extᵈ(S,S) |
|---|---|
| (2 2; 2 2), (2 4; 6 2), (1/2 1/4; 1/6 1/2), (2 3; 5 7), (−1 2; 3 −1), (3 9; 3 27) | 1, 0, 0, 0, 0, 0, 0 |
| (1 1; 1 1), (1 −1; −1 1), (1 2; 1/2 1) | 1, 0, 3, 5, 11, 21, 43 |
| (−1 −1; −1 −1), (−1 2; 1/2 −1), (2 1; 1 2) | 1, 0, 1, 3, 6, 12, 24 |
| (1 1; 1 −1), (1 2; 3 1) | 1, 0, 2, 4, 8, 16, 32 |
| (1 2; 1 2), (1 2; 1 −2) | 1, 0, 1, 2, 4, 8, 16 |

## Which values were fixed before the run

The identity of Proposition 2(1) was first seen in a pilot on 17 matrices and then recognized as a known statement on Nichols algebras; the script checks it as a prediction on the full strata. The prediction for the stages (Theorem 1 with Q = −ν) was derived before the first stage with a matrix ν was computed; a pilot on 7 matrices agreed. The lists of matrices over ℚ were fixed before the full run. No case failed in any run.

## Scope and limits

- These are checks in finite ranges of degrees and word lengths. They do not prove the statements of the note.
- Only stages with classes of degree two were computed. The sign rule of Theorem 1 for classes with degrees of both parities is not checked by any stage. (Matrices of the shape it produces are covered in the operator part.)
- Theorem 7 of the note (no input over homogeneous algebras in characteristic p) has no machine check. The base pairs here are not of infinite grade.
- Over ℚ the matrices are a sample. Over the listed prime fields every matrix of units is used.
- The script exits with an error on any mismatch.
