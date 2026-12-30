# Exact checks of module-local stages and twisted stages

- **Date:** 2026-12-10T12:23:12+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ and over the prime fields stated below, in the stated finite ranges of degrees.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_module_local_and_twisted_stages.py`](../../experiments/auslander-reiten-counterexample/verify_module_local_and_twisted_stages.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_module_local_and_twisted_stages.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/module-local-and-twisted-stages.json`, 73612 bytes, SHA-256 `ae9c725b2a9ed22962961e9beecd9442afaa66f72ee595d8f9279127ea6f012e` (the same on two runs; it has no timestamp).
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, exact arithmetic over ℚ and 𝔽_p. Runtime 2.1 seconds. Preflight `uv run python tools/research_preflight.py --profile qpa-python` passed.
- **Conventions:** paths are in traversal order. Extⁿ(M,N) is computed as Hom for n = 0 and as Ext¹ of the (n−1)-st syzygy of M for n ≥ 1.
- **Statements checked:** examples of Theorem 1, Proposition 2, Theorem 3, Theorem 5 and Proposition 6 of [the note on module-local and twisted stages](../../threads/auslander-reiten-counterexample/notes/2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md).

## Free stages (coefficients End_k(X))

Fields: ℚ, 𝔽₂, 𝔽₃, 𝔽₅. Each case is run over each field. 24 cases, 0 mismatches. SHA-256 of the table: `f5bca6bfefa82e70c297e3cf80358d8878cb3d58dd8d8375f5960ce83327d0a9`.

| Case | Base and module | Stage algebra (dimension) | Degrees | Predicted series of Ext*(X,X) | Result |
|---|---|---|---|---|---|
| F1 | k(a,b)/(ab), S₁, Ext = k⊕k[−2] | k(a,b)/(aba, bab) (6) | 0 to 30 | (1+t³)/(1−t⁴) | equal |
| F2 | k(a,b)/(ab, ba), S₁, Ext = k[c], \|c\| = 2 | k(a,b)/(ba) (5) | 0 to 30 | 1 | equal |
| F3 | 3-cycle with ab = bc = 0 (7), S₁, Ext = k⊕k[−3] | arrows r:1→ω, p:ω→3; relations bc, cr, pca, rp − ab (12) | 0 to 30 | (1+t⁵)/(1−t⁷) | equal |
| F4 | 3-cycle with ab = bc = ca = 0 (6), S₁, Ext = k[c], \|c\| = 3 | relations bc, ca, cr, rp − ab (11) | 0 to 30 | 1 | equal |
| F5 | 3-cycle with all paths of length 4 zero (12), X = (1,2) of dimension 2, zero class of degree 3 | arrows r:2→ω, p:ω→2; relations abca, bcab, cabc, car, pr, rpbc (23) | 0 to 14 | 1/P′ = 1/P − t², P measured on the base | equal |
| F6 | the same base and module, nonzero class of degree 3 | relations abca − arp, bcab − rpb, cabc, car, pr, rpbc (23) | 0 to 14 | (1+t²)/(1−t⁴) | equal |

The script first checks the stated Ext*(X,X) of each base (in degrees 0 to 6, 0 to 8, or 0 to 14).

For F5 the measured series of the base is (1+t²)/(1−t³) and the stage gives 1, 0, 2, 1, 3, 3, 6, 7, 12, 16, 25, 35, 53, 76, 113.

## Twisted stages (coefficients a twisted regular bimodule, degree 2)

Two families with a parameter ν ≠ 0:

- T1: k(a:1→2, b:2→1, c:2→2)/((ab)², c², aba − ac, bab − ν·cb), dimension 10, over the base k(a,b)/(ab).
- T2: 3-cycle a, b, c with loops l at 2 and m at 3, relations (abc)², l², m², abca − al, lb − bm, mc − ν·cabc, dimension 24, over the base k(a,b,c)/(abc) of dimension 12.

In both, S = S₁ has Ext*(S,S) = k⊕k[−2] over the base. Let r be the least i ≥ 2 with 1 + (−ν) + ⋯ + (−ν)^{i−1} = 0 (r = ∞ if there is none). Predicted: dim Extⁿ(S,S) = 1 for n = 0, for r | n, and for n > r with n ≡ 1 mod r; 0 otherwise. Also dim Extⁿ(S,Γ) = dim Extⁿ over the base into the base, for 0 ≤ n ≤ 8.

Strata, both complete: every ν ∈ 𝔽_p^× for p ∈ {2, 3, 5, 7, 11, 13}, degrees 0 to 2p+3; and ν ∈ {1, −1, 2, −2, 3, −3, 1/2, −1/2} over ℚ, degrees 0 to 24. For each ν both families are run. 86 cases, 0 mismatches. SHA-256 of the table: `45fe353b96d18898db66895c320f0c2810026373da08d876717211178950d363`.

| Field | Values of ν | Values of r that occur |
|---|---|---|
| ℚ | 8 | 2 (ν = 1), ∞ (the other 7) |
| 𝔽₂ | 1 | 2 |
| 𝔽₃ | 2 | 2, 3 |
| 𝔽₅ | 4 | 2, 4, 5 |
| 𝔽₇ | 6 | 2, 3, 6, 7 |
| 𝔽₁₁ | 10 | 2, 5, 10, 11 |
| 𝔽₁₃ | 12 | 2, 3, 4, 6, 12, 13 |

In the 14 cases with r = ∞ (7 values of ν over ℚ, two families) the script also checks: the third syzygy M of S is not projective, Extⁿ(M,Γ) = 0 for 1 ≤ n ≤ 8, Ext¹(M,M) has dimension 1 and Extⁿ(M,M) = 0 for 2 ≤ n ≤ 8. For T1 this M has dimension 3.

## Which values were fixed before the run

The series for F1, F3 and the law for r were derived before the first computation of the corresponding case. F1 was first seen in an earlier pilot on the algebra k(a,b)/(aba, bab) and then explained by the formula; F3 was predicted and then computed. The prediction for F6 was derived after seeing the output 1, 0, 1, 0, …; see the limits below. The first run of the full script failed on a comparison of a string with an integer (the engine returns the dimension of an algebra as a string) and on a field accessor; after these two fixes of the script no case failed. Pilots over ℚ, 𝔽₃, 𝔽₅, 𝔽₇ for T1 preceded the full run and showed no mismatch with the law.

## Scope and limits

- These are checks of examples in finite ranges of degrees. They do not prove the theorems of the note.
- F6 is a consistency check only. Its prediction is computed from the cohomology ring k[c]⊗Λ(d) of the base, assuming that the spectral sequence of the note's filtration degenerates after the first differential.
- The strata of the twisted families are complete for the listed fields and values; ℚ is sampled at 8 values and that is not a statement about all rational ν.
- No twisted stage of odd degree and no stage over a pure-boundary pair was computed. The pairs here are not ARC witnesses: in the cases with r = ∞ the syzygy has Ext¹(M,M) ≠ 0.
- The script exits with an error on any mismatch.
