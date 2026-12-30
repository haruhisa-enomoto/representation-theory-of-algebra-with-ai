# Exact rational check of a first-order even Hochschild stage on a two-sphere pair

- **Date:** 2026-12-10T07:58:05+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ. The Ext dimensions are computed for degrees 0…12; the syzygy isomorphism below extends them to all degrees.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_even_hochschild_stage_two_sphere.py`](../../experiments/auslander-reiten-counterexample/verify_even_hochschild_stage_two_sphere.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_even_hochschild_stage_two_sphere.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/even-hochschild-stage-two-sphere.json`. It contains a run timestamp, so its hash changes on rerun; the run recorded here had 1470 bytes and SHA-256 `0928b85038751cccd457fe0e11db6b830e6fe7b74e41b112f95eeabed22e52f6`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python 3.12.11, Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35, exact rational arithmetic. Runtime under one second.
- **Conventions:** as in [the earlier mapping-torus record](mapping-torus-join-and-cones.md). QPA path products are in traversal order, and QPA right modules encode the note's left modules.
- **Statement checked:** [the odd-stage note](../../threads/auslander-reiten-counterexample/notes/2026-12-10-075604-odd-hochschild-stages-keep-infinite-self-extensions-infinite-in-characteristic-zero.md), Section 4.

B = ℚ(a: 1→2, b: 2→1)/(a·b). Γ = ℚ(a, b, loop c at 2)/((a·b)², c², a·b·a − a·c, c·b − b·a·b). S₁ is the simple module at vertex 1.

| Quantity | Value |
|---|---|
| dim B | 5 |
| dim Extⁿ_B(S₁,S₁), n = 0…6 | 1,0,1,0,0,0,0 |
| dim Γ | 10 |
| dim Extⁿ_Γ(S₁,S₁), n = 0…12 | 1,0,1,1,1,1,1,1,1,1,1,1,1 |
| dim ΩⁿS₁ over Γ, n = 0…10 | 1,3,3,7,3,7,3,7,3,7,3 |
| Ω^{n+2}S₁ ≅ ΩⁿS₁ over Γ | false for n = 0, 1; true for n = 2,…,8 |

The isomorphism Ω⁴S₁ ≅ Ω²S₁ gives dim Extⁿ_Γ(S₁,S₁) = 1 for all n ≥ 2, because Extⁿ(S₁,S₁) = Hom(ΩⁿS₁,S₁) for a simple module. The isomorphism test is QPA's `isomorphic_to`. The Ext dimensions over Γ are the values given by the catalog formula k[w₂]⊗Λ(y₃), stated before any run. The syzygy data were found in a first exploratory run and then fixed in the script. The script exits with an error on a mismatch.
