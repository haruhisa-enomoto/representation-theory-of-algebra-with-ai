# Stratum P-28: a projective-injective does not force positive dominant dimension

Date: 2026-07-29T10:18:22+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Claim 35 reduced the last open converse in the claim-33(a) chain to:
does a projective-injective right module force `domdim(A_A) ≥ 1`
(equivalently `r(𝔷) = 0`)? Answer: NO. The chain
`domdim ≥ 1 ⟺ r(𝔷) = 0 ⟹ ∃ proj-injective` is strict.

## The witness

Over any field `k`: quiver `Q` with vertices `1, 2, 3`, arrows
`α : 1 → 2`, `δ : 2 → 3`, `γ : 3 → 3`; `A = kQ/(αδ, δγ, γ²)`
(monomial, `dim A = 6`, Loewy length 2 on each projective).

Right projectives: `P(1) = ⟨e₁, α⟩` (top `S₁`, socle `S₂`),
`P(2) = ⟨e₂, δ⟩` (top `S₂`, socle `S₃`), `P(3) = ⟨e₃, γ⟩` (top and
socle `S₃`). Right injectives: `I(1) = D(Ae₁) = S₁`;
`I(2) = D(Ae₂)` of dimension 2 with top `S₁`, socle `S₂`;
`I(3) = D(Ae₃)` of dimension 3 (`Ae₃ = ⟨e₃, δ, γ⟩`).

1. `P(1) ≅ I(2)` is projective-injective: both are non-split
   extensions of `S₁` by `S₂`, and `dim Ext¹(S₁, S₂) = 1` (one
   arrow, no surviving length-2 paths `1 → 2`), so the non-split
   extension is unique up to isomorphism.
2. `domdim(A_A) = 0`: `soc P(2) = S₃`, so `E(P(2)) = I(3)`, which is
   indecomposable of dimension 3 while every projective has
   dimension 2 — `E(A_A) = I(2) ⊕ I(3) ⊕ I(3)` has a non-projective
   summand.
3. By claim 35, `r(𝔷) ≠ 0`.

## Machine verification

`experiments/gorenstein-symmetry-proof/verify-projinj-without-domdim-counterexample.py`
(engine: qpa rust port, Python binding, PORT_GIT_COMMIT
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, GF(2), right modules):
projective dimensions `[2, 2, 2]`; proj-injective vertices `[1]`;
`dim E(A_A) = 8`, not projective; `domdim(A_A) = 0`; injective
dimensions `[1, 2, 3]`; `dim 𝔷 = 4`, `dim r(𝔷) = 2 ≠ 0`. All
assertions pass.

## Consequences

- The claim-32(a) proj-injective case split is strictly finer than
  the claim-35 dominant-dimension dichotomy: on the (A*) battlefield
  (`domdim(A_A) = 0`, `r(𝔷) ≠ 0`) BOTH proj-inj cases occur. The
  coincidence `∃ proj-inj ⟺ domdim ≥ 1` observed on all 142
  calibration anchors (claim 33(c)) is a feature of that stratum,
  not a theorem.
- `𝔷 ⊄ rad` is possible with `r(𝔷) ≠ 0` (here `𝔷` contains `e` for
  the proj-inj vertex yet annihilates nothing enough): trace-ideal
  size and trace-annihilator vanishing are independent axes.

## Canonical implications

- Claim 36 (new): the second arrow of claim 33(a) does not reverse;
  witness as above. Claim 35's closing question is answered
  negatively.
