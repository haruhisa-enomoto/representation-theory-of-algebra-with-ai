# Stratum P-34: Euler chi-vectors and the numerical kill of the RHom-dead horn

Date: 2026-07-29T11:33:51+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Two items. First, a bookkeeping remark closing the P-33 frontier's
direct attack: at `id(_A A) = 2`, for any `X ∈ ⊥A` the torsion part
`t(X) = Rej_X(A)` again lies in `⊥A` (LES through the torsionless
quotient `X̄ = X/t`, using `Ext³(−, A) = 0` and `X̄ ↪ A^N`), with
`t(X)* ≅ Ext¹(X̄, A)` and `Ext²(X̄, A) = 0`. Iterating descends to
either a nonzero RHom-dead module or a torsionless terminal — this is
exactly the claim-29 canonical chain read in left coordinates through
the claim-28 duality. No new claim; the direct proof of
`⊥A ⊆ Sub(_A A)` faces the same three horns (claims 29–30). Recorded
so the attack is not re-derived.

Second, the stratum: an additive Euler functional that can kill the
horn (B*) per algebra, with exact values on all 9 anchors.

## Lemma II17 (the chi-functional at finite injective dimension)

Let `id(_A A) = n < ∞` and set, for a left module `X`,
`χ(X) = Σ_{i=0}^{n} (−1)^i dim Ext^i(X, _A A)`.

1. (Additivity) `χ` is additive on short exact sequences, hence
   factors through `K₀(mod A)`: `χ(X) = Σ_v m_v(X) · χ(S_v)` with
   `m_v` the composition multiplicities. Proof: the `Ext(−, A)` long
   exact sequence is bounded (degrees `> n` vanish); the alternating
   dimension sum of a bounded exact sequence is zero.
2. (Cartan determination) `Σ_v (dim e_v A e_w) · χ(S_v) = dim e_w A`
   for every `w`, since `[Ae_w : S_v] = dim e_v A e_w` and
   `χ(Ae_w) = dim Hom(Ae_w, A) = dim e_w A`. So `χ(S)` solves the
   left-Cartan integer system; when `det C ≠ 0` it is determined by
   Cartan data alone, no resolutions needed. In particular the
   solvability of this system over `ℤ` is a necessary condition for
   `id(_A A) < ∞` (vacuous when `det C = ±1`).
3. (The pin) Any `X ∈ 𝒯` (the RHom-dead class of claim 29:
   `Ext^{0..n}(X, A) = 0`, equivalently `Tor_•(D(A), X) = 0` by
   claim 28) satisfies `Σ_v m_v(X) · χ(S_v) = 0`. This recasts the
   claim-29(b) Euler relation through `K₀`.
4. (The kill) If `χ(S_v) > 0` for every `v`, then `𝒯 = 0`: SNC-left
   holds for `A` and horn (B*) is empty — with no Gorenstein
   hypothesis. (A counterexample with this sign pattern must realize
   horn (A*) or (C*).)
5. (No all-nonpositive case) `χ(_A A) = dim End(A) = dim A > 0`, so
   some `χ(S_v)` is always positive. The failure mode of (4) is mixed
   signs or zeros only.

## Computation (verified-computationally, exact scope)

Program:
`experiments/gorenstein-symmetry-proof/compute-euler-chi-vectors-id2-anchors.py`
(engine: qpa rust port, GF(2)). Scope: all 9 certified Gorenstein
id-2 GF(2) Loewy-4 two-vertex anchors (6 LL, 3 LT). Three routes
asserted equal per anchor: (1) per-vertex Betti numbers of the
minimal resolution of `DA_A` (`χ_v = a₀ − a₁ + a₂`, claim-28
duality); (2) `Σ (−1)^i dim Ext^i_B(S_v, B_B)` over `B = A^op` via
syzygies; (3) the Cartan system of II17(2), including the total
`Σ_v [_AA : S_v] χ_v = dim A`. Data:
`data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf2-loewy4.json`.

| anchors | Betti of `DA_A` (per vertex) | `χ` | verdict |
|---|---|---|---|
| all 6 LL (both domdim classes) | swap-pairs of (2,0),(1,0),(0,1) and (4,0),(3,2),(0,3) | (1, 1) | `𝒯 = 0` numerically; (B*) empty; SNC-left holds |
| all 3 LT (domdim 0) | (4,0),(1,9),(0,2) | (3, −7) | mixed signs; kill unavailable; any `𝒯`-module has `m ∝ (7,3)`, `dim ∈ 10ℤ` |

## Headline consequences

- The sign pattern of `χ(S)` is NOT controlled by `id(_A A) = 2`,
  nor by domdim: the two fake-lock LL anchors (domdim 0) are
  positive, the three LT anchors (domdim 0) are mixed. "χ-positivity
  at id 2" is refuted as a general theorem; the kill II17(4) is a
  per-algebra sieve, not a uniform horn closure.
- On the LL profile the RHom-dead horn is numerically dead. This is
  the first (B*)-exclusion that does not pass through Gorensteinness
  (claim 29(b) needs `id(A_A) < ∞`).
- Sieve upgrade for candidate testing: compute `χ(S)` from Cartan
  data (II17(2), instant). If positive, (B*) is off the table for
  that candidate and only horns (A*)/(C*) need testing; if mixed,
  the pin II17(3) restricts `𝒯`-scans to composition vectors in a
  proper subcone.

## Canonical implications

- Claim 42 (new): Lemma II17 and the anchor computation.

## Frontier

1. Horn (A*)/(C*) analogues: `χ(E) = dim E* > 0` on `⊥A`-modules, so
   `χ` alone cannot kill them; the LT pin (7,3) could combine with
   claim 30(c)'s support constraints if a candidate with mixed signs
   ever appears.
2. Carried: `𝔞 = 𝔷'` vs `𝔞 ⊋ 𝔷'` dichotomy (claim 40); (C*-per)
   pressure points (claim 34); (B*) via II3 layer transfer;
   general-`n` transport.
