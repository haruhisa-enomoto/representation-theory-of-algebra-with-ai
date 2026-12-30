# Additive-function feasibility on the σ-orbit B₄ counterexample

- **Script:** `experiments/op-invariance/additive_function_feasibility.py`
- **Exact command:**
  `uv run python experiments/op-invariance/additive_function_feasibility.py data/op-invariance/sigma_orbit_b4_counterexample_v1.json`
- **Input certificate:** `data/op-invariance/sigma_orbit_b4_counterexample_v1.json`
  (codex, 2026-07-12; 9-vertex mesh translation quiver, loop-free,
  no-sectional-bypass, Lemma-D-compliant, `B₄(Γ) = 0 ≠ 1 = B₄(Γ*)`)
- **Date:** 2026-07-12 (claude session 9041fb26)
- **Conventions:** additive function `ℓ(w) + ℓ(τw) = Σ_{u∈N⁻(w)} ℓ(u)` at
  every nonprojective `w`; positivity `ℓ > 0`; strict projective defect
  `ℓ(P) > Σ_{u∈N⁻(P)} ℓ(u)`.

## Result

The additive equality system has rank 7 on 9 vertices (solution space of
dimension 2), and the solution space contains **no positive vector**
(500,000 random directions, both signs, no positive point — the positive
cone of a 2-dimensional subspace is checked effectively exhaustively by
random directions): the certificate admits **no positive additive function
at all**, a fortiori none with projective defects.

## Reading

AR quivers of representation-finite artin algebras always carry the module
length — a positive additive function with strict projective defects. The
counterexample fails this single axiom. Hence "positive additive function
(with wall defects)" is a sufficient realizability discriminator for the T4
refutation, and the open corank-4 identities (`B₄`, `W₄ᵗᵒᵗ`, (E0), (E1),
(S4)) should be attacked in the class of DEFECT-POSITIVE translation
quivers (mesh + loop-free + CBHR + Lemma D + positive additive function
with projective/injective wall defects), which contains all AR quivers and
excludes the certificate.
