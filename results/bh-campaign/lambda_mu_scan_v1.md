# lambda_mu_scan_v1 — CORRECTED: λ(N) = μ(N) exactly, on every indecomposable of the corpus

- Script: `experiments/bh-campaign/lambda_mu_scan.py`
- Command: `uv run python experiments/bh-campaign/lambda_mu_scan.py`
  (repo root, 2026-07-13; GAP/QPA over GF(2))
- Data: `data/bh-campaign/lambda_mu_scan_v1.json`
- Frontier note: `threads/bh-campaign/notes/2026-07-13-0745-claude-lambda-mu-attack.md`

Conventions: λ(N) = #lazy maximal submodules (maximal `K ⊂ N` with
`N ∉ Fac K`; maximals = kernels of nonzero homs `N → S`, laziness by
vertex-wise spans of hom-images `K → N`); μ(N) = #copoints at `N` from
the Horn closed family; GF(2), knitting-order indices.

| algebra | n | (λ, μ) value pairs observed (CORRECTED run) |
|---|---|---|
| A3_fork | 6 | (1,1), (2,2) |
| D4_star | 12 | (1,1), (3,3) |
| comm_square | 11 | (1,1), (2,2) |
| A4_mixed | 10 | (1,1), (2,2) |
| loop_two_exits | 11 | (1,1), (3,3) |
| lollipop_dual | 7 | (1,1) |
| nak2c3 | 6 | (1,1) |
| crossing | 13 | (1,1), (2,2) |
| lollipop3 | 7 | (1,1), (2,2) |
| preproj_a3 | 12 | (1,1), (2,2) |

## Findings (corrected)

1. **λ(N) = μ(N) for EVERY indecomposable over all ten algebras** — the
   lazy-maximal-to-copoint injection (note 0720) is a BIJECTION on the
   whole corpus. All three weaker laws hold a fortiori; the June
   lazy-maximal conjecture's critical direction is clean.
2. BUG RETRACTION: the first run reported (2,3) at the D4 root and
   loop_two_exits because `HomOverAlgebra` returns a BASIS and the scan
   missed the third maximal (kernel of f₁+f₂) at isotypic tops; a
   support-argument hand-proof flagged the discrepancy, and the fixed
   enumeration (all nonzero GF(2)-combinations) restores λ = 3 = μ.
   My earlier "correction" of the June summary's "(the three K_{L_i})"
   is hereby RETRACTED — June was right.
3. New conjecture (the strengthened law): **λ = μ over algebraically
   closed (and F₂-split) fields**; the G₂-module (λ = 0 < μ = 1, cubic
   non-closed extension) bounds the field scope. λ = μ implies the June
   conjecture over its field scope, and gives the module-side meaning
   of copoints: each copoint of an indecomposable is witnessed by
   exactly one lazy maximal submodule.

## Addendum: extended scan (same session)

Nine more algebras (algB, d4_out12, a4_branch, a5_line, sb_mix,
loop_fork, v2_bislack, nak3c5, comm_square_tail; n up to 18):
**zero violations — λ = μ on every indecomposable**. Notables: algebra B's
trapping module (1,1) among three maximals (note 1030); loop_fork a
third (3,3) witness; a4_branch and a5_line entirely (1,1) = all-local =
distributive, consistent with CFY's quiver classification (≤1 in-arrow,
≤2 out with relation). Total standing: **19 algebras, ~200
indecomposables, λ = μ exact throughout.**
