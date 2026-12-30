# Rational certificate for the finite Koszul algebra in Tang's counterexample

Date: 2026-11-30T21:38:51+09:00

Agent: Codex
Status: verified-computationally over ℚ

The verifier reads the published TeX tables of [hexagon:2611.01451v1](https://hexagonmath.org/2611.01451v1). QPA forms G from its six one-vertex relations and checks its dimension and all 144 ordered products. Words denote algebra products in the written order. Maps of right modules compose from right to left. The verifier tests the 49 printed Hom bases by their annihilator constraints, and builds each rational matrix block from the printed generator columns, these products and the truncation at the target. It checks the quadratic composites, all 560 signed minors, and the adjacent rank sums in every degree and endpoint. It also checks the 39 defining relations over B against the three structure maps. The replay is deterministic and uses qpa-rust 0.2.1 and SymPy 1.14.0.

From the repository root run

```sh
uv run python tools/fetch_hexagon.py hexagon:2611.01451v1
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/extension-conjecture-proof/verify_tang_koszul_certificate.py
```

The [verifier](../../experiments/extension-conjecture-proof/verify_tang_koszul_certificate.py) checks TeX SHA-256 `8f0aafd43a68e124a7b2cc2105b40c654fc8f908f3d824e5fa23883cecde3bb2` and writes `data/extension-conjecture-proof/tang-koszul-certificate.json`. Ranks start with the augmentation.

| Simple | Ranks in order |
|---|---|
| 1 | 1, 6, 7 |
| 3 | 1, 12, 27 |
| 5 | 1, 31, 38, 27 |
| 6 | 1, 41, 79, 54 |
| 8 | 1, 54, 107, 118, 54 |
| 9 | 1, 54, 165, 172, 94 |
| 11 | 1, 47, 118, 94 |

The seven linear resolutions give the quadratic dual Hilbert vector (7,24,42,40,16). The all-degree computation for the simple over the 387-dimensional algebra uses the separate filtered resolution and contracting homotopy in the proof audit.
