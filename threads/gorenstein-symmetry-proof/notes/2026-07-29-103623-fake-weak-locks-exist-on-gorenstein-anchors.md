# Stratum P-30: fake weak locks exist — the 𝔷'-part of 𝔞 has no separating power

Date: 2026-07-29T10:36:23+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Claim 37 pinned the locked socle line of a counterexample at
`id(_A A) = 2` into the computable "weak lock" space

  `L = soc(_A A) ∩ l(𝔷') ∩ ⋂_{v ∈ 𝒫₀} ann_A(D(e_vA))`,

using the lower bound `𝔷' ⊆ 𝔞 = r-ann(γ²)` and the claim-24(d)
annihilations. Frontier question (P-29, item 1): is `L = 0` on
Gorenstein `id = 2` algebras — i.e., do the weak conditions alone
already separate counterexamples from Gorenstein algebras?

## Answer: NO (verified-computationally, exact scope)

Probe: `experiments/gorenstein-symmetry-proof/probe-fake-locks-on-id2-gorenstein-anchors.py`
(engine: qpa rust port, Python binding, PORT_GIT_COMMIT
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, GF(2); all computations
over `B = A^op` with right modules; `l_A(𝔷') = r_B(𝔷'_B)`;
`ann_A(D(e_vA)) = ⋂_{g: B→I_B(v)} ker g`; `v ∈ 𝒫₀` via the duality
`Ext²_{mod-A}(DA, e_vA) ≅ Ext²_{mod-B}(I_B(v), B)`). Scope: all 9
certified Gorenstein `id = 2` anchors of the GF(2) Loewy-4
two-vertex strata (LL 6, LT 3). Data:
`data/gorenstein-symmetry-proof/fake-lock-probe-id2-gf2-loewy4.json`.

| profile | count | `𝒫₀` | `dim l(𝔷')` | `dim soc(_A A)` | `dim L` |
|---|---|---|---|---|---|
| domdim 2 (left proj-inj exists) | 4 | {proj-inj vertex} | 0 | 2 | 0 |
| domdim 0 (no proj-inj) | 5 | ∅ | 8–9 (of 10) | 4 | 4 |

On every domdim-0 Gorenstein anchor: `𝒫₀ = ∅` (both `Ext²(DA, P(v))`
nonzero) and `soc(_A A) ⊆ l(𝔷')`, so `L = soc(_A A)` — EVERY socle
line is a weak lock. On the domdim-2 anchors `l(𝔷') = 0` (claim
37(b)) and `L = 0` trivially.

## Why `soc(_A A)·𝔷' = 0` is identically true here

For `u ∈ soc(_A A)` and `z' = h(1) ∈ 𝔷'` (`h : J⁰ = E(_A A) → A`
left-linear): `u·z' = u·h(1) = h(u·1) = h(u)`. Since
`soc(_A A) = soc(J⁰)` (essential extension), `soc(_A A)·𝔷' =
Σ_h h(soc J⁰)`. On all five domdim-0 anchors every hom `J⁰ → A`
kills `soc J⁰`. (Not claimed as a theorem; recorded as the observed
mechanism. If it were a theorem at `id(_A A) = 2`, domdim 0, the
`U_S·𝔷' = 0` pin of claim 37 would be vacuous exactly on the
battlefield.)

## Consequences for the attack map

1. The weak lock conditions (`U·𝔷' = 0`, `U·D(𝒫₀) = 0`) carry NO
   separating power on the domdim-0 battlefield in this stratum:
   `𝒫₀` can be empty, and the `𝔷'`-annihilation is satisfied by the
   whole socle. Route (i) must use the FULL defect annihilator
   `𝔞 = r-ann(γ²)` (its part beyond `𝔷'`) or the witness origin.
2. `𝒫₀ = ∅` is possible on Gorenstein `id = 2` algebras — the
   claim-23 reachability sum can lose its `𝒫₀`-term entirely; on
   such algebras `R = Σ_{f ∈ 𝔞} im f` alone must reach `DA`.
   Computing `𝔞` itself (which needs `γ²` and lifted chain maps) is
   the missing computational capability.
3. Empirical: `dim 𝔷' = dim 𝔷` on all 9 anchors (5/5/4 pattern
   matching the P-25 right-trace calibration).

## Canonical implications

- Claim 38: the weak-lock space is nonzero (equal to the full
  socle) on all 5 domdim-0 Gorenstein id-2 anchors — claim 37's
  pins do not suffice to kill the horns; route (i) is redirected to
  the full `𝔞` or the witness origin.

## Frontier

1. Compute `𝔞 = r-ann(γ²)` exactly on the 5 domdim-0 anchors:
   needs `γ²` as an extension class and the End(DA)-action on
   `Ext²(DA, A)` (chain-map lifting along the minimal resolution of
   `DA`). Then: is the TRUE lock space zero on Gorenstein anchors?
2. Decide whether `Σ_h h(soc J⁰) = 0` is a theorem at
   `id(_A A) = 2`, domdim 0 — if yes, the `U_S·𝔷' = 0` pin is
   vacuous on the battlefield and claim 37(c1) should be
   deprecated in the attack map; if no, find where it bites.
3. Carried: (C*-per) pressure points; (B*) via II3; general-`n`.
