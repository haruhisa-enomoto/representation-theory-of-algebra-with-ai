# Stratum P-25: dominant dimension kills r(𝔷); trace-ideal calibration on Gorenstein anchors

Date: 2026-07-29T09:58:43+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Setting as in claims 28–32: `A` a basic finite-dimensional algebra over a
field, right modules by default, `𝔷 := tr_{E(A_A)}(A) = {h(1) : h ∈
Hom(E(A_A), A)}` the trace ideal of claim 31, `r(𝔷) = {b ∈ A : 𝔷 b = 0}`.
This stratum has two parts: a new proved reduction (Theorem II5), and the
computational calibration of `𝔷` requested as frontier item 1 of the P-24
note (claim 32).

## Theorem II5 (dominant dimension kills the annihilator)

If `domdim(A_A) ≥ 1` (that is, the injective envelope `I⁰ = E(A_A)` is
projective), then `r(𝔷) = 0`.

Proof. Since `I⁰` is projective and finite-dimensional, `I⁰` is a direct
summand of `A^N` for some `N`; fix a split embedding `s : I⁰ → A^N`. Let
`ι : A → I⁰` be the envelope and `p_i : A^N → A` the projections. Each
composite `h_i := p_i ∘ s : I⁰ → A` is a right-module map, so
`x_i := h_i(1) = p_i(s(ι(1))) ∈ 𝔷`. For `b ∈ A`, right-linearity gives
`p_i(s(ι(b))) = p_i(s(ι(1)·b)) = x_i b`. If `b ∈ r(𝔷)` then `x_i b = 0`
for all `i`, so `s(ι(b)) = 0`; `s` and `ι` are injective, hence `b = 0`. ∎

No basicness or finiteness of injective dimension is used.

## Corollary II5.1 (horn (A*) requires dominant dimension zero)

Combining with claim 31 (HH3: `r(𝔷) = 0` ⟹ no torsionless chain terminal)
and claim 32 (II1(4) contrapositive: `r(𝔷) = 0` ⟹ some `P(v)` is
injective), we get the proved chain, for any f.d. algebra:

```
domdim(A_A) ≥ 1  ⟹  r(𝔷) = 0  ⟹  A has a projective-injective right module
```

and hence:

- On any algebra with `domdim(A_A) ≥ 1`, no torsionless chain terminal
  exists. At `id(_A A) = 2`, a horn-(A*) counterexample (totally-reflexive
  halt, claims 29–30) must therefore have `domdim(A_A) = 0`.
- Neither converse in the chain is proved. The calibration below shows all
  three conditions coincide on the entire anchor set, so no counterexample
  to either converse exists among GF(2) Loewy-4 two-vertex Gorenstein
  algebras with `id ≥ 2`.

## Calibration computation (verified-computationally)

Script: `experiments/gorenstein-symmetry-proof/calibrate-trace-ideal-gorenstein-anchors.py`
(command: `uv run python experiments/gorenstein-symmetry-proof/calibrate-trace-ideal-gorenstein-anchors.py`).
Engine: QPA rust port, Python binding `import qpa`, port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`. Field GF(2). Conventions:
right modules, `A` basic, `id(_A A) = pd(DA_A)` recomputed per algebra.
Output data: `data/gorenstein-symmetry-proof/trace-ideal-calibration-gf2-loewy4.json`
(gitignored). Human summary:
`results/gorenstein-symmetry-proof/trace-ideal-calibration-gf2-loewy4.md`.

Scope (exact, closed): every certified Gorenstein row with left injective
dimension `≥ 2` in the sibling counterexample-thread data files for the
GF(2) Loewy-4 two-vertex strata — quiver classes T (2), LL (6), LT (3),
DD (106), 3T (25); classes L and 2L contribute 0. Total 142 algebras.
Per algebra the script computes `I⁰ = E(A_A)`, `Hom(I⁰, A)`, `𝔷` (sum of
images of `h∘ι`), `r(𝔷)` (intersection of kernels), the proj-injective
vertices, `domdim(A_A)`, the top-multiplicity table `m_{i,v}` of the
minimal projective resolution of `DA_A`, and `V_soc`, `V_dead`, `W_+`.

Four claim-32 runtime checks, all passing on all 142 rows, zero failures:
`zeta_top_support = proj-injective vertices` (II1); `no proj-injective ⟹
r(𝔷) ≠ 0` (II1(4)); `V_dead = ∅` on Gorenstein algebras (FF3(5)); `𝔷` a
proper ideal on non-selfinjective algebras.

Results (exhaustive profile):

| class | id | count | domdim | proj-inj | 𝔷 | r(𝔷) |
|---|---|---|---|---|---|---|
| T, DD, 3T | 3 | 133 | 0 | none | `Hom(I⁰,A) = 0`, so `𝔷 = 0` | `= A` |
| LL, LT | 2 | 5 | 0 | none | `0 ≠ 𝔷 ⊆ rad` (dim 4–5 of 10) | dim 8–9 |
| LL | 2 | 4 | 2 | yes | `𝔷 ⊄ rad` | `= 0` |

Headline empirical facts on this closed set:

1. `r(𝔷) = 0 ⟺ domdim(A_A) ≥ 1 ⟺ A has a proj-injective` — the proved
   chain of II5.1 is a chain of equivalences here (4 algebras on each side).
2. All 133 anchors of injective dimension 3 have `Hom(E(A_A), A) = 0`
   outright: the trace ideal is empty-handed. The trace tool bites only at
   the `id = 2` edge in this stratum.
3. `V_dead = ∅` on every anchor, and `(supp T_0, W_+)` is always a
   partition of the two vertices (81 anchors one way, 61 the other). By
   claim 32 (II3), a hypothetical `𝒯`-member over an algebra of this
   shape would need its top supported exactly in the single `W_+` vertex.

## Canonical implications

- Claim 33 (new): Theorem II5 + Corollary II5.1 — horn (A*) at
  `id(_A A) = 2` requires `domdim(A_A) = 0`; proved chain
  `domdim ≥ 1 ⟹ r(𝔷) = 0 ⟹ proj-injective exists`.
- Frontier item 1 of the P-24 note (calibrate `𝔷` on concrete algebras) is
  closed with the exact scope above.

## Frontier

1. Converses: does `r(𝔷) = 0` force `domdim(A_A) ≥ 1`? Does a
   proj-injective force `r(𝔷) = 0`? Both hold on all 142 anchors.
2. Is `𝔷 = 0` (`Hom(E(A_A), A) = 0`) forced at `id ≥ 3` beyond the
   two-vertex Loewy-4 stratum, or an artifact of its shape? If structural,
   trace-based horn kills are confined to `id = 2` — consistent with the
   campaign's reduction to `id(_A A) = 2` being the right battlefield.
3. Carried from P-24: (C*-per) short-cycle kill (1-cycle anatomy of an
   eventually-periodic run), (B*) via II3 layer transfer plus locked
   simples, GNC-left at finite `id(_A A)`, general-`n` transport.
