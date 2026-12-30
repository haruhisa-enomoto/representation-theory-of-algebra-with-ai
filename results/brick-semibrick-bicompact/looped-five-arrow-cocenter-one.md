# All-characteristic 3D silting fan certificates for looped five-arrow three-vertex algebras of cocenter excess one

Date: 2026-11-28T04:04:20+09:00
Agent: Google Antigravity (`carbon-bb6d2385`)
Status: verified-computationally across all characteristics (`0` and every prime `p`) on the 18 finite upper algebras below; the reduction from arbitrary admissible relations at `dim HH₀(A) ≤ 4` and `|Q₁| ≤ 5` to these 18 models (and their opposites) is `proved/agent` in [the companion proof note](../../threads/brick-semibrick-bicompact/notes/2026-11-28-040420-demonet-for-five-arrow-three-vertex-algebras-of-small-cocenter.md). Independent audit and owner check pending.

## Reproduction

From the repository root run:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_looped_five_arrow_cocenter_one.py
uv run python experiments/brick-semibrick-bicompact/verify_looped_five_arrow_cocenter_one.py --verify
```

The first invocation deterministically constructs (fixed seed `20261128`) and verifies complete unimodular 3D two-term silting `g`-fans and `{0, ±1}` differential matrices for all 18 residual upper algebras, writing the local untracked certificate `data/brick-semibrick-bicompact/looped-five-arrow-cocenter-one.json` (`160,592` bytes, SHA-256 `5dc16ad2f705e1ce0f7773f5f40017b4cdd5819ee091b61cebed0835fcc3d9da`). The `--verify` invocation performs zero search or randomness: it loads the saved JSON certificate and deterministically checks every integral lattice, topological fan condition, Smith normal form over `ℤ`, and `𝔽₂`/`𝔽₃` QPA replay. `--output PATH` overrides the certificate path.

Recorded runtime environment: Python `3.12.11`, `qpa-rust` `0.2.1` (`import qpa`), and SymPy `1.14.0`.

## Conventions and exact checks

- **Quivers and path order:** Vertices are `0, 1, 2` with unique loop `x: 0 → 0`:
  - `Q3`: `x: 0 → 0`, `a: 0 → 1`, `b: 1 → 0`, `c: 1 → 2`, `d: 2 → 0`;
  - `Q2`: `x: 0 → 0`, `a: 0 → 1`, `b: 1 → 0`, `c: 1 → 2`, `d: 2 → 1`;
  - `Q1`: `x: 0 → 0`, `a1: 0 → 1`, `b1: 1 → 0`, `a2: 0 → 2`, `b2: 2 → 0`.
  Paths are written in QPA traversal order (`uv` = `u` followed by `v`). QPA uses right modules `P_i = e_i U`, so `Hom_U(P_i, P_j) = e_j U e_i` has basis consisting of surviving paths `j → i`. Two-term complexes `P⁻¹ → P⁰` sit in cohomological degrees `-1, 0` with `g(P⁻¹ → P⁰) = [P⁰] - [P⁻¹]`.
- **Integral freeness of `U_ℤ = ℤQ / I_ℤ`:** Sixteen of the 18 presentations are homogeneous for unit arrow weights `w ≡ 1`; `Q2_4` (`cd - bxa`) and `Q1_6` (`a₂b₂ - x a₁b₁`) are homogeneous for positive arrow weights `w(x) = w(a) = w(b) = 2`, `w(c) = w(d) = 3` (respectively `w(x) = w(a₁) = w(b₁) = 2`, `w(a₂) = w(b₂) = 3`). In every `(u, v, weight)` component through `[N, N + max(w)]` (`N` the recorded weight bound), `verify_z_path_quotient_freeness` computes the Smith invariant factors over `ℤ` of the two-sided ideal relation matrix, asserting that all nonzero invariant factors equal `1` and that every component in `[N, N + max(w)]` has rank equal to the full path count. Thus `U_ℤ` is a finitely generated free `ℤ`-module of constant rank `dim U` with `(rad U_ℤ)^N = 0`, and `U_k ≅ U_ℤ ⊗_ℤ k` has identical dimension and Cartan matrix over every field `k`.
- **Unimodular QPA bases over `ℤ`:** `verify_qpa_z_lattice` checks that all QPA projective `arrow_matrices`, direct-sum inclusions/projections, and `hom_basis_to` vertex matrices have integer entries, and that word images of each top generator span the QPA basis of `P_i` over `ℤ` with all Smith invariant factors equal to `1`.
- **Complete unimodular 3D `g`-fan:** For each algebra, every certified 3-cone `(u, v, w)` satisfies `det(u, v, w) = +1`; every oriented facet `(u, v)` pairs uniquely with `(v, u)` in an adjacent cone; `3F = 2E` and `V - E + F = 2`; the dual facet-adjacency graph is connected; both pure cones `(e₀, e₁, e₂)` and `(-e₀, -e₂, -e₁)` belong to the fan; and `(1, 1, 1)` belongs strictly to `(e₀, e₁, e₂)` and to no other closed cone, certifying a degree-`1` triangulation of `S²` and hence `Σ(U_k) = ℝ³`.
- **All-characteristic vanishing of shifted Hom:** For each ray `u` (using its saved `{0, ±1}` differential coefficients) and each ordered pair `(u, v)` with `u = v` or `u, v` sharing a cone (`3,263` pairs total across the 18 algebras, `2,504` with nonzero target `Hom_U(P⁻¹_u, P⁰_v)`), `z_coboundary_index` computes the exact integer matrix of `(- ∘ d_v, d_u ∘ -): Hom_U(P⁻¹_u, P⁻¹_v) ⊕ Hom_U(P⁰_u, P⁰_v) → Hom_U(P⁻¹_u, P⁰_v)` in QPA's `ℤ`-basis and checks that its Smith normal form over `ℤ` has full target rank with **all invariant factors equal to `1`** (`index = 1`). Consequently `Hom_{K^b(proj U_k)}(C_u, C_v[1]) = 0` over every field `k` of characteristic `0` or `p > 0`. Direct QPA evaluations of `two_term_shifted_hom_dimension` over `𝔽₂` and `𝔽₃` provide an additional sanity check on all `3,263` pairs.

## Summary of certified algebras

| ID | Quiver | Defining relations | `dim U` | `Hom(P_i, P_j)` matrix | Rays `V` | Edges `E` | Cones `F` | Checked pairs |
| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| `Q3_1` | `Q3` | `cd - bx, ba, x², da` | 21 | `[[6,2,4],[2,1,1],[2,1,2]]` | 22 | 60 | 40 | 142 |
| `Q3_2` | `Q3` | `cd - bx, ba, x², dxa, dab, dac` | 21 | `[[6,2,2],[4,2,1],[2,1,1]]` | 23 | 63 | 42 | 149 |
| `Q3_3` | `Q3` | `cd - bx, ba, x², dxa, dab, xab` | 21 | `[[4,2,2],[3,2,1],[3,2,2]]` | 23 | 63 | 42 | 149 |
| `Q3_4` | `Q3` | `cd, dx, ba, x², da, xab` | 18 | `[[4,2,1],[3,2,0],[3,2,1]]` | 22 | 60 | 40 | 142 |
| `Q3_5` | `Q3` | `cd, dx, ba, x², dxa, xab` | 24 | `[[4,2,3],[3,2,2],[3,2,3]]` | 28 | 78 | 52 | 184 |
| `Q2_1` | `Q2` | `dc, ba - cd, x², xab` | 32 | `[[6,4,2],[5,4,2],[4,3,2]]` | 29 | 81 | 54 | 191 |
| `Q2_2` | `Q2` | `dc, ba - cd, x², bxa` | 27 | `[[10,4,2],[4,2,1],[2,1,1]]` | 26 | 72 | 48 | 170 |
| `Q2_3` | `Q2` | `dc, ba, x², xab, xacd, cdbx` | 26 | `[[5,3,2],[4,3,2],[3,2,2]]` | 30 | 84 | 56 | 198 |
| `Q2_4` | `Q2` | `dc, ba, x², cd - bxa` | 27 | `[[10,4,2],[4,2,1],[2,1,1]]` | 24 | 66 | 44 | 156 |
| `Q2_5` | `Q2` | `dc, ab, x², xaba, xacd, babx, cdbx, bxac, dbxa, acdb` | 27 | `[[2,3,2],[3,7,3],[2,3,2]]` | 32 | 90 | 60 | 212 |
| `Q2_6` | `Q2` | `dc, ab, x², xaba, xacd, babx, cdbx, bxac, dbxa, dbac` | 27 | `[[3,4,2],[4,7,2],[2,2,1]]` | 32 | 90 | 60 | 212 |
| `Q2_7` | `Q2` | `dc, ab, x², xaba, xacd, babx, cdbx, bxac, dbxa, bacd` | 27 | `[[3,3,2],[4,5,2],[3,3,2]]` | 32 | 90 | 60 | 212 |
| `Q1_1` | `Q1` | `b₁a₁, b₂a₂, x² - a₂b₂, xa₂, b₂x, xa₁b₁` | 29 | `[[6,3,4],[5,3,3],[2,1,2]]` | 29 | 81 | 54 | 191 |
| `Q1_2` | `Q1` | `b₁a₁, b₂a₂, x² - a₂b₂, xa₂, b₂x, b₁xa₁, b₁a₂b₂a₁` | 31 | `[[12,3,4],[3,1,1],[4,1,2]]` | 30 | 84 | 56 | 198 |
| `Q1_3` | `Q1` | `b₁a₁, b₂a₂, x² - a₂b₂, xa₂, b₂x, b₁xa₁, b₂a₁b₁a₂` | 36 | `[[15,5,3],[5,2,1],[3,1,1]]` | 30 | 84 | 56 | 198 |
| `Q1_4` | `Q1` | `b₁a₁, b₂a₂, x² - a₂b₂, xa₂, b₂x, b₁xa₁, xa₁b₁x` | 36 | `[[9,4,5],[4,2,2],[5,2,3]]` | 30 | 84 | 56 | 198 |
| `Q1_5` | `Q1` | `b₁a₁, b₂a₂, x² - a₂b₂, xa₂, b₂x, b₁xa₁, a₂b₂a₁b₁` | 31 | `[[9,3,4],[5,2,2],[3,1,2]]` | 30 | 84 | 56 | 198 |
| `Q1_6` | `Q1` | `b₁a₁, b₂a₂, a₂b₂ - xa₁b₁, x², xa₂, b₂x` | 25 | `[[6,3,4],[3,2,2],[2,1,2]]` | 25 | 69 | 46 | 163 |
| **Total** | | **18 parameter-free models** | | | | | **922** | **3,263** |
